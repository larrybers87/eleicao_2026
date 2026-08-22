import CompassIcon from './CompassIcon'
import StepNumber from './StepNumber'
import CandidateMarquee from './CandidateMarquee'
import type { Candidate } from '../types'

interface Props {
  onStart: () => void
  totalQuestions: number
  candidates: Candidate[]
}

const STEPS = [
  <>Para cada <strong>tese</strong>, escolha se concorda, é neutro ou discorda. Marque "importante para mim" para dobrar o peso da questão.</>,
  <>Para perguntas de <strong>múltipla escolha</strong>, selecione a opção que mais representa sua visão.</>,
  <>Você pode <strong>pular</strong> perguntas — elas não contam nem a favor nem contra nenhum candidato.</>,
  <>Ao final, veja o ranking de compatibilidade, gráfico radar por tema e as propostas que mais pesaram.</>,
]

export default function WelcomeScreen({ onStart, totalQuestions, candidates }: Props) {
  return (
    <div className="flex flex-col items-center text-center gap-8 py-8">
      <div>
        <CompassIcon className="w-16 h-16 mx-auto mb-4" />
        <h2 className="text-3xl font-extrabold text-primary-900 mb-3 tracking-tight">
          Qual candidato combina com você?
        </h2>
        <p className="text-slate-600 text-lg max-w-xl">
          Responda {totalQuestions} perguntas sobre propostas de governo e descubra quais
          candidatos presidenciais de 2026 mais se aproximam das suas posições.
        </p>
      </div>

      <CandidateMarquee candidates={candidates} />

      <div className="bg-background-card rounded-2xl shadow-sm border border-slate-200 p-6 max-w-lg w-full text-left space-y-4">
        <h3 className="font-semibold text-primary-700 text-sm uppercase tracking-wide">Como funciona</h3>
        <ul className="space-y-3 text-slate-600 text-sm">
          {STEPS.map((step, i) => (
            <li key={i} className="flex gap-3">
              <StepNumber n={i + 1} />
              <span>{step}</span>
            </li>
          ))}
        </ul>
      </div>

      <div className="bg-accent-50 border border-accent-300 rounded-xl p-4 max-w-lg w-full text-sm text-primary-900 text-left">
        <strong>Privacidade:</strong> Suas respostas ficam apenas no seu navegador — nenhum dado é
        enviado a servidores. Na tela final há uma opção separada e opcional para contribuir de
        forma anônima com estatísticas futuras, mas nada é enviado a menos que você marque o
        checkbox e clique em "Enviar".{' '}
        <a href="#privacidade" className="underline underline-offset-2 hover:text-primary-700">
          Saiba mais
        </a>
        .
      </div>

      <button
        onClick={onStart}
        className="bg-primary-700 hover:bg-primary-800 active:bg-primary-900 text-white font-semibold px-10 py-4 rounded-2xl text-lg shadow-md transition-colors"
      >
        Começar questionário →
      </button>

      <p className="text-muted text-sm">{totalQuestions} perguntas · ~5 minutos</p>
    </div>
  )
}
