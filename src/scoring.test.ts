/**
 * Testes automatizados para o algoritmo de compatibilidade (scoring.ts).
 *
 * Critério de desempate documentado:
 *   Quando dois candidatos ficam com o mesmo percentual, a ordenação entre eles
 *   segue a posição original no array `candidatos` do JSON (sort estável do JS).
 *   A UI exibe ambos com o mesmo percentual — nenhum tie-breaking oculto.
 */
import { describe, it, expect } from 'vitest'
import { computeResults } from './scoring'
import rawData from './data/teses.json'
import type { Answer, Candidate, Question, UserStance } from './types'

const questions = rawData.perguntas as unknown as Question[]
const candidates = rawData.candidatos as Candidate[]

function get(results: ReturnType<typeof computeResults>, id: string) {
  const r = results.find((r) => r.candidate.id === id)
  if (!r) throw new Error(`Candidato '${id}' não encontrado`)
  return r
}

// ────────────────────────────────────────────────────────────────────────────
// 1. Match perfeito
// ────────────────────────────────────────────────────────────────────────────
describe('1 – Match perfeito', () => {
  /**
   * Verifica que um usuário que responde EXATAMENTE como Zema em todas as
   * perguntas onde isso é possível recebe 100% de compatibilidade com Zema.
   *
   * Para tese:
   *   - Zema com sem_posicao (q19) → pergunta ignorada (excluída do denominador de Zema)
   *   - Demais → responder o mesmo stance → sim=2 → contrib/max = 1.0
   *
   * Para M.C.:
   *   - Responde a opção de Zema sempre que ele aparecer em alguma — o denominador é o
   *     PRÓPRIO peso máximo do candidato na pergunta, então escolher a opção do Zema
   *     sempre bate no teto dele (100%), independente do peso de outros candidatos
   *     em outras opções da mesma pergunta.
   *   - Exceção: q25 (Zema não aparece em nenhuma opção) → pulada.
   */
  it('usuário que replica todas as posições de Zema recebe 100%', () => {
    const answers: Record<string, Answer> = {}

    for (const q of questions) {
      if (q.tipo === 'tese' && q.posicoes) {
        const zemaStance = q.posicoes['zema']?.stance
        // Se Zema tem sem_posicao, pular — o denominador de Zema a exclui de qualquer forma.
        if (zemaStance && zemaStance !== 'sem_posicao') {
          answers[q.id] = { tipo: 'tese', stance: zemaStance as UserStance, importante: false }
        }
      } else if (q.tipo === 'multipla_escolha' && q.opcoes) {
        const opt = q.opcoes.find((o) => 'zema' in o.candidatos_alinhados)
        if (opt) answers[q.id] = { tipo: 'multipla_escolha', opcaoId: opt.id }
      }
    }

    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'zema').percentage).toBe(100)
  })
})

// ────────────────────────────────────────────────────────────────────────────
// 2. Neutro geral (ausência de viés estrutural)
// ────────────────────────────────────────────────────────────────────────────
describe('2 – Neutro geral', () => {
  /**
   * Quando o usuário responde "neutro" em TODAS as teses e pula todas as
   * múltiplas escolhas, para qualquer tese com posição real do candidato:
   *   sim(neutro, neutro)    = 2  → ratio 1.0
   *   sim(neutro, concorda)  = 1  → ratio 0.5
   *   sim(neutro, discorda)  = 1  → ratio 0.5
   *
   * Quando o candidato tem sem_posicao em uma tese, essa pergunta é excluída
   * do denominador dele — mas as demais perguntas com posição real ainda
   * garantem ratio ≥ 0.5.
   *
   * Logo todos os candidatos (com pelo menos uma posição real) devem ficar
   * entre 50% e 100%, sem viés estrutural.
   */
  it('resposta neutra em todas as teses → todos os candidatos entre 50% e 100%', () => {
    const answers: Record<string, Answer> = {}
    for (const q of questions) {
      if (q.tipo === 'tese') {
        answers[q.id] = { tipo: 'tese', stance: 'neutro', importante: false }
      }
      // múltiplas escolhas: puladas (sem contribuição)
    }

    const results = computeResults(questions, answers, candidates)

    for (const r of results) {
      expect(r.percentage).toBeGreaterThanOrEqual(50)
      expect(r.percentage).toBeLessThanOrEqual(100)
    }
  })
})

// ────────────────────────────────────────────────────────────────────────────
// 3. Perguntas puladas
// ────────────────────────────────────────────────────────────────────────────
describe('3 – Perguntas puladas não distorcem o resultado', () => {
  /**
   * Cenário: usuário responde apenas q1=a (opção de Lula, peso 3) e pula o resto.
   *
   * q1=a: candidatos_alinhados = { lula: 3 }; max teórico = 3 (todos os candidatos
   * têm opção com peso 3 nessa pergunta).
   *
   * Lula: score=3, max=3 → 100%.
   * Todas as demais perguntas são puladas e NÃO entram no denominador
   * → totalMaxScore deve ser exatamente 3.
   */
  it('pular todas as demais perguntas deixa o denominador igual ao de só-responder-q1', () => {
    const answersOnlyQ1: Record<string, Answer> = {
      q1: { tipo: 'multipla_escolha', opcaoId: 'a' },
    }
    const r1 = computeResults(questions, answersOnlyQ1, candidates)
    const lula1 = get(r1, 'lula')
    expect(lula1.percentage).toBe(100)
    expect(lula1.totalMaxScore).toBe(3) // apenas q1 no denominador
  })

  /**
   * Confirmação por contraste: acrescentar q23=concorda (usuário concorda com redução
   * da autonomia universitária — Lula discorda, logo sim=0) muda o percentual de Lula.
   *
   * q23: Lula=discorda(peso=1). User=concorda.
   *   sim = 2 - |1 - (-1)| = 0. contrib=0. max=2.
   * Total Lula: q1(3) + q23(0) = 3; max: 3 + 2 = 5 → 60%.
   */
  it('responder q23 contrariamente a Lula reduz seu % de 100% para 60%', () => {
    const answersQ1Q23: Record<string, Answer> = {
      q1:  { tipo: 'multipla_escolha', opcaoId: 'a' },
      q23: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const r2 = computeResults(questions, answersQ1Q23, candidates)
    const lula2 = get(r2, 'lula')
    expect(lula2.percentage).toBe(60)    // 3/5 = 60%
    expect(lula2.totalMaxScore).toBe(5)  // q1(3) + q23(2) no denominador
  })
})

// ────────────────────────────────────────────────────────────────────────────
// 4. Peso "importante para mim"
// ────────────────────────────────────────────────────────────────────────────
describe('4 – "Importante para mim" dobra o impacto relativo da pergunta', () => {
  /**
   * Usamos q11 (ruim para Zema: user=concorda, Zema=discorda → sim=0)
   *   e q10 (bom para Zema: user=concorda, Zema=concorda → sim=2).
   *
   * Cálculo base (nenhuma marcada como importante):
   *   q11: user=concorda, Zema=discorda(3), sim=0, mult=1 → contrib=0, max=6
   *   q10: user=concorda, Zema=concorda(2), sim=2, mult=1 → contrib=4, max=4
   *   Zema: 4/10 = 40%
   *
   * Com q10 marcada importante (bom para Zema):
   *   q11: contrib=0, max=6
   *   q10: contrib=8, max=8  (mult=2)
   *   Zema: 8/14 ≈ 57%  (aumenta)
   *
   * Com q11 marcada importante (ruim para Zema):
   *   q11: contrib=0, max=12  (mult=2)
   *   q10: contrib=4, max=4
   *   Zema: 4/16 = 25%  (diminui)
   */
  it('base (sem importantes): Zema = 40%', () => {
    const answers: Record<string, Answer> = {
      q11: { tipo: 'tese', stance: 'concorda', importante: false },
      q10: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    expect(get(computeResults(questions, answers, candidates), 'zema').percentage).toBe(40)
  })

  it('q10 marcada importante (favorável a Zema): Zema sobe para 57%', () => {
    const answers: Record<string, Answer> = {
      q11: { tipo: 'tese', stance: 'concorda', importante: false },
      q10: { tipo: 'tese', stance: 'concorda', importante: true },
    }
    // 8 / 14 = 0.5714... → Math.round = 57
    expect(get(computeResults(questions, answers, candidates), 'zema').percentage).toBe(57)
  })

  it('q11 marcada importante (desfavorável a Zema): Zema cai para 25%', () => {
    const answers: Record<string, Answer> = {
      q11: { tipo: 'tese', stance: 'concorda', importante: true },
      q10: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    // 4 / 16 = 25%
    expect(get(computeResults(questions, answers, candidates), 'zema').percentage).toBe(25)
  })

  it('marcar a pergunta favorável como importante eleva o %', () => {
    const base: Record<string, Answer> = {
      q11: { tipo: 'tese', stance: 'concorda', importante: false },
      q10: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const withImportant: Record<string, Answer> = {
      q11: { tipo: 'tese', stance: 'concorda', importante: false },
      q10: { tipo: 'tese', stance: 'concorda', importante: true },
    }
    const pBase = get(computeResults(questions, base, candidates), 'zema').percentage
    const pImp  = get(computeResults(questions, withImportant, candidates), 'zema').percentage
    expect(pImp).toBeGreaterThan(pBase)
  })
})

// ────────────────────────────────────────────────────────────────────────────
// 5. Radar por eixo
// ────────────────────────────────────────────────────────────────────────────
describe('5 – Radar por eixo bate com cálculo manual (Defesa Nacional)', () => {
  /**
   * q17 é a única pergunta do eixo "Defesa Nacional".
   * User responde concorda.
   *
   * q17 posições (v5):
   *   Grassi = concorda, peso=2 → sim=2, contrib=4, max=4 → 100%
   *   Lula   = neutro,   peso=2 → sim=1, contrib=2, max=4 → 50%
   *   Zema   = neutro,   peso=1 → sim=1, contrib=1, max=2 → 50%
   *   Missao = neutro,   peso=1 → sim=1, contrib=1, max=2 → 50%
   *   UP     = sem_posicao → excluído (não entra no eixo Defesa Nacional)
   *   PSTU   = sem_posicao → excluído (não entra no eixo Defesa Nacional)
   */
  it('Grassi fica em 100% no eixo Defesa Nacional', () => {
    const answers: Record<string, Answer> = {
      q17: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'grassi').axisScores['Defesa Nacional']!.percentage).toBe(100)
  })

  it('Lula fica em 50% no eixo Defesa Nacional (neutro vs concorda do usuário)', () => {
    const answers: Record<string, Answer> = {
      q17: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'lula').axisScores['Defesa Nacional']!.percentage).toBe(50)
  })

  it('quando só q17 é respondida, o % total de Grassi coincide com o % do eixo Defesa Nacional', () => {
    const answers: Record<string, Answer> = {
      q17: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const results = computeResults(questions, answers, candidates)
    const grassi = get(results, 'grassi')
    expect(grassi.percentage).toBe(grassi.axisScores['Defesa Nacional']!.percentage)
  })

  it('UP e PSTU não têm entrada no eixo Defesa Nacional (sem_posicao em q17)', () => {
    const answers: Record<string, Answer> = {
      q17: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'up').axisScores['Defesa Nacional']).toBeUndefined()
    expect(get(results, 'pstu').axisScores['Defesa Nacional']).toBeUndefined()
  })
})

// ────────────────────────────────────────────────────────────────────────────
// 6. Empate
// ────────────────────────────────────────────────────────────────────────────
describe('6 – Empate: dois candidatos com mesmo % não quebram o cálculo', () => {
  /**
   * q1=b: candidatos_alinhados = { up: 3, pstu: 3, pcb: 2, pco: 3 }.
   * Máximo teórico é o PRÓPRIO peso máximo de cada candidato nessa pergunta
   * (não o máximo global de 3) — up/pstu/pco só aparecem em b com peso 3 →
   * 3/3 = 100%. pcb só aparece em b com peso 2 → 2/2 = 100% também (mesmo
   * tendo peso nominal menor, seu teto de participação nessa pergunta é 2,
   * então bate no próprio teto). Empate quádruplo perfeito.
   *
   * Critério de desempate: sort estável pelo array original de candidatos.
   * UP vem antes de PSTU, PCB e PCO no JSON → fica no índice 0.
   * A UI exibe todos com o mesmo percentual (nenhum é "promovido").
   */
  it('UP, PSTU, PCB e PCO ficam empatados em 100% ao escolher a opção b de q1', () => {
    const answers: Record<string, Answer> = {
      q1: { tipo: 'multipla_escolha', opcaoId: 'b' },
    }
    const results = computeResults(questions, answers, candidates)

    expect(results.length).toBe(12) // todos os candidatos presentes

    const up   = get(results, 'up')
    const pstu = get(results, 'pstu')
    const pcb  = get(results, 'pcb')
    const pco  = get(results, 'pco')
    expect(up.percentage).toBe(100)
    expect(pstu.percentage).toBe(100)
    expect(pcb.percentage).toBe(100)
    expect(pco.percentage).toBe(100)

    // Todos os quatro estão no topo (índices 0 a 3)
    const idx = (id: string) => results.findIndex((r) => r.candidate.id === id)
    expect(Math.max(idx('up'), idx('pstu'), idx('pcb'), idx('pco'))).toBeLessThan(4)
  })

  it('candidatos com 0% também aparecem no resultado (sem exceção)', () => {
    // Ao escolher q1=b só UP, PSTU, PCB e PCO ganham pontos; os outros 8
    // candidatos aparecem em outras opções de q1, mas não na escolhida — 0/próprio_max = 0%
    const answers: Record<string, Answer> = {
      q1: { tipo: 'multipla_escolha', opcaoId: 'b' },
    }
    const results = computeResults(questions, answers, candidates)
    const zero = results.filter((r) => r.percentage === 0)
    // lula, grassi, zema, missao, caiado, bolsonaro, cury, dc ficam em 0%
    expect(zero.length).toBe(8)
  })
})

// ────────────────────────────────────────────────────────────────────────────
// 7. q14 e q15 — formato multipla_escolha (v3/v4/v5)
// ────────────────────────────────────────────────────────────────────────────
describe('7 – q14 (Cultura) e q15 (Combate à Corrupção) no formato multipla_escolha', () => {
  /**
   * q14 opções: a=UP(3), b=Zema(3), c=Missão(3), d=Lula(3). Max=3.
   * PSTU e Grassi não têm opção em q14 → sempre ficam com 0 nessa pergunta.
   *
   * q15 (v4+): a=UP(3), b=Zema(3), c=Missão(3), d=Lula(3), e=PSTU(2), f=Grassi(2). Max=3.
   * Todos os candidatos têm pelo menos uma opção.
   */

  it('q14 opção d (Lula) → Lula recebe 100% no eixo Cultura', () => {
    const answers: Record<string, Answer> = {
      q14: { tipo: 'multipla_escolha', opcaoId: 'd' },
    }
    // candidatos_alinhados da opção d: { lula: 3 }; max=3 → Lula 3/3 = 100%
    const results = computeResults(questions, answers, candidates)
    const lula = get(results, 'lula')
    expect(lula.axisScores['Cultura']!.percentage).toBe(100)
    expect(lula.percentage).toBe(100) // q14 é a única pergunta respondida
  })

  it('q14 opção d → PSTU e Grassi ficam com 0% (não têm opção alinhada nessa pergunta)', () => {
    const answers: Record<string, Answer> = {
      q14: { tipo: 'multipla_escolha', opcaoId: 'd' },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'pstu').percentage).toBe(0)
    expect(get(results, 'grassi').percentage).toBe(0)
  })

  it('q15 opção b (Zema) → Zema recebe 100% no eixo Combate à Corrupção', () => {
    const answers: Record<string, Answer> = {
      q15: { tipo: 'multipla_escolha', opcaoId: 'b' },
    }
    // candidatos_alinhados da opção b: { zema: 3 }; max=3 → Zema 3/3 = 100%
    const results = computeResults(questions, answers, candidates)
    const zema = get(results, 'zema')
    expect(zema.axisScores['Combate à Corrupção']!.percentage).toBe(100)
    expect(zema.percentage).toBe(100)
  })

  it('q15 opção a (UP) → somente UP recebe pontos; todos os demais ficam com 0%', () => {
    // Na v5 a opção a contém só UP(3); os demais candidatos recebem 0.
    const answers: Record<string, Answer> = {
      q15: { tipo: 'multipla_escolha', opcaoId: 'a' },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'up').percentage).toBe(100)   // 3/3 = 100%
    expect(get(results, 'pstu').percentage).toBe(0)
    expect(get(results, 'lula').percentage).toBe(0)
    expect(get(results, 'grassi').percentage).toBe(0)
    expect(get(results, 'zema').percentage).toBe(0)
    expect(get(results, 'missao').percentage).toBe(0)
  })

  it('q15 opção d (Lula) → Lula recebe 100% no eixo Combate à Corrupção', () => {
    const answers: Record<string, Answer> = {
      q15: { tipo: 'multipla_escolha', opcaoId: 'd' },
    }
    // candidatos_alinhados opção d: { lula: 3 }; max=3 → Lula 3/3 = 100%
    const results = computeResults(questions, answers, candidates)
    const lula = get(results, 'lula')
    expect(lula.axisScores['Combate à Corrupção']!.percentage).toBe(100)
    expect(lula.percentage).toBe(100)
  })
})

// ────────────────────────────────────────────────────────────────────────────
// 8. sem_posicao não distorce o cálculo
// ────────────────────────────────────────────────────────────────────────────
describe('8 – sem_posicao: excluído do numerador e do denominador do candidato', () => {
  /**
   * q19 (Aborto): UP=concorda(3), PSTU=concorda(2),
   *               Lula/Grassi/Zema/Missão = sem_posicao.
   *
   * Quando o usuário responde q19=concorda:
   *   UP:   sim=2, contrib=6, max=6 → 100%
   *   PSTU: sim=2, contrib=4, max=4 → 100%
   *   Lula/Grassi/Zema/Missão: sem_posicao → excluídos.
   *     totalScore=0, totalMaxScore=0 → 0% (denominador zero).
   *
   * O ponto crítico: Lula NÃO fica em 100% nem em 50% — fica em 0%
   * porque a pergunta não conta para ele. Isso evita a falsa similaridade
   * do comportamento antigo (onde neutro candidato + neutro usuário → 100%).
   */
  it('Lula e Zema ficam com 0% ao responder só q19 (sem_posicao → excluídos do denominador)', () => {
    const answers: Record<string, Answer> = {
      q19: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'lula').percentage).toBe(0)
    expect(get(results, 'zema').percentage).toBe(0)
    expect(get(results, 'lula').totalMaxScore).toBe(0)
    expect(get(results, 'zema').totalMaxScore).toBe(0)
  })

  it('UP e PSTU ficam em 100% ao responder só q19=concorda', () => {
    const answers: Record<string, Answer> = {
      q19: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'up').percentage).toBe(100)
    expect(get(results, 'pstu').percentage).toBe(100)
  })

  it('responder neutro em q19 NÃO gera falsa similaridade com candidatos sem_posicao', () => {
    /**
     * Comportamento antigo (buggy): Lula tinha neutro em q19;
     * usuário=neutro → sim=2 → max=2 → 100% (falso).
     *
     * Comportamento novo: Lula tem sem_posicao → excluído → 0%.
     */
    const answers: Record<string, Answer> = {
      q19: { tipo: 'tese', stance: 'neutro', importante: false },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'lula').percentage).toBe(0)
    expect(get(results, 'grassi').percentage).toBe(0)
    expect(get(results, 'zema').percentage).toBe(0)
    expect(get(results, 'missao').percentage).toBe(0)
    // UP e PSTU têm concorda; user=neutro → sim=1, max=2 → 50%
    expect(get(results, 'up').percentage).toBe(50)
    expect(get(results, 'pstu').percentage).toBe(50)
  })

  it('sem_posicao em q11 (Missão) não entra no denominador de Missão', () => {
    /**
     * q11: UP=concorda(2), PSTU=concorda(3), Lula=discorda(2),
     *       Grassi=discorda(1), Zema=discorda(3), Missão=sem_posicao.
     * User responde q11=concorda.
     * Missão: sem_posicao → totalMaxScore=0 → 0%.
     */
    const answers: Record<string, Answer> = {
      q11: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'missao').percentage).toBe(0)
    expect(get(results, 'missao').totalMaxScore).toBe(0)
  })
})

// ────────────────────────────────────────────────────────────────────────────
// 9. Perguntas novas (v5)
// ────────────────────────────────────────────────────────────────────────────
describe('9 – Perguntas novas adicionadas na v5', () => {
  /**
   * Verifica que as perguntas adicionadas (q23-q30) são carregadas e calculadas
   * corretamente. Testa representantes de cada tipo.
   */

  it('q27 (fusão de municípios) — só Zema e Missão têm posição; demais têm sem_posicao', () => {
    /**
     * q27: todos com sem_posicao exceto Zema=concorda(2) e Missão=concorda(3).
     * User responde q27=concorda.
     * Zema: sim=2, contrib=4, max=4 → 100%
     * Missão: sim=2, contrib=6, max=6 → 100%
     * Demais: sem_posicao → totalMaxScore=0 → 0%
     */
    const answers: Record<string, Answer> = {
      q27: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'zema').percentage).toBe(100)
    expect(get(results, 'missao').percentage).toBe(100)
    expect(get(results, 'up').percentage).toBe(0)
    expect(get(results, 'pstu').percentage).toBe(0)
    expect(get(results, 'lula').percentage).toBe(0)
    expect(get(results, 'grassi').percentage).toBe(0)
  })

  it('q1 (dívida pública) opção f — Caiado+Bolsonaro+Cury+DC alinham em pesos diferentes; cada um no próprio teto', () => {
    /**
     * q1 opção f: { caiado:3, bolsonaro:1, cury:1, dc:1 }. Máximo teórico é o PRÓPRIO
     * peso máximo de cada candidato entre as opções de q1 (não o máximo global de 3):
     * Caiado só aparece na opção f com peso 3 → 3/3=100%.
     * Bolsonaro, Cury e DC só aparecem na opção f com peso 1 → 1/1=100% cada (não 1/3=33% —
     * usar o máximo global penalizaria os três por terem uma posição mais fraca nessa
     * pergunta específica, mesmo estando corretamente alinhados; ver o bug já documentado
     * em dados/monte_carlo_report.md).
     * Zema/Grassi/Missão: 0% (só aparecem em outras opções, não escolhidas). UP/PSTU/Lula/PCB/PCO: 0%.
     */
    const answers: Record<string, Answer> = {
      q1: { tipo: 'multipla_escolha', opcaoId: 'f' },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'caiado').percentage).toBe(100)    // 3/3
    expect(get(results, 'bolsonaro').percentage).toBe(100) // 1/1 (próprio teto, não 1/3)
    expect(get(results, 'cury').percentage).toBe(100)      // 1/1
    expect(get(results, 'dc').percentage).toBe(100)        // 1/1
    expect(get(results, 'zema').percentage).toBe(0)
    expect(get(results, 'grassi').percentage).toBe(0)
    expect(get(results, 'missao').percentage).toBe(0)
  })

  it('q23 (autonomia universitária) — Zema e Missão concordam; UP/PSTU/Lula discordam', () => {
    /**
     * q23: Zema=concorda(3), Missão=concorda(3), Grassi=sem_posicao.
     * User responde q23=concorda.
     * Zema e Missão: sim=2, 100%. UP/PSTU/Lula: sim=0 (discordam). Grassi: sem_posicao.
     */
    const answers: Record<string, Answer> = {
      q23: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'zema').percentage).toBe(100)
    expect(get(results, 'missao').percentage).toBe(100)
    expect(get(results, 'up').percentage).toBe(0)
    expect(get(results, 'pstu').percentage).toBe(0)
    expect(get(results, 'lula').percentage).toBe(0)
    expect(get(results, 'grassi').percentage).toBe(0) // sem_posicao → 0%
  })
})

// ────────────────────────────────────────────────────────────────────────────
// 10. ignorarImportancia — ranking "sem peso de importante"
// ────────────────────────────────────────────────────────────────────────────
describe('10 – options.ignorarImportancia neutraliza o multiplicador de "importante"', () => {
  /**
   * Reusa o cenário do describe 4: q11 marcada importante (desfavorável a Zema)
   * normalmente derruba Zema para 25%. Com ignorarImportancia:true, o
   * multiplicador vira sempre 1x, como se nada tivesse sido marcado — o
   * resultado deve bater com o "base" (40%).
   */
  it('com ignorarImportancia:true, marcar "importante" não muda o percentual', () => {
    const answers: Record<string, Answer> = {
      q11: { tipo: 'tese', stance: 'concorda', importante: true },
      q10: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const comImportancia = get(computeResults(questions, answers, candidates), 'zema').percentage
    const semImportancia = get(
      computeResults(questions, answers, candidates, { ignorarImportancia: true }),
      'zema',
    ).percentage

    expect(comImportancia).toBe(25) // efeito normal do peso dobrado (ver describe 4)
    expect(semImportancia).toBe(40) // ignorando o peso, volta ao cálculo "base"
  })

  it('sem nenhuma pergunta marcada como importante, os dois cálculos são idênticos', () => {
    const answers: Record<string, Answer> = {
      q11: { tipo: 'tese', stance: 'concorda', importante: false },
      q10: { tipo: 'tese', stance: 'concorda', importante: false },
    }
    const comOpcao = computeResults(questions, answers, candidates)
    const semOpcao = computeResults(questions, answers, candidates, { ignorarImportancia: true })

    for (const c of candidates) {
      expect(get(comOpcao, c.id).percentage).toBe(get(semOpcao, c.id).percentage)
    }
  })
})

// ────────────────────────────────────────────────────────────────────────────
// 11. multipla_escolha: candidato ausente de TODAS as opções é excluído (fix v7)
// ────────────────────────────────────────────────────────────────────────────
describe('11 – multipla_escolha: ausência em todas as opções não conta como "discorda de tudo"', () => {
  /**
   * q14 (Cultura): a=UP(3), b=Zema(3), c=Missão(3), d=Lula(3).
   * PSTU e Grassi não aparecem em NENHUMA opção — devem ser excluídos do
   * cálculo dessa pergunta (numerador E denominador), igual ao sem_posicao
   * de tese. Antes do fix (v7), eles contavam com denominador=3 e numerador=0.
   */
  it('PSTU e Grassi (ausentes de todas as opções de q14): totalMaxScore fica 0, não 3', () => {
    const answers: Record<string, Answer> = {
      q14: { tipo: 'multipla_escolha', opcaoId: 'd' },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'pstu').totalMaxScore).toBe(0)
    expect(get(results, 'grassi').totalMaxScore).toBe(0)
  })

  it('PSTU e Grassi ganham uma entrada em semPosicaoQuestions para q14', () => {
    const answers: Record<string, Answer> = {
      q14: { tipo: 'multipla_escolha', opcaoId: 'd' },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'pstu').semPosicaoQuestions.map((e) => e.questionId)).toContain('q14')
    expect(get(results, 'grassi').semPosicaoQuestions.map((e) => e.questionId)).toContain('q14')
  })

  it('UP e Zema (presentes em q14, mas não na opção escolhida) continuam contando no denominador normalmente', () => {
    // Diferença crucial do bug: candidato presente em ALGUMA opção (só não a
    // escolhida) tem posição real divergente do usuário — deve continuar
    // valendo 0/maxPossible, e NÃO ser excluído.
    const answers: Record<string, Answer> = {
      q14: { tipo: 'multipla_escolha', opcaoId: 'd' },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'up').totalMaxScore).toBe(3)
    expect(get(results, 'up').percentage).toBe(0)
    expect(get(results, 'zema').totalMaxScore).toBe(3)
    expect(get(results, 'up').semPosicaoQuestions.map((e) => e.questionId)).not.toContain('q14')
  })

  /**
   * q24 (Desenvolvimento Econômico — Petrobras): a={up:2,pstu:3,pcb:2,pco:3}, b={lula:3}, c={zema:3}.
   * Missão não aparece em nenhuma das três opções.
   */
  it('Missão (ausente de todas as opções de q24): excluído do cálculo, não 0/3', () => {
    const answers: Record<string, Answer> = {
      q24: { tipo: 'multipla_escolha', opcaoId: 'b' },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'missao').totalMaxScore).toBe(0)
    expect(get(results, 'missao').percentage).toBe(0)
    expect(get(results, 'missao').semPosicaoQuestions.map((e) => e.questionId)).toContain('q24')
  })

  it('UP e PCB (presentes na opção a de q24, não escolhida) continuam no denominador', () => {
    // Opção a de q24: { up: 2, pstu: 3, pcb: 2, pco: 3 } — 2 é o próprio teto de UP e
    // PCB em q24 (única opção em que aparecem), não o máximo global da pergunta (3, de Lula).
    const answers: Record<string, Answer> = {
      q24: { tipo: 'multipla_escolha', opcaoId: 'b' },
    }
    const results = computeResults(questions, answers, candidates)
    expect(get(results, 'up').totalMaxScore).toBe(2)
    expect(get(results, 'pcb').totalMaxScore).toBe(2)
  })
})
