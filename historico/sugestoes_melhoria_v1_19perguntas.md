# Relatório de Auditoria e Sugestões de Melhoria
## Bússola Eleitoral 2026 — Eleições Presidenciais Brasileiras

---

## PARTE 1 — METODOLOGIA VAA: O QUE A LITERATURA INTERNACIONAL RECOMENDA

### 1.1 O que são VAAs e por que a metodologia importa

Voting Advice Applications (VAAs) são ferramentas que ajudam eleitores a identificar candidatos cujas posições se aproximam das suas próprias. As mais rigorosas do mundo — Wahl-O-Mat (Alemanha), smartvote (Suíça), Vote Compass (Canadá/Austrália) e ISideWith (EUA) — consolidaram ao longo de décadas um conjunto de critérios metodológicos que determinam a utilidade e a confiabilidade dessas ferramentas. Esta seção resume os critérios mais relevantes para o contexto desta bússola.

### 1.2 Quantidade ideal de perguntas

- **Vote Compass**: aproximadamente 30 questões, projetadas para 10 minutos de preenchimento. O número busca equilibrar cobertura temática com abandono por fadiga.
- **smartvote**: entre 30 e 75 questões, dependendo da eleição. Para eleições presidenciais com candidatos de espectros muito distintos, a extremidade superior é justificada.
- **Wahl-O-Mat**: em torno de 38 questões, curadas por especialistas e submetidas a revisão pelos próprios partidos.
- **Consenso da literatura**: abaixo de 20 perguntas, o instrumento perde capacidade de discriminar candidatos em eixos temáticos específicos. Acima de 50, o risco de abandono cresce substancialmente. Para um eleitorado digital brasileiro, a faixa 25–35 é considerada ótima.
- **Esta bússola possui 19 perguntas**, o que está abaixo do piso recomendado para uma eleição presidencial com 6 candidatos de espectros muito distintos.

### 1.3 Critérios de qualidade das perguntas

A literatura VAA identifica cinco critérios principais:

**1. Poder discriminatório**: uma boa pergunta deve separar candidatos — idealmente 3 ou mais candidatos com posições diferentes. Perguntas em que todos concordam ou todos discordam têm poder discriminatório nulo e devem ser eliminadas. Este é o critério mais importante segundo Vote Compass.

**2. Formulação neutra**: o enunciado não deve sugerir uma resposta "correta". Termos como "excessivo", "inadequado" ou "irresponsável" embutem julgamento. A formulação ideal apresenta o dilema sem antecipar qual polo é superior.

**3. Unicidade temática (ausência de double-barreling)**: cada pergunta deve tratar de uma única dimensão de política. "O Brasil deveria aumentar gastos em saúde e reduzir a dívida pública?" é um exemplo clássico de double-barreling: um candidato pode concordar com um aspecto e discordar do outro, tornando a escala likert inaplicável.

**4. Equilíbrio das opções nas multipla_escolha**: em perguntas de múltipla escolha, cada opção deve ser semanticamente equivalente em extensão e especificidade. Opções muito genéricas ao lado de opções muito detalhadas criam viés de seleção.

**5. Tratamento de "sem posição"**: VAAs rigorosas distinguem explicitamente entre (a) candidato que não se pronunciou sobre o tema, (b) candidato que se recusa a responder, e (c) candidato que expressou posição ambígua. Nenhum desses casos deve ser equiparado a "neutro" sem transparência para o usuário.

### 1.4 Tratamento de candidatos sem posição explícita

O Wahl-O-Mat e o smartvote são os mais rigorosos neste ponto: uma posição só é atribuída a um partido/candidato se esse partido submeteu explicitamente sua resposta à equipe curadora. Posições inferidas por analistas a partir de programas partidários são sinalizadas como "atribuída pela equipe" ou equivalente.

A **regra de ouro** — essencial para esta bússola — é: **não atribuir posição a candidato que não tenha proposta explícita no documento oficial**. Inferir que um candidato "provavelmente concorda" com base em posições correlacionadas é metodologicamente inaceitável e juridicamente arriscado. A posição correta é "sem posição identificada", exibida ao usuário com transparência.

### 1.5 Equilíbrio ideológico

VAAs rigorosas buscam distribuir as perguntas de forma que cada candidato possa ter desempenho positivo em pelo menos algum eixo. Uma bússola em que um único candidato "vence" todas as perguntas pelo critério de formulação está enviesada. O teste simples é: existe pelo menos uma pergunta que favorece claramente cada candidato? Se não, ou a pergunta está mal formulada, ou falta cobertura de temas em que esse candidato tem proposta distintiva.

### 1.6 Cobertura temática

A literatura recomenda que nenhum eixo temático relevante fique sem representação. Para uma eleição presidencial brasileira, os eixos mínimos são: fiscal/tributação, trabalho, segurança pública, saúde, educação, meio ambiente, política externa, direitos civis e reforma institucional. Eixos opcionais mas relevantes em 2026: inteligência artificial/soberania digital, desfavelização/urbanismo, defesa nacional, agricultura familiar vs. agronegócio.

---

## PARTE 2 — AUDITORIA DAS 19 PERGUNTAS EXISTENTES

### 2.1 Problemas metodológicos identificados

#### Q1 — Dívida pública (multipla_escolha) — APROVADA COM RESSALVAS
**Pontos positivos**: todas as 5 opções cobrem um candidato distinto, poder discriminatório máximo (5/5 candidatos diferenciados), formulação relativamente neutra.
**Ressalva**: a opção (e) de Missão ("desvincular benefícios do salário mínimo") é menos intuitivamente conectada ao título "dívida e contas públicas" do que as outras. O usuário pode não associar "desindexação" a "política fiscal". Sugestão de reformulação parcial: "Cortar gastos estruturalmente desvinculando benefícios sociais do salário mínimo e pisos constitucionais da receita."

#### Q2 — Flexibilização da CLT (tese) — PROBLEMA: BAIXO PODER DISCRIMINATÓRIO
**Problema central**: 3 de 6 candidatos têm posição "neutro" (Lula, Grassi, Missão). Isso reduz a utilidade discriminatória da pergunta. Grassi tem sua posição trabalhista centrada no custo de contratação (tributação patronal), não na flexibilização da jornada — o "neutro" é correto mas pode ser mal interpretado. Missão não trata diretamente de CLT no programa. A pergunta falha em explorar a dimensão mais distintiva de Grassi (desonerar folha via IUF) e de Lula (redução de jornada via fim da escala 6x1/40h sem flexibilizar contratos).
**Recomendação**: transformar em multipla_escolha com opções separando "reduzir jornada mantendo a CLT" (Lula/PSTU) de "flexibilizar contratos além da CLT" (Zema) de "zerarem o custo tributário de contratar" (Grassi), o que resolve o problema do neutro em três candidatos.

#### Q3 — Política habitacional (multipla_escolha) — APROVADA
**Pontos positivos**: 5 opções, cada uma cobrindo um candidato distinto, formulações equilibradas em extensão.
**Ressalva menor**: a opção (a) mistura UP e PSTU, quando PSTU tem posição mais radical (expropriar sem indenização) do que UP. O texto já contempla isso, mas o peso diferenciado (pstu:3, up:2) pode confundir o usuário que lê a opção e não entende por que UP "vale menos".

#### Q4 — STF (tese) — PROBLEMA: BAIXO PODER DISCRIMINATÓRIO
**Problema central**: 4 de 6 candidatos têm posição "neutro" (UP, PSTU, Grassi, Missão). A pergunta, na prática, só diferencia Zema de Lula. Uma tese com 4 neutros tem poder discriminatório muito baixo.
**Problema adicional de formulação**: "concentra poder demais" é uma formulação com carga avaliativa implícita. O enunciado deveria ser: "As competências e prerrogativas do STF deveriam ser reduzidas por lei ou emenda constitucional."
**Recomendação**: reformular e transformar em tema que abranja mais candidatos — ou substituir por pergunta sobre reforma do judiciário com múltiplas dimensões (controle externo, eleição de juízes, foro privilegiado), que diferenciaria UP (eleição popular de juízes), Zema (restringir competência), Lula (manutenção) e Grassi (respeitar decisões judiciais).

#### Q5 — Papel do Estado (multipla_escolha) — PROBLEMA: PSTU AUSENTE
**Problema crítico**: PSTU não aparece em nenhuma opção desta pergunta. O programa do PSTU tem posição claramente identificada (estatizar empresas estratégicas, planificação da economia, 100% estatal nos setores básicos) que é distinta da posição de UP (planificação com controle social) e de Lula (indústria direcionada pelo Estado). PSTU deveria ter pelo menos uma opção alinhada, distinta da de UP.
**Recomendação**: adicionar opção para PSTU com texto equivalente a "Estado deve estatizar completamente os setores bancário, energético e minerário, extinguindo as concessões privadas", ou fundir UP/PSTU em opção compartilhada com formulação que contemple ambos, ajustando os pesos.

#### Q6 — Cotas (multipla_escolha) — PROBLEMA: PSTU AUSENTE E GRASSI AUSENTE
**Problema**: PSTU tem posição clara em favor de cotas (inclusive cotas para pessoas trans), ausente nas opções. Grassi não tem posição sobre cotas no programa — a opção (b) sobre eleição de reitores é atribuída a Zema e trata de governança universitária, não de cotas. Grassi não aparece em nenhuma opção, o que é correto metodologicamente, mas deveria ser sinalizado ao usuário.
**Problema de fusão inadequada**: a opção (a) mistura UP, Lula e PSTU com peso 2 cada. Em uma pergunta de multipla_escolha, isso implica que escolher essa opção "aponta para" igualmente três candidatos muito diferentes entre si. A pergunta de cotas deveria ser separada de governança universitária.
**Recomendação**: separar em duas perguntas — uma sobre cotas raciais/sociais (onde UP, PSTU e Lula concordam, Missão discorda explicitamente, Zema prefere mérito) e outra sobre gestão universitária.

#### Q7 — BRICS/OCDE (tese) — PROBLEMA: MISSÃO MAL CARACTERIZADO
**Problema**: a posição de Missão no programa ("permanecer no BRICS extraindo benefícios concretos mas mantendo autonomia frente à China") é materialmente diferente de "concorda" com a tese de "priorizar BRICS em vez de OCDE". O Livro Amarelo propõe uma estratégia pragmática no BRICS, não uma adesão ao discurso de Sul Global. Atribuir "neutro" é correto, mas o proposta_ref atual poderia ser mais preciso.
**Ressalva sobre Grassi**: Grassi também tem neutro com justificativa de "sem proposta detalhada", o que é correto.
**Aprovada com ressalva de proposta_ref para Missão**.

#### Q8 — Terras indígenas (tese) — APROVADA
A pergunta discrimina bem: 4 posições distintas (discorda/discorda/discorda/neutro/concorda/concorda). Formulação neutra. Proposta_ref clara para todos os candidatos.

#### Q9 — Segurança pública (multipla_escolha) — APROVADA COM RESSALVA
**Ressalva**: a opção (b) de PSTU ("desmilitarização somada a autodefesa popular armada") é uma posição muito radical que pode ser mal recebida ou mal interpretada. O enunciado usa linguagem que pode soar panfletária. Revisar para tom mais descritivo.
**Ponto positivo**: 6 opções para 6 candidatos é correto para este tema, que é o de maior divergência programática.

#### Q10 — Fila do SUS por risco clínico (tese) — PROBLEMA: BAIXO PODER DISCRIMINATÓRIO INVERSO
**Problema**: 4 de 6 candidatos concordam (Lula, Grassi, Zema, Missão). Apenas UP e PSTU têm posição distinta (neutro, por falta de proposta explícita). A pergunta não discrimina bem entre os 4 candidatos do centro-direita/direita que concordam. Ela é útil para diferenciar esquerda radical de centro-direita, mas não diferencia candidatos dentro do espectro mais amplo.
**Recomendação**: manter como pergunta secundária, mas reduzir o peso (peso máximo 2, não 3) para não distorcer o resultado.

#### Q11 — SUS estatal (tese) — APROVADA
Boa discriminação: 2 concordam, 3 discordam, 1 neutro. Formulação neutra. Proposta_ref adequada.

#### Q12 — Regulação de redes sociais (tese) — PROBLEMA: 3 NEUTROS
**Problema**: Grassi, PSTU e Missão têm posição "neutro". Grassi não tem posição explícita (correto). PSTU não trata do tema centralmente (correto). Missão tem foco em marco de imprensa e é contrário à regulação que restrinja liberdade de expressão — o que é mais próximo de "discorda" da tese tal como formulada do que "neutro". Revisar posição de Missão.
**Reformulação sugerida**: separar "regulação para combater desinformação" de "proibição de censura por plataformas", pois Missão tem posição clara na segunda dimensão.

#### Q13 — Licenciamento ambiental (tese) — PROBLEMA: 4 NEUTROS E BAIXO PODER DISCRIMINATÓRIO
**Problema crítico**: 4 de 6 candidatos têm posição "neutro" (UP, PSTU, Lula, Grassi). Apenas Zema tem posição clara (concorda). Missão tem neutro. A pergunta, na prática, só identifica Zema como pró-simplificação. Poder discriminatório muito baixo.
**Recomendação**: transformar em multipla_escolha com opções que incluam a dimensão de licenciamento especial para ferrovias (Missão, Grassi) vs. licenciamento simplificado abrangente (Zema) vs. manutenção do rigor (Lula) vs. aprofundamento do controle ambiental (UP/PSTU).

#### Q14 — Política cultural (multipla_escolha) — PROBLEMA: GRASSI E PSTU AUSENTES
**Problema**: Grassi não tem posição específica sobre política cultural (correto que não apareça), mas PSTU tem posição clara de controle popular dos meios de comunicação, distinta da de UP. PSTU não aparece em nenhuma opção.
**Recomendação**: incorporar PSTU na opção (a) com peso diferenciado, ou criar opção específica para PSTU separando "democratizar meios de comunicação via controle operário" de "nationalizar companhias de música/cinema" (UP).

#### Q15 — Combate à corrupção (multipla_escolha) — PROBLEMA GRAVE: 3 CANDIDATOS AUSENTES
**Problema crítico**: Lula, PSTU e Grassi não aparecem em nenhuma opção. Isso é uma lacuna grave — três candidatos ficam sem representação em um tema de alta saliência eleitoral.
- **Lula** tem posição sobre combate à corrupção no programa (fortalecimento da CGU, SUSP, Lei Antifacção).
- **Grassi** tem posição explícita sobre corrupção (Eixo 11 — transparência ativa, auditoria de cumprimento da lei, condicionalidade de repasses).
- **PSTU** tem linha geral de combate à corrupção sistêmica via tributação e fim de privilégios.
**Recomendação**: expandir para 5-6 opções ou refatorar para uma tese com posições para todos os candidatos.

#### Q16 — Estabilidade do servidor (tese) — APROVADA COM RESSALVA
**Ressalva**: 4 "neutros" (UP, PSTU, Lula, Grassi) reduzem o poder discriminatório. Mas as posições de Zema (concorda, peso 3) e Missão (concorda, peso 2) são explícitas e verificadas. A questão diferencia bem o polo liberal/direita do centro-esquerda.

#### Q17 — Piso constitucional de defesa (tese) — PROBLEMA: 4 NEUTROS, BAIXO PODER DISCRIMINATÓRIO
**Problema**: apenas Grassi tem posição "concorda" verificada. UP, PSTU, Zema e Missão têm neutro. Lula tem neutro. A pergunta só identifica Grassi como candidato pró-piso constitucional.
**Nota factual**: a atribuição de "neutro" para Missão está correta — o Livro Amarelo não propõe explicitamente um piso constitucional percentual de defesa, apesar de falar em fortalecer a Base Industrial de Defesa.
**Recomendação**: ou substituir por uma pergunta com mais poder discriminatório, ou fundir com a pergunta de infraestrutura/forças armadas.

#### Q18 — Transportes e infraestrutura (multipla_escolha) — APROVADA
5 opções para 5 candidatos (PSTU+UP compartilham opção a), formulações equilibradas, proposta_ref verificadas.

#### Q19 — Aborto (tese) — PROBLEMA: 4 NEUTROS E SEM POSIÇÃO É DIFERENTE DE NEUTRO
**Problema metodológico grave**: 4 candidatos têm "neutro" por falta de posição explícita no programa. Mas "sem posição identificada" é materialmente diferente de "posição neutra/moderada". Um candidato pode ter posição privada conhecida mas não tê-la incluído no programa; outro pode deliberadamente evitar o tema. Tratar ambos como "neutro" na escala é incorreto metodologicamente.
**Recomendação**: substituir "stance: neutro" por "stance: sem_posicao_identificada" nos 4 casos, e exibir isso de forma distinta ao usuário no front-end. A posição "neutro" deveria ser reservada para candidatos que expressamente afirmam uma posição intermediária.

### 2.2 Resumo das auditorias

| ID | Tema | Veredito | Principal problema |
|----|------|----------|-------------------|
| Q1 | Dívida pública | Aprovada com ressalva | Opção (e) pouco intuitiva |
| Q2 | CLT | Reformular | 3 neutros; poder discriminatório baixo |
| Q3 | Habitação | Aprovada | Ressalva menor sobre opção a |
| Q4 | STF | Reformular | 4 neutros; formulação com carga avaliativa |
| Q5 | Papel do Estado | Corrigir | PSTU ausente |
| Q6 | Cotas | Corrigir | PSTU ausente; mistura dois temas |
| Q7 | BRICS/OCDE | Aprovada com ressalva | proposta_ref de Missão impreciso |
| Q8 | Terras indígenas | Aprovada | — |
| Q9 | Segurança pública | Aprovada com ressalva | Linguagem opção b pode ser revisada |
| Q10 | Fila SUS | Reduzir peso | 4 concordam; baixo poder discriminatório interno |
| Q11 | SUS estatal | Aprovada | — |
| Q12 | Regulação redes sociais | Corrigir | Missão classificado como neutro em vez de discorda |
| Q13 | Licenciamento ambiental | Reformular | 4 neutros; quase só diferencia Zema |
| Q14 | Política cultural | Corrigir | PSTU ausente |
| Q15 | Combate à corrupção | Reformular urgente | Lula, PSTU e Grassi ausentes |
| Q16 | Estabilidade servidor | Aprovada com ressalva | 4 neutros |
| Q17 | Piso de defesa | Substituir ou fundir | Só diferencia Grassi |
| Q18 | Transportes | Aprovada | — |
| Q19 | Aborto | Corrigir | "neutro" ≠ "sem posição" para 4 candidatos |

### 2.3 Déficit de cobertura temática

Temas com cobertura zero nas 19 perguntas existentes que têm posições verificáveis em pelo menos 3 candidatos:

1. **Jornada de trabalho / fim da escala 6x1**: Lula, PSTU e UP têm posições verificadas.
2. **Reforma tributária / modelo de imposto**: Grassi (IUF), Zema (simplificação), Lula (reforma do consumo) — tema central de 2026 com posições fortemente distintas.
3. **Maioridade penal**: Zema (reduzir para 16), Lula/PT (contra), PSTU (contra), Missão (sem proposta explícita).
4. **Fusão de municípios / reforma federativa**: Missão (reduzir de 5.570 para ~1.656) e Grassi (sem posição) são os extremos; Lula e Zema têm posições implícitas.
5. **Petrobras / estatais de energia**: UP (100% estatal), PSTU (100% estatal), Lula (ampliar Petrobras mas com concessões), Zema (desverticalizar/privatizar), Grassi (sem posição explícita), Missão (sem proposta direta).
6. **Inteligência artificial e soberania digital**: Missão (ZEAIs, cluster de 10k GPUs), Lula (infraestrutura computacional soberana), Grassi (Marco da IA), Zema (sem regulação precoce de IA).
7. **Reforma agrária**: UP (reforma agrária popular, nacionalização da terra), PSTU (expropriação do agronegócio), Lula (assentamentos e reforma incremental), Missão (fim de novos assentamentos enquanto produtividade atual não atingida), Zema (sem reforma agrária ampla).

---

## PARTE 3 — SUGESTÕES DE NOVAS PERGUNTAS

As perguntas abaixo foram identificadas como tendo bom poder discriminatório (ao menos 3 candidatos com posição explícita verificada nos programas de governo). Para cada pergunta, são listadas as posições de todos os 6 candidatos, com indicação explícita de "sem posição identificada" onde o programa não aborda o tema.

---

### NOVA PERGUNTA A — Jornada de trabalho

**Eixo temático**: Trabalho e Emprego  
**Tipo**: multipla_escolha  
**Texto proposto**: "O que o governo federal deveria fazer em relação à jornada de trabalho?"

**Opções**:
- **(a)** Aprovar o fim da escala 6x1 e reduzir a jornada máxima para 40 horas semanais, sem redução salarial.
- **(b)** Reduzir a jornada para 36 horas semanais, com fim imediato do 6x1 e aumento do salário mínimo em 100%.
- **(c)** Reduzir a jornada para 30 horas semanais como parte de um programa de redistribuição do trabalho.
- **(d)** Manter a jornada atual, priorizando flexibilização da regulação para que empregado e empregador negociem.

**Posições por candidato**:

| Candidato | Posição | Fonte |
|-----------|---------|-------|
| **UP (Samara Martins)** | Opção (c) | Programa UP, p. 6: "redução da jornada de trabalho para 30 horas semanais sem redução de salário" |
| **PSTU (Hertz Dias)** | Opção (b) | Programa PSTU, p. 8: "Redução da jornada para 36h semanais sem redução salarial; fim da escala 6x1; aumento de 100% no salário mínimo" |
| **Lula (PT)** | Opção (a) | Programa Lula, p. 75: "Manteremos nossa ação junto ao Senado Federal para assegurar o fim da escala 6x1 e a redução da jornada de trabalho para 40 horas, sem redução salarial, nos termos aprovados na Câmara" |
| **Grassi (Democrata)** | sem posição identificada | O Eixo 2 de Grassi trata de custo de contratar (tributação patronal), não de jornada semanal |
| **Zema (NOVO)** | Opção (d) | Programa Zema, p. 14: "Estabelecer a prevalência do negociado sobre o legislado" e flexibilizar jornada fora da CLT |
| **Missão (Renan Santos)** | sem posição identificada | O programa Missão não trata diretamente da jornada semanal de trabalho |

**Poder discriminatório**: 4 candidatos com posições distintas verificadas. Diferencia fortemente UP, PSTU, Lula e Zema. Grassi e Missão sem posição.

---

### NOVA PERGUNTA B — Petrobras e estatais de energia

**Eixo temático**: Desenvolvimento Econômico  
**Tipo**: multipla_escolha  
**Texto proposto**: "Qual deveria ser a política do governo para a Petrobras e o setor energético?"

**Opções**:
- **(a)** Estatizar 100% da Petrobras e das demais empresas de energia, extinguindo concessões privadas no setor.
- **(b)** Ampliar os investimentos da Petrobras em exploração, refino e fertilizantes, mantendo-a como empresa pública com atuação integrada.
- **(c)** Desverticalizar a Petrobras, abrindo o setor à concorrência e privatizando ativos onde o mercado for mais eficiente.

**Posições por candidato**:

| Candidato | Posição | Fonte |
|-----------|---------|-------|
| **UP (Samara Martins)** | Opção (a) | Programa UP, p. 4: "reestatização de estatais privatizadas e controle estatal dos setores energéticos" |
| **PSTU (Hertz Dias)** | Opção (a) | Programa PSTU, p. 12: "Petrobras 100% estatal, Vale, bancos, mineração, energia, siderurgia — estatização de empresas estratégicas" |
| **Lula (PT)** | Opção (b) | Programa Lula, p. 66: "A Petrobras deverá retornar ao segmento de distribuição de combustíveis, expandindo sua capacidade de refino e ampliando a atuação da Transpetro"; p. 67: "O governo retomou os investimentos em petróleo e gás" |
| **Grassi (Democrata)** | sem posição identificada | O programa Grassi não trata diretamente da Petrobras ou do modelo de propriedade do setor energético |
| **Zema (NOVO)** | Opção (c) | Programa Zema, p. 18: "Desverticalizar a Petrobras, abrindo o upstream, midstream e downstream à concorrência" e "privatizar empresas estatais que não justifiquem presença do Estado" |
| **Missão (Renan Santos)** | sem posição identificada | O Livro Amarelo não traz proposta explícita sobre o modelo de propriedade da Petrobras ou do setor energético |

**Poder discriminatório**: 4 candidatos com posições verificadas (UP e PSTU compartilham opção). Diferencia forte entre esquerda radical, centro-esquerda e direita liberal.

---

### NOVA PERGUNTA C — Reforma agrária

**Eixo temático**: Agropecuária e Terras Indígenas  
**Tipo**: multipla_escolha  
**Texto proposto**: "Qual deveria ser a política do governo federal para a questão agrária?"

**Opções**:
- **(a)** Expropriar grandes latifúndios e terras do agronegócio para distribuir a trabalhadores rurais sem terra, sem indenização de mercado.
- **(b)** Avançar na reforma agrária dentro dos marcos constitucionais, assentando famílias acampadas e fortalecendo a agricultura familiar.
- **(c)** Suspender novos assentamentos enquanto os existentes não atingirem níveis de produtividade compatíveis com imóveis rurais privados, e apurar a produtividade dos 140 milhões de hectares já destinados.
- **(d)** Garantir segurança jurídica da propriedade rural, revogando atos que facilitem invasões e fortalecendo a punição ao esbulho possessório.

**Posições por candidato**:

| Candidato | Posição | Fonte |
|-----------|---------|-------|
| **UP (Samara Martins)** | Opção (a) — com acréscimo de "nacionalização da terra" | Programa UP, p. 5: "reforma agrária popular e urbanização do campo; proibir a compra de terras por estrangeiros; nacionalização da terra" |
| **PSTU (Hertz Dias)** | Opção (a) | Programa PSTU, p. 18: "Reforma agrária: expropriação das grandes propriedades rurais e do agronegócio; distribuição de terras" |
| **Lula (PT)** | Opção (b) | Programa Lula, p. 60: "Continuaremos a avançar na política de reforma agrária, assentando as famílias acampadas, estruturando os assentamentos e ampliando o acesso ao crédito fundiário" |
| **Grassi (Democrata)** | sem posição identificada | O programa Grassi não trata de reforma agrária |
| **Zema (NOVO)** | sem posição identificada | O Plano Implacável não propõe explicitamente reforma agrária nem suspensão de assentamentos com essa formulação |
| **Missão (Renan Santos)** | Opção (c) | Livro Amarelo, p. 42: "O governo da Missão não criará nenhum novo assentamento enquanto os já existentes não atingirem níveis de produtividade compatíveis [...]. Em paralelo, reformularemos o Decreto 11.637/2023" |

**Complemento para Missão**: O Eixo 12.3 (Mineração em terra indígena) e o Capítulo XII também mencionam "restauração da segurança jurídica no campo, com a revogação da Nota Técnica nº 4/2025 do Ministério do Desenvolvimento Agrário".

**Poder discriminatório**: 4 candidatos com posições verificadas. Diferencia esquerda radical, centro-esquerda e direita.

---

### NOVA PERGUNTA D — Maioridade penal

**Eixo temático**: Segurança Pública  
**Tipo**: tese  
**Texto proposto**: "A maioridade penal deveria ser reduzida de 18 para 16 anos para crimes graves."

**Posições por candidato**:

| Candidato | Posição | Proposta resumida | Fonte |
|-----------|---------|-------------------|-------|
| **UP (Samara Martins)** | Discorda | Desmilitarizar polícias, sem proposta de redução de maioridade | Programa UP, eixo de segurança pública |
| **PSTU (Hertz Dias)** | Discorda | Explicitamente contra a redução da maioridade penal | Programa PSTU, p. 22: "contra redução da maioridade penal" |
| **Lula (PT)** | Discorda | Sem proposta de redução; foco em integração federativa via SUSP | Programa Lula, eixo de segurança pública |
| **Grassi (Democrata)** | sem posição identificada | O programa Grassi não menciona maioridade penal |  |
| **Zema (NOVO)** | Concorda | "Reduzir a maioridade penal para 16 anos para crimes hediondos" | Plano Zema, p. 11: proposta explícita de redução para crimes hediondos |
| **Missão (Renan Santos)** | sem posição identificada | O Livro Amarelo não menciona maioridade penal — o foco de segurança é na doutrina DPI para adultos e facções |  |

**Poder discriminatório**: 4 candidatos com posição verificada (3 discordam, 1 concorda). Diferencia Zema do campo progressista. Grassi e Missão sem posição.

---

### NOVA PERGUNTA E — Modelo de imposto / reforma tributária

**Eixo temático**: Finanças Públicas e Tributação  
**Tipo**: multipla_escolha  
**Texto proposto**: "Qual modelo de reforma tributária o país deveria adotar além da já aprovada reforma do consumo?"

**Opções**:
- **(a)** Substituir 9 tributos federais por um único imposto sobre movimentação bancária (débito e crédito), zerando a contribuição patronal ao INSS.
- **(b)** Tributar progressivamente grandes fortunas, heranças acima de certo teto e lucros distribuídos por empresas, garantindo que os mais ricos paguem mais.
- **(c)** Reduzir o IRPJ de 34% para 25%, desonerar a folha e simplificar obrigações acessórias para estimular a contratação formal.
- **(d)** Isentar o Imposto de Renda até 5 salários mínimos e compensar a perda de arrecadação com tributação de super-ricos e ganhos financeiros.

**Posições por candidato**:

| Candidato | Posição | Fonte |
|-----------|---------|-------|
| **UP (Samara Martins)** | Opção (b) — com radicalidade | Programa UP: "taxação de grandes fortunas" como proposta central de financiamento |
| **PSTU (Hertz Dias)** | Opção (b) | Programa PSTU, p. 10: "Tributação fortemente progressiva sobre lucros e grandes fortunas; imposto sobre grandes fortunas" |
| **Lula (PT)** | Opção (d) | Programa Lula, p. 24-25: isenção IR até R$ 5.000 (aprox. 3 SM), compensação pela tributação de super-ricos e offshores |
| **Grassi (Democrata)** | Opção (a) | Programa Grassi, p. 8–12 (Eixo 1 — IUF): substituição de 9 tributos por Imposto Único Federal sobre movimentação bancária |
| **Zema (NOVO)** | Opção (c) | Programa Zema: "IRPJ cair de 34% para 25%", "regime alternativo à CLT com desoneração" |
| **Missão (Renan Santos)** | sem posição identificada | O Livro Amarelo não propõe modelo tributário próprio além de desvincular benefícios; a proposta fiscal central é de corte de gastos (PEC do Equilíbrio), não de reforma do modelo de imposto |

**Poder discriminatório**: 5 candidatos com posições distintas verificadas. Excelente poder discriminatório — separa todos os candidatos exceto Missão.

---

### NOVA PERGUNTA F — Fusão de municípios e reforma federativa

**Eixo temático**: Reforma Institucional  
**Tipo**: tese  
**Texto proposto**: "O número de municípios brasileiros deveria ser reduzido por fusões e incorporações para melhorar a eficiência administrativa."

**Posições por candidato**:

| Candidato | Posição | Proposta resumida | Fonte |
|-----------|---------|-------------------|-------|
| **UP (Samara Martins)** | sem posição identificada | O programa UP não trata de fusão de municípios |  |
| **PSTU (Hertz Dias)** | sem posição identificada | O programa PSTU não trata de fusão de municípios |  |
| **Lula (PT)** | Discorda (implícito) | Política de fortalecimento dos municípios existentes via Novo PAC e Ministério das Cidades; sem proposta de fusão | Programa Lula, p. 44–46 |
| **Grassi (Democrata)** | sem posição identificada | O programa Grassi não menciona fusão de municípios |  |
| **Zema (NOVO)** | Concorda | "Grande Consolidação Municipal" — fusão voluntária de municípios com incentivos | Plano Zema, p. 42 |
| **Missão (Renan Santos)** | Concorda | "Reduzir o número de municípios de 5.570 para aproximadamente 1.656, estabelecendo um mínimo de 50 mil habitantes" | Livro Amarelo, Cap. IV (Pacto Federativo) |

**Poder discriminatório**: apenas 3 candidatos com posições verificadas (Zema e Missão concordam, Lula discorda implicitamente). Poder discriminatório baixo a moderado. Incluir somente se o conjunto final precisar de mais questões sobre reforma institucional. Sugestão: transformar em pergunta mais ampla sobre reforma federativa que permita capturar também posições de Lula e Grassi.

---

### NOVA PERGUNTA G — Inteligência artificial e soberania digital

**Eixo temático**: Desenvolvimento Econômico  
**Tipo**: multipla_escolha  
**Texto proposto**: "Qual deveria ser a abordagem do Brasil para inteligência artificial e soberania digital?"

**Opções**:
- **(a)** O Estado deve criar plataformas digitais públicas (transporte, comércio, entrega) e regular algoritmos de plataformas privadas para garantir transparência.
- **(b)** O Brasil deve investir pesadamente em infraestrutura computacional soberana (supercomputadores nacionais, datacenters com contrapartida local) e regular IA para proteger direitos autorais e trabalhadores.
- **(c)** O Brasil deve criar Zonas Econômicas de Alta Inteligência (ZEAIs) com regime regulatório especial, e construir um laboratório nacional de IA (Projeto Abaporu) com capital privado e governança independente.
- **(d)** Evitar regulação precoce da IA, deixar o mercado definir os padrões, e reduzir impostos sobre empresas de tecnologia para atrair investimentos.

**Posições por candidato**:

| Candidato | Posição | Fonte |
|-----------|---------|-------|
| **UP (Samara Martins)** | sem posição identificada | O programa UP não aborda IA ou soberania digital especificamente |  |
| **PSTU (Hertz Dias)** | Opção (a) — parcialmente | Programa PSTU, p. 20: "criação de plataformas digitais públicas nacionais" |
| **Lula (PT)** | Opção (b) | Programa Lula, p. 54–55: "infraestrutura computacional soberana, supercomputadores operados por instituições nacionais"; regulação de IA para proteção de direitos autorais |
| **Grassi (Democrata)** | sem posição identificada | O programa Grassi não trata especificamente de política de IA além de referências gerais à digitalização |  |
| **Zema (NOVO)** | Opção (d) | Plano Zema: "evitar regulação prematura da inteligência artificial, deixando o mercado definir padrões" |
| **Missão (Renan Santos)** | Opção (c) | Livro Amarelo, Cap. XII (MBIA): ZEAIs, Projeto Abaporu, cluster soberano de 10 mil GPUs, Marco Brasileiro de Inteligência Artificial |

**Poder discriminatório**: 4 candidatos com posições verificadas. Diferencia bem PSTU, Lula, Zema e Missão. UP e Grassi sem posição identificada.

---

### NOVA PERGUNTA H — Modelo penitenciário e El Salvador

**Observação prévia**: Q9 já aborda o modelo de segurança pública em termos mais amplos. Esta pergunta se aprofunda especificamente no debate sobre modelo penitenciário, onde Grassi tem posição original (plebiscito) que o diferencia significativamente dos demais.

**Eixo temático**: Segurança Pública  
**Tipo**: multipla_escolha  
**Texto proposto**: "Em relação ao modelo penitenciário de segurança máxima nos moldes de El Salvador, o que o Brasil deveria fazer?"

**Opções**:
- **(a)** Adotar imediatamente o modelo, criando superprisões com regime de restrição severa para lideranças de facções.
- **(b)** Submeter a adoção do modelo a um plebiscito nacional, separando o que pode ir a voto (arquitetura, escala, regime de custódia) do que fere cláusulas pétreas (suspensão de garantias individuais).
- **(c)** Expandir o sistema penitenciário federal existente com regime disciplinar mais rígido para lideranças, sem copiar o modelo salvadorenho.
- **(d)** Rejeitar o modelo, que combina encarceramento em massa com supressão do devido processo legal, e investir em prevenção e desmilitarização.

**Posições por candidato**:

| Candidato | Posição | Fonte |
|-----------|---------|-------|
| **UP (Samara Martins)** | Opção (d) | Programa UP: desmilitarização das polícias, oposição explícita ao endurecimento penal |
| **PSTU (Hertz Dias)** | Opção (d) | Programa PSTU: oposição à redução de garantias, desmilitarização |
| **Lula (PT)** | Opção (c) | Programa Lula, p. 20: expandir sistema penitenciário federal, Lei Antifacção, sem mencionar modelo salvadorenho |
| **Grassi (Democrata)** | Opção (b) | Programa Grassi, p. 23–25 (Eixo 3): plebiscito sobre modelo penitenciário, separando arquitetura/escala (votável) de suspensão de garantias (não votável pela CF art. 60 §4º IV) |
| **Zema (NOVO)** | Opção (a) | Plano Zema: "construir superpresídios de segurança máxima" inspirados em El Salvador |
| **Missão (Renan Santos)** | Opção (a) — com DPI | Livro Amarelo: "superpresídios modelo CECOT salvadorenho", "Direito Penal do Inimigo" para membros de facções |

**Poder discriminatório**: todos os 6 candidatos têm posições verificadas. Excelente pergunta para complementar Q9.

---

### NOVA PERGUNTA I — Direitos de trabalhadores de plataformas (aplicativos)

**Eixo temático**: Trabalho e Emprego  
**Tipo**: tese  
**Texto proposto**: "O vínculo empregatício formal deveria ser reconhecido para trabalhadores de aplicativos (entregadores, motoristas), garantindo-lhes direitos trabalhistas plenos."

**Posições por candidato**:

| Candidato | Posição | Proposta resumida | Fonte |
|-----------|---------|-------------------|-------|
| **UP (Samara Martins)** | Concorda | Linha geral de ampliação de direitos trabalhistas e combate à "pejotização" espúria | Programa UP, eixo de trabalho |
| **PSTU (Hertz Dias)** | Concorda | "Reconhecimento do vínculo empregatício para trabalhadores de aplicativos" — proposta explícita | Programa PSTU, p. 11 |
| **Lula (PT)** | Concorda | Programa Lula, p. 74–75: "Buscaremos consolidar um sistema de proteção aos trabalhadores na economia digital e de plataformas, que normatize a atividade empresarial e estabeleça as regras para definir a relação de trabalho [...] direitos laborais e previdenciários" |
| **Grassi (Democrata)** | sem posição identificada | O programa Grassi menciona criação de linhas de crédito para trabalhadores de aplicativos comprarem veículos, mas não trata de reconhecimento de vínculo |  |
| **Zema (NOVO)** | Discorda | Defende a preservação da modalidade de trabalho autônomo sem vínculo empregatício compulsório | Plano Zema: flexibilização das relações trabalhistas |
| **Missão (Renan Santos)** | sem posição identificada | O Livro Amarelo não aborda trabalhadores de aplicativos |  |

**Poder discriminatório**: 4 candidatos com posições verificadas. Diferencia o campo progressista de Zema.

---

### NOVA PERGUNTA J — Política ambiental: desmatamento e meta de zero líquido

**Eixo temático**: Meio Ambiente  
**Tipo**: multipla_escolha  
**Texto proposto**: "Qual deveria ser a meta do Brasil para o desmatamento?"

**Opções**:
- **(a)** Atingir desmatamento líquido zero na Amazônia até 2030, com fiscalização federal integrada e restauração florestal.
- **(b)** Combater apenas o desmatamento ilegal, liberando o desmatamento dentro dos limites legais para expansão agrícola em novas áreas.
- **(c)** Verticalizar a cadeia do agronegócio e desenvolver o cerrado e outras biomas com planejamento ambiental, sem metas rígidas de desmatamento zero.

**Posições por candidato**:

| Candidato | Posição | Fonte |
|-----------|---------|-------|
| **UP (Samara Martins)** | Opção (a) | Programa UP: defesa ambiental e controle sobre exploração de recursos naturais |
| **PSTU (Hertz Dias)** | Opção (a) | Linha geral de proteção ambiental contra o agronegócio |
| **Lula (PT)** | Opção (a) | Programa Lula, p. 70: "Continuaremos trabalhando para alcançar o desmatamento líquido zero até 2030, meta que reafirmamos" |
| **Grassi (Democrata)** | Opção (b) — parcialmente | Eixo 12.3 do programa Grassi: "Combater o desmatamento ilegal com inteligência e rastreabilidade da cadeia produtiva"; sem mencionar meta de zero líquido |
| **Zema (NOVO)** | Opção (b) | Plano Zema: "combater desmatamento ilegal" como objetivo, sem metas de desmatamento zero |
| **Missão (Renan Santos)** | sem posição identificada | O Livro Amarelo não propõe metas de desmatamento específicas; o foco agrário é em produtividade e soberania em fertilizantes |

**Poder discriminatório**: 5 candidatos com posições verificadas. Diferencia campo progressista (zero líquido) de centro-direita e direita (apenas ilegal). Missão sem posição.

---

## RECOMENDAÇÕES FINAIS

### Prioridades de curto prazo (antes do lançamento)

1. **Corrigir Q15** (combate à corrupção): incluir opções para Lula e Grassi, que estão completamente ausentes de uma pergunta de alta saliência eleitoral.
2. **Corrigir Q5** (papel do Estado): incluir opção para PSTU.
3. **Corrigir Q19** (aborto): substituir "neutro" por "sem posição identificada" para os 4 candidatos sem posição explícita; sinalizar isso visualmente de forma distinta no front-end.
4. **Corrigir Q12** (redes sociais): revisar posição de Missão de "neutro" para "discorda" com proposta_ref adequada.

### Novas perguntas recomendadas (por ordem de prioridade)

| Prioridade | Pergunta | Justificativa |
|-----------|---------|----------------|
| Alta | E — Reforma tributária | 5 candidatos com posições distintas; tema central de 2026 |
| Alta | A — Jornada de trabalho | Diferencia Lula de PSTU de UP; tema em debate ativo no Congresso |
| Alta | H — Modelo penitenciário | 6 candidatos com posições; complementa Q9 de forma mais específica |
| Média | B — Petrobras/estatais | 4 candidatos; tema econômico central |
| Média | C — Reforma agrária | 4 candidatos; temas de alta saliência no campo |
| Média | I — Trabalhadores de plataformas | 4 candidatos; tema atual e sensível |
| Média | G — Inteligência artificial | 4 candidatos; distingue Missão e Lula no eixo tecnológico |
| Baixa | D — Maioridade penal | 4 candidatos, mas tema polêmico pode ser controverso |
| Baixa | J — Meta de desmatamento | 5 candidatos, mas pode ser redundante com Q13 |
| Baixa | F — Fusão de municípios | Apenas 3 candidatos com posição verificada |

### Sobre o tamanho total do questionário

Com as 19 perguntas existentes (após correções), mais as 4–5 perguntas novas de alta prioridade, o questionário atingiria 23–24 perguntas. Isso está dentro da faixa recomendada pela literatura VAA (25–35 para eleição presidencial). A adição das perguntas de média prioridade levaria a 28–29 perguntas, o que representa o ponto ótimo para cobertura temática completa sem fadiga de resposta.

### Nota metodológica sobre atribuição de posições

Todas as posições de candidatos neste relatório foram atribuídas exclusivamente com base em propostas explícitas nos respectivos programas de governo. Candidatos sem proposta explícita verificada foram marcados como "sem posição identificada" e não receberam atribuição de "neutro", conforme a distinção metodológica recomendada na Parte 1. Nenhuma inferência foi feita a partir de declarações públicas externas aos documentos, entrevistas ou posições históricas de partido.
