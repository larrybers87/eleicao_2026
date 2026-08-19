# Prompt para Claude Code — Auditoria e sugestões de melhoria do questionário

Cole na pasta do projeto `eleicao_2026`, com os 6 PDFs já copiados em `fontes/`.

---

## O que eu quero

Uma auditoria do questionário atual (`src/data/teses.json`), com sugestões de melhoria. **Não edite `teses.json` nesta etapa** — o objetivo é só produzir um relatório em `sugestoes_melhoria.md` na raiz do projeto, que eu vou revisar antes de decidir o que aplicar.

## Parte 1 — Pesquisa de metodologia

Pesquise na web como aplicações de "voting advice" (bússolas eleitorais) bem avaliadas constroem seus questionários — referências como Wahl-O-Mat (Alemanha), smartvote (Suíça), Vote Compass (Canadá), ISideWith. Foque em critérios práticos de qualidade de pergunta, por exemplo:

- Teses devem ser afirmações únicas e claras (evitar "double-barreled questions" — duas ideias numa só frase).
- Evitar linguagem tendenciosa ou que já embuta um julgamento de valor na formulação.
- Balancear a dificuldade/especificidade das perguntas (nem todas técnicas demais, nem todas genéricas demais).
- Quantidade recomendada de perguntas para não cansar o usuário nem perder poder discriminatório.
- Como essas ferramentas lidam com candidatos que "não têm posição" sobre um tema (é um problema conhecido, veja como cada uma resolve).

Resuma o que for mais aplicável ao nosso caso no início do relatório.

## Parte 2 — Auditoria das perguntas atuais

Releia as 19 perguntas de `src/data/teses.json` com esses critérios e aponte, pergunta por pergunta, apenas onde houver problema real (não precisa comentar as que estão bem):

- Alguma tese está formulada de forma tendenciosa ou pouco neutra?
- Alguma multiplicidade de escolha tem opções desbalanceadas (uma opção obviamente mais "razoável" que as outras, o que enviesa a resposta)?
- Algum eixo ainda tem baixo poder discriminatório (poucos candidatos com posição real, como já identificamos em Cultura e Combate à Corrupção antes de serem corrigidas)?

## Parte 3 — Ler os PDFs e sugerir novas perguntas

Leia os 6 PDFs em `fontes/`. Para cada um, procure propostas **relevantes e comparáveis entre pelo menos 2-3 candidatos** que ainda não viraram pergunta em `teses.json` (cheque os `proposta_ref`/`proposta` já usados para não repetir). Priorize temas que:

- Têm posições claramente divergentes entre candidatos (bom poder discriminatório).
- São relevantes/atuais para quem vai votar (não propostas muito marginais).
- Ainda não estão cobertos nos 17 eixos existentes, ou aprofundam um eixo já existente que ficou raso.

Para cada sugestão, no relatório, inclua:
- Eixo temático.
- Tipo sugerido (`tese` ou `multipla_escolha`).
- Texto da pergunta proposto.
- Para cada candidato com posição identificada: a proposta original resumida + de qual PDF/seção veio (para eu conferir a fonte).
- **Não** atribua posição a um candidato que não tenha proposta correspondente no PDF dele — se não achar, diga explicitamente "sem posição identificada" em vez de inferir.

## Entregável

Um único arquivo `sugestoes_melhoria.md`, organizado nas três partes acima, que eu vou revisar depois em outra conversa (com o Claude que fez a análise original dos planos) antes de decidir o que entra no dataset de verdade.
