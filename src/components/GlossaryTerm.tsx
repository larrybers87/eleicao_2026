import { useId, useState } from 'react'
import { getDefinition } from '../lib/glossary'

interface Props {
  /** Chave canônica do termo no glossario.json (ver src/data/glossario.json). */
  term: string
  children: React.ReactNode
}

/**
 * Envolve um termo técnico com sublinhado pontilhado; ao passar o mouse
 * (desktop) ou tocar (mobile) mostra a explicação em um popover.
 */
export default function GlossaryTerm({ term, children }: Props) {
  const [open, setOpen] = useState(false)
  const id = useId()
  const definition = getDefinition(term)

  if (!definition) return <>{children}</>

  return (
    <span className="relative inline-block">
      <button
        type="button"
        aria-describedby={open ? id : undefined}
        aria-expanded={open}
        onMouseEnter={() => setOpen(true)}
        onMouseLeave={() => setOpen(false)}
        onFocus={() => setOpen(true)}
        onBlur={() => setOpen(false)}
        onClick={() => setOpen((v) => !v)}
        className="underline decoration-dotted decoration-primary-400 underline-offset-2 text-inherit font-inherit
          hover:decoration-primary-600 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-400 rounded-sm"
      >
        {children}
      </button>
      {open && (
        <span
          id={id}
          role="tooltip"
          className="absolute z-20 left-1/2 -translate-x-1/2 top-full mt-1.5 w-64 max-w-[80vw]
            bg-primary-900 text-white text-xs leading-snug rounded-lg shadow-lg p-3 text-left normal-case"
        >
          <strong className="block text-accent-300 mb-1">{term}</strong>
          {definition}
        </span>
      )}
    </span>
  )
}
