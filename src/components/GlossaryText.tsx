import { Fragment } from 'react'
import GlossaryTerm from './GlossaryTerm'
import { GLOSSARY_REGEX, resolveGlossaryTerm } from '../lib/glossary'

/**
 * Renderiza `text` destacando qualquer termo do glossário que apareça nele
 * (ver src/data/glossario.json), com tooltip explicativo. Use em qualquer
 * lugar que mostre texto de pergunta/proposta vindo dos dados — pergunta,
 * opção de múltipla escolha, proposta que mais pesou etc.
 */
export default function GlossaryText({ text }: { text: string }) {
  if (!GLOSSARY_REGEX || !text) return <>{text}</>

  const regex = new RegExp(GLOSSARY_REGEX) // instância própria: regex global tem estado (lastIndex)
  const nodes: React.ReactNode[] = []
  let lastIndex = 0
  let match: RegExpExecArray | null

  while ((match = regex.exec(text)) !== null) {
    const matched = match[0]
    const canonicalTerm = resolveGlossaryTerm(matched)

    if (match.index > lastIndex) {
      nodes.push(<Fragment key={lastIndex}>{text.slice(lastIndex, match.index)}</Fragment>)
    }

    if (canonicalTerm) {
      nodes.push(
        <GlossaryTerm key={match.index} term={canonicalTerm}>
          {matched}
        </GlossaryTerm>,
      )
    } else {
      nodes.push(<Fragment key={match.index}>{matched}</Fragment>)
    }

    lastIndex = match.index + matched.length
    // evita loop infinito em match de tamanho zero (não deveria ocorrer aqui, mas por segurança)
    if (matched.length === 0) regex.lastIndex++
  }

  if (lastIndex < text.length) {
    nodes.push(<Fragment key={lastIndex}>{text.slice(lastIndex)}</Fragment>)
  }

  return <>{nodes}</>
}
