import { useId, useState } from 'react'
import type { Answer, CandidateResult } from '../types'
import { buildOptInPayload, submitOptIn } from '../lib/optIn'

interface Props {
  answers: Record<string, Answer>
  results: CandidateResult[]
}

type SendState = 'idle' | 'sending' | 'sent' | 'error'

// Card separado do resultado em si, opt-in explícito — ver
// historico/prompts/prompt_coleta_dados_optin_claude_code.md. Sem consentimento
// (checkbox + clique em "Enviar"), este componente nunca dispara nenhum request.
export default function OptInSurvey({ answers, results }: Props) {
  const [checked, setChecked] = useState(false)
  const [state, setState] = useState<SendState>('idle')
  const checkboxId = useId()

  async function handleSubmit() {
    if (!checked || state === 'sending') return
    setState('sending')
    try {
      const payload = buildOptInPayload(answers, results)
      await submitOptIn(payload)
      setState('sent')
    } catch {
      setState('error')
    }
  }

  if (state === 'sent') {
    return (
      <section className="bg-secondary-50 border border-secondary-300 rounded-xl p-5 text-sm text-primary-900">
        <p className="font-semibold">Obrigado, enviado. 🙏</p>
        <p className="text-muted mt-1">
          Suas respostas anônimas vão ajudar a melhorar essa pesquisa no futuro.
        </p>
      </section>
    )
  }

  return (
    <section className="bg-background-card border border-slate-200 rounded-xl p-5">
      <h3 className="font-semibold text-primary-800 text-sm mb-2">
        Contribuir com a pesquisa (opcional)
      </h3>
      <p className="text-sm text-slate-600 mb-3">
        Quer ajudar a melhorar essa pesquisa? Você pode enviar suas respostas e seu resultado, de
        forma anônima, para eu usar futuramente em estatísticas agregadas sobre o perfil dos
        participantes. Nenhum dado pessoal é coletado — nem nome, nem e-mail, nem IP, nem
        identificador de dispositivo. Veja o que é enviado na{' '}
        <a href="#privacidade" className="underline underline-offset-2 hover:text-primary-700">
          página de privacidade
        </a>
        .
      </p>

      <label htmlFor={checkboxId} className="flex items-start gap-2 text-sm text-slate-700 cursor-pointer mb-4">
        <input
          id={checkboxId}
          type="checkbox"
          checked={checked}
          onChange={(e) => setChecked(e.target.checked)}
          className="mt-0.5 h-4 w-4 shrink-0 accent-primary-700"
        />
        <span>
          Concordo em enviar minhas respostas e resultado, de forma anônima, para fins
          estatísticos.
        </span>
      </label>

      <button
        type="button"
        disabled={!checked || state === 'sending'}
        onClick={handleSubmit}
        className="bg-primary-700 hover:bg-primary-800 active:bg-primary-900 disabled:bg-slate-300 disabled:cursor-not-allowed text-white font-semibold px-5 py-2 rounded-lg text-sm transition-colors"
      >
        {state === 'sending' ? 'Enviando…' : 'Enviar'}
      </button>

      {state === 'error' && (
        <p className="text-red-600 text-xs mt-2">
          Não foi possível enviar agora. Você pode tentar de novo — nada além deste clique dispara
          um novo envio.
        </p>
      )}
    </section>
  )
}
