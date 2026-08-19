/**
 * Validação de integridade de dados/teses.json. Reimplementa em TS as checagens
 * que sessões anteriores rodavam ad-hoc em Python (ver dados/LEIA-ME_handoff.md):
 *   - todo candidato tem entrada em posicoes de toda pergunta tese
 *   - nenhum peso fora de 1-3
 *   - nenhum id de opção duplicado dentro da mesma pergunta
 *   - candidatos_alinhados só referencia ids de candidatos que existem
 *   - eixo de cada pergunta está na lista declarada em `eixos`
 *   - ids de pergunta únicos
 *   - schema de tese (posicoes, sem opcoes) e multipla_escolha (opcoes, sem posicoes) não se misturam
 *
 * Uso: npm run validate-teses
 */
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const SOURCE = path.resolve(__dirname, '..', 'dados', 'teses.json')

const d = JSON.parse(fs.readFileSync(SOURCE, 'utf-8'))
const candidateIds: string[] = d.candidatos.map((c: any) => c.id)
const eixosValidos: string[] = d.eixos

const errors: string[] = []
const seenQuestionIds = new Set<string>()

for (const q of d.perguntas) {
  const ctx = `[${q.id}]`

  if (seenQuestionIds.has(q.id)) errors.push(`${ctx} id de pergunta duplicado`)
  seenQuestionIds.add(q.id)

  if (!eixosValidos.includes(q.eixo)) errors.push(`${ctx} eixo "${q.eixo}" não está na lista declarada em 'eixos'`)

  if (q.tipo === 'tese') {
    if (q.opcoes) errors.push(`${ctx} tipo=tese mas tem campo 'opcoes' residual`)
    if (!q.posicoes) { errors.push(`${ctx} tipo=tese sem campo 'posicoes'`); continue }

    for (const id of candidateIds) {
      const pos = q.posicoes[id]
      if (!pos) { errors.push(`${ctx} falta posição de '${id}'`); continue }
      if (!['concorda', 'neutro', 'discorda', 'sem_posicao'].includes(pos.stance)) {
        errors.push(`${ctx} stance inválida para '${id}': ${pos.stance}`)
      }
      if (!(pos.peso >= 1 && pos.peso <= 3)) errors.push(`${ctx} peso fora de 1-3 para '${id}': ${pos.peso}`)
      if (!pos.proposta) errors.push(`${ctx} proposta vazia para '${id}'`)
    }
    for (const id of Object.keys(q.posicoes)) {
      if (!candidateIds.includes(id)) errors.push(`${ctx} posição para candidato inexistente '${id}'`)
    }
  } else if (q.tipo === 'multipla_escolha') {
    if (q.posicoes) errors.push(`${ctx} tipo=multipla_escolha mas tem campo 'posicoes' residual`)
    if (!q.opcoes || q.opcoes.length === 0) { errors.push(`${ctx} tipo=multipla_escolha sem 'opcoes'`); continue }

    const seenOptIds = new Set<string>()
    for (const opt of q.opcoes) {
      if (seenOptIds.has(opt.id)) errors.push(`${ctx} id de opção duplicado: '${opt.id}'`)
      seenOptIds.add(opt.id)
      if (!opt.proposta_ref) errors.push(`${ctx} opção '${opt.id}' sem proposta_ref`)
      for (const [id, peso] of Object.entries(opt.candidatos_alinhados)) {
        if (!candidateIds.includes(id)) errors.push(`${ctx} opção '${opt.id}' referencia candidato inexistente '${id}'`)
        if (!((peso as number) >= 1 && (peso as number) <= 3)) {
          errors.push(`${ctx} opção '${opt.id}' peso fora de 1-3 para '${id}': ${peso}`)
        }
      }
    }
  } else {
    errors.push(`${ctx} tipo desconhecido: ${q.tipo}`)
  }
}

const teseCount = d.perguntas.filter((q: any) => q.tipo === 'tese').length
const mcCount = d.perguntas.filter((q: any) => q.tipo === 'multipla_escolha').length

console.log(`Perguntas: ${d.perguntas.length} (${teseCount} tese, ${mcCount} multipla_escolha) | Candidatos: ${candidateIds.length}`)

if (errors.length === 0) {
  console.log('✓ 0 erros de integridade.')
  process.exit(0)
} else {
  console.error(`✗ ${errors.length} erro(s) de integridade:`)
  errors.forEach((e) => console.error('  -', e))
  process.exit(1)
}
