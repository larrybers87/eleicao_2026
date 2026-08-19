# Prompt consolidado v6 para Claude Code — polish de UI, glossário, ranking duplo e auditoria de viés

Cole na pasta do projeto `eleicao_2026`. Etapas sequenciais — confirme build/testes antes de passar para a próxima.

---

## Etapa 1 — Tela inicial (`WelcomeScreen.tsx`)

Dois bugs visuais:

1. **Numeração ①②③④**: hoje provavelmente está usando os caracteres Unicode de número-com-círculo direto no texto. Isso depende do glifo estar disponível na fonte carregada (Plus Jakarta Sans) e está renderizando feio/ilegível. Troque por um componente de verdade: um `<span>`/`<div>` circular com `background: primary`, número branco centralizado, `border-radius: 50%` — não depender de nenhum caractere Unicode especial.
2. **Ícone da bússola**: é um emoji, que renderiza diferente por sistema operacional/navegador e não segue a identidade visual aplicada no resto do site. Substitua por um SVG simples no estilo do resto do site (pode reaproveitar a linguagem de linhas onduladas/genérica que você já criou para a identidade visual, ou um ícone de bússola vetorial nas cores `primary`/`accent`).

## Etapa 2 — Glossário inline nas perguntas

Anexo `glossario.json` com ~30 termos técnicos usados nas perguntas (arcabouço fiscal, foro privilegiado, PEC, GLO, CECOT, etc.), cada um com explicação curta em linguagem simples.

Implemente em `QuizScreen.tsx` (e em qualquer outro lugar que mostre o texto das perguntas, como o painel de "propostas que mais pesaram" na tela de resultado):

- Para cada termo do glossário que aparecer no texto de uma pergunta ou opção, sublinhe/destaque sutilmente o termo (ex: underline pontilhado).
- Ao passar o mouse (desktop) ou tocar (mobile), mostre a explicação em um tooltip/popover simples.
- Faça isso via um componente reutilizável (ex: `<GlossaryTerm term="arcabouço fiscal">arcabouço fiscal</GlossaryTerm>`) que busca a explicação em `glossario.json` — não hardcode a explicação em cada pergunta.
- Cuidado com correspondência de texto: o termo pode aparecer com variações (plural, maiúscula/minúscula) — normalize antes de comparar, mas não faça match parcial demais (ex: "PEC" não deveria casar com uma palavra qualquer que contenha "pec").

## Etapa 3 — Dois rankings lado a lado (com/sem peso de "importante")

Na tela de resultado, adicione uma visão que mostra **dois rankings lado a lado** (ou em abas/toggle, o que ficar mais legível): um calculado normalmente (com o dobro de peso nas perguntas marcadas como "importante para mim") e outro recalculado ignorando esse multiplicador (todas as perguntas com peso normal, mesmo as marcadas como importantes). Isso deixa visível, pro usuário, o quanto suas marcações de "importante" mudaram o resultado. Pode reaproveitar a função de scoring já existente, só chamando ela duas vezes com um parâmetro `ignorarImportancia: boolean`.

## Etapa 4 — Auditoria estatística de viés estrutural (Monte Carlo)

Isso é o mais importante desta rodada. Crie um script standalone (ex: `scripts/fairness-audit.ts`, rodável com `npx tsx scripts/fairness-audit.ts` ou similar — use o que for mais simples de rodar no projeto) que testa se o questionário favorece estruturalmente algum candidato, independente das respostas do usuário. O script deve:

1. **Perfis determinísticos**: rodar o cálculo de compatibilidade com perfis de resposta fixos — todas as teses "concorda", todas "discorda", todas "neutro", e para múltipla escolha, sempre a primeira opção / sempre a última opção. Reportar o percentual de cada candidato em cada perfil.
2. **Simulação Monte Carlo**: gerar 1.000 (ou mais) perfis de resposta aleatórios — para cada tese, sortear concorda/neutro/discorda com probabilidade igual, e marcar "importante" aleatoriamente em ~20% das perguntas; para múltipla escolha, sortear uma opção com probabilidade igual entre as disponíveis. Para cada perfil, calcular o ranking completo (1º ao 6º lugar).
3. **Relatório de saída**, por candidato:
   - Percentual médio de compatibilidade nas 1.000 simulações aleatórias (idealmente todos devem ficar próximos entre si, já que as respostas são aleatórias — se um candidato tiver média muito mais alta ou mais baixa que os outros nesse cenário aleatório, isso é sinal de viés estrutural do questionário, não de posição política real).
   - Quantas vezes (de 1.000) o candidato ficou em 1º lugar, em último lugar, e a distribuição de posições (1º a 6º).
   - Quantas perguntas o candidato tem `sem_posicao` no total (de 30), para dar contexto de quão "fina" é a base de comparação dele.
4. Salve o relatório em `fairness-audit-report.md`, com uma conclusão em texto simples: se os percentuais médios entre candidatos no cenário aleatório estiverem razoavelmente próximos (ex: dentro de uns 10-15 pontos percentuais um do outro) e a distribuição de posições no ranking for razoavelmente espalhada para todos, não há indício forte de viés estrutural. Se algum candidato se destacar de forma consistente (média muito mais alta/baixa, ou quase nunca aparece em 1º/2º lugar mesmo em respostas aleatórias), aponte isso explicitamente como um problema a investigar — pode ser um sinal de que os pesos das perguntas dele estão desbalanceados em relação aos outros, mais do que os outros candidatos.

Depois de rodar, me mostre o conteúdo do `fairness-audit-report.md` na íntegra — quero ver os números, não só um resumo de "está tudo bem".

## Ao final de cada etapa

Rode `npm run build` e `npm run test`, e me dê um resumo curto antes de eu revisar.
