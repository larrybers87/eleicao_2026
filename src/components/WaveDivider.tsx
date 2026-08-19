/**
 * Divisor decorativo de linhas onduladas, inspirado na linguagem visual de
 * "flâmula e movimento" (linhas curvas) sem reproduzir nenhum logo/emblema
 * institucional — é um motivo gráfico genérico, só na paleta de cores do site.
 */
export default function WaveDivider({ className = '' }: { className?: string }) {
  return (
    <svg
      viewBox="0 0 1200 28"
      preserveAspectRatio="none"
      className={`w-full h-4 ${className}`}
      aria-hidden="true"
    >
      <path
        d="M0,20 C150,8 300,32 450,20 C600,8 750,32 900,20 C1050,8 1150,26 1200,20"
        fill="none"
        stroke="currentColor"
        strokeWidth="2.5"
        className="text-secondary-500"
      />
      <path
        d="M0,14 C150,2 300,26 450,14 C600,2 750,26 900,14 C1050,2 1150,20 1200,14"
        fill="none"
        stroke="currentColor"
        strokeWidth="2.5"
        className="text-accent-500"
      />
      <path
        d="M0,8 C150,-4 300,20 450,8 C600,-4 750,20 900,8 C1050,-4 1150,14 1200,8"
        fill="none"
        stroke="currentColor"
        strokeWidth="2.5"
        className="text-primary-500"
      />
    </svg>
  )
}
