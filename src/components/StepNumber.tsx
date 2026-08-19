/**
 * Numeração circular (substitui os caracteres Unicode ①②③④, que dependem do
 * glifo estar disponível na fonte carregada e renderizavam mal).
 */
export default function StepNumber({ n }: { n: number }) {
  return (
    <span
      aria-hidden="true"
      className="flex items-center justify-center shrink-0 w-6 h-6 rounded-full bg-primary-700 text-white text-xs font-bold mt-0.5"
    >
      {n}
    </span>
  )
}
