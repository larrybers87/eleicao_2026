# Prompt consolidado v5 para Claude Code — dados, transparência, radar e perfis

Cole na pasta do projeto `eleicao_2026`. As etapas abaixo são sequenciais — faça uma de cada vez, na ordem, e confirme que os testes continuam passando antes de ir para a próxima.

---

## Etapa 1 — Atualizar dados (`src/data/teses.json`)

Substitua pelo `teses.json` anexo (v5). Mudanças em relação à versão anterior (22 → 29 perguntas):

- **Removida**: `q2` (CLT) — foi absorvida por `q20` (jornada de trabalho), que cobre o mesmo eixo com mais poder discriminatório. Remova o teste correspondente a `q2` se ainda existir.
- **Reformulada**: `q6` agora trata só de cotas raciais/sociais (antes misturava com governança universitária).
- **Nova**: `q23` — separa o tema de autonomia/gestão universitária que saiu de `q6`.
- **Reformulada**: `q13` (licenciamento ambiental) — virou `multipla_escolha` com 2 opções em vez de `tese` com 4 "sem_posicao".
- **Peso reduzido**: `q10` (fila do SUS) e `q16` (estabilidade do servidor) — candidatos que concordam agora têm peso máximo 2 em vez de 3, refletindo o baixo poder discriminatório dessas perguntas (correção pedida na auditoria anterior).
- **7 perguntas novas**: `q24` (Petrobras/estatais), `q25` (reforma agrária), `q26` (maioridade penal), `q27` (fusão de municípios), `q28` (IA/soberania digital), `q29` (trabalhadores de plataforma), `q30` (meta de desmatamento).

Depois de trocar o arquivo:
1. Rode `npm run test`. Espere que alguns testes precisem de ajuste (principalmente os que referenciavam `q2`, `q6`, `q13`, `q10`, `q16` no formato antigo) — atualize-os para refletir o novo conteúdo, sem reduzir a cobertura de teste que já existia (mesmo número ou mais de testes no final).
2. Rode `runSanityCheck()`.
3. Me diga quantos testes passam.

## Etapa 2 — Transparência de `sem_posicao` na tela de resultado

Hoje um candidato com `sem_posicao` simplesmente não aparece em nenhum lugar do resultado — o que é estruturalmente correto no cálculo, mas pouco transparente para o usuário. Adicione, na tela de resultado (`ResultsScreen.tsx`), uma seção ou indicador que mostre, para o candidato selecionado, **em quantas e quais perguntas ele não tinha posição no documento** (ex: "Sem posição declarada em 6 das 29 perguntas: [lista dos eixos/textos]"). Não precisa ser proeminente — pode ser um texto secundário/expansível — mas precisa existir, para que o usuário entenda que o percentual daquele candidato foi calculado sobre uma base menor de perguntas.

## Etapa 3 — Alternativa ao gráfico radar

O radar com 6 candidatos ficou confuso de ler. Mantenha o radar como opção (as pessoas gostam dele), mas adicione uma visualização alternativa que o usuário possa alternar via toggle/tab, mais legível para comparar 6 séries ao mesmo tempo. Sugestões (escolha a que ficar melhor implementada com `recharts`, ou proponha outra se achar melhor):

- **Heatmap eixo × candidato**: uma grade onde cada célula é colorida pela intensidade do percentual de compatibilidade naquele eixo para aquele candidato — bom para 6 séries porque não empilha linhas.
- **Small multiples**: um mini gráfico de barras horizontais por eixo (seções empilhadas verticalmente), cada um comparando os 6 candidatos só naquele tema — mais scannable que um radar único.

Evite adicionar uma terceira dependência nova se `recharts` já resolver (ex: `BarChart` para small multiples, célula colorida manual para heatmap).

## Etapa 4 — Fotos e informações dos candidatos

Adicione, na tela de resultado (ao lado de cada candidato no ranking) e/ou em um card expansível:

- Foto do candidato à presidência e do vice, quando houver informação pública disponível.
- Nome do vice/vice-presidente de cada chapa (pesquise na web — isso pode ter mudado desde que o `teses.json` foi montado; se não encontrar confirmação clara para algum candidato, deixe em branco em vez de arriscar um nome errado).
- Uma linha curta de contexto por candidato (partido, coligação, se é atual titular de outro cargo) — sem opinião, só fato.

Sobre as fotos: use apenas imagens de fontes com licença livre/pública (Wikimedia Commons, sites oficiais de campanha) — não faça scraping de imagens de terceiros sem licença clara. Se não encontrar uma imagem licenciada para algum candidato, use um avatar/placeholder com as iniciais em vez de arriscar problema de direito de imagem.

## Ao final de cada etapa

Rode `npm run build` para garantir que nada quebrou, e me dê um resumo curto do que mudou antes de eu revisar.
