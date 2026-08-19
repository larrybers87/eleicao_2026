# Prompt follow-up para Claude Code

Cole no Claude Code, dentro da pasta do projeto `eleicao_2026` já existente.

---

## Parte 1 — Atualizar dados

Substitua `src/data/teses.json` pelo `teses.json` anexo (versão atualizada). Mudanças em relação à versão anterior:

- Duas novas perguntas: `q18` (Infraestrutura, múltipla escolha) e `q19` (Direitos e Costumes — aborto, tese).
- Agora **todos os 17 eixos temáticos do dataset têm pelo menos uma pergunta** (antes, "Infraestrutura" ficava de fora).
- Nenhuma pergunta existente foi alterada — é seguro apenas sobrescrever o arquivo e rodar `npm run dev` para conferir que continua funcionando sem quebrar nada (os `id`s antigos não mudaram).

Depois de trocar o arquivo, rode o `runSanityCheck()` (modo DEV) de novo e confirme que ele ainda passa.

## Parte 2 — Reforçar testes

Quero mais confiança de que o questionário e o cálculo estão corretos. Adicione testes automatizados com Vitest (`npm install -D vitest` se ainda não tiver) para `scoring.ts`, cobrindo pelo menos:

1. **Match perfeito**: um usuário que responde exatamente igual às posições de um único candidato em todas as perguntas (tese: mesmo `stance`; múltipla escolha: sempre a opção alinhada a esse candidato) deve receber exatamente 100% para esse candidato.
2. **Neutro geral**: um usuário que responde "neutro" em todas as teses e não marca nenhuma opção alinhada a ninguém nas múltiplas escolhas deve receber percentuais baixos e relativamente próximos entre todos os candidatos (não deve haver viés estrutural favorecendo um candidato por causa de como o cálculo trata neutralidade).
3. **Perguntas puladas**: pular metade das perguntas não deve distorcer o resultado — o cálculo deve normalizar apenas pelas perguntas respondidas, e o teste deve confirmar isso comparando com o resultado de responder só essa metade normalmente.
4. **Peso "importante para mim"**: marcar uma tese como importante deve dobrar seu impacto relativo no resultado final comparado a deixá-la sem marcar, com as mesmas respostas.
5. **Radar por eixo**: o percentual calculado por eixo deve bater com o cálculo manual considerando só as perguntas daquele eixo (teste com um eixo pequeno, tipo "Defesa Nacional", que tem poucas perguntas, pra facilitar o cálculo manual de conferência).
6. **Empate**: um cenário fabricado onde dois candidatos ficam matematicamente empatados — confirme que a UI não quebra e mostra os dois de forma clara (mesmo rank, ou critério de desempate claro — decida e documente qual).

Além dos testes de `scoring.ts`, faça uma passada rápida de qualidade na UI:
- Teste de acessibilidade básica (navegação por teclado no questionário, labels em inputs).
- Confirme responsividade em telas pequenas (o radar chart principalmente, que costuma ser o mais complicado em mobile).
- Rode `npm run build` para garantir que o build de produção não tem erros/warnings novos.

Ao final, rode `npm run test` e me mostre o resumo dos resultados (quantos testes, todos passando).

Se, ao revisar o dataset atualizado, você achar que algum eixo ainda está fraco (poucas perguntas, ou perguntas pouco discriminantes entre os candidatos), pode sinalizar — mas não invente posições de candidatos que não estejam no JSON.
