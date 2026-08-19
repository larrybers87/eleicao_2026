import type {
  Answer,
  Candidate,
  CandidateResult,
  Contribution,
  Question,
  SemPosicaoEntry,
  UserStance,
} from './types'

function stanceToValue(stance: UserStance): number {
  if (stance === 'concorda') return 1
  if (stance === 'discorda') return -1
  return 0
}

/**
 * Computes compatibility scores for all candidates given the user's answers.
 *
 * Tese questions:
 *   sim = 2 - |user_val - candidate_val|  (0–2)
 *   contribution = sim * peso * (2 if "importante", else 1)
 *   max_contribution = 2 * peso * multiplier
 *
 * Multiple-choice questions:
 *   candidate receives candidatos_alinhados[candidate_id] from the chosen option, or 0.
 *   max theoretical = candidate's OWN highest weight across the options of that question
 *   (not the global max across all candidates — using the global max would penalize a
 *   candidate correctly listed with a weaker alignment, e.g. peso 1, against others with
 *   peso 3 on the same question. Audited/fixed on the data side; mirrored here).
 *   (Criterion is documented here so the normalisation is explicit.)
 */
export function computeResults(
  questions: Question[],
  answers: Record<string, Answer>,
  candidates: Candidate[],
  options: { ignorarImportancia?: boolean } = {},
): CandidateResult[] {
  const { ignorarImportancia = false } = options
  const totalScore: Record<string, number> = {}
  const totalMaxScore: Record<string, number> = {}
  const axisScore: Record<string, Record<string, number>> = {}
  const axisMaxScore: Record<string, Record<string, number>> = {}
  const contributions: Record<string, Contribution[]> = {}
  const semPosicao: Record<string, SemPosicaoEntry[]> = {}

  for (const c of candidates) {
    totalScore[c.id] = 0
    totalMaxScore[c.id] = 0
    axisScore[c.id] = {}
    axisMaxScore[c.id] = {}
    contributions[c.id] = []
    semPosicao[c.id] = []
  }

  for (const q of questions) {
    const answer = answers[q.id]
    if (!answer) continue // skipped — does not affect numerator or denominator

    if (q.tipo === 'tese' && answer.tipo === 'tese' && q.posicoes) {
      const userVal = stanceToValue(answer.stance)
      const multiplier = answer.importante && !ignorarImportancia ? 2 : 1

      for (const c of candidates) {
        const pos = q.posicoes[c.id]
        if (!pos) continue
        // sem_posicao: excluded from both numerator and denominator for this candidate
        if (pos.stance === 'sem_posicao') {
          semPosicao[c.id].push({ questionId: q.id, questionText: q.texto, eixo: q.eixo })
          continue
        }
        const candidateVal = stanceToValue(pos.stance)
        const sim = 2 - Math.abs(userVal - candidateVal)
        const contrib = sim * pos.peso * multiplier
        const maxContrib = 2 * pos.peso * multiplier

        totalScore[c.id] += contrib
        totalMaxScore[c.id] += maxContrib

        axisScore[c.id][q.eixo] = (axisScore[c.id][q.eixo] ?? 0) + contrib
        axisMaxScore[c.id][q.eixo] = (axisMaxScore[c.id][q.eixo] ?? 0) + maxContrib

        contributions[c.id].push({
          questionId: q.id,
          questionText: q.texto,
          eixo: q.eixo,
          contribution: contrib,
          proposalText: pos.proposta,
        })
      }
    } else if (
      q.tipo === 'multipla_escolha' &&
      answer.tipo === 'multipla_escolha' &&
      q.opcoes
    ) {
      const chosenOption = q.opcoes.find((o) => o.id === answer.opcaoId)
      if (!chosenOption) continue

      // Máximo teórico por candidato: o próprio peso máximo desse candidato entre
      // as opções da pergunta em que ele aparece — NÃO o peso máximo global da
      // pergunta. Usar o máximo global penalizava candidatos corretamente listados
      // mas com alinhamento mais fraco (peso 1) frente a outros com peso 3 na mesma
      // pergunta (bug já identificado e corrigido na auditoria Monte Carlo do lado
      // dos dados — ver dados/monte_carlo_report.md — mas que tinha ficado
      // sem correção aqui no front-end).
      const maxPerCandidate: Record<string, number> = {}
      const candidatesWithPosition = new Set<string>()
      for (const opt of q.opcoes) {
        for (const [id, w] of Object.entries(opt.candidatos_alinhados)) {
          candidatesWithPosition.add(id)
          if (w > (maxPerCandidate[id] ?? 0)) maxPerCandidate[id] = w
        }
      }

      for (const c of candidates) {
        if (!candidatesWithPosition.has(c.id)) {
          semPosicao[c.id].push({ questionId: q.id, questionText: q.texto, eixo: q.eixo })
          continue
        }

        const contrib = chosenOption.candidatos_alinhados[c.id] ?? 0
        const maxPossible = maxPerCandidate[c.id]

        totalScore[c.id] += contrib
        totalMaxScore[c.id] += maxPossible

        axisScore[c.id][q.eixo] = (axisScore[c.id][q.eixo] ?? 0) + contrib
        axisMaxScore[c.id][q.eixo] = (axisMaxScore[c.id][q.eixo] ?? 0) + maxPossible

        contributions[c.id].push({
          questionId: q.id,
          questionText: q.texto,
          eixo: q.eixo,
          contribution: contrib,
          proposalText: chosenOption.proposta_ref,
        })
      }
    }
  }

  return candidates
    .map((c): CandidateResult => {
      const pct =
        totalMaxScore[c.id] > 0
          ? Math.round((totalScore[c.id] / totalMaxScore[c.id]) * 100)
          : 0

      const axisScores: CandidateResult['axisScores'] = {}
      for (const eixo of Object.keys(axisMaxScore[c.id])) {
        const max = axisMaxScore[c.id][eixo]
        const score = axisScore[c.id][eixo] ?? 0
        axisScores[eixo] = {
          score,
          maxScore: max,
          percentage: max > 0 ? Math.round((score / max) * 100) : 0,
        }
      }

      const topContributions = [...contributions[c.id]]
        .sort((a, b) => Math.abs(b.contribution) - Math.abs(a.contribution))
        .slice(0, 5)

      return {
        candidate: c,
        totalScore: totalScore[c.id],
        totalMaxScore: totalMaxScore[c.id],
        percentage: pct,
        axisScores,
        topContributions,
        semPosicaoQuestions: semPosicao[c.id],
      }
    })
    .sort((a, b) => b.percentage - a.percentage)
}

/** Sanity-check: console.logs results for two hardcoded fictitious answers. */
export function runSanityCheck(questions: Question[], candidates: Candidate[]) {
  const answers: Record<string, Answer> = {
    q1: { tipo: 'multipla_escolha', opcaoId: 'b' }, // UP/PSTU option
    q4: { tipo: 'tese', stance: 'discorda', importante: true },  // STF: user discorda
    q7: { tipo: 'tese', stance: 'concorda', importante: false },
  }
  const results = computeResults(questions, answers, candidates)
  console.group('[Sanity Check] Resultados com respostas fictícias')
  results.forEach((r) =>
    console.log(
      `${r.candidate.nome}: ${r.percentage}% (${r.totalScore.toFixed(1)} / ${r.totalMaxScore.toFixed(1)})`,
    ),
  )
  console.groupEnd()
}
