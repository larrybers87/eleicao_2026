# Prompt v7 para Claude Code — corrigir bug de viés estrutural em múltipla escolha

Cole na pasta do projeto `eleicao_2026`.

---

## O bug

Confirmado pela auditoria (`fairness-audit-report.md`): candidatos ausentes de todas as opções de uma pergunta `multipla_escolha` recebem 0 pontos naquela pergunta, mas o peso máximo dela **ainda conta no denominador**. Isso trata "sem dado" como "discorda de tudo", diferente de como `sem_posicao` já é tratado corretamente nas perguntas do tipo `tese` (excluído do numerador E do denominador). Wilson Grassi é o mais afetado (ausente em 8 das 16 perguntas de múltipla escolha), o que explica a média de 23,6% dele no cenário aleatório contra 34,7%-39,4% dos outros.

## A correção

Em `scoring.ts`, na lógica de `multipla_escolha`: antes de computar a contribuição de um candidato numa pergunta, verifique se esse candidato aparece em **pelo menos uma** das `opcoes[].candidatos_alinhados` daquela pergunta inteira (não só na opção escolhida pelo usuário). Se ele não aparecer em nenhuma opção, essa pergunta é excluída do cálculo dele — nem soma ao numerador, nem conta no denominador — exatamente o mesmo tratamento que `sem_posicao` já recebe em `tese`.

Importante: isso é diferente de "o usuário escolheu uma opção onde esse candidato não está" — nesse caso (candidato aparece em ALGUMA opção da pergunta, só não na que foi escolhida), o candidato deve continuar contando no denominador com 0 de contribuição nessa pergunta, porque ali existe uma posição real dele que diverge da escolha do usuário. A exclusão só vale quando o candidato não tem posição cadastrada em NENHUMA opção da pergunta inteira.

## Depois de aplicar

1. Atualize os testes que dependiam do comportamento antigo (algum teste pode ter fixado o valor esperado assumindo o denominador cheio para um candidato ausente).
2. Rode `npm run test` e `npm run build`.
3. Rode `npm run fairness-audit` de novo e me mande o `fairness-audit-report.md` atualizado na íntegra — quero ver se a média do Grassi no cenário aleatório sobe para perto da faixa dos outros 5 (34-39%), ou se ainda sobra alguma diferença residual (o que seria esperado e aceitável, já que ele genuinamente tem menos perguntas respondíveis no total — isso não é bug, é a base de comparação dele ser menor).
4. Na tela de resultado, confirme que o painel de transparência (perguntas sem posição / ausência do candidato) que já existe também reflete corretamente as ausências em múltipla escolha, não só os `sem_posicao` de tese — para manter a mesma transparência que já tínhamos para um tipo de pergunta, agora estendida pro outro.
