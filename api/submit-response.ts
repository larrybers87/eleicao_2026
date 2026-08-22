import type { VercelRequest, VercelResponse } from '@vercel/node'
import { createClient } from '@supabase/supabase-js'
import { z } from 'zod'

// ---------------------------------------------------------------------------
// Rate limit efêmero por IP — só em memória do processo da function, nunca
// persistido em disco/banco. Reseta a cada cold start; propositalmente
// "básico" (ver prompt de origem) — não é uma defesa contra abuso distribuído,
// só um freio contra double-submit/script simples.
// ---------------------------------------------------------------------------
const RATE_LIMIT_WINDOW_MS = 60_000
const RATE_LIMIT_MAX_REQUESTS = 5
const hitsByIp = new Map<string, number[]>()

function isRateLimited(ip: string): boolean {
  const now = Date.now()
  const hits = (hitsByIp.get(ip) ?? []).filter((t) => now - t < RATE_LIMIT_WINDOW_MS)
  hits.push(now)
  hitsByIp.set(ip, hits)
  // Evita crescimento ilimitado do Map num processo de vida longa.
  if (hitsByIp.size > 5000) hitsByIp.clear()
  return hits.length > RATE_LIMIT_MAX_REQUESTS
}

// ---------------------------------------------------------------------------
// Schema — .strict() em todos os níveis: qualquer campo fora do esperado
// (ex.: alguém tentando injetar "nome", "email", "device_id") faz o payload
// inteiro ser rejeitado com 400, antes de chegar perto do banco.
// ---------------------------------------------------------------------------
const respostaSchema = z.discriminatedUnion('tipo', [
  z
    .object({
      tipo: z.literal('tese'),
      tese_id: z.string().min(1).max(50),
      opcao_selecionada: z.enum(['concorda', 'neutro', 'discorda']),
      importante_pra_mim: z.boolean(),
    })
    .strict(),
  z
    .object({
      tipo: z.literal('multipla_escolha'),
      tese_id: z.string().min(1).max(50),
      opcao_selecionada: z.string().min(1).max(50),
    })
    .strict(),
])

const resultadoSchema = z
  .object({
    candidato_id: z.string().min(1).max(50),
    compatibilidade_pct: z.number().min(0).max(100),
  })
  .strict()

const payloadSchema = z
  .object({
    session_uuid: z.string().uuid(),
    timestamp: z.string().datetime({ offset: true }),
    respostas: z.array(respostaSchema).min(1).max(100),
    resultado: z.array(resultadoSchema).min(1).max(50),
  })
  .strict()

export default async function handler(req: VercelRequest, res: VercelResponse) {
  if (req.method !== 'POST') {
    res.status(405).json({ error: 'method_not_allowed' })
    return
  }

  // IP usado só efemeramente pra throttling em memória — nunca gravado no
  // banco, nunca passado a console.log/console.error nesta função.
  const ip = String(req.headers['x-forwarded-for'] ?? req.socket.remoteAddress ?? 'unknown')
    .split(',')[0]
    .trim()

  if (isRateLimited(ip)) {
    res.status(429).json({ error: 'rate_limited' })
    return
  }

  const parsed = payloadSchema.safeParse(req.body)
  if (!parsed.success) {
    res.status(400).json({ error: 'invalid_payload' })
    return
  }

  const supabaseUrl = process.env.SUPABASE_URL
  const serviceKey = process.env.SUPABASE_SERVICE_ROLE_KEY
  if (!supabaseUrl || !serviceKey) {
    res.status(500).json({ error: 'server_not_configured' })
    return
  }

  const { session_uuid, timestamp, respostas, resultado } = parsed.data

  const supabase = createClient(supabaseUrl, serviceKey, {
    auth: { persistSession: false },
  })

  // upsert com ignoreDuplicates: se o mesmo session_uuid chegar de novo
  // (duplo clique, retry de rede), a segunda tentativa é silenciosamente
  // ignorada em vez de gerar erro de unique constraint ou linha duplicada.
  const { error } = await supabase
    .from('respostas_anonimas')
    .upsert(
      { session_uuid, timestamp, respostas, resultado },
      { onConflict: 'session_uuid', ignoreDuplicates: true },
    )

  if (error) {
    console.error('[submit-response] falha ao gravar no Supabase:', error.message)
    res.status(500).json({ error: 'storage_failed' })
    return
  }

  res.status(200).json({ ok: true })
}
