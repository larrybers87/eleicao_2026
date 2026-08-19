/**
 * Avatar circular de candidato (foto ou iniciais coloridas como placeholder),
 * com variante empilhada (candidato + vice). Extraído de ResultsScreen.tsx
 * pra ser reaproveitado também em PerfisScreen.tsx e no CandidateMarquee da
 * home — mesma identidade visual em todo o app, sem recriar do zero.
 */
export function getInitials(name: string): string {
  const parts = name.trim().split(/\s+/)
  if (parts.length === 1) return parts[0].slice(0, 2).toUpperCase()
  return (parts[0][0] + parts[1][0]).toUpperCase()
}

export function CandidateAvatar({
  name,
  color,
  foto,
  size = 40,
}: {
  name: string
  color: string
  foto?: string
  size?: number
}) {
  const initials = getInitials(name)
  const fontSize = Math.round(size * 0.35)
  return (
    <div
      style={{
        width: size,
        height: size,
        borderRadius: '50%',
        overflow: 'hidden',
        flexShrink: 0,
        border: `2px solid ${color}50`,
        backgroundColor: `${color}18`,
        display: 'flex',
        alignItems: 'center',
        justifyContent: 'center',
      }}
    >
      {foto ? (
        <img
          src={foto}
          alt={name}
          loading="lazy"
          style={{ width: '100%', height: '100%', objectFit: 'cover', objectPosition: 'top' }}
        />
      ) : (
        <span
          style={{
            color: color,
            fontSize: fontSize,
            fontWeight: 700,
            letterSpacing: '-0.02em',
            lineHeight: 1,
          }}
        >
          {initials}
        </span>
      )}
    </div>
  )
}

export function AvatarStack({
  name,
  color,
  foto,
  viceName,
  fotoVice,
  size = 40,
}: {
  name: string
  color: string
  foto?: string
  viceName?: string
  fotoVice?: string
  size?: number
}) {
  const viceSize = Math.round(size * 0.52)
  const hasVice = viceName || fotoVice

  if (!hasVice) {
    return <CandidateAvatar name={name} color={color} foto={foto} size={size} />
  }

  const offset = Math.round(viceSize * 0.42)
  const wrapW = size + offset
  const wrapH = size + offset

  return (
    <div style={{ position: 'relative', width: wrapW, height: wrapH, flexShrink: 0 }}>
      <div style={{ position: 'absolute', top: 0, left: 0 }}>
        <CandidateAvatar name={name} color={color} foto={foto} size={size} />
      </div>
      <div
        style={{
          position: 'absolute',
          bottom: 0,
          right: 0,
          borderRadius: '50%',
          boxShadow: '0 0 0 2px white',
        }}
      >
        <CandidateAvatar
          name={viceName ?? '?'}
          color={color}
          foto={fotoVice}
          size={viceSize}
        />
      </div>
    </div>
  )
}
