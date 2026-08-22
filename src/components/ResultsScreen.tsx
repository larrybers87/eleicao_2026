import { useState, useId } from 'react'
import {
  Radar,
  RadarChart,
  PolarGrid,
  PolarAngleAxis,
  PolarRadiusAxis,
  ResponsiveContainer,
  Legend,
  Tooltip,
} from 'recharts'
import type { Answer, CandidateResult, SemPosicaoEntry } from '../types'
import GlossaryText from './GlossaryText'
import { CandidateAvatar, AvatarStack } from './CandidateAvatar'
import { CANDIDATE_COLORS, textColorFor, hexToRgba } from '../lib/candidateColors'
import OptInSurvey from './OptInSurvey'

interface Props {
  results: CandidateResult[]
  resultsSemImportancia: CandidateResult[]
  importantCount: number
  answers: Record<string, Answer>
  onRestart: () => void
}

// Gradiente esquerda→direita usando as famílias de cor do Tailwind, na ordem
// red → orange → amber → cyan → teal → blue → indigo → purple. "Radical de
// ordem e segurança" fica fora do gradiente (slate) por ser mais sobre
// autoritarismo do que posição econômica esquerda/direita.
const ESPECTRO_COLOR: Record<string, string> = {
  'extrema-esquerda': 'bg-red-100 text-red-700',
  'extrema-esquerda (trotskista)': 'bg-red-100 text-red-700',
  'centro-esquerda institucional': 'bg-orange-100 text-orange-700',
  'centro (tecnocrático-outsider)': 'bg-amber-100 text-amber-700',
  'centro-direita técnica': 'bg-cyan-100 text-cyan-700',
  'centro-direita institucional': 'bg-teal-100 text-teal-700',
  'direita liberal-conservadora': 'bg-blue-100 text-blue-700',
  'direita conservadora-populista': 'bg-indigo-100 text-indigo-700',
  'direita cristã-conservadora': 'bg-purple-100 text-purple-700',
  'direita (ordem e segurança radical)': 'bg-slate-200 text-slate-700',
}

function EspectroChip({ espectro }: { espectro: string }) {
  const cls = ESPECTRO_COLOR[espectro] ?? 'bg-gray-100 text-gray-700'
  return (
    <span className={`text-xs px-2 py-0.5 rounded-full font-medium ${cls}`}>
      {espectro}
    </span>
  )
}

export default function ResultsScreen({ results, resultsSemImportancia, importantCount, answers, onRestart }: Props) {
  const [selectedCandidateId, setSelectedCandidateId] = useState<string>(
    results[0]?.candidate.id ?? '',
  )
  // Com 12 candidatos, mostrar todo mundo de cara deixa o radar ilegível — o
  // padrão é só o topo 5 (results já vem ordenado por percentage desc), com
  // toggle individual ou "mostrar todos" pra quem quiser comparar mais.
  const TOP_N_DEFAULT = 5
  const [visibleCandidates, setVisibleCandidates] = useState<Set<string>>(
    new Set(results.slice(0, TOP_N_DEFAULT).map((r) => r.candidate.id)),
  )
  const [chartView, setChartView] = useState<'radar' | 'heatmap'>('radar')

  const selectedResult = results.find((r) => r.candidate.id === selectedCandidateId) ?? results[0]

  // Build radar data — only axes with data from answered questions
  const allAxes = Array.from(
    new Set(
      results.flatMap((r) => Object.keys(r.axisScores)),
    ),
  )

  const radarData = allAxes.map((eixo) => {
    const entry: Record<string, string | number> = { eixo: shortenEixo(eixo) }
    for (const r of results) {
      entry[r.candidate.id] = r.axisScores[eixo]?.percentage ?? 0
    }
    return entry
  })

  function toggleCandidate(id: string) {
    setVisibleCandidates((prev) => {
      const next = new Set(prev)
      if (next.has(id)) {
        if (next.size > 1) next.delete(id) // keep at least one visible
      } else {
        next.add(id)
      }
      return next
    })
  }

  const noAnswers = results.length === 0 || results[0].totalMaxScore === 0

  return (
    <div className="flex flex-col gap-8">
      {/* Header */}
      <div className="text-center">
        <h2 className="text-2xl font-extrabold text-primary-900 tracking-tight">Seu resultado</h2>
        <p className="text-slate-500 text-sm mt-1">
          Baseado nas respostas fornecidas
        </p>
      </div>

      {/* Aviso antecipado do opt-in — o card em si fica lá embaixo, depois de
          seções longas (radar, propostas), e corre risco de nunca ser visto
          por quem não rola até o final. Este aviso some se o usuário não
          respondeu nada (mesma condição de noAnswers, já que o card real
          também não aparece nesse caso). */}
      {!noAnswers && (
        <div className="bg-primary-50 border border-primary-200 rounded-xl p-4 text-sm text-primary-900 flex items-center justify-between gap-3 flex-wrap">
          <span>
            📊 Ao final desta página você pode contribuir, de forma <strong>anônima e opcional</strong>,
            com uma pesquisa sobre o perfil dos participantes.
          </span>
          <button
            type="button"
            onClick={() =>
              document.getElementById('opt-in-pesquisa')?.scrollIntoView({ behavior: 'smooth', block: 'start' })
            }
            className="shrink-0 text-primary-700 hover:text-primary-900 font-semibold underline underline-offset-2 whitespace-nowrap"
          >
            Ir para o convite ↓
          </button>
        </div>
      )}

      {noAnswers && (
        <div className="bg-accent-50 border border-accent-300 rounded-xl p-4 text-primary-900 text-sm">
          Você não respondeu nenhuma pergunta. Os resultados abaixo não refletem suas posições.
        </div>
      )}

      {/* 1. Ranking */}
      <section>
        <h3 className="text-lg font-semibold text-primary-800 mb-3">
          Ranking de compatibilidade
        </h3>
        <div className="space-y-3">
          {results.map((r, i) => (
            <button
              key={r.candidate.id}
              onClick={() => setSelectedCandidateId(r.candidate.id)}
              className={`w-full text-left bg-background-card rounded-xl border-2 p-4 transition-all shadow-sm ${
                selectedCandidateId === r.candidate.id
                  ? 'border-primary-600'
                  : 'border-slate-200 hover:border-primary-300'
              }`}
            >
              <div className="flex items-center gap-3">
                <span className="text-2xl font-bold text-muted w-7 shrink-0">
                  {i + 1}
                </span>
                <AvatarStack
                  name={r.candidate.nome.split('/')[0].trim()}
                  color={CANDIDATE_COLORS[r.candidate.id]}
                  foto={r.candidate.foto}
                  viceName={r.candidate.vice}
                  fotoVice={r.candidate.fotoVice}
                  size={40}
                />
                <div className="flex-1 min-w-0">
                  <div className="flex items-center gap-2 flex-wrap">
                    <span className="font-semibold text-slate-800 text-sm">
                      {r.candidate.nome.split('/')[0].trim()}
                    </span>
                    <span className="text-muted text-xs">{r.candidate.partido}</span>
                  </div>
                  {r.candidate.vice && (
                    <p className="text-xs text-muted mt-0.5">Vice: {r.candidate.vice}</p>
                  )}
                  {r.candidate.contexto && (
                    <p className="text-xs text-muted leading-tight">{r.candidate.contexto}</p>
                  )}
                  <div className="mt-1">
                    <EspectroChip espectro={r.candidate.espectro} />
                  </div>
                  <div className="mt-2 flex items-center gap-2">
                    <div className="flex-1 bg-slate-100 rounded-full h-3">
                      <div
                        className="h-3 rounded-full transition-all duration-500"
                        style={{
                          width: `${r.percentage}%`,
                          backgroundColor: CANDIDATE_COLORS[r.candidate.id],
                        }}
                      />
                    </div>
                    <span
                      className="text-sm font-bold w-12 shrink-0 text-right"
                      style={{ color: CANDIDATE_COLORS[r.candidate.id] }}
                    >
                      {r.percentage}%
                    </span>
                  </div>
                </div>
              </div>
            </button>
          ))}
        </div>
      </section>

      {/* 1.5. Comparação com/sem peso de "importante" */}
      {results.length > 0 && !noAnswers && (
        <ImportanceComparison
          results={results}
          resultsSemImportancia={resultsSemImportancia}
          importantCount={importantCount}
        />
      )}

      {/* 2. Radar / Heatmap */}
      {radarData.length > 0 && (
        <section>
          <div className="flex items-start justify-between gap-3 mb-3 flex-wrap">
            <div>
              <h3 className="text-lg font-semibold text-primary-800">
                Compatibilidade por eixo temático
              </h3>
              {chartView === 'radar' && (
                <p className="text-muted text-xs mt-0.5">
                  Mostrando o topo {Math.min(TOP_N_DEFAULT, results.length)} por padrão — clique nos candidatos
                  abaixo para mostrar/ocultar, ou{' '}
                  <button
                    type="button"
                    onClick={() =>
                      setVisibleCandidates(
                        visibleCandidates.size === results.length
                          ? new Set(results.slice(0, TOP_N_DEFAULT).map((r) => r.candidate.id))
                          : new Set(results.map((r) => r.candidate.id)),
                      )
                    }
                    className="text-primary-600 hover:text-primary-800 underline underline-offset-2 font-medium"
                  >
                    {visibleCandidates.size === results.length ? `mostrar só o topo ${TOP_N_DEFAULT}` : 'mostrar todos'}
                  </button>
                </p>
              )}
            </div>
            {/* View toggle */}
            <div className="flex gap-1 bg-slate-100 p-1 rounded-lg shrink-0">
              {(['radar', 'heatmap'] as const).map((v) => (
                <button
                  key={v}
                  type="button"
                  onClick={() => setChartView(v)}
                  className={`px-3 py-1 rounded-md text-xs font-medium transition-all ${
                    chartView === v
                      ? 'bg-background-card text-slate-700 shadow-sm'
                      : 'text-muted hover:text-slate-600'
                  }`}
                >
                  {v === 'radar' ? 'Radar' : 'Tabela'}
                </button>
              ))}
            </div>
          </div>

          {/* Candidate toggle (radar only) */}
          {chartView === 'radar' && (
            <div className="flex flex-wrap gap-2 mb-4">
              {results.map((r) => (
                <button
                  key={r.candidate.id}
                  onClick={() => toggleCandidate(r.candidate.id)}
                  className={`px-3 py-1.5 rounded-full text-xs font-medium border-2 transition-all ${
                    visibleCandidates.has(r.candidate.id)
                      ? ''
                      : 'bg-background-card text-muted border-slate-200'
                  }`}
                  style={
                    visibleCandidates.has(r.candidate.id)
                      ? {
                          backgroundColor: CANDIDATE_COLORS[r.candidate.id],
                          borderColor: CANDIDATE_COLORS[r.candidate.id],
                          color: textColorFor(CANDIDATE_COLORS[r.candidate.id]),
                        }
                      : undefined
                  }
                >
                  {r.candidate.nome.split('/')[0].trim()}
                </button>
              ))}
            </div>
          )}

          {chartView === 'radar' ? (
            /* overflow-x-auto + min-width garante que o radar não fique ilegível em mobile */
            <div className="bg-background-card rounded-2xl border border-slate-200 shadow-sm p-2 overflow-x-auto">
              <div style={{ minWidth: 360 }}>
                <ResponsiveContainer width="100%" height={420}>
                  <RadarChart data={radarData} margin={{ top: 10, right: 40, bottom: 10, left: 40 }}>
                    <PolarGrid stroke="#e2e8f0" />
                    <PolarAngleAxis
                      dataKey="eixo"
                      tick={{ fontSize: 10, fill: '#64748b' }}
                    />
                    <PolarRadiusAxis
                      angle={90}
                      domain={[0, 100]}
                      tick={{ fontSize: 9, fill: '#94a3b8' }}
                      tickCount={5}
                    />
                    <Tooltip
                      formatter={(value: number, name: string) => {
                        const r = results.find((r) => r.candidate.id === name)
                        return [`${value}%`, r?.candidate.nome ?? name]
                      }}
                    />
                    {results.map((r) =>
                      visibleCandidates.has(r.candidate.id) ? (
                        <Radar
                          key={r.candidate.id}
                          name={r.candidate.id}
                          dataKey={r.candidate.id}
                          stroke={CANDIDATE_COLORS[r.candidate.id]}
                          fill={CANDIDATE_COLORS[r.candidate.id]}
                          fillOpacity={0.08}
                          strokeWidth={2}
                        />
                      ) : null,
                    )}
                    <Legend
                      formatter={(value) => {
                        const r = results.find((r) => r.candidate.id === value)
                        return r?.candidate.nome.split('/')[0].trim() ?? value
                      }}
                    />
                  </RadarChart>
                </ResponsiveContainer>
              </div>
            </div>
          ) : (
            <AxisHeatmap results={results} allAxes={allAxes} />
          )}
        </section>
      )}

      {/* 3. Propostas que mais pesaram */}
      <section>
        <h3 className="text-lg font-semibold text-primary-800 mb-1">
          Propostas que mais pesaram
        </h3>
        <p className="text-muted text-xs mb-3">
          Para o candidato selecionado no ranking acima
        </p>

        {selectedResult && (
          <div className="bg-background-card rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
            <div
              className="px-5 py-4 flex items-center gap-3"
              style={{ borderLeft: `4px solid ${CANDIDATE_COLORS[selectedResult.candidate.id]}` }}
            >
              <AvatarStack
                name={selectedResult.candidate.nome.split('/')[0].trim()}
                color={CANDIDATE_COLORS[selectedResult.candidate.id]}
                foto={selectedResult.candidate.foto}
                viceName={selectedResult.candidate.vice}
                fotoVice={selectedResult.candidate.fotoVice}
                size={48}
              />
              <div className="flex-1 min-w-0">
                <div className="font-semibold text-slate-800">
                  {selectedResult.candidate.nome.split('/')[0].trim()}
                </div>
                <div className="text-sm text-slate-500">{selectedResult.candidate.partido}</div>
                {selectedResult.candidate.vice && (
                  <div className="text-xs text-muted mt-0.5">Vice: {selectedResult.candidate.vice}</div>
                )}
                {selectedResult.candidate.contexto && (
                  <div className="text-xs text-muted leading-tight">{selectedResult.candidate.contexto}</div>
                )}
              </div>
              <div className="ml-auto text-right shrink-0">
                <div
                  className="text-2xl font-bold"
                  style={{ color: CANDIDATE_COLORS[selectedResult.candidate.id] }}
                >
                  {selectedResult.percentage}%
                </div>
                <div className="text-xs text-muted">compatibilidade</div>
              </div>
            </div>

            <div className="divide-y divide-slate-100">
              {selectedResult.topContributions.length === 0 ? (
                <p className="p-5 text-muted text-sm">
                  Nenhuma pergunta respondida com contribuição para este candidato.
                </p>
              ) : (
                selectedResult.topContributions.map((c, i) => (
                  <div key={`${c.questionId}-${i}`} className="px-5 py-4">
                    <div className="flex items-start gap-3">
                      <span className="text-muted font-bold text-sm mt-0.5 shrink-0">
                        #{i + 1}
                      </span>
                      <div className="flex-1">
                        <p className="text-sm text-slate-500 mb-1">{c.eixo}</p>
                        <p className="text-sm font-medium text-slate-800 mb-2">
                          <GlossaryText text={c.questionText} />
                        </p>
                        <div className="bg-slate-50 rounded-lg p-3">
                          <p className="text-xs text-slate-500 font-semibold uppercase tracking-wide mb-1">
                            Proposta
                          </p>
                          <p className="text-sm text-slate-700">
                            <GlossaryText text={c.proposalText} />
                          </p>
                        </div>
                        <div className="mt-2 flex items-center gap-1 text-xs text-muted">
                          <span>Contribuição:</span>
                          <span
                            className="font-semibold"
                            style={{ color: CANDIDATE_COLORS[selectedResult.candidate.id] }}
                          >
                            {c.contribution.toFixed(1)} pts
                          </span>
                        </div>
                      </div>
                    </div>
                  </div>
                ))
              )}
            </div>
          </div>
        )}

        {/* sem_posicao disclosure */}
        {selectedResult && selectedResult.semPosicaoQuestions.length > 0 && (
          <SemPosicaoDisclosure
            candidateName={selectedResult.candidate.nome.split('/')[0].trim()}
            entries={selectedResult.semPosicaoQuestions}
          />
        )}

        {/* Candidate selector for details */}
        <div className="mt-3 flex flex-wrap gap-2">
          {results.map((r) => (
            <button
              key={r.candidate.id}
              onClick={() => setSelectedCandidateId(r.candidate.id)}
              className={`px-3 py-1.5 rounded-full text-xs font-medium border-2 transition-all ${
                selectedCandidateId === r.candidate.id
                  ? ''
                  : 'bg-background-card text-slate-500 border-slate-200 hover:border-slate-300'
              }`}
              style={
                selectedCandidateId === r.candidate.id
                  ? {
                      backgroundColor: CANDIDATE_COLORS[r.candidate.id],
                      borderColor: CANDIDATE_COLORS[r.candidate.id],
                      color: textColorFor(CANDIDATE_COLORS[r.candidate.id]),
                    }
                  : undefined
              }
            >
              {r.candidate.nome.split('/')[0].trim()}
            </button>
          ))}
        </div>
      </section>

      {/* Opt-in de coleta anônima — separado do resultado, checkbox desmarcado
          por padrão, sem envio automático (ver PrivacyScreen para o texto completo).
          id usado pelo aviso lá em cima pra rolar até aqui. */}
      {!noAnswers && (
        <div id="opt-in-pesquisa" className="scroll-mt-4">
          <OptInSurvey answers={answers} results={results} />
        </div>
      )}

      {/* Restart */}
      <div className="flex justify-center pt-4 pb-8">
        <button
          onClick={onRestart}
          className="border-2 border-primary-700 text-primary-700 hover:bg-primary-50 font-semibold px-8 py-3 rounded-xl transition-colors"
        >
          ↺ Refazer o questionário
        </button>
      </div>
    </div>
  )
}

function ImportanceComparison({
  results,
  resultsSemImportancia,
  importantCount,
}: {
  results: CandidateResult[]
  resultsSemImportancia: CandidateResult[]
  importantCount: number
}) {
  return (
    <section>
      <h3 className="text-lg font-semibold text-primary-800 mb-1">
        Com peso de "importante" vs. sem peso
      </h3>
      <p className="text-muted text-xs mb-3">
        {importantCount === 0
          ? 'Você não marcou nenhuma pergunta como "importante para mim" — os dois rankings abaixo são idênticos.'
          : `Você marcou ${importantCount} pergunta${importantCount !== 1 ? 's' : ''} como "importante para mim" (peso dobrado nelas). Compare como isso mudou o seu resultado:`}
      </p>
      <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
        <RankingColumn
          title='Com peso de "importante"'
          results={results}
          otherResults={resultsSemImportancia}
        />
        <RankingColumn
          title='Sem peso de "importante"'
          results={resultsSemImportancia}
          otherResults={results}
        />
      </div>
    </section>
  )
}

function RankingColumn({
  title,
  results,
  otherResults,
}: {
  title: string
  results: CandidateResult[]
  otherResults: CandidateResult[]
}) {
  return (
    <div className="bg-background-card rounded-2xl border border-slate-200 shadow-sm overflow-hidden">
      <div className="px-4 py-2 bg-slate-50 border-b border-slate-100">
        <h4 className="text-xs font-semibold uppercase tracking-wide text-slate-500">{title}</h4>
      </div>
      <ol className="divide-y divide-slate-100">
        {results.map((r, i) => {
          const otherIndex = otherResults.findIndex((o) => o.candidate.id === r.candidate.id)
          // positivo: candidato fica em posição melhor (número menor) NESTA coluna do que na outra
          const delta = otherIndex - i
          return (
            <li key={r.candidate.id} className="flex items-center gap-2 px-4 py-2.5">
              <span className="text-sm font-bold text-muted w-5 shrink-0">{i + 1}</span>
              <span
                className="w-2.5 h-2.5 rounded-full shrink-0"
                style={{ backgroundColor: CANDIDATE_COLORS[r.candidate.id] }}
                aria-hidden="true"
              />
              <span className="flex-1 min-w-0 text-sm font-medium text-slate-700 truncate">
                {r.candidate.nome.split('/')[0].trim()}
              </span>
              <span
                className="text-sm font-bold shrink-0 tabular-nums"
                style={{ color: CANDIDATE_COLORS[r.candidate.id] }}
              >
                {r.percentage}%
              </span>
              <span
                className={`text-xs font-semibold shrink-0 w-9 text-right tabular-nums ${
                  delta > 0 ? 'text-secondary-700' : delta < 0 ? 'text-red-600' : 'text-muted'
                }`}
                aria-label={
                  delta === 0
                    ? 'Mesma posição nos dois rankings'
                    : delta > 0
                      ? `${delta} posição${delta !== 1 ? 'ões' : ''} melhor que no outro ranking`
                      : `${Math.abs(delta)} posição${Math.abs(delta) !== 1 ? 'ões' : ''} pior que no outro ranking`
                }
              >
                {delta === 0 ? '—' : delta > 0 ? `▲${delta}` : `▼${Math.abs(delta)}`}
              </span>
            </li>
          )
        })}
      </ol>
    </div>
  )
}

function AxisHeatmap({
  results,
  allAxes,
}: {
  results: CandidateResult[]
  allAxes: string[]
}) {
  return (
    <div className="bg-background-card rounded-2xl border border-slate-200 shadow-sm overflow-x-auto">
      <table className="w-full border-collapse text-xs" style={{ minWidth: 420 }}>
        <thead>
          <tr className="border-b border-slate-100">
            <th className="text-left p-3 text-muted font-medium w-28 min-w-[7rem]">Eixo</th>
            {results.map((r) => (
              <th
                key={r.candidate.id}
                className="p-2 text-center font-semibold"
                style={{ color: CANDIDATE_COLORS[r.candidate.id] }}
              >
                {r.candidate.nome.split('/')[0].trim()}
              </th>
            ))}
          </tr>
        </thead>
        <tbody>
          {allAxes.map((eixo) => (
            <tr key={eixo} className="border-t border-slate-50">
              <td className="p-3 text-slate-500 font-medium whitespace-nowrap">
                {shortenEixo(eixo)}
              </td>
              {results.map((r) => {
                const pct = r.axisScores[eixo]?.percentage ?? 0
                const color = CANDIDATE_COLORS[r.candidate.id]
                const alpha = 0.06 + (pct / 100) * 0.44
                return (
                  <td key={r.candidate.id} className="p-1 text-center">
                    <div
                      className="mx-auto rounded-md py-1.5 font-bold tabular-nums"
                      style={{
                        backgroundColor: hexToRgba(color, alpha),
                        color: pct >= 50 ? color : '#94a3b8',
                        minWidth: '3rem',
                      }}
                    >
                      {pct}%
                    </div>
                  </td>
                )
              })}
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

function SemPosicaoDisclosure({
  candidateName,
  entries,
}: {
  candidateName: string
  entries: SemPosicaoEntry[]
}) {
  const [open, setOpen] = useState(false)
  const id = useId()
  const n = entries.length

  return (
    <div className="mt-4 border-t border-slate-100 pt-4 px-5 pb-4">
      <button
        type="button"
        onClick={() => setOpen((v) => !v)}
        aria-expanded={open}
        aria-controls={id}
        className="w-full flex items-center justify-between gap-2 text-left text-xs text-muted hover:text-slate-600 transition-colors"
      >
        <span>
          <span className="font-semibold text-slate-500">
            {n} pergunta{n !== 1 ? 's' : ''} sem posição declarada
          </span>
          {' '}— {candidateName} não tinha posição no documento nestas perguntas,
          que foram excluídas do cálculo dele.
        </span>
        <span className="shrink-0 text-slate-300 text-base leading-none">{open ? '▲' : '▼'}</span>
      </button>

      {open && (
        <ul id={id} className="mt-3 space-y-1">
          {entries.map((e) => (
            <li key={e.questionId} className="flex gap-2 text-xs text-slate-500">
              <span className="text-slate-300 shrink-0">•</span>
              <span>
                <span className="text-muted italic">{e.eixo}:</span>{' '}
                <GlossaryText text={e.questionText} />
              </span>
            </li>
          ))}
        </ul>
      )}
    </div>
  )
}

function shortenEixo(eixo: string): string {
  const map: Record<string, string> = {
    'Finanças Públicas e Tributação': 'Finanças',
    'Trabalho e Emprego': 'Trabalho',
    'Desenvolvimento Social e Habitação': 'Habitação',
    'Reforma Institucional': 'Instituições',
    'Desenvolvimento Econômico': 'Economia',
    'Educação': 'Educação',
    'Política Externa': 'P. Externa',
    'Agropecuária e Terras Indígenas': 'Agro/TI',
    'Infraestrutura': 'Infraestrutura',
    'Segurança Pública': 'Segurança',
    'Saúde': 'Saúde',
    'Direitos e Costumes': 'Direitos',
    'Meio Ambiente': 'Meio Amb.',
    'Cultura': 'Cultura',
    'Combate à Corrupção': 'Corrupção',
    'Gestão Pública': 'Gestão',
    'Defesa Nacional': 'Defesa',
  }
  return map[eixo] ?? eixo
}
