# Prompt follow-up v4 para Claude Code — mudança de schema + novas perguntas

Cole na pasta do projeto `eleicao_2026`.

---

Substitua `src/data/teses.json` pelo anexo (v4). Duas mudanças importantes, uma delas afeta a lógica de cálculo, não só os dados:

## 1. Novo valor de stance: `"sem_posicao"`

Antes, todo candidato sem proposta identificada no documento era marcado como `"stance": "neutro"`. Isso está metodologicamente errado: "neutro" deveria significar que o candidato expressou uma posição intermediária de verdade, e "sem posição" significa que o tema simplesmente não foi tratado no documento — são coisas diferentes e devem ter tratamento diferente no cálculo.

**Mudança na lógica de `scoring.ts`:** quando `posicoes[candidato].stance === "sem_posicao"`, essa pergunta **não conta para esse candidato** — não soma nada ao numerador nem ao denominador do cálculo daquele candidato especificamente (os outros candidatos da mesma pergunta continuam sendo calculados normalmente). Isso evita favorecer artificialmente um candidato sem proposta no tema quando o usuário também responde "neutro" na mesma tese (com a lógica antiga, isso geraria falsa similaridade máxima).

No front-end, ao mostrar "quais propostas mais pesaram" (ou qualquer lugar que liste posições dos candidatos), `sem_posicao` deve aparecer com um rótulo visualmente distinto de "neutro" — algo como "sem posição no documento" em cinza/itálico, não como um botão de resposta igual aos outros.

**Atualize os testes existentes** que dependiam do comportamento antigo de "neutro" para candidatos sem dado — decida caso a caso se o teste deve virar um teste de `sem_posicao` (adicione um teste novo específico para confirmar que `sem_posicao` não distorce nem o numerador nem o denominador do candidato) ou se deve ser removido por estar testando um comportamento que não existe mais.

## 2. Três novas perguntas (`q20`, `q21`, `q22`) e correções em `q4`, `q5`, `q15`, `q9`

Já estão no JSON anexo. Não precisam de nenhuma mudança de código — só a substituição do arquivo de dados. Total agora: 22 perguntas.

## Depois de aplicar

1. Rode `npm run test` e reporte quantos passam/falham.
2. Rode `runSanityCheck()`.
3. Confirme visualmente que `sem_posicao` aparece diferenciado de `neutro` na tela de resultado (screenshot ou descrição, o que for mais fácil).
