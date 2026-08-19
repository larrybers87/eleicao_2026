import { useState } from 'react'
import type { Answer, Question, UserStance } from '../types'
import GlossaryText from './GlossaryText'

interface Props {
  questions: Question[]
  answers: Record<string, Answer>
  onAnswer: (questionId: string, answer: Answer | null) => void
  onFinish: () => void
}

const STANCE_LABELS: Record<UserStance, string> = {
  concorda: 'Concordo',
  neutro: 'Neutro',
  discorda: 'Discordo',
}

const STANCE_SELECTED: Record<UserStance, string> = {
  concorda: 'bg-secondary-700 text-white border-secondary-700',
  neutro:   'bg-slate-400 text-white border-slate-400',
  discorda: 'bg-red-500 text-white border-red-500',
}

const STANCE_IDLE: Record<UserStance, string> = {
  concorda: 'border-secondary-400 text-secondary-700 hover:bg-secondary-50 focus-visible:ring-secondary-400',
  neutro:   'border-slate-300 text-slate-600 hover:bg-slate-50 focus-visible:ring-slate-400',
  discorda: 'border-red-400 text-red-700 hover:bg-red-50 focus-visible:ring-red-400',
}

export default function QuizScreen({ questions, answers, onAnswer, onFinish }: Props) {
  const [currentIndex, setCurrentIndex] = useState(0)
  const question = questions[currentIndex]
  const answer = answers[question.id]
  const isLast = currentIndex === questions.length - 1

  function handleStance(stance: UserStance) {
    const prev = answer?.tipo === 'tese' ? answer : null
    onAnswer(question.id, {
      tipo: 'tese',
      stance,
      importante: prev?.importante ?? false,
    })
  }

  function handleImportante(checked: boolean) {
    if (answer?.tipo !== 'tese') return
    onAnswer(question.id, { ...answer, importante: checked })
  }

  function handleOption(opcaoId: string) {
    onAnswer(question.id, { tipo: 'multipla_escolha', opcaoId })
  }

  function handleSkip() {
    onAnswer(question.id, null)
    goNext()
  }

  function goNext() {
    if (isLast) onFinish()
    else setCurrentIndex((i) => i + 1)
  }

  function goBack() {
    if (currentIndex > 0) setCurrentIndex((i) => i - 1)
  }

  const canGoNext = answer !== undefined || question.tipo === 'tese'
  const progress = ((currentIndex + 1) / questions.length) * 100
  const groupId = `q-${question.id}`

  return (
    <div className="flex flex-col gap-6">
      {/* Progress */}
      <div>
        <div className="flex justify-between text-sm text-slate-500 mb-2">
          <span>Pergunta {currentIndex + 1} de {questions.length}</span>
          <span className="text-primary-700 font-medium">{question.eixo}</span>
        </div>
        <div
          role="progressbar"
          aria-valuenow={currentIndex + 1}
          aria-valuemin={1}
          aria-valuemax={questions.length}
          aria-label={`Progresso: pergunta ${currentIndex + 1} de ${questions.length}`}
          className="w-full bg-slate-200 rounded-full h-2"
        >
          <div
            className="bg-primary-600 h-2 rounded-full transition-all duration-300"
            style={{ width: `${progress}%` }}
          />
        </div>
      </div>

      {/* Question card */}
      <div className="bg-background-card rounded-2xl shadow-sm border border-slate-200 p-6">
        <div className="mb-1">
          <span
            aria-label={question.tipo === 'tese' ? 'Pergunta de concordância' : 'Pergunta de múltipla escolha'}
            className={`text-xs font-semibold uppercase tracking-wide px-2 py-0.5 rounded-full ${
              question.tipo === 'tese' ? 'bg-primary-100 text-primary-700' : 'bg-accent-200 text-primary-900'
            }`}
          >
            {question.tipo === 'tese' ? 'Concordância' : 'Múltipla escolha'}
          </span>
        </div>

        <h2 id={groupId} className="text-xl font-semibold text-slate-800 mt-3 mb-5 leading-snug">
          <GlossaryText text={question.texto} />
        </h2>

        {/* Tese: Concordo / Neutro / Discordo */}
        {question.tipo === 'tese' && (
          <div className="space-y-4">
            <div
              role="group"
              aria-labelledby={groupId}
              className="flex gap-3 flex-wrap"
            >
              {(['concorda', 'neutro', 'discorda'] as UserStance[]).map((stance) => {
                const isSelected = answer?.tipo === 'tese' && answer.stance === stance
                return (
                  <button
                    key={stance}
                    type="button"
                    onClick={() => handleStance(stance)}
                    aria-pressed={isSelected}
                    className={`flex-1 min-w-[90px] py-3 px-2 rounded-xl border-2 font-semibold text-sm transition-all
                      focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-1
                      ${isSelected ? STANCE_SELECTED[stance] : `bg-background-elevated ${STANCE_IDLE[stance]}`}`}
                  >
                    {STANCE_LABELS[stance]}
                  </button>
                )
              })}
            </div>

            {/* "Importante para mim" — só aparece após escolher uma posição */}
            {answer?.tipo === 'tese' && (
              <label className="flex items-center gap-3 cursor-pointer p-3 rounded-xl border border-accent-300 bg-accent-50 hover:bg-accent-100 transition-colors">
                <input
                  type="checkbox"
                  id={`importante-${question.id}`}
                  checked={answer.importante}
                  onChange={(e) => handleImportante(e.target.checked)}
                  className="w-5 h-5 accent-accent-600 cursor-pointer"
                  aria-describedby={`importante-desc-${question.id}`}
                />
                <span className="text-sm text-primary-900 font-medium select-none">
                  ⭐ Esta questão é importante para mim{' '}
                  <span
                    id={`importante-desc-${question.id}`}
                    className="font-normal text-primary-700"
                  >
                    (dobra o peso no cálculo)
                  </span>
                </span>
              </label>
            )}
          </div>
        )}

        {/* Múltipla escolha: radio group */}
        {question.tipo === 'multipla_escolha' && question.opcoes && (
          <fieldset
            aria-labelledby={groupId}
            className="space-y-2 border-0 p-0 m-0"
          >
            <legend className="sr-only">{question.texto}</legend>
            {question.opcoes.map((opt) => {
              const isSelected = answer?.tipo === 'multipla_escolha' && answer.opcaoId === opt.id
              const inputId = `opt-${question.id}-${opt.id}`
              return (
                <label
                  key={opt.id}
                  htmlFor={inputId}
                  className={`flex items-start gap-3 w-full text-left px-4 py-3 rounded-xl border-2 text-sm cursor-pointer transition-all ${
                    isSelected
                      ? 'border-primary-600 bg-primary-50 text-primary-900 font-medium'
                      : 'border-slate-200 bg-background-elevated text-slate-700 hover:border-primary-300 hover:bg-primary-50'
                  }`}
                >
                  <input
                    type="radio"
                    id={inputId}
                    name={`q-${question.id}`}
                    value={opt.id}
                    checked={isSelected}
                    onChange={() => handleOption(opt.id)}
                    className="mt-0.5 accent-primary-700 shrink-0"
                  />
                  <span>
                    <span className="font-semibold text-muted mr-1">{opt.id.toUpperCase()}.</span>
                    <GlossaryText text={opt.texto} />
                  </span>
                </label>
              )
            })}
          </fieldset>
        )}
      </div>

      {/* Navigation */}
      <div className="flex items-center gap-3">
        <button
          type="button"
          onClick={goBack}
          disabled={currentIndex === 0}
          aria-label="Voltar para a pergunta anterior"
          className="px-5 py-3 rounded-xl border border-slate-300 text-slate-600 font-medium text-sm
            hover:bg-slate-100 disabled:opacity-40 disabled:cursor-not-allowed
            focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400 transition-colors"
        >
          ← Voltar
        </button>

        <button
          type="button"
          onClick={handleSkip}
          aria-label="Pular esta pergunta (não conta no cálculo)"
          className="px-5 py-3 rounded-xl border border-slate-300 text-slate-500 font-medium text-sm
            hover:bg-slate-100
            focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-slate-400 transition-colors"
        >
          Pular
        </button>

        <div className="flex-1" />

        {isLast ? (
          <button
            type="button"
            onClick={onFinish}
            aria-label="Ver resultado do questionário"
            className="bg-secondary-700 hover:bg-secondary-800 text-white font-semibold px-6 py-3 rounded-xl text-sm shadow
              focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-secondary-400 transition-colors"
          >
            Ver resultado →
          </button>
        ) : (
          <button
            type="button"
            onClick={goNext}
            disabled={!canGoNext}
            aria-label={isLast ? 'Ver resultado' : 'Próxima pergunta'}
            className="bg-primary-700 hover:bg-primary-800 disabled:opacity-40 disabled:cursor-not-allowed
              text-white font-semibold px-6 py-3 rounded-xl text-sm shadow
              focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-400 transition-colors"
          >
            Próxima →
          </button>
        )}
      </div>

      {/* Answered count */}
      <p className="text-center text-xs text-muted" aria-live="polite">
        {Object.keys(answers).length} de {questions.length} perguntas respondidas
      </p>
    </div>
  )
}
