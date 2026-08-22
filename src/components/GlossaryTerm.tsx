import { useEffect, useId, useRef, useState } from 'react'
import { getDefinition } from '../lib/glossary'
import { releaseHintClaim, shouldAutoOpenHint } from '../lib/glossaryHint'

interface Props {
  /** Chave canônica do termo no glossario.json (ver src/data/glossario.json). */
  term: string
  children: React.ReactNode
}

/**
 * Envolve um termo técnico com sublinhado pontilhado + selo "ⓘ" (o selo é o
 * que garante que dá pra perceber que é clicável sem depender de reparar no
 * sublinhado); ao passar o mouse (desktop) ou tocar (mobile) mostra a
 * explicação em um popover que abre/fecha com fade suave (nunca aparece nem
 * some abruptamente).
 *
 * Descoberta a cada questionário: o primeiro termo do glossário que aparecer
 * na tela abre o popover sozinho por alguns segundos (ver
 * src/lib/glossaryHint.ts), com uma linha extra explicando o selo — se
 * repete a cada novo questionário (início ou "Refazer"), não só uma vez na
 * vida do navegador.
 */
export default function GlossaryTerm({ term, children }: Props) {
  const [open, setOpen] = useState(false)
  const [isAutoHint, setIsAutoHint] = useState(false)
  const id = useId()
  const definition = getDefinition(term)
  const autoTimer = useRef<ReturnType<typeof setTimeout>>()

  function endAutoHint() {
    clearTimeout(autoTimer.current)
    setIsAutoHint(false)
  }

  useEffect(() => {
    if (!definition || !shouldAutoOpenHint()) return
    setOpen(true)
    setIsAutoHint(true)
    let fired = false
    autoTimer.current = setTimeout(() => {
      fired = true
      setOpen(false)
      setIsAutoHint(false)
    }, 2500)
    return () => {
      clearTimeout(autoTimer.current)
      // Cleanup antes do timer disparar = ou foi o double-invoke do
      // StrictMode (dev) ou o termo saiu de tela cedo demais — nos dois
      // casos devolve a reserva pra outro termo poder tentar mostrar a dica.
      if (!fired) releaseHintClaim()
    }
  }, [definition])

  if (!definition) return <>{children}</>

  // Abrir sempre "afirma" true (nunca alterna): hover, foco por teclado e
  // clique/toque disparam eventos em sequências que variam entre navegador e
  // dispositivo (ex.: no mouse, "mouseenter" já abre antes do "click"
  // chegar) — um toggle relativo ao estado atual ficava dependente dessa
  // ordem e podia fechar o popover que o próprio hover tinha acabado de
  // abrir. Fechar só acontece ao sair do hover (mouseleave) ou perder o
  // foco (blur, inclusive tocar em outro lugar da tela).
  return (
    <span className="relative inline-block">
      <button
        type="button"
        aria-describedby={open ? id : undefined}
        aria-expanded={open}
        onMouseEnter={() => {
          endAutoHint()
          setOpen(true)
        }}
        onMouseLeave={() => setOpen(false)}
        onFocus={(e) => {
          // :focus-visible só é true em foco por teclado (Tab) — clique/toque
          // de mouse também dispara "focus" no mesmo gesto do "click", e esse
          // handler não precisa fazer nada nesse caso (onClick já cobre).
          if (!e.currentTarget.matches(':focus-visible')) return
          endAutoHint()
          setOpen(true)
        }}
        onBlur={() => setOpen(false)}
        onClick={(e) => {
          // preventDefault: sem isso, quando o termo está dentro do <label>
          // de uma opção de múltipla escolha, o navegador repassa o clique
          // pro <input type="radio"> associado — selecionando a opção só
          // por tocar no termo, e tirando o foco do botão (fechando o
          // popover no mesmo instante via onBlur).
          e.preventDefault()
          endAutoHint()
          setOpen(true)
        }}
        className="underline decoration-dotted decoration-primary-400 underline-offset-2 text-inherit font-inherit
          hover:decoration-primary-600 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-400 rounded-sm"
      >
        {children}
        <sup
          aria-hidden="true"
          className="ml-0.5 inline-flex h-3.5 w-3.5 items-center justify-center rounded-full
            bg-primary-100 text-[9px] font-bold not-italic leading-none text-primary-700"
        >
          i
        </sup>
      </button>
      {/* Sempre montado (não só quando `open`), pra opacity/translate poderem
          fazer a transição de entrada E saída — se desmontasse direto no
          `open=false`, o CSS não teria nada pra animar e ela sumiria de
          uma vez, sem fade. pointer-events-none enquanto invisível evita que
          o popover "fantasma" intercepte clique/toque por cima do conteúdo
          abaixo dele. */}
      <span
        id={id}
        role="tooltip"
        aria-hidden={!open}
        className={`absolute z-20 left-1/2 -translate-x-1/2 top-full mt-1.5 w-64 max-w-[80vw]
          bg-primary-900 text-white text-xs leading-snug rounded-lg shadow-lg p-3 text-left normal-case
          transition-all duration-300 ease-out
          ${open ? 'opacity-100 translate-y-0 pointer-events-auto' : 'opacity-0 -translate-y-1 pointer-events-none'}`}
      >
        <strong className="block text-accent-300 mb-1">{term}</strong>
        {definition}
        {isAutoHint && (
          <span className="mt-2 block border-t border-primary-700 pt-2 text-[11px] font-medium text-accent-200">
            💡 Termos com o ⓘ têm explicação — é só tocar
          </span>
        )}
      </span>
    </span>
  )
}
