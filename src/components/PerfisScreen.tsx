import { useEffect, useId, useMemo, useState } from 'react'
import type { Candidate, CandidatoPerfil, CorClassificacao, EixoPerfil, PerfisData, PropostaPerfil } from '../types'
import { AvatarStack, CandidateAvatar } from './CandidateAvatar'
import { CANDIDATE_COLORS, textColorFor } from '../lib/candidateColors'
import CorBadge from './CorBadge'

/**
 * Aba de CONSULTA "Perfil dos Candidatos" — resumo das propostas de cada
 * candidato, agrupadas por eixo e classificadas pela mesma metodologia de
 * cor 🟢🟡🔴🟣 usada em analise_planos_governo.md/.xlsx.
 *
 * Importante: é só consulta. Não usa nem altera `answers`/`teses.json`/
 * `scoring.ts` — zero relação com o cálculo de compatibilidade do
 * questionário (ver App.tsx).
 */

interface Props {
  candidates: Candidate[]
}

const CORES: CorClassificacao[] = ['🟢', '🟡', '🔴', '🟣']
const TODOS_ID = '__todos__'

function filterEixos(
  eixos: EixoPerfil[],
  eixoFiltro: string,
  coresAtivas: Set<CorClassificacao>,
  busca: string,
): EixoPerfil[] {
  const termo = busca.trim().toLowerCase()
  return eixos
    .filter((e) => eixoFiltro === 'todos' || e.eixo === eixoFiltro)
    .map((e) => ({
      eixo: e.eixo,
      propostas: e.propostas.filter(
        (p) =>
          coresAtivas.has(p.cor) &&
          (termo === '' ||
            p.proposta.toLowerCase().includes(termo) ||
            p.analise.toLowerCase().includes(termo)),
      ),
    }))
    .filter((e) => e.propostas.length > 0)
}

export default function PerfisScreen({ candidates }: Props) {
  const [data, setData] = useState<PerfisData | null>(null)
  const [loadError, setLoadError] = useState(false)
  const [selectedId, setSelectedId] = useState<string>(candidates[0]?.id ?? TODOS_ID)
  const [eixoFiltro, setEixoFiltro] = useState('todos')
  const [coresAtivas, setCoresAtivas] = useState<Set<CorClassificacao>>(new Set(CORES))
  const [busca, setBusca] = useState('')

  // Import dinâmico: o JSON de perfis (~750kb, 736 propostas) só é baixado
  // se o usuário abrir esta aba — não pesa no carregamento inicial do
  // questionário, que é o fluxo principal do site.
  useEffect(() => {
    let cancelled = false
    import('../data/candidatos_perfis.json')
      .then((mod) => {
        if (!cancelled) setData((mod.default ?? mod) as unknown as PerfisData)
      })
      .catch(() => {
        if (!cancelled) setLoadError(true)
      })
    return () => {
      cancelled = true
    }
  }, [])

  const perfilPorId = useMemo(() => {
    const map = new Map<string, CandidatoPerfil>()
    data?.candidatos.forEach((c) => map.set(c.id, c))
    return map
  }, [data])

  function toggleCor(cor: CorClassificacao) {
    setCoresAtivas((prev) => {
      const next = new Set(prev)
      if (next.has(cor)) {
        if (next.size > 1) next.delete(cor) // manter ao menos uma cor ativa
      } else {
        next.add(cor)
      }
      return next
    })
  }

  if (loadError) {
    return (
      <div className="text-center py-16 text-muted text-sm">
        Não foi possível carregar os perfis dos candidatos. Tente recarregar a página.
      </div>
    )
  }

  if (!data) {
    return (
      <div className="flex flex-col items-center gap-3 py-16 text-muted text-sm">
        <div
          className="w-8 h-8 border-2 border-primary-300 border-t-primary-700 rounded-full animate-spin"
          aria-hidden="true"
        />
        Carregando perfis dos candidatos…
      </div>
    )
  }

  return (
    <div className="flex flex-col gap-6">
      <div className="text-center">
        <h2 className="text-2xl font-extrabold text-primary-900 tracking-tight">Perfil dos candidatos</h2>
        <p className="text-slate-500 text-sm mt-1 max-w-xl mx-auto">
          Resumo das propostas de cada candidato, classificadas por uma análise jurídica
          independente. Consulta apenas — não influencia o resultado do questionário.
        </p>
      </div>

      {/* Seletor de candidato */}
      <div className="flex flex-wrap gap-2 justify-center">
        <CandidatoTab label="Todos" active={selectedId === TODOS_ID} onClick={() => setSelectedId(TODOS_ID)} />
        {candidates.map((c) => (
          <CandidatoTab
            key={c.id}
            label={c.nome.split('/')[0].trim()}
            color={CANDIDATE_COLORS[c.id]}
            foto={c.foto}
            active={selectedId === c.id}
            onClick={() => setSelectedId(c.id)}
          />
        ))}
      </div>

      {/* Filtros */}
      <div className="bg-background-card rounded-2xl border border-slate-200 p-4 flex flex-col gap-3">
        <div className="flex flex-wrap gap-3 items-center">
          <label className="flex items-center gap-2 text-sm">
            <span className="text-slate-600 font-medium shrink-0">Eixo:</span>
            <select
              value={eixoFiltro}
              onChange={(e) => setEixoFiltro(e.target.value)}
              className="border border-slate-300 rounded-lg px-2 py-1.5 text-sm bg-background-elevated text-slate-700"
            >
              <option value="todos">Todos os eixos</option>
              {data.macroEixos.map((e) => (
                <option key={e} value={e}>
                  {e}
                </option>
              ))}
            </select>
          </label>

          <input
            type="search"
            value={busca}
            onChange={(e) => setBusca(e.target.value)}
            placeholder="Buscar por palavra-chave…"
            className="flex-1 min-w-[160px] border border-slate-300 rounded-lg px-3 py-1.5 text-sm bg-background-elevated text-slate-700 placeholder:text-muted"
            aria-label="Buscar proposta por palavra-chave"
          />
        </div>

        <div className="flex flex-wrap gap-2 items-center">
          <span className="text-slate-600 font-medium text-sm shrink-0">Cor:</span>
          {CORES.map((cor) => (
            <button
              key={cor}
              type="button"
              onClick={() => toggleCor(cor)}
              aria-pressed={coresAtivas.has(cor)}
              aria-label={`Alternar propostas ${cor}`}
              className={`transition-opacity focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-primary-400 rounded-full ${
                coresAtivas.has(cor) ? 'opacity-100' : 'opacity-30'
              }`}
            >
              <CorBadge cor={cor} size="sm" />
            </button>
          ))}
        </div>
      </div>

      <MetodologiaNote metodologia={data.metodologia} />

      {selectedId === TODOS_ID ? (
        <TodosCandidatosView
          candidates={candidates}
          perfilPorId={perfilPorId}
          eixoFiltro={eixoFiltro}
          coresAtivas={coresAtivas}
          busca={busca}
        />
      ) : (
        <CandidatoView
          candidate={candidates.find((c) => c.id === selectedId)}
          perfil={perfilPorId.get(selectedId)}
          eixoFiltro={eixoFiltro}
          coresAtivas={coresAtivas}
          busca={busca}
        />
      )}
    </div>
  )
}

function CandidatoTab({
  label,
  color,
  foto,
  active,
  onClick,
}: {
  label: string
  color?: string
  foto?: string
  active: boolean
  onClick: () => void
}) {
  const activeColor = color ?? '#32388C'
  return (
    <button
      type="button"
      onClick={onClick}
      aria-pressed={active}
      className={`flex items-center gap-2 pl-1.5 pr-3 py-1.5 rounded-full text-sm font-medium border-2 transition-all ${
        active ? '' : 'bg-background-card text-slate-500 border-slate-200 hover:border-slate-300'
      }`}
      style={active ? { backgroundColor: activeColor, borderColor: activeColor, color: textColorFor(activeColor) } : undefined}
    >
      {color ? (
        <CandidateAvatar name={label} color={active ? textColorFor(activeColor) : color} foto={foto} size={22} />
      ) : (
        <span
          className="w-[22px] h-[22px] rounded-full bg-primary-700 text-white flex items-center justify-center text-[11px] shrink-0"
          aria-hidden="true"
        >
          ⊙
        </span>
      )}
      {label}
    </button>
  )
}

function CandidatoView({
  candidate,
  perfil,
  eixoFiltro,
  coresAtivas,
  busca,
}: {
  candidate: Candidate | undefined
  perfil: CandidatoPerfil | undefined
  eixoFiltro: string
  coresAtivas: Set<CorClassificacao>
  busca: string
}) {
  const eixosFiltrados = useMemo(
    () => (perfil ? filterEixos(perfil.eixos, eixoFiltro, coresAtivas, busca) : []),
    [perfil, eixoFiltro, coresAtivas, busca],
  )

  if (!candidate || !perfil) {
    return <p className="text-center text-muted text-sm py-8">Candidato não encontrado.</p>
  }

  const color = CANDIDATE_COLORS[candidate.id]
  const nome = candidate.nome.split('/')[0].trim()
  const totalFiltrado = eixosFiltrados.reduce((n, e) => n + e.propostas.length, 0)

  return (
    <div className="flex flex-col gap-5">
      <div className="bg-background-card rounded-2xl border border-slate-200 shadow-sm p-5">
        <div className="flex items-start gap-4 flex-wrap">
          <AvatarStack
            name={nome}
            color={color}
            foto={candidate.foto}
            viceName={candidate.vice}
            fotoVice={candidate.fotoVice}
            size={56}
          />
          <div className="flex-1 min-w-[200px]">
            <div className="flex items-center gap-2 flex-wrap">
              <h3 className="font-bold text-lg text-slate-800">{nome}</h3>
              <span className="text-slate-500 text-sm">{candidate.partido}</span>
            </div>
            {candidate.vice && <p className="text-xs text-muted mt-0.5">Vice: {candidate.vice}</p>}
            <p className="text-sm text-slate-600 mt-2 leading-relaxed">{perfil.resumo}</p>
          </div>
        </div>
        <div className="flex flex-wrap items-center gap-3 mt-4 pt-4 border-t border-slate-100">
          {CORES.map((cor) => (
            <span key={cor} className="text-xs text-slate-500 flex items-center gap-1">
              <CorBadge cor={cor} size="sm" showLabel={false} /> × {perfil.stats[cor]}
            </span>
          ))}
          <span className="text-xs text-muted ml-auto">{perfil.totalPropostas} propostas catalogadas</span>
        </div>
      </div>

      {totalFiltrado === 0 ? (
        <p className="text-center text-muted text-sm py-6">Nenhuma proposta encontrada com esses filtros.</p>
      ) : (
        eixosFiltrados.map((e) => (
          <section key={e.eixo}>
            <h4 className="text-sm font-semibold text-primary-800 mb-2">{e.eixo}</h4>
            <div className="flex flex-col gap-2">
              {e.propostas.map((p, i) => (
                <PropostaCard key={i} proposta={p} />
              ))}
            </div>
          </section>
        ))
      )}
    </div>
  )
}

function TodosCandidatosView({
  candidates,
  perfilPorId,
  eixoFiltro,
  coresAtivas,
  busca,
}: {
  candidates: Candidate[]
  perfilPorId: Map<string, CandidatoPerfil>
  eixoFiltro: string
  coresAtivas: Set<CorClassificacao>
  busca: string
}) {
  const PAGE = 40
  const [limit, setLimit] = useState(PAGE)

  const items = useMemo(() => {
    const out: { candidate: Candidate; eixo: string; proposta: PropostaPerfil }[] = []
    for (const c of candidates) {
      const perfil = perfilPorId.get(c.id)
      if (!perfil) continue
      for (const e of filterEixos(perfil.eixos, eixoFiltro, coresAtivas, busca)) {
        for (const p of e.propostas) out.push({ candidate: c, eixo: e.eixo, proposta: p })
      }
    }
    return out
  }, [candidates, perfilPorId, eixoFiltro, coresAtivas, busca])

  useEffect(() => {
    setLimit(PAGE)
  }, [eixoFiltro, coresAtivas, busca])

  if (items.length === 0) {
    return <p className="text-center text-muted text-sm py-6">Nenhuma proposta encontrada com esses filtros.</p>
  }

  const visible = items.slice(0, limit)

  return (
    <div className="flex flex-col gap-4">
      <p className="text-xs text-muted text-center" aria-live="polite">
        {items.length} proposta{items.length !== 1 ? 's' : ''} encontrada{items.length !== 1 ? 's' : ''}
        {items.length > limit ? ` — mostrando ${limit}` : ''}
      </p>
      <div className="flex flex-col gap-2">
        {visible.map((item, i) => (
          <PropostaCard key={i} proposta={item.proposta} eixo={item.eixo} candidate={item.candidate} />
        ))}
      </div>
      {limit < items.length && (
        <button
          type="button"
          onClick={() => setLimit((n) => n + PAGE)}
          className="mx-auto text-sm font-medium text-primary-700 hover:text-primary-900 underline underline-offset-2"
        >
          Mostrar mais ({items.length - limit} restantes)
        </button>
      )}
    </div>
  )
}

function PropostaCard({
  proposta,
  eixo,
  candidate,
}: {
  proposta: PropostaPerfil
  eixo?: string
  candidate?: Candidate
}) {
  const [open, setOpen] = useState(false)
  const id = useId()
  const hasDetalhe = Boolean(proposta.analise || proposta.comparacao)

  return (
    <div className="bg-background-card rounded-xl border border-slate-200 overflow-hidden">
      <button
        type="button"
        onClick={() => hasDetalhe && setOpen((v) => !v)}
        aria-expanded={hasDetalhe ? open : undefined}
        aria-controls={hasDetalhe ? id : undefined}
        className={`w-full text-left px-4 py-3 flex items-start gap-3 transition-colors ${
          hasDetalhe ? 'cursor-pointer hover:bg-primary-50/50' : 'cursor-default'
        }`}
      >
        <span className="mt-0.5">
          <CorBadge cor={proposta.cor} showLabel={false} />
        </span>
        <div className="flex-1 min-w-0">
          {candidate && (
            <div className="flex items-center gap-1.5 mb-1 flex-wrap">
              <span
                className="w-2 h-2 rounded-full shrink-0"
                style={{ backgroundColor: CANDIDATE_COLORS[candidate.id] }}
                aria-hidden="true"
              />
              <span className="text-xs font-semibold text-slate-500">
                {candidate.nome.split('/')[0].trim()}
              </span>
              {eixo && <span className="text-xs text-muted">· {eixo}</span>}
            </div>
          )}
          {!candidate && eixo && <p className="text-xs text-muted mb-1">{eixo}</p>}
          <p className="text-sm text-slate-800 leading-snug">{proposta.proposta}</p>
          <p className="text-xs text-muted mt-1 italic">{proposta.localizacao}</p>
        </div>
        {hasDetalhe && (
          <span className="text-slate-300 text-xs shrink-0 mt-1" aria-hidden="true">
            {open ? '▲' : '▼'}
          </span>
        )}
      </button>
      {open && hasDetalhe && (
        <div id={id} className="px-4 pb-4 border-t border-slate-100">
          {proposta.analise && (
            <div className="mt-3">
              <p className="text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1">Análise</p>
              <p className="text-sm text-slate-700 leading-relaxed">{proposta.analise}</p>
            </div>
          )}
          {proposta.comparacao && (
            <div className="mt-3">
              <p className="text-xs font-semibold uppercase tracking-wide text-slate-500 mb-1">
                Comparação internacional
              </p>
              <p className="text-sm text-slate-700 leading-relaxed">{proposta.comparacao}</p>
            </div>
          )}
        </div>
      )}
    </div>
  )
}

function MetodologiaNote({ metodologia }: { metodologia: PerfisData['metodologia'] }) {
  const [open, setOpen] = useState(false)
  const id = useId()
  return (
    <div className="bg-accent-50 border border-accent-300 rounded-xl p-4 text-sm text-primary-900">
      <button
        type="button"
        onClick={() => setOpen((v) => !v)}
        aria-expanded={open}
        aria-controls={id}
        className="w-full flex items-center justify-between gap-2 text-left font-semibold"
      >
        <span>Como funciona esta classificação de cores</span>
        <span className="shrink-0 text-primary-700" aria-hidden="true">
          {open ? '▲' : '▼'}
        </span>
      </button>
      {open && (
        <div id={id} className="mt-3 space-y-3">
          <p className="text-primary-800 leading-relaxed font-normal">{metodologia.texto}</p>
          <ul className="space-y-1.5">
            {metodologia.cores.map((c) => (
              <li key={c.cor} className="flex items-start gap-2 font-normal">
                <span aria-hidden="true">{c.cor}</span>
                <span>
                  <strong className="font-semibold">{c.nome}:</strong> {c.descricao}
                </span>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  )
}
