import { useEffect, useState } from 'react'
import data from './data/teses.json'
import type { Answer, Candidate, Question } from './types'
import { computeResults, runSanityCheck } from './scoring'
import WelcomeScreen from './components/WelcomeScreen'
import QuizScreen from './components/QuizScreen'
import ResultsScreen from './components/ResultsScreen'
import PerfisScreen from './components/PerfisScreen'
import PrivacyScreen from './components/PrivacyScreen'
import WaveDivider from './components/WaveDivider'
import { resetGlossaryHint } from './lib/glossaryHint'

const questions = data.perguntas as Question[]
const candidates = data.candidatos as Candidate[]

// Run sanity check once in dev mode
if (import.meta.env.DEV) {
  runSanityCheck(questions, candidates)
}

type Phase = 'welcome' | 'quiz' | 'results'

// A aba "Perfil dos Candidatos" e a página de privacidade são telas de
// consulta separadas do fluxo do questionário (welcome/quiz/results acima) —
// troca de `view` não mexe em `phase`/`answers`, então voltar para o
// questionário retoma de onde parou.
type View = 'questionario' | 'perfis' | 'privacidade'

function viewFromHash(): View {
  if (window.location.hash === '#perfis') return 'perfis'
  if (window.location.hash === '#privacidade') return 'privacidade'
  return 'questionario'
}

export default function App() {
  const [view, setView] = useState<View>(viewFromHash)
  const [phase, setPhase] = useState<Phase>('welcome')
  const [answers, setAnswers] = useState<Record<string, Answer>>({})
  const [emailCopiado, setEmailCopiado] = useState(false)

  // Sincroniza com o hash da URL (permite compartilhar link direto pra
  // #perfis e usar o botão voltar/avançar do navegador entre as duas telas).
  useEffect(() => {
    function onHashChange() {
      setView(viewFromHash())
    }
    window.addEventListener('hashchange', onHashChange)
    return () => window.removeEventListener('hashchange', onHashChange)
  }, [])

  function goToView(next: View) {
    window.location.hash = next === 'questionario' ? '#questionario' : `#${next}`
    setView(next)
  }

  function handleStart() {
    setAnswers({})
    setPhase('quiz')
    // Cada questionário novo (primeira vez OU depois de "Refazer") merece
    // ver a dica do glossário de novo — não é uma dica de uso único na vida
    // do navegador, é de uso único por tentativa (ver src/lib/glossaryHint.ts).
    resetGlossaryHint()
  }

  function handleAnswer(questionId: string, answer: Answer | null) {
    setAnswers((prev) => {
      if (answer === null) {
        const next = { ...prev }
        delete next[questionId]
        return next
      }
      return { ...prev, [questionId]: answer }
    })
  }

  function handleFinish() {
    setPhase('results')
  }

  function handleRestart() {
    setAnswers({})
    setPhase('welcome')
  }

  async function handleCopyEmail() {
    const email = 'larrybers@gmail.com'
    try {
      await navigator.clipboard.writeText(email)
    } catch {
      // Clipboard API pode falhar (ex: navegador sem suporte ou sem
      // permissão) — nesse caso o usuário ainda pode selecionar o texto
      // manualmente, então só ignoramos o erro silenciosamente.
      return
    }
    setEmailCopiado(true)
    setTimeout(() => setEmailCopiado(false), 2000)
  }

  const results =
    phase === 'results'
      ? computeResults(questions, answers, candidates)
      : []

  const resultsSemImportancia =
    phase === 'results'
      ? computeResults(questions, answers, candidates, { ignorarImportancia: true })
      : []

  const importantCount = Object.values(answers).filter(
    (a) => a.tipo === 'tese' && a.importante,
  ).length

  return (
    <div className="min-h-screen flex flex-col">
      <header className="bg-primary-700 text-white py-3 px-4 shadow-md">
        <div className="max-w-3xl mx-auto flex items-center gap-3 flex-wrap">
          <span className="text-2xl">🧭</span>
          <div className="mr-auto">
            <h1 className="font-extrabold text-lg leading-tight tracking-tight">Bússola Eleitoral 2026</h1>
            <p className="text-primary-200 text-xs">Presidencial brasileira</p>
          </div>
          <nav className="flex gap-1 bg-primary-800/60 p-1 rounded-lg text-sm" aria-label="Navegação principal">
            <button
              type="button"
              onClick={() => goToView('questionario')}
              aria-current={view === 'questionario' ? 'page' : undefined}
              className={`px-3 py-1.5 rounded-md font-medium transition-colors ${
                view === 'questionario' ? 'bg-white text-primary-800' : 'text-primary-100 hover:bg-primary-700'
              }`}
            >
              Questionário
            </button>
            <button
              type="button"
              onClick={() => goToView('perfis')}
              aria-current={view === 'perfis' ? 'page' : undefined}
              className={`px-3 py-1.5 rounded-md font-medium transition-colors ${
                view === 'perfis' ? 'bg-white text-primary-800' : 'text-primary-100 hover:bg-primary-700'
              }`}
            >
              Perfil dos Candidatos
            </button>
          </nav>
        </div>
      </header>
      <WaveDivider />

      <main className="flex-1 max-w-3xl mx-auto w-full px-4 py-6">
        {view === 'perfis' && <PerfisScreen candidates={candidates} />}
        {view === 'privacidade' && <PrivacyScreen />}
        {view === 'questionario' && phase === 'welcome' && (
          <WelcomeScreen onStart={handleStart} totalQuestions={questions.length} candidates={candidates} />
        )}
        {view === 'questionario' && phase === 'quiz' && (
          <QuizScreen
            questions={questions}
            answers={answers}
            onAnswer={handleAnswer}
            onFinish={handleFinish}
          />
        )}
        {view === 'questionario' && phase === 'results' && (
          <ResultsScreen
            results={results}
            resultsSemImportancia={resultsSemImportancia}
            importantCount={importantCount}
            answers={answers}
            onRestart={handleRestart}
          />
        )}
      </main>

      <footer className="bg-background-card border-t border-primary-100 py-4 px-4 text-center">
        <p className="text-xs text-slate-500 max-w-2xl mx-auto">
          Ferramenta de caráter informativo e não-partidário, criada de forma independente por
          Larry Bertoncello, baseada em análise independente de planos de governo públicos. Não
          substitui a leitura dos documentos originais.
        </p>
        <div className="flex flex-wrap items-center justify-center gap-x-2 gap-y-1 mt-2 text-xs">
          <button
            type="button"
            onClick={() => goToView('privacidade')}
            className="text-primary-700 hover:text-primary-900 underline underline-offset-2"
          >
            Privacidade
          </button>
          <span className="text-slate-300" aria-hidden="true">·</span>
          <span>
            Dúvidas, sugestões ou erros? Entre em contato:{' '}
            <button
              type="button"
              onClick={handleCopyEmail}
              className="text-primary-700 hover:text-primary-900 underline underline-offset-2"
              title="Clique para copiar o email"
            >
              {emailCopiado ? 'Email copiado!' : 'larrybers@gmail.com'}
            </button>
          </span>
          <span className="text-slate-300" aria-hidden="true">·</span>
          <a
            href="https://github.com/larrybers87/eleicao_2026"
            target="_blank"
            rel="noopener noreferrer"
            className="text-primary-700 hover:text-primary-900 underline underline-offset-2"
          >
            Código no GitHub
          </a>
        </div>
      </footer>
    </div>
  )
}
