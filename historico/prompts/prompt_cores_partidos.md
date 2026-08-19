# Prompt para Claude Code — cores dos candidatos baseadas nos partidos reais

Cole na pasta do projeto `eleicao_2026`.

---

Troque a paleta categórica sintética usada para diferenciar os 6 candidatos (no radar/heatmap e em qualquer outro lugar que use cor por candidato) pelas cores abaixo, baseadas nas cores reais de cada partido — com ajuste de tom onde dois partidos colidiam na mesma cor:

| Candidato | Partido | Hex | Observação |
|---|---|---|---|
| Lula | PT | `#8C1D2B` | Vermelho histórico do PT, em tom mais escuro/bordô |
| Hertz Dias | PSTU | `#E4232F` | Vermelho oficial do PSTU, em tom mais vivo/claro que o do PT — os dois precisam ficar visualmente distinguíveis mesmo sendo "vermelhos" |
| Samara Martins | UP | `#1C1C1C` | Preto, cor oficial do UP |
| Renan Santos | Missão | `#F2C230` | Amarelo-dourado, a terceira cor da bandeira do Missão (preto/branco/amarelo) — usar o amarelo em vez do preto para não colidir com o UP |
| Romeu Zema | NOVO | `#239ED9` | Azul claro/vivo do manual de marca do NOVO — usado em vez do azul mais escuro do mesmo manual para não colidir com o Democrata |
| Wilson Grassi | Democrata | `#0B2545` | Azul-marinho escuro — a Wikipédia lista "Dark blue" como cor oficial do partido (sem hex divulgado); esse tom escuro/dessaturado diferencia do azul vivo do NOVO |

## O que fazer

1. Atualize a paleta de cores por candidato onde ela estiver definida (provavelmente um arquivo de constantes/tema, ou direto nos componentes de radar/heatmap).
2. Rode de novo a validação de contraste/distinguibilidade que você já tinha usado antes (o script de validação de paleta), agora com esses 6 hex, e me diga se algum par fica abaixo do limite de distinguibilidade — em especial os dois pares de mesma família de cor: PT/PSTU (vermelhos) e NOVO/Democrata (azuis).
3. Se algum par falhar na validação, ajuste só a luminosidade/saturação dentro da mesma família de cor (não troque a cor por outra família), pra manter o lastro na identidade partidária.
4. Rode `npm run build` e `npm run test` pra confirmar que nada quebrou.
