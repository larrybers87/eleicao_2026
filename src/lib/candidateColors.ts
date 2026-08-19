/**
 * Paleta dos candidatos baseada nas cores reais de cada partido (logos/manuais
 * oficiais), com ajuste de tom nos pares que colidiam na mesma família — pra
 * continuarem distinguíveis entre si. Validado com ΔE76 (CIE Lab) par a par:
 * mínimo entre quaisquer dois candidatos é 16.1, acima do piso de 15 adotado
 * no projeto (abaixo disso duas cores ficam indistinguíveis lado a lado).
 *
 * Extraído de ResultsScreen.tsx pra ser reaproveitado também em
 * PerfisScreen.tsx — mesma identidade visual por candidato nas duas telas.
 */
export const CANDIDATE_COLORS: Record<string, string> = {
  lula:      '#8C1D2B', // PT — vermelho histórico, tom mais escuro/bordô
  pstu:      '#E4232F', // PSTU — vermelho oficial, mais vivo/claro que o do PT
  up:        '#1C1C1C', // UP — preto, cor oficial do partido
  missao:    '#F2C230', // Missão — amarelo-dourado (3ª cor da bandeira do partido, em vez do preto, pra não colidir com o UP)
  zema:      '#239ED9', // NOVO — azul claro/vivo do manual de marca
  grassi:    '#16406E', // Democrata — azul-marinho ("Dark blue", cor oficial listada, sem hex divulgado);
                         // clareado/saturado a partir do #0B2545 original — ficava indistinguível do preto do UP (ΔE 7.8, abaixo do piso de 15)
  caiado:    '#7FC342', // PSD — verde oficial da logo (extraído do arquivo oficial do partido), sem colisão: único candidato na família verde
  bolsonaro: '#3E4095', // PL — azul-índigo da metade inferior da logo oficial (não o vermelho da metade superior,
                         // que colidiria com PT/PSTU já ocupando o vermelho — ΔE ~3 com o PSTU se usado)
  cury:      '#ED6C34', // AVANTE — laranja da bandeira oficial do partido, único candidato na família laranja
  pcb:       '#A72823', // PCB — vermelho tijolo/terracota da logo oficial (foice e martelo), mais escuro/dessaturado
                         // que o vermelho do PT e do PSTU — os 3 vermelhos ficam distinguíveis entre si (ΔE mínimo 16.1)
  pco:       '#FFE600', // PCO — amarelo puro da logo oficial (cores do partido são vermelho+amarelo; usado o amarelo
                         // pra não virar um 4º vermelho — já saturados demais nesse trio PT/PSTU/PCB)
  dc:        '#0F2A6B', // DC — azul-royal da bandeira oficial (#293D9B), escurecido/dessaturado pra não colidir com o
                         // azul-índigo do PL (ΔE 6.6 na cor original, abaixo do piso de 15 — ajustado só a luminosidade,
                         // mantendo a mesma família de cor real do partido)
}

// Cores de partido variam muito em luminosidade (do preto do UP ao amarelo do
// PCO) — texto branco fixo fica ilegível nas mais claras (ex: PCO, Missão).
// Escolhe branco ou um escuro neutro por candidato com base no contraste WCAG.
function relativeLuminance(hex: string): number {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
  const [rl, gl, bl] = [r, g, b].map((c) => (c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4)))
  return 0.2126 * rl + 0.7152 * gl + 0.0722 * bl
}
function contrastRatio(hex1: string, hex2: string): number {
  const l1 = relativeLuminance(hex1)
  const l2 = relativeLuminance(hex2)
  const [a, b] = l1 > l2 ? [l1, l2] : [l2, l1]
  return (a + 0.05) / (b + 0.05)
}
export function textColorFor(bgHex: string): string {
  return contrastRatio(bgHex, '#ffffff') >= contrastRatio(bgHex, '#1e293b') ? '#ffffff' : '#1e293b'
}

export function hexToRgba(hex: string, alpha: number): string {
  const r = parseInt(hex.slice(1, 3), 16)
  const g = parseInt(hex.slice(3, 5), 16)
  const b = parseInt(hex.slice(5, 7), 16)
  return `rgba(${r},${g},${b},${alpha.toFixed(2)})`
}
