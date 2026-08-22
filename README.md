# Bússola Eleitoral 2026

Ferramenta de compatibilidade eleitoral para as eleições presidenciais brasileiras de 2026, inspirada no Wahl-O-Mat alemão e no smartvote suíço.

🔗 Acesse: https://eleicao-2026-beta.vercel.app/

## Sobre o projeto

Você responde a um conjunto de teses sobre propostas de governo e o site calcula sua
compatibilidade com os 12 candidatos presidenciais de 2026, com base nas posições que cada um
assumiu em seu plano de governo público.

- **Autor**: [Larry Bertoncello](https://github.com/larrybers87) — projeto pessoal e
  independente, feito por iniciativa própria.
- **Caráter não-partidário**: sem financiamento, vínculo ou aprovação de qualquer partido,
  campanha ou candidato. As posições de cada candidato vêm da leitura direta dos planos de
  governo, não de discurso, entrevista ou histórico político.
- **Erros acontecem**: a curadoria dos dados é manual e passou por uma auditoria de viés, mas
  erros de leitura são possíveis. Encontrou um? [Abra uma
  issue](https://github.com/larrybers87/eleicao_2026/issues).
- **Privacidade**: o site roda 100% no navegador — nenhuma resposta é enviada a servidor nenhum,
  a menos que você opte explicitamente por contribuir de forma anônima com uma pesquisa na tela
  de resultado. Ver a página `/#privacidade` do site para o texto completo.

## Como funciona o cálculo de compatibilidade

Cada pergunta tem um peso (o quanto ela diferencia os candidatos) e, opcionalmente, você pode
marcá-la como "importante para mim" para que conte em dobro.

- **Perguntas de tese** ("concordo / neutro / discordo"): quanto mais próxima sua posição está da
  posição do candidato, maior a pontuação naquela pergunta.
- **Perguntas de múltipla escolha**: cada opção já indica quais candidatos estão alinhados a ela
  e o quanto.
- No final, soma-se a pontuação obtida com cada candidato e divide-se pelo total teórico máximo,
  gerando o **% de compatibilidade**. O radar por eixo (economia, segurança, meio ambiente etc.)
  repete esse mesmo cálculo, mas só com as perguntas daquele eixo.
- Perguntas puladas simplesmente não entram na conta.

## Tecnologias

React + Vite + TypeScript, Tailwind CSS e Recharts (gráfico radar). Os dados dos candidatos e
das perguntas ficam em `dados/teses.json` — nenhum texto de pergunta ou proposta está
hardcoded nos componentes.
