import glossarioRaw from '../data/glossario.json'

const glossario = glossarioRaw as Record<string, string>

/** Chave canônica (com a grafia original do glossário) indexada por versão minúscula. */
const canonicalByLower = new Map<string, string>(
  Object.keys(glossario).map((term) => [term.toLowerCase(), term]),
)

function escapeRegExp(s: string): string {
  return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')
}

/** Só termos de uma única palavra alfabética recebem a variação de plural (s/es). */
function isSingleAlphaWord(term: string): boolean {
  return /^[A-Za-zÀ-ÖØ-öø-ÿ]+$/.test(term)
}

// Termos mais longos primeiro, para o alternation do regex priorizar frases
// inteiras sobre substrings menores quando houver sobreposição.
const sortedTerms = Object.keys(glossario).sort((a, b) => b.length - a.length)

const pattern = sortedTerms
  .map((term) => {
    const escaped = escapeRegExp(term)
    return isSingleAlphaWord(term) ? `${escaped}(?:s|es)?` : escaped
  })
  .join('|')

/**
 * Casa um termo do glossário inteiro (não como substring de outra palavra),
 * usando limites de palavra "unicode-aware" — \b do JS só reconhece [A-Za-z0-9_],
 * então usamos lookaround com \p{L}/\p{N} pra lidar com acentos corretamente.
 */
export const GLOSSARY_REGEX =
  pattern.length > 0 ? new RegExp(`(?<![\\p{L}\\p{N}])(?:${pattern})(?![\\p{L}\\p{N}])`, 'giu') : null

/** Resolve o texto casado (com possível variação de plural/maiúsculas) para a chave canônica. */
export function resolveGlossaryTerm(matched: string): string | undefined {
  const lower = matched.toLowerCase()
  if (canonicalByLower.has(lower)) return canonicalByLower.get(lower)
  if (lower.endsWith('es') && canonicalByLower.has(lower.slice(0, -2))) {
    return canonicalByLower.get(lower.slice(0, -2))
  }
  if (lower.endsWith('s') && canonicalByLower.has(lower.slice(0, -1))) {
    return canonicalByLower.get(lower.slice(0, -1))
  }
  return undefined
}

export function getDefinition(canonicalTerm: string): string | undefined {
  return glossario[canonicalTerm]
}
