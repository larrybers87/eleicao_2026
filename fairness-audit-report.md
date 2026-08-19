# Auditoria estatística de viés estrutural do questionário

Gerado em 2026-08-18T01:45:06.669Z por `scripts/fairness-audit.ts`.

Dataset: 35 perguntas (21 de tese + 14 de múltipla escolha) e 12 candidatos.

> **O que este relatório mede:** o quanto o instrumento (perguntas, pesos, posições cadastradas) favorece algum candidato mesmo quando as respostas do usuário são artificiais/aleatórias — e não se um candidato específico "merece" nota alta ou baixa nas posições reais dele.

## 1. Perfis determinísticos

### Todas as teses = Concordo

_Responde "concorda" em toda tese; múltipla escolha fica sem resposta (pulada)._

| # | Candidato | % compatibilidade |
|---|---|---|
| 1 | Clariana Barão (DC) | 100% |
| 2 | Augusto Cury (AVANTE) | 92% |
| 3 | Rui Costa Pimenta (PCO) | 91% |
| 4 | Renan Santos (Partido Missão) | 88% |
| 5 | Ronaldo Caiado (PSD) | 69% |
| 6 | Edmilson Costa (PCB) | 68% |
| 7 | Lula (PT e coligação) | 67% |
| 8 | Wilson Grassi (Democrata) | 64% |
| 9 | Hertz Dias (PSTU) | 63% |
| 10 | Samara Martins (UP) | 58% |
| 11 | Romeu Zema (NOVO) | 57% |
| 12 | Flávio Bolsonaro (PL) | 48% |

### Todas as teses = Discordo

_Responde "discorda" em toda tese; múltipla escolha fica sem resposta (pulada)._

| # | Candidato | % compatibilidade |
|---|---|---|
| 1 | Flávio Bolsonaro (PL) | 52% |
| 2 | Romeu Zema (NOVO) | 43% |
| 3 | Samara Martins (UP) | 42% |
| 4 | Hertz Dias (PSTU) | 38% |
| 5 | Wilson Grassi (Democrata) | 36% |
| 6 | Lula (PT e coligação) | 33% |
| 7 | Edmilson Costa (PCB) | 32% |
| 8 | Ronaldo Caiado (PSD) | 31% |
| 9 | Renan Santos (Partido Missão) | 12% |
| 10 | Rui Costa Pimenta (PCO) | 9% |
| 11 | Augusto Cury (AVANTE) | 8% |
| 12 | Clariana Barão (DC) | 0% |

### Todas as teses = Neutro

_Responde "neutro" em toda tese; múltipla escolha fica sem resposta (pulada)._

| # | Candidato | % compatibilidade |
|---|---|---|
| 1 | Renan Santos (Partido Missão) | 62% |
| 2 | Wilson Grassi (Democrata) | 59% |
| 3 | Ronaldo Caiado (PSD) | 58% |
| 4 | Augusto Cury (AVANTE) | 58% |
| 5 | Samara Martins (UP) | 53% |
| 6 | Lula (PT e coligação) | 53% |
| 7 | Hertz Dias (PSTU) | 52% |
| 8 | Flávio Bolsonaro (PL) | 52% |
| 9 | Romeu Zema (NOVO) | 51% |
| 10 | Edmilson Costa (PCB) | 50% |
| 11 | Rui Costa Pimenta (PCO) | 50% |
| 12 | Clariana Barão (DC) | 50% |

### Múltipla escolha = sempre a 1ª opção

_Escolhe sempre a opção "a" (primeira listada); teses ficam sem resposta (puladas)._

| # | Candidato | % compatibilidade |
|---|---|---|
| 1 | Samara Martins (UP) | 64% |
| 2 | Edmilson Costa (PCB) | 55% |
| 3 | Hertz Dias (PSTU) | 43% |
| 4 | Rui Costa Pimenta (PCO) | 41% |
| 5 | Ronaldo Caiado (PSD) | 30% |
| 6 | Flávio Bolsonaro (PL) | 21% |
| 7 | Lula (PT e coligação) | 15% |
| 8 | Wilson Grassi (Democrata) | 15% |
| 9 | Romeu Zema (NOVO) | 15% |
| 10 | Augusto Cury (AVANTE) | 11% |
| 11 | Renan Santos (Partido Missão) | 9% |
| 12 | Clariana Barão (DC) | 0% |

### Múltipla escolha = sempre a última opção

_Escolhe sempre a última opção listada; teses ficam sem resposta (puladas)._

| # | Candidato | % compatibilidade |
|---|---|---|
| 1 | Ronaldo Caiado (PSD) | 45% |
| 2 | Wilson Grassi (Democrata) | 40% |
| 3 | Romeu Zema (NOVO) | 23% |
| 4 | Rui Costa Pimenta (PCO) | 23% |
| 5 | Flávio Bolsonaro (PL) | 21% |
| 6 | Renan Santos (Partido Missão) | 19% |
| 7 | Hertz Dias (PSTU) | 17% |
| 8 | Lula (PT e coligação) | 15% |
| 9 | Clariana Barão (DC) | 13% |
| 10 | Augusto Cury (AVANTE) | 11% |
| 11 | Edmilson Costa (PCB) | 10% |
| 12 | Samara Martins (UP) | 9% |

## 2. Simulação Monte Carlo

40.000 perfis de resposta aleatórios: cada tese sorteada com probabilidade igual entre concorda/neutro/discorda, marcada "importante" com 20% de probabilidade; cada múltipla escolha sorteada com probabilidade igual entre as opções disponíveis. Todas as 35 perguntas são respondidas em cada simulação (nenhuma pulada). Tempo de execução: 6636ms — bem abaixo do limite de 30s-1min, sem necessidade de otimizar o loop.

### Checagem de convergência

Média acumulada de cada candidato nos prefixos de 1.000 / 5.000 / 10.000 / 40.000 simulações da mesma sequência (em vez de 3 lotes independentes) — isso mostra a "running mean" estabilizando conforme a amostra cresce, sem misturar o ruído de sorteios diferentes entre os tamanhos.

| Candidato | média @1.000 | média @5.000 | média @10.000 | média @40.000 | Δ (1.000→5.000) | Δ (5.000→10.000) | Δ (10.000→40.000) |
|---|---|---|---|---|---|---|---|
| Samara Martins (UP) | 42.4% | 42.4% | 42.4% | 42.3% | 0.06 pts | 0.05 pts | 0.05 pts |
| Hertz Dias (PSTU) | 41.2% | 41.3% | 41.1% | 41.1% | 0.06 pts | 0.12 pts | 0.03 pts |
| Lula (PT e coligação) | 40.9% | 41.2% | 41.1% | 41.1% | 0.28 pts | 0.05 pts | 0.01 pts |
| Wilson Grassi (Democrata) | 40.4% | 39.8% | 39.9% | 39.9% | 0.61 pts | 0.10 pts | 0.03 pts |
| Romeu Zema (NOVO) | 43.2% | 43.0% | 43.1% | 43.1% | 0.20 pts | 0.12 pts | 0.00 pts |
| Renan Santos (Partido Missão) | 42.7% | 42.4% | 42.3% | 42.3% | 0.32 pts | 0.05 pts | 0.02 pts |
| Ronaldo Caiado (PSD) | 40.1% | 40.7% | 40.9% | 41.1% | 0.61 pts | 0.20 pts | 0.14 pts |
| Flávio Bolsonaro (PL) | 43.8% | 44.3% | 44.4% | 44.4% | 0.43 pts | 0.19 pts | 0.00 pts |
| Augusto Cury (AVANTE) | 41.2% | 41.3% | 41.4% | 41.3% | 0.18 pts | 0.08 pts | 0.10 pts |
| Edmilson Costa (PCB) | 43.5% | 42.9% | 43.0% | 42.9% | 0.59 pts | 0.06 pts | 0.04 pts |
| Rui Costa Pimenta (PCO) | 38.4% | 37.9% | 37.7% | 37.6% | 0.56 pts | 0.19 pts | 0.07 pts |
| Clariana Barão (DC) | 30.5% | 30.7% | 30.9% | 30.9% | 0.26 pts | 0.19 pts | 0.02 pts |

**Convergiu**: a maior variação entre 5.000 e 10.000 simulações foi de 0.20 pontos (abaixo do limite de 1.0 ponto) — 10.000 simulações já seria uma amostra estável para este problema. Foi além (40.000) só pra resolver com folga o par de candidatos mais próximo entre si (ver seção 3).

### Resultado final (40.000 simulações) — média, desvio-padrão e IC 95%

Erro-padrão = desvio-padrão amostral / √40.000. IC 95% = média ± 1,96 × erro-padrão desse candidato (intervalo em torno da própria média — não confundir com o teste par a par da seção seguinte).

| Candidato | % médio | desvio-padrão | erro-padrão | IC 95% | 1º lugar | último (6º) | sem_posicao (teses) | ausente em MC |
|---|---|---|---|---|---|---|---|---|
| Samara Martins (UP) | 42.3% | 8.5 | 0.043 | [42.3%, 42.4%] | 2259/40000 | 670/40000 | 4/21 | 2/14 |
| Hertz Dias (PSTU) | 41.1% | 9.3 | 0.046 | [41.0%, 41.2%] | 2502/40000 | 2026/40000 | 7/21 | 2/14 |
| Lula (PT e coligação) | 41.1% | 8.8 | 0.044 | [41.1%, 41.2%] | 2043/40000 | 1064/40000 | 7/21 | 1/14 |
| Wilson Grassi (Democrata) | 39.9% | 11.5 | 0.057 | [39.8%, 40.0%] | 3737/40000 | 4001/40000 | 14/21 | 7/14 |
| Romeu Zema (NOVO) | 43.1% | 8.4 | 0.042 | [43.0%, 43.2%] | 1829/40000 | 471/40000 | 4/21 | 1/14 |
| Renan Santos (Partido Missão) | 42.3% | 9.8 | 0.049 | [42.2%, 42.4%] | 3904/40000 | 2108/40000 | 11/21 | 3/14 |
| Ronaldo Caiado (PSD) | 41.1% | 12.1 | 0.060 | [40.9%, 41.2%] | 3128/40000 | 2487/40000 | 15/21 | 5/14 |
| Flávio Bolsonaro (PL) | 44.4% | 11.2 | 0.056 | [44.3%, 44.6%] | 5647/40000 | 1237/40000 | 10/21 | 5/14 |
| Augusto Cury (AVANTE) | 41.3% | 16.8 | 0.084 | [41.2%, 41.5%] | 6386/40000 | 1936/40000 | 18/21 | 7/14 |
| Edmilson Costa (PCB) | 42.9% | 10.6 | 0.053 | [42.8%, 43.0%] | 4107/40000 | 1425/40000 | 9/21 | 5/14 |
| Rui Costa Pimenta (PCO) | 37.6% | 12.9 | 0.064 | [37.5%, 37.7%] | 2503/40000 | 6696/40000 | 16/21 | 6/14 |
| Clariana Barão (DC) | 30.9% | 18.8 | 0.094 | [30.7%, 31.1%] | 1955/40000 | 15879/40000 | 20/21 | 8/14 |

### Significância da diferença entre candidatos vizinhos (ordenados por média)

Teste de duas amostras sobre a diferença de médias: `SE_diff = √(SE_a² + SE_b²)`, significativo a 95% se `|diferença| > 1,96 × SE_diff`.

| Par | Diferença de média | SE da diferença | z | Estatisticamente significativo (95%)? |
|---|---|---|---|---|
| Flávio Bolsonaro (PL) vs. Romeu Zema (NOVO) | 1.3 pts | 0.070 | 18.74 | Sim |
| Romeu Zema (NOVO) vs. Edmilson Costa (PCB) | 0.2 pts | 0.068 | 2.82 | Sim |
| Edmilson Costa (PCB) vs. Samara Martins (UP) | 0.6 pts | 0.068 | 8.85 | Sim |
| Samara Martins (UP) vs. Renan Santos (Partido Missão) | 0.1 pts | 0.065 | 0.82 | Não |
| Renan Santos (Partido Missão) vs. Augusto Cury (AVANTE) | 1.0 pts | 0.097 | 9.96 | Sim |
| Augusto Cury (AVANTE) vs. Lula (PT e coligação) | 0.2 pts | 0.095 | 1.88 | Não |
| Lula (PT e coligação) vs. Hertz Dias (PSTU) | 0.0 pts | 0.064 | 0.56 | Não |
| Hertz Dias (PSTU) vs. Ronaldo Caiado (PSD) | 0.0 pts | 0.076 | 0.64 | Não |
| Ronaldo Caiado (PSD) vs. Wilson Grassi (Democrata) | 1.2 pts | 0.083 | 14.25 | Sim |
| Wilson Grassi (Democrata) vs. Rui Costa Pimenta (PCO) | 2.3 pts | 0.086 | 26.12 | Sim |
| Rui Costa Pimenta (PCO) vs. Clariana Barão (DC) | 6.7 pts | 0.114 | 58.92 | Sim |

### Distribuição completa de posições (1º a 6º lugar) — de 40.000 simulações

| Candidato | 1º | 2º | 3º | 4º | 5º | 6º | 7º | 8º | 9º | 10º | 11º | 12º |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Samara Martins (UP) | 2259 | 3906 | 4498 | 4475 | 3964 | 3961 | 4137 | 3948 | 3669 | 2814 | 1699 | 670 |
| Hertz Dias (PSTU) | 2502 | 3010 | 3728 | 3697 | 3700 | 3703 | 3658 | 3893 | 3640 | 3473 | 2970 | 2026 |
| Lula (PT e coligação) | 2043 | 2761 | 3287 | 3711 | 4220 | 4606 | 4480 | 4225 | 3951 | 3470 | 2182 | 1064 |
| Wilson Grassi (Democrata) | 3737 | 2748 | 2670 | 2848 | 3088 | 3216 | 3309 | 3442 | 3543 | 3489 | 3909 | 4001 |
| Romeu Zema (NOVO) | 1829 | 4115 | 4750 | 4616 | 4340 | 4084 | 4049 | 3940 | 3623 | 2663 | 1520 | 471 |
| Renan Santos (Partido Missão) | 3904 | 3499 | 3336 | 3623 | 3649 | 3676 | 3599 | 3540 | 3277 | 3089 | 2700 | 2108 |
| Ronaldo Caiado (PSD) | 3128 | 3278 | 3453 | 3300 | 3367 | 3091 | 3198 | 3471 | 3652 | 4032 | 3543 | 2487 |
| Flávio Bolsonaro (PL) | 5647 | 4543 | 4098 | 3571 | 3344 | 3182 | 3026 | 3062 | 2962 | 2818 | 2510 | 1237 |
| Augusto Cury (AVANTE) | 6386 | 3591 | 2524 | 2438 | 2550 | 2567 | 2441 | 2447 | 2700 | 3753 | 6667 | 1936 |
| Edmilson Costa (PCB) | 4107 | 3927 | 3855 | 3560 | 3510 | 3408 | 3358 | 3195 | 3481 | 3268 | 2906 | 1425 |
| Rui Costa Pimenta (PCO) | 2503 | 2430 | 2198 | 2468 | 2573 | 2751 | 3078 | 3076 | 3404 | 4211 | 4612 | 6696 |
| Clariana Barão (DC) | 1955 | 2192 | 1603 | 1693 | 1695 | 1755 | 1667 | 1761 | 2098 | 2920 | 4782 | 15879 |

## 3. O tamanho de amostra (40.000) foi adequado?

O maior erro-padrão entre os 6 candidatos foi de 0.094 pontos percentuais — ou seja, meio-IC de ~0.18 pontos no pior caso. A menor diferença de média entre candidatos vizinhos no ranking foi de 0.0 pontos. Partimos de 10.000 (pedido original), vimos que convergia rápido e que a execução era barata (~800ms a cada 10.000), e subimos pra 40.000 especificamente pra tentar resolver o par mais próximo com folga (ver justificativa no topo do script).

**Ainda há 4 par(es) de candidatos vizinhos sem diferença estatisticamente significativa** (Samara Martins (UP) vs. Renan Santos (Partido Missão); Augusto Cury (AVANTE) vs. Lula (PT e coligação); Lula (PT e coligação) vs. Hertz Dias (PSTU); Hertz Dias (PSTU) vs. Ronaldo Caiado (PSD)) mesmo com 40.000 simulações — a diferença real entre eles provavelmente é mesmo pequena (perto de zero) e/ou exigiria uma amostra bem maior pra confirmar. Como o erro-padrão cai proporcionalmente a 1/√N, reduzir o intervalo pela metade exigiria ~4x mais amostra (~160.000 simulações). Dado que a execução ainda é rápida nessa escala, isso é viável rodar de novo com N maior se o objetivo for separar especificamente esse par — mas não é necessário pra conclusão geral do relatório (viés estrutural forte ou não), que já fica clara com a amostra atual: uma diferença que só aparece (ou não) depois de dezenas de milhares de simulações não é, na prática, um viés estrutural relevante.

## 4. Conclusão

Faixa entre médias no cenário aleatório: **30.9% a 44.4%** (diferença de 13.6 pontos percentuais entre o candidato mais alto e o mais baixo). Referência usada: até ~10-15 pontos de diferença é considerado dentro do esperado por ruído estatístico; acima disso, sinal de investigar. Com o IC 95% calculado acima, mesmo diferenças pequenas entre médias já podem ser estatisticamente significativas — mas "significativo" aqui não é o mesmo que "grande o suficiente pra ser viés estrutural relevante"; use as duas seções em conjunto.

**Sinais de possível viés estrutural a investigar:**

- **Clariana Barão (DC)**: fica em último lugar em 15879/40000 simulações (39.7%).

Isso indica que os pesos (`peso` nas teses, ou os valores em `candidatos_alinhados` nas opções de múltipla escolha) desses candidatos podem estar desbalanceados em relação aos demais — vale revisar `src/data/teses.json` especificamente nas perguntas onde o candidato tem posições/pesos muito mais fortes (ou mais fracos) que a média, e checar as colunas "ausente em MC" acima: um candidato ausente em muitas perguntas de múltipla escolha (diferente de sem_posicao em tese, que é neutro) recebe um "0 automático" nelas, o que pode puxar a média dele pra baixo estruturalmente mesmo sem nenhuma posição real desfavorável cadastrada.
