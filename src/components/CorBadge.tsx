import type { CorClassificacao } from '../types'

/**
 * Selo de cor 🟢🟡🔴🟣 da metodologia de análise de planos de governo (ver
 * dados/analise_planos_governo.md, seção 1). Usado só na aba de consulta
 * "Perfil dos Candidatos" — não tem relação com o resultado do questionário.
 * Mesmo padrão visual do EspectroChip de ResultsScreen.tsx (pill
 * arredondado, text-xs font-medium), pra manter um único "componente de
 * selo" no design system do projeto.
 */
const COR_INFO: Record<CorClassificacao, { nome: string; cls: string }> = {
  '🟢': { nome: 'Verde', cls: 'bg-secondary-100 text-secondary-800' },
  '🟡': { nome: 'Amarelo', cls: 'bg-accent-200 text-accent-900' },
  '🔴': { nome: 'Vermelho', cls: 'bg-red-100 text-red-700' },
  '🟣': { nome: 'Roxo', cls: 'bg-purple-100 text-purple-700' },
}

export default function CorBadge({
  cor,
  showLabel = true,
  size = 'md',
}: {
  cor: CorClassificacao
  showLabel?: boolean
  size?: 'sm' | 'md'
}) {
  const info = COR_INFO[cor]
  const padding = size === 'sm' ? 'px-1.5 py-0.5 text-[11px]' : 'px-2 py-0.5 text-xs'
  return (
    <span
      className={`inline-flex items-center gap-1 rounded-full font-medium shrink-0 ${padding} ${info.cls}`}
    >
      <span aria-hidden="true">{cor}</span>
      {showLabel && info.nome}
    </span>
  )
}
