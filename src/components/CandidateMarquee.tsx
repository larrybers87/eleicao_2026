import type { Candidate } from '../types'
import { CandidateAvatar } from './CandidateAvatar'
import { CANDIDATE_COLORS } from '../lib/candidateColors'

interface Props {
  candidates: Candidate[]
}

/**
 * Faixa horizontal com as fotos dos 12 candidatos deslizando continuamente —
 * preenche o espaço "vazio" da home e dá vida à página sem depender de JS de
 * animação: só CSS (transform via a keyframe `marquee` do tailwind.config.js).
 *
 * - Pausa no hover (`hover:[animation-play-state:paused]`).
 * - Respeita `prefers-reduced-motion` via `motion-reduce:animate-none` — a
 *   faixa fica parada, mas continua rolável manualmente (overflow-x-auto),
 *   então nenhum candidato fica inacessível.
 * - Mais lenta no mobile (`[animation-duration]` responsivo) — marquee
 *   rápido demais é frustrante de ler no celular.
 * - Placeholder de iniciais coloridas quando não há foto (CandidateAvatar,
 *   reaproveitado de ResultsScreen/PerfisScreen — não recriado aqui).
 * - `aria-hidden`: puramente decorativo/duplicado para o loop infinito; a
 *   lista completa de candidatos já está acessível no questionário e na aba
 *   "Perfil dos Candidatos".
 */
/**
 * Reduz o nome do partido a uma palavra curta pra caber no card do marquee
 * (ex.: "PT e coligação" -> "PT"). "Partido" sozinho não identifica nada
 * (caso de "Partido Missão"), então nesse caso usa a palavra seguinte.
 */
function siglaPartido(partido: string) {
  const [primeira, segunda] = partido.split(' ')
  return primeira === 'Partido' && segunda ? segunda : primeira
}

export default function CandidateMarquee({ candidates }: Props) {
  if (candidates.length === 0) return null

  // Lista duplicada uma vez: com o track em translateX(-50%), a segunda
  // cópia entra exatamente onde a primeira "sairia", fechando o loop.
  const track = [...candidates, ...candidates]

  return (
    <div className="w-full overflow-x-auto sm:overflow-hidden -mx-4 px-4 sm:mx-0 sm:px-0" aria-hidden="true">
      <div
        className="flex gap-5 sm:gap-7 w-max animate-marquee motion-reduce:animate-none
          hover:[animation-play-state:paused] [animation-duration:60s] sm:[animation-duration:36s]"
      >
        {track.map((c, i) => {
          const nome = c.nome.split('/')[0].trim()
          return (
            <div key={`${c.id}-${i}`} className="flex flex-col items-center gap-1.5 w-16 shrink-0">
              <CandidateAvatar name={nome} color={CANDIDATE_COLORS[c.id]} foto={c.foto} size={56} />
              <span className="text-[11px] font-semibold text-slate-600 text-center leading-tight truncate w-full">
                {nome.split(' ')[0]}
              </span>
              <span className="text-[10px] text-muted">{siglaPartido(c.partido)}</span>
            </div>
          )
        })}
      </div>
    </div>
  )
}
