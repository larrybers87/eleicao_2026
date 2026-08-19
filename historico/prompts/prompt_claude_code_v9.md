# Prompt v9 para Claude Code — auditoria Monte Carlo robustecida

Cole na pasta do projeto `eleicao_2026`, depois de já ter aplicado v7 e v8.

---

Quero rodar a auditoria de viés estrutural (`scripts/fairness-audit.ts`) de novo, agora sobre o dataset de 34 perguntas com o bug de múltipla escolha já corrigido, com mais rigor estatístico. Ajustes:

1. **Aumentar amostra**: em vez de fixar 1.000, rode com **10.000** simulações aleatórias. Se o tempo de execução ficar alto demais (mais de uns 30s-1min), pode otimizar o loop em vez de reduzir a amostra.
2. **Checar convergência**: antes de fechar no número final, rode a mesma simulação em 3 tamanhos crescentes (ex: 1.000 / 5.000 / 10.000) e compare a média de cada candidato entre eles — se a média já não estiver mudando de forma relevante (variação abaixo de ~1 ponto percentual) entre 5.000 e 10.000, isso confirma que 10.000 é suficiente e estável. Reporte essa comparação de convergência no relatório.
3. **Intervalo de confiança**: para a rodada final de 10.000, reporte não só a média por candidato, mas também o desvio-padrão e um intervalo de confiança de 95% (média ± 1,96 × erro-padrão, onde erro-padrão = desvio-padrão / √10000). Isso deixa claro se a diferença entre dois candidatos é estatisticamente significativa ou só ruído — se os intervalos de confiança de dois candidatos se sobrepõem bastante, a diferença entre eles não é conclusiva.
4. Mantenha a tabela de distribuição de posição no ranking (1º a 6º lugar) e a comparação com os perfis determinísticos, como no relatório anterior.
5. Se, olhando o resultado, você (Claude Code) achar que 10.000 não é o tamanho de amostra ideal para esse problema específico — por exemplo, se a variância for muito baixa e um valor menor já bastasse, ou se fizer sentido ir além de 10.000 para resolver uma diferença pequena entre dois candidatos com significância estatística — pode ajustar e justificar a escolha no relatório.

Salve como `fairness-audit-report.md` (sobrescrevendo o anterior) e me mande o conteúdo completo.
