# Prompt v8 para Claude Code — dataset revisado (34 perguntas) + revalidação

Cole na pasta do projeto `eleicao_2026`, **depois** de já ter aplicado a correção do bug de múltipla escolha (prompt v7). Se ainda não aplicou o v7, aplique primeiro — este prompt assume que o fix de `sem_posicao` para múltipla escolha já está em `scoring.ts`.

---

## O que mudou no `teses.json` (anexo, substitui o atual)

Fiz uma auditoria cruzada de **todas** as propostas da planilha original contra as perguntas já existentes, candidato por candidato, para achar convergências reais que ainda não tinham virado pergunta. Resultado: de 29 para 34 perguntas.

- **Dois furos de curadoria no Wilson Grassi corrigidos**: ele entra em `q8` (exploração mineral em terras indígenas, com posição mais cautelosa que a de Zema/Missão — condiciona a consentimento) e em `q21` (isenção de IRPF até 5 salários mínimos — convergência direta e específica com a proposta do Lula, apesar dos dois virem de campos políticos opostos).
- **5 perguntas novas**: `q31` (revogar Novo Ensino Médio/BNCC), `q32` (financiamento de campanha), `q33` (rede de proteção à mulher), `q34` (demarcação de terras indígenas/titulação quilombola), `q35` (descriminalização de drogas).

## O que fazer

1. Substitua `src/data/teses.json` pelo anexo.
2. Rode `npm run test` — atualize testes que dependerem de contagem fixa de perguntas (ex: algum teste pode ter `29` hardcoded em vez de ler `teses.json.perguntas.length`).
3. Rode `npm run build`.
4. Rode `npm run fairness-audit` de novo e me mande o `fairness-audit-report.md` completo. Quero comparar com o relatório anterior (onde o Wilson Grassi tinha média de 23,6% no cenário aleatório contra 34,7%-39,4% dos outros) — depois do fix do bug de múltipla escolha (v7) mais essas duas posições novas dele (v8), espero que a média dele suba consideravelmente. Se ainda sobrar uma diferença residual pequena em relação aos outros, é esperado (ele segue tendo a base de propostas mais enxuta dos seis) — só me avise se a diferença continuar grande (mais de ~10-15 pontos da média dos outros).
