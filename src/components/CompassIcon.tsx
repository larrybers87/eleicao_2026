/**
 * Ícone de bússola vetorial (substitui o emoji 🧭, que renderiza diferente por
 * SO/navegador e não segue a paleta da identidade visual). Usa as cores
 * `primary`/`accent` do tema.
 */
export default function CompassIcon({ className = 'w-16 h-16' }: { className?: string }) {
  return (
    <svg viewBox="0 0 64 64" className={className} aria-hidden="true">
      <circle cx="32" cy="32" r="29" fill="none" className="stroke-primary-700" strokeWidth="3" />
      <circle cx="32" cy="32" r="29" fill="none" className="stroke-accent-400" strokeWidth="1" strokeDasharray="1 5" />
      {/* Agulha: metade aponta para o "norte" (accent), metade para o "sul" (primary) */}
      <path d="M32 12 L40 32 L32 30 Z" className="fill-accent-500" />
      <path d="M32 52 L24 32 L32 34 Z" className="fill-primary-700" />
      <circle cx="32" cy="32" r="3.5" className="fill-primary-900" />
      {/* Marcadores cardeais */}
      <circle cx="32" cy="8" r="1.6" className="fill-primary-700" />
      <circle cx="32" cy="56" r="1.6" className="fill-primary-700" />
      <circle cx="8" cy="32" r="1.6" className="fill-primary-700" />
      <circle cx="56" cy="32" r="1.6" className="fill-primary-700" />
    </svg>
  )
}
