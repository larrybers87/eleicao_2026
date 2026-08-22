// Controla a dica automática do glossário (ver GlossaryTerm.tsx): abre
// sozinha só no primeiro termo do glossário que aparecer em tela DENTRO DE
// CADA questionário — não uma vez pra sempre. De propósito NÃO usa
// localStorage: cada "Começar questionário" (WelcomeScreen) ou "Refazer o
// questionário" (ResultsScreen) chama resetGlossaryHint() via handleStart()
// em App.tsx, então atualizar a página ou refazer o teste sempre mostra a
// dica de novo — é isso que faz ela valer a pena de ver de novo a cada
// tentativa, em vez de só na primeiríssima visita do navegador.
let claimed = false

/** Chamado ao iniciar (ou reiniciar) um questionário, pra dica poder aparecer de novo. */
export function resetGlossaryHint(): void {
  claimed = false
}

/**
 * Verdadeiro só pro primeiro <GlossaryTerm/> que perguntar, desde o último
 * resetGlossaryHint() — evita que vários termos na mesma tela abram a dica
 * ao mesmo tempo. Chamar já reserva a vez pros próximos.
 */
export function shouldAutoOpenHint(): boolean {
  if (claimed) return false
  claimed = true
  return true
}

/**
 * Desfaz a reserva feita por shouldAutoOpenHint(). Necessário porque o React
 * StrictMode (dev) roda todo efeito como mount → cleanup → mount de novo:
 * sem isso, a 1ª montagem "fantasma" consumiria a reserva e cancelaria seu
 * timer no cleanup, e a 2ª montagem (a real) não conseguiria reservar de
 * novo — a dica ficaria aberta pra sempre, sem timer que a feche.
 */
export function releaseHintClaim(): void {
  claimed = false
}
