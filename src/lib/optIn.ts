import type { Answer, CandidateResult } from '../types'

// Gerado uma vez por carregamento de página (top-level do módulo) — nunca
// persistido em localStorage/cookie, então não sobrevive a um refresh nem é
// reaproveitável entre visitas. Serve só pra permitir ao backend fazer dedupe
// de duplo clique/duplo submit dentro da mesma sessão.
export const sessionUuid = crypto.randomUUID()

export interface OptInPayload {
  session_uuid: string
  timestamp: string
  respostas: Array<
    | {
        tipo: 'tese'
        tese_id: string
        opcao_selecionada: 'concorda' | 'neutro' | 'discorda'
        importante_pra_mim: boolean
      }
    | {
        tipo: 'multipla_escolha'
        tese_id: string
        opcao_selecionada: string
      }
  >
  resultado: Array<{ candidato_id: string; compatibilidade_pct: number }>
}

/**
 * Monta o payload anônimo a partir das respostas e do resultado JÁ calculado
 * (com peso de "importante" aplicado — o mesmo ranking mostrado como
 * principal na tela de resultado). Não inclui nada além do especificado:
 * sem nome, email, IP ou identificador de dispositivo.
 */
export function buildOptInPayload(
  answers: Record<string, Answer>,
  results: CandidateResult[],
): OptInPayload {
  const respostas: OptInPayload['respostas'] = Object.entries(answers).map(([questionId, answer]) => {
    if (answer.tipo === 'tese') {
      return {
        tipo: 'tese',
        tese_id: questionId,
        opcao_selecionada: answer.stance,
        importante_pra_mim: answer.importante,
      }
    }
    return {
      tipo: 'multipla_escolha',
      tese_id: questionId,
      opcao_selecionada: answer.opcaoId,
    }
  })

  const resultado = results.map((r) => ({
    candidato_id: r.candidate.id,
    compatibilidade_pct: r.percentage,
  }))

  return {
    session_uuid: sessionUuid,
    timestamp: new Date().toISOString(),
    respostas,
    resultado,
  }
}

/**
 * Único ponto do app que faz um request de rede. Só é chamado a partir de um
 * clique explícito em "Enviar" no card de opt-in — nunca automaticamente.
 */
export async function submitOptIn(payload: OptInPayload): Promise<void> {
  const res = await fetch('/api/submit-response', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(payload),
  })
  if (!res.ok) {
    throw new Error(`submit_failed_${res.status}`)
  }
}
