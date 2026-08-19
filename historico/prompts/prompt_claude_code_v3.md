# Prompt follow-up v3 para Claude Code

Cole na pasta do projeto `eleicao_2026`.

---

Substitua `src/data/teses.json` pelo `teses.json` anexo (versão 3). Mudança única: as perguntas `q14` (Cultura) e `q15` (Combate à Corrupção), que você sinalizou como pouco discriminantes, foram reformuladas de `tese` para `multipla_escolha`, usando outras posições reais que já existiam nos documentos-fonte mas não tinham sido usadas antes (nenhuma posição foi inventada — só usei um recorte mais amplo do mesmo eixo):

- `q14` agora distingue UP, Zema, Missão e Lula (PSTU e Grassi seguem sem posição no documento).
- `q15` agora distingue UP, Zema e Missão (Lula, PSTU e Grassi seguem sem posição no documento).

Os `id`s das perguntas não mudaram, mas o `tipo` de `q14` e `q15` passou de `"tese"` para `"multipla_escolha"` — confirme que os testes que dependiam do formato antigo dessas duas perguntas específicas são atualizados/removidos e substituídos por equivalentes no novo formato (os outros 17 testes que já passavam não devem ser afetados, já que não usam `q14`/`q15`).

Depois de aplicar:
1. Rode `npm run test` e me confirme quantos passam.
2. Rode o `runSanityCheck()` de novo.
3. Não precisa de nenhuma outra mudança de UI — o componente de múltipla escolha já existe e deve renderizar essas duas perguntas automaticamente no novo formato.
