export type Stance = 'concorda' | 'neutro' | 'discorda' | 'sem_posicao'
export type UserStance = 'concorda' | 'neutro' | 'discorda'

export interface CandidatePosition {
  stance: Stance
  peso: number
  proposta: string
}

export interface MultipleChoiceOption {
  id: string
  texto: string
  proposta_ref: string
  candidatos_alinhados: Record<string, number>
}

export interface Question {
  id: string
  eixo: string
  tipo: 'tese' | 'multipla_escolha'
  texto: string
  posicoes?: Record<string, CandidatePosition>
  opcoes?: MultipleChoiceOption[]
}

export interface Candidate {
  id: string
  nome: string
  partido: string
  espectro: string
  vice?: string
  contexto?: string
  foto?: string
  fotoVice?: string
}

export interface TeseAnswer {
  tipo: 'tese'
  stance: UserStance
  importante: boolean
}

export interface MultipleChoiceAnswer {
  tipo: 'multipla_escolha'
  opcaoId: string
}

export type Answer = TeseAnswer | MultipleChoiceAnswer

export interface Contribution {
  questionId: string
  questionText: string
  eixo: string
  contribution: number
  proposalText: string
}

export interface AxisScore {
  score: number
  maxScore: number
  percentage: number
}

export interface SemPosicaoEntry {
  questionId: string
  questionText: string
  eixo: string
}

export interface CandidateResult {
  candidate: Candidate
  totalScore: number
  totalMaxScore: number
  percentage: number
  axisScores: Record<string, AxisScore>
  topContributions: Contribution[]
  semPosicaoQuestions: SemPosicaoEntry[]
}

// --- Aba "Perfil dos Candidatos" (consulta) -------------------------------
// Gerado a partir de dados/build_data.py por dados/build_perfis.py — ver
// dados/LEIA-ME_handoff.md. Puramente informativo: não tem relação com
// Question/Answer/CandidateResult acima nem com o cálculo de compatibilidade.

export type CorClassificacao = '🟢' | '🟡' | '🔴' | '🟣'

export interface PropostaPerfil {
  localizacao: string
  proposta: string
  cor: CorClassificacao
  analise: string
  comparacao: string
}

export interface EixoPerfil {
  eixo: string
  propostas: PropostaPerfil[]
}

export type CorStats = Record<CorClassificacao, number>

export interface CandidatoPerfil {
  id: string
  resumo: string
  totalPropostas: number
  stats: CorStats
  eixos: EixoPerfil[]
}

export interface CorInfo {
  cor: CorClassificacao
  nome: string
  descricao: string
}

export interface PerfisData {
  macroEixos: string[]
  metodologia: {
    texto: string
    cores: CorInfo[]
  }
  candidatos: CandidatoPerfil[]
}
