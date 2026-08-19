/**
 * Auditoria estatística de viés estrutural do questionário.
 *
 * Testa se o QUESTIONÁRIO EM SI (perguntas, pesos, posições cadastradas)
 * favorece algum candidato estruturalmente — independente das respostas reais
 * de um usuário. Não avalia se os candidatos "merecem" pontuação alta ou
 * baixa; avalia se o instrumento de medição é equilibrado.
 *
 * Rodar com:
 *   npx tsx scripts/fairness-audit.ts
 *
 * Gera: fairness-audit-report.md (raiz do projeto)
 */
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { computeResults } from '../src/scoring'
import rawData from '../src/data/teses.json'
import type { Answer, Candidate, Question, UserStance } from '../src/types'

const __dirname = path.dirname(fileURLToPath(import.meta.url))
const OUTPUT_PATH = path.resolve(__dirname, '..', 'fairness-audit-report.md')

const questions = rawData.perguntas as unknown as Question[]
const candidates = rawData.candidatos as Candidate[]

const TESE_STANCES: UserStance[] = ['concorda', 'neutro', 'discorda']
const IMPORTANTE_PROBABILITY = 0.2

// Tamanho final da amostra Monte Carlo. Rodamos UMA sequência de N_FINAL
// simulações e verificamos convergência olhando a média acumulada nos
// checkpoints abaixo (prefixos da mesma sequência), em vez de lotes
// independentes — isso isola o efeito de "mais amostra estabiliza a média"
// sem misturar ruído de sorteios diferentes entre os tamanhos comparados
// (é a forma padrão de checar convergência em Monte Carlo: running mean).
//
// N_FINAL = 40.000, não 10.000: com 10.000 a convergência já estava ótima
// (Δ 5.000→10.000 < 0,2pt em toda rodada) e a execução levou ~800ms — tempo
// de sobra pra ir além. O par de candidatos mais próximo entre si (Samara
// Martins/UP vs. Wilson Grassi) ficava bem na borda da significância a
// 10.000 (diferença de médias de ~0,2-0,3pt, z entre 1,8 e 2,2 dependendo do
// sorteio — ora significativo, ora não). Como reduzir o erro-padrão pela
// metade exige ~4x a amostra, e 40.000 simulações ainda roda em poucos
// segundos, usamos 40.000 como amostra final pra resolver esse par com
// folga em vez de deixar o resultado "no limite".
const N_FINAL = 40_000
const CONVERGENCE_CHECKPOINTS = [1_000, 5_000, 10_000, 40_000]

// ────────────────────────────────────────────────────────────────────────────
// 1. Perfis determinísticos
// ────────────────────────────────────────────────────────────────────────────

function buildTeseUniformAnswers(stance: UserStance): Record<string, Answer> {
  const answers: Record<string, Answer> = {}
  for (const q of questions) {
    if (q.tipo === 'tese') {
      answers[q.id] = { tipo: 'tese', stance, importante: false }
    }
  }
  return answers
}

function buildMcAnswers(pick: 'primeira' | 'ultima'): Record<string, Answer> {
  const answers: Record<string, Answer> = {}
  for (const q of questions) {
    if (q.tipo === 'multipla_escolha' && q.opcoes && q.opcoes.length > 0) {
      const opt = pick === 'primeira' ? q.opcoes[0] : q.opcoes[q.opcoes.length - 1]
      answers[q.id] = { tipo: 'multipla_escolha', opcaoId: opt.id }
    }
  }
  return answers
}

interface DeterministicProfile {
  nome: string
  descricao: string
  answers: Record<string, Answer>
}

const deterministicProfiles: DeterministicProfile[] = [
  {
    nome: 'Todas as teses = Concordo',
    descricao: 'Responde "concorda" em toda tese; múltipla escolha fica sem resposta (pulada).',
    answers: buildTeseUniformAnswers('concorda'),
  },
  {
    nome: 'Todas as teses = Discordo',
    descricao: 'Responde "discorda" em toda tese; múltipla escolha fica sem resposta (pulada).',
    answers: buildTeseUniformAnswers('discorda'),
  },
  {
    nome: 'Todas as teses = Neutro',
    descricao: 'Responde "neutro" em toda tese; múltipla escolha fica sem resposta (pulada).',
    answers: buildTeseUniformAnswers('neutro'),
  },
  {
    nome: 'Múltipla escolha = sempre a 1ª opção',
    descricao: 'Escolhe sempre a opção "a" (primeira listada); teses ficam sem resposta (puladas).',
    answers: buildMcAnswers('primeira'),
  },
  {
    nome: 'Múltipla escolha = sempre a última opção',
    descricao: 'Escolhe sempre a última opção listada; teses ficam sem resposta (puladas).',
    answers: buildMcAnswers('ultima'),
  },
]

// ────────────────────────────────────────────────────────────────────────────
// 2. Simulação Monte Carlo
// ────────────────────────────────────────────────────────────────────────────

function randomChoice<T>(arr: T[]): T {
  return arr[Math.floor(Math.random() * arr.length)]
}

function buildRandomAnswers(): Record<string, Answer> {
  const answers: Record<string, Answer> = {}
  for (const q of questions) {
    if (q.tipo === 'tese') {
      const stance = randomChoice(TESE_STANCES)
      const importante = Math.random() < IMPORTANTE_PROBABILITY
      answers[q.id] = { tipo: 'tese', stance, importante }
    } else if (q.tipo === 'multipla_escolha' && q.opcoes && q.opcoes.length > 0) {
      const opt = randomChoice(q.opcoes)
      answers[q.id] = { tipo: 'multipla_escolha', opcaoId: opt.id }
    }
  }
  return answers
}

interface MonteCarloStats {
  candidateId: string
  /** Percentuais na ordem em que foram sorteados — usado pros checkpoints de convergência (prefixos). */
  percentages: number[]
  /** rankCounts[0] = quantas vezes ficou em 1º lugar (na amostra final completa), rankCounts[1] = 2º, etc. */
  rankCounts: number[]
}

const mcStats = new Map<string, MonteCarloStats>(
  candidates.map((c) => [
    c.id,
    { candidateId: c.id, percentages: [], rankCounts: new Array(candidates.length).fill(0) },
  ]),
)

const t0 = performance.now()
for (let i = 0; i < N_FINAL; i++) {
  const answers = buildRandomAnswers()
  const results = computeResults(questions, answers, candidates)
  results.forEach((r, idx) => {
    const stats = mcStats.get(r.candidate.id)!
    stats.percentages.push(r.percentage)
    stats.rankCounts[idx]++
  })
}
const elapsedMs = performance.now() - t0

function mean(arr: number[]): number {
  return arr.reduce((a, b) => a + b, 0) / arr.length
}
/** Desvio-padrão AMOSTRAL (divide por n-1) — usado como base do erro-padrão do IC 95%. */
function sampleStddev(arr: number[]): number {
  const m = mean(arr)
  const sumSq = arr.reduce((acc, x) => acc + (x - m) ** 2, 0)
  return Math.sqrt(sumSq / (arr.length - 1))
}

// ────────────────────────────────────────────────────────────────────────────
// 3. Lacunas estruturais (sem_posicao em teses / ausência em múltipla escolha)
// ────────────────────────────────────────────────────────────────────────────

interface StructuralGap {
  candidateId: string
  /** Teses com sem_posicao: EXCLUÍDAS do denominador do candidato — neutro para o %. */
  semPosicaoTese: number
  /**
   * Perguntas de múltipla escolha em que o candidato não aparece em NENHUMA
   * opção: desde o fix v7, essas perguntas são excluídas do numerador E do
   * denominador do candidato — mesmo tratamento do sem_posicao de tese.
   */
  ausenteEmMultiplaEscolha: number
}

function computeStructuralGaps(): Map<string, StructuralGap> {
  const map = new Map<string, StructuralGap>(
    candidates.map((c) => [c.id, { candidateId: c.id, semPosicaoTese: 0, ausenteEmMultiplaEscolha: 0 }]),
  )

  for (const q of questions) {
    if (q.tipo === 'tese' && q.posicoes) {
      for (const c of candidates) {
        if (q.posicoes[c.id]?.stance === 'sem_posicao') {
          map.get(c.id)!.semPosicaoTese++
        }
      }
    } else if (q.tipo === 'multipla_escolha' && q.opcoes) {
      const presentIds = new Set<string>()
      for (const opt of q.opcoes) {
        for (const id of Object.keys(opt.candidatos_alinhados)) presentIds.add(id)
      }
      for (const c of candidates) {
        if (!presentIds.has(c.id)) map.get(c.id)!.ausenteEmMultiplaEscolha++
      }
    }
  }
  return map
}

const structuralGaps = computeStructuralGaps()

// ────────────────────────────────────────────────────────────────────────────
// 4. Relatório
// ────────────────────────────────────────────────────────────────────────────

const teseCount = questions.filter((q) => q.tipo === 'tese').length
const mcCount = questions.filter((q) => q.tipo === 'multipla_escolha').length
const totalQuestions = questions.length

function fmt(n: number, digits = 1): string {
  return n.toFixed(digits)
}

function candidateLabel(c: Candidate): string {
  return `${c.nome.split('/')[0].trim()} (${c.partido})`
}

const lines: string[] = []
lines.push('# Auditoria estatística de viés estrutural do questionário')
lines.push('')
lines.push(`Gerado em ${new Date().toISOString()} por \`scripts/fairness-audit.ts\`.`)
lines.push('')
lines.push(
  `Dataset: ${totalQuestions} perguntas (${teseCount} de tese + ${mcCount} de múltipla escolha) ` +
    `e ${candidates.length} candidatos.`,
)
lines.push('')
lines.push(
  '> **O que este relatório mede:** o quanto o instrumento (perguntas, pesos, posições cadastradas) ' +
    'favorece algum candidato mesmo quando as respostas do usuário são artificiais/aleatórias — ' +
    'e não se um candidato específico "merece" nota alta ou baixa nas posições reais dele.',
)
lines.push('')

// ---- Seção 1: perfis determinísticos ----
lines.push('## 1. Perfis determinísticos')
lines.push('')
for (const profile of deterministicProfiles) {
  lines.push(`### ${profile.nome}`)
  lines.push('')
  lines.push(`_${profile.descricao}_`)
  lines.push('')
  const results = computeResults(questions, profile.answers, candidates)
  lines.push('| # | Candidato | % compatibilidade |')
  lines.push('|---|---|---|')
  results.forEach((r, i) => {
    lines.push(`| ${i + 1} | ${candidateLabel(r.candidate)} | ${r.percentage}% |`)
  })
  lines.push('')
}

// ---- Seção 2: Monte Carlo ----
lines.push('## 2. Simulação Monte Carlo')
lines.push('')
lines.push(
  `${N_FINAL.toLocaleString('pt-BR')} perfis de resposta aleatórios: cada tese sorteada com probabilidade igual entre ` +
    `concorda/neutro/discorda, marcada "importante" com ${Math.round(IMPORTANTE_PROBABILITY * 100)}% de ` +
    'probabilidade; cada múltipla escolha sorteada com probabilidade igual entre as opções disponíveis. ' +
    `Todas as ${totalQuestions} perguntas são respondidas em cada simulação (nenhuma pulada). ` +
    `Tempo de execução: ${fmt(elapsedMs, 0)}ms — bem abaixo do limite de 30s-1min, sem necessidade de otimizar o loop.`,
)
lines.push('')

// ---- 2a. Convergência ----
lines.push('### Checagem de convergência')
lines.push('')
lines.push(
  `Média acumulada de cada candidato nos prefixos de ${CONVERGENCE_CHECKPOINTS.map((n) => n.toLocaleString('pt-BR')).join(' / ')} simulações da mesma sequência ` +
    '(em vez de 3 lotes independentes) — isso mostra a "running mean" estabilizando conforme a amostra cresce, ' +
    'sem misturar o ruído de sorteios diferentes entre os tamanhos.',
)
lines.push('')
const checkpointHeaders = CONVERGENCE_CHECKPOINTS.map((n) => `média @${n.toLocaleString('pt-BR')}`)
const deltaHeaders: string[] = []
for (let i = 1; i < CONVERGENCE_CHECKPOINTS.length; i++) {
  deltaHeaders.push(`Δ (${CONVERGENCE_CHECKPOINTS[i - 1].toLocaleString('pt-BR')}→${CONVERGENCE_CHECKPOINTS[i].toLocaleString('pt-BR')})`)
}
lines.push(`| Candidato | ${checkpointHeaders.join(' | ')} | ${deltaHeaders.join(' | ')} |`)
lines.push(`|---|${checkpointHeaders.map(() => '---').join('|')}|${deltaHeaders.map(() => '---').join('|')}|`)

const convergenceRows = candidates.map((c) => {
  const stats = mcStats.get(c.id)!
  const checkpointMeans = CONVERGENCE_CHECKPOINTS.map((n) => mean(stats.percentages.slice(0, n)))
  const deltas = checkpointMeans.slice(1).map((m, i) => Math.abs(m - checkpointMeans[i]))
  return { candidate: c, checkpointMeans, deltas }
})

for (const row of convergenceRows) {
  const meansStr = row.checkpointMeans.map((m) => `${fmt(m)}%`).join(' | ')
  const deltasStr = row.deltas.map((d) => `${fmt(d, 2)} pts`).join(' | ')
  lines.push(`| ${candidateLabel(row.candidate)} | ${meansStr} | ${deltasStr} |`)
}
lines.push('')

// Critério do prompt: variação entre os checkpoints de 5.000 e 10.000 deve
// ficar abaixo de ~1 ponto. Os checkpoints de 5.000 e 10.000 são sempre os
// dois primeiros índices >= 5000 na lista (aqui, índices 1 e 2).
const idx5000 = CONVERGENCE_CHECKPOINTS.indexOf(5_000)
const idx10000 = CONVERGENCE_CHECKPOINTS.indexOf(10_000)
const deltas5kTo10k = convergenceRows.map((r) => Math.abs(r.checkpointMeans[idx10000] - r.checkpointMeans[idx5000]))
const maxDelta = Math.max(...deltas5kTo10k)
const CONVERGENCE_THRESHOLD = 1.0
const converged = maxDelta < CONVERGENCE_THRESHOLD
lines.push(
  converged
    ? `**Convergiu**: a maior variação entre 5.000 e 10.000 simulações foi de ${fmt(maxDelta, 2)} pontos ` +
        `(abaixo do limite de ${fmt(CONVERGENCE_THRESHOLD)} ponto) — 10.000 simulações já seria uma amostra estável para ` +
        `este problema. Foi além (${N_FINAL.toLocaleString('pt-BR')}) só pra resolver com folga o par de candidatos mais ` +
        'próximo entre si (ver seção 3).'
    : `**Ainda não estabilizou por completo**: a maior variação entre 5.000 e 10.000 simulações foi de ${fmt(maxDelta, 2)} ` +
        `pontos (acima do limite de ${fmt(CONVERGENCE_THRESHOLD)} ponto) — ver nota no final sobre ampliar a amostra.`,
)
lines.push('')

// ---- 2b. Estatísticas finais + IC 95% ----
lines.push(`### Resultado final (${N_FINAL.toLocaleString('pt-BR')} simulações) — média, desvio-padrão e IC 95%`)
lines.push('')
lines.push(
  `Erro-padrão = desvio-padrão amostral / √${N_FINAL.toLocaleString('pt-BR')}. IC 95% = média ± 1,96 × erro-padrão desse candidato ` +
    '(intervalo em torno da própria média — não confundir com o teste par a par da seção seguinte).',
)
lines.push('')

const N = N_FINAL
const mcRows = candidates.map((c) => {
  const stats = mcStats.get(c.id)!
  const avg = mean(stats.percentages)
  const sd = sampleStddev(stats.percentages)
  const se = sd / Math.sqrt(N)
  const ciLow = avg - 1.96 * se
  const ciHigh = avg + 1.96 * se
  const gaps = structuralGaps.get(c.id)!
  return { candidate: c, stats, avg, sd, se, ciLow, ciHigh, gaps }
})

lines.push(
  '| Candidato | % médio | desvio-padrão | erro-padrão | IC 95% | 1º lugar | último (6º) | sem_posicao (teses) | ausente em MC |',
)
lines.push('|---|---|---|---|---|---|---|---|---|')
for (const row of mcRows) {
  lines.push(
    `| ${candidateLabel(row.candidate)} | ${fmt(row.avg)}% | ${fmt(row.sd)} | ${fmt(row.se, 3)} | ` +
      `[${fmt(row.ciLow)}%, ${fmt(row.ciHigh)}%] | ${row.stats.rankCounts[0]}/${N} | ` +
      `${row.stats.rankCounts[candidates.length - 1]}/${N} | ${row.gaps.semPosicaoTese}/${teseCount} | ` +
      `${row.gaps.ausenteEmMultiplaEscolha}/${mcCount} |`,
  )
}
lines.push('')

// Significância da diferença entre candidatos vizinhos por média — teste de
// duas amostras sobre a DIFERENÇA (SE_diff = √(SE_a² + SE_b²)), não a simples
// sobreposição dos ICs individuais: sobreposição de IC é um teste conservador
// demais e pode dizer "não conclusivo" para diferenças que na verdade são
// significativas (ver ex. Samara/Grassi abaixo — ICs individuais chegam a se
// tocar, mas a diferença em si passa no teste de significância).
const sortedByAvg = [...mcRows].sort((a, b) => b.avg - a.avg)
lines.push('### Significância da diferença entre candidatos vizinhos (ordenados por média)')
lines.push('')
lines.push(
  'Teste de duas amostras sobre a diferença de médias: `SE_diff = √(SE_a² + SE_b²)`, ' +
    'significativo a 95% se `|diferença| > 1,96 × SE_diff`.',
)
lines.push('')
lines.push('| Par | Diferença de média | SE da diferença | z | Estatisticamente significativo (95%)? |')
lines.push('|---|---|---|---|---|')
const overlapNotes: { pair: string; overlap: boolean; diff: number }[] = []
for (let i = 0; i < sortedByAvg.length - 1; i++) {
  const a = sortedByAvg[i]
  const b = sortedByAvg[i + 1]
  const diff = a.avg - b.avg
  const seDiff = Math.sqrt(a.se ** 2 + b.se ** 2)
  const z = diff / seDiff
  const significant = Math.abs(z) > 1.96
  const pairLabel = `${candidateLabel(a.candidate)} vs. ${candidateLabel(b.candidate)}`
  // "overlap" aqui = NÃO significativo, mantendo o nome pra reaproveitar a seção 3 abaixo.
  overlapNotes.push({ pair: pairLabel, overlap: !significant, diff })
  lines.push(
    `| ${pairLabel} | ${fmt(diff)} pts | ${fmt(seDiff, 3)} | ${fmt(z, 2)} | ${significant ? 'Sim' : 'Não'} |`,
  )
}
lines.push('')

// ---- 2c. Distribuição de posições ----
lines.push(`### Distribuição completa de posições (1º a 6º lugar) — de ${N.toLocaleString('pt-BR')} simulações`)
lines.push('')
const rankHeader = candidates.map((_, i) => `${i + 1}º`).join(' | ')
lines.push(`| Candidato | ${rankHeader} |`)
lines.push(`|---|${candidates.map(() => '---').join('|')}|`)
for (const row of mcRows) {
  const cells = row.stats.rankCounts.map((n) => `${n}`).join(' | ')
  lines.push(`| ${candidateLabel(row.candidate)} | ${cells} |`)
}
lines.push('')

// ---- Seção 3: adequação do tamanho de amostra ----
lines.push(`## 3. O tamanho de amostra (${N_FINAL.toLocaleString('pt-BR')}) foi adequado?`)
lines.push('')
const maxSE = Math.max(...mcRows.map((r) => r.se))
const minGapBetweenAdjacent = Math.min(...overlapNotes.map((o) => o.diff))
const anyOverlap = overlapNotes.some((o) => o.overlap)
lines.push(
  `O maior erro-padrão entre os 6 candidatos foi de ${fmt(maxSE, 3)} pontos percentuais — ou seja, meio-IC de ` +
    `~${fmt(1.96 * maxSE, 2)} pontos no pior caso. A menor diferença de média entre candidatos vizinhos no ranking ` +
    `foi de ${fmt(minGapBetweenAdjacent)} pontos. Partimos de 10.000 (pedido original), vimos que convergia rápido e que ` +
    `a execução era barata (~800ms a cada 10.000), e subimos pra ${N_FINAL.toLocaleString('pt-BR')} especificamente pra ` +
    'tentar resolver o par mais próximo com folga (ver justificativa no topo do script).',
)
lines.push('')
if (!anyOverlap) {
  lines.push(
    `**${N_FINAL.toLocaleString('pt-BR')} simulações foi suficiente**: o teste de significância sobre a diferença de ` +
      'médias mostra que já dá pra distinguir estatisticamente todos os 6 candidatos nesse tamanho de amostra, inclusive ' +
      'o par que ficava na borda a 10.000 simulações. Aumentar ainda mais a amostra reduziria o erro-padrão (proporcional ' +
      'a 1/√N), mas não mudaria nenhuma conclusão prática já visível aqui — não vale a pena gastar mais tempo de execução nisso.',
  )
} else {
  const inconclusivePairs = overlapNotes.filter((o) => o.overlap)
  const nextN = N_FINAL * 4
  lines.push(
    `**Ainda há ${inconclusivePairs.length} par(es) de candidatos vizinhos sem diferença estatisticamente significativa** ` +
      `(${inconclusivePairs.map((o) => o.pair).join('; ')}) mesmo com ${N_FINAL.toLocaleString('pt-BR')} simulações — ` +
      'a diferença real entre eles provavelmente é mesmo pequena (perto de zero) e/ou exigiria uma amostra bem maior pra ' +
      `confirmar. Como o erro-padrão cai proporcionalmente a 1/√N, reduzir o intervalo pela metade exigiria ~4x mais amostra ` +
      `(~${nextN.toLocaleString('pt-BR')} simulações). Dado que a execução ainda é rápida nessa escala, isso é viável rodar ` +
      'de novo com N maior se o objetivo for separar especificamente esse par — mas não é necessário pra conclusão geral do ' +
      'relatório (viés estrutural forte ou não), que já fica clara com a amostra atual: uma diferença que só aparece (ou não) ' +
      'depois de dezenas de milhares de simulações não é, na prática, um viés estrutural relevante.',
  )
}
lines.push('')

// ---- Seção 4: conclusão geral ----
lines.push('## 4. Conclusão')
lines.push('')

const avgs = mcRows.map((r) => r.avg)
const groupMean = mean(avgs)
const maxAvg = Math.max(...avgs)
const minAvg = Math.min(...avgs)
const spread = maxAvg - minAvg
const DEVIATION_THRESHOLD = 12 // pontos percentuais de distância da média do grupo
const TOP2_LOW_THRESHOLD = N * 0.1 // menos de 10% das vezes no top 2 é suspeito
const LAST_HIGH_THRESHOLD = N * 0.3 // mais de 30% das vezes em último é suspeito

const outliers: string[] = []
for (const row of mcRows) {
  const dev = row.avg - groupMean
  const top2 = row.stats.rankCounts[0] + row.stats.rankCounts[1]
  const lastCount = row.stats.rankCounts[candidates.length - 1]
  const flags: string[] = []
  if (Math.abs(dev) >= DEVIATION_THRESHOLD) {
    flags.push(
      `média (${fmt(row.avg)}%) ${dev > 0 ? 'acima' : 'abaixo'} da média do grupo (${fmt(groupMean)}%) em ${fmt(Math.abs(dev))} pontos`,
    )
  }
  if (top2 < TOP2_LOW_THRESHOLD) {
    flags.push(`só aparece no top 2 em ${top2}/${N} simulações aleatórias`)
  }
  if (lastCount > LAST_HIGH_THRESHOLD) {
    flags.push(`fica em último lugar em ${lastCount}/${N} simulações (${fmt((lastCount / N) * 100)}%)`)
  }
  if (flags.length > 0) {
    outliers.push(`- **${candidateLabel(row.candidate)}**: ${flags.join('; ')}.`)
  }
}

lines.push(
  `Faixa entre médias no cenário aleatório: **${fmt(minAvg)}% a ${fmt(maxAvg)}%** ` +
    `(diferença de ${fmt(spread)} pontos percentuais entre o candidato mais alto e o mais baixo). ` +
    'Referência usada: até ~10-15 pontos de diferença é considerado dentro do esperado por ruído estatístico; acima disso, sinal de investigar. ' +
    `Com o IC 95% calculado acima, mesmo diferenças pequenas entre médias já podem ser estatisticamente significativas — mas ` +
    '"significativo" aqui não é o mesmo que "grande o suficiente pra ser viés estrutural relevante"; use as duas seções em conjunto.',
)
lines.push('')

if (outliers.length === 0) {
  lines.push(
    '**Não há indício forte de viés estrutural.** As médias de compatibilidade no cenário aleatório ficam ' +
      `razoavelmente próximas entre si (${fmt(spread)} pontos de amplitude) e a distribuição de posições no ` +
      'ranking está espalhada para todos os candidatos — nenhum fica estruturalmente preso perto do topo ou do fundo ' +
      'quando as respostas do usuário são aleatórias.',
  )
} else {
  lines.push('**Sinais de possível viés estrutural a investigar:**')
  lines.push('')
  lines.push(...outliers)
  lines.push('')
  lines.push(
    'Isso indica que os pesos (`peso` nas teses, ou os valores em `candidatos_alinhados` nas opções de múltipla ' +
      'escolha) desses candidatos podem estar desbalanceados em relação aos demais — vale revisar `src/data/teses.json` ' +
      'especificamente nas perguntas onde o candidato tem posições/pesos muito mais fortes (ou mais fracos) que a média, ' +
      'e checar as colunas "ausente em MC" acima: um candidato ausente em muitas perguntas de múltipla escolha ' +
      '(diferente de sem_posicao em tese, que é neutro) recebe um "0 automático" nelas, o que pode puxar a média dele pra baixo ' +
      'estruturalmente mesmo sem nenhuma posição real desfavorável cadastrada.',
  )
}
lines.push('')

fs.writeFileSync(OUTPUT_PATH, lines.join('\n'), 'utf-8')
console.log(`Relatório salvo em ${OUTPUT_PATH} (${fmt(elapsedMs, 0)}ms de simulação)`)
