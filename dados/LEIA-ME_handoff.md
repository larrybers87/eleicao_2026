# Handoff — Análise Comparativa de Planos de Governo (2026)

Atualizado em 17/08/2026 (**Sessão I CONCLUÍDA** — remapeamento de
cobertura Cury/Caiado + conversão de 4 perguntas binárias para `tese` +
Monte Carlo re-rodado. A Opção C — front-end — também avançou bastante
desde a última atualização deste arquivo: scaffold completo, bug de
denominador em `multipla_escolha` corrigido no front-end, dados
sincronizados dos 6→12 candidatos, fotos de candidato/vice conectadas,
repositório reorganizado. Ver `README.md` na raiz do projeto para o
estado atual do site. Projeto de dados segue completo e validado.)

## ✅ Sessão I concluída — remapeamento de cobertura + perguntas binárias → tese

**Contexto:** revisão de cobertura de Cury, Barão, Caiado e Grassi — os 4
candidatos com pior % de perguntas respondidas relativo ao tamanho do
próprio plano de governo — feita em outra sessão (Claude via claude.ai,
sem acesso ao código do front-end) e concluída aqui.

**3 remapeamentos de cobertura aplicados** em `teses.json` (detalhe
completo em `monte_carlo_report.md`, seção "Sessão I"):
- q33 (Segurança Pública, tese): Cury ganhou posição real ("Programa
  Mulheres Vivas") — antes `sem_posicao`, sem base real, agora `concorda`
  peso 3.
- q18 opção b (Infraestrutura, multipla_escolha): Cury adicionado com
  peso 2 (alinhamento parcial).
- q13 opção a (Meio Ambiente, multipla_escolha): Caiado adicionado com
  peso 3 (Tema 16 do documento dele).
- **Barão confirmada como não precisando de remapeamento** — plano curto
  e sem metas numéricas por declaração do próprio documento; cobertura
  baixa (20%) é fiel ao material-fonte, não lacuna de curadoria.

**4 perguntas convertidas de `multipla_escolha` (2 opções) para `tese`**:
q6 (cotas raciais/sociais), q30 (meta de desmatamento zero), q31 (Novo
Ensino Médio/BNCC), q32 (financiamento de campanhas). Eram oposições
binárias limpas (concorda/discorda de uma proposição única) que, como
`multipla_escolha`, ficavam sem o recurso de peso "importante para mim"
(exclusivo de `tese`) e fora da faixa de 3-5 opções documentada em
`metodologia_pesos`. **q13 foi mantida como `multipla_escolha`** — as
duas opções são mecanismos diferentes pro mesmo objetivo (licenciamento
mais rápido), não um "a favor/contra" de proposição única; forçar em
tese distorceria o conteúdo. Verificado no código do front-end
(`scoring.ts`, `QuizScreen.tsx`, `fairness-audit.ts`) que a conversão é
100% segura — despacho por `q.tipo` genérico, sem nada hardcoded.

**Busca por material pra rebalancear eixos com só 1 pergunta** (Política
Externa, Defesa Nacional, Infraestrutura, Cultura, Combate à Corrupção,
Gestão Pública, Desenvolvimento Social/Habitação): descoberta principal —
o critério certo é *candidatos diferenciados por eixo*, não *perguntas
por eixo* (a maioria desses eixos de "1 pergunta" já diferencia 8-10 dos
12 candidatos via multipla_escolha com várias opções). Os eixos realmente
carentes são Cultura (4/12), Defesa Nacional (5/12), Gestão Pública
(6/12) e Educação (5/12). Busca dirigida nos três primeiros não achou
material que atendesse ao critério de n≥4-5 candidatos com posições
genuinamente divergentes (só consenso ou n=1) — **nenhuma pergunta nova
foi adicionada**, por decisão deliberada de não forçar dado sem base
real. Detalhe completo em `monte_carlo_report.md`.

**Resultado:** 35 perguntas (21 tese + 14 multipla_escolha, antes 17+18),
12 candidatos, 0 erros de integridade — validado com o script novo
`npm run validate-teses` (front-end, reimplementa em TS as checagens que
antes eram rodadas ad-hoc em Python). Monte Carlo de 40.000 simulações
re-rodado (`dados/monte_carlo.py` e `scripts/fairness-audit.ts`, os dois
lados ficam sincronizados): Cury subiu de 39,7%→40,9% (efeito do
remapeamento q33), Caiado de 40,1%→40,7% (efeito de q13), demais
candidatos oscilaram décimos — dentro do esperado pela reamostragem
aleatória nas 4 perguntas convertidas.

**Pendente para sessão futura (não bloqueador):** Cultura, Defesa
Nacional e Gestão Pública continuam com diferenciação fraca entre
candidatos (a busca desta sessão não encontrou material qualificado, mas
não foi exaustiva — não abriu todos os 736 registros do `build_data.py`
por tema, só os mais óbvios). Educação (5/12 candidatos apesar de 3
perguntas) não chegou a ser investigada. Se uma sessão futura quiser
insistir nesses eixos, o critério de corte já está estabelecido: só vale
adicionar pergunta nova com n≥4-5 candidatos com posições **divergentes**
entre si (consenso unânime não gera poder discriminatório, mesmo com
boa amostra).

## ✅ Sessão H concluída — revisão de perguntas esparsas + pergunta nova

**Revisão das 5 perguntas com mais `sem_posicao` (Opção B).** Busca por
palavra-chave em todo `build_data.py` (736 propostas) confirmou 2
omissões reais na curadoria de sessões anteriores:
- **q19 (aborto)**: Edmilson Costa (PCB) tem posição explícita
  ("legalizar o aborto com atendimento garantido na rede pública") que
  não tinha sido capturada — adicionado, `concorda`, peso 3.
- **q35 (drogas)**: Samara Martins (UP) também tem posição explícita
  ("substituir paradigma penal de guerra às drogas por paradigma de
  saúde pública") — adicionado, `concorda`, peso 2.

As outras 3 perguntas (q17 piso de defesa, q27 fusão de municípios, q29
CLT para app) foram confirmadas como genuinamente esparsas — busca
exaustiva no dataset não encontrou posições adicionais reais. Não são
lacunas de curadoria, são temas que a maioria dos 12 planos
efetivamente não aborda com essa especificidade. Mantidas como estão.

**Pergunta nova adicionada (Opção A), `q36`, eixo Trabalho e Emprego:**
"O Estado deveria proteger fortemente contra demissões, incluindo
restrições legais ao desligamento de trabalhadores em massa." Ancorada
em posições reais e bem discriminantes: Pimenta (PCO) concorda
fortemente (proibir demissões + ocupação de empresas, peso 3), Edmilson
Costa (PCB) concorda moderadamente (estabilidade após 5 anos via
Convenção 158 da OIT, peso 2), Zema e Bolsonaro discordam (flexibilização
CLT / prevalência do negociado sobre o legislado). Os demais 8
candidatos ficam `sem_posicao` porque genuinamente não tratam do tema —
não foi forçada nenhuma posição sem base real.

**Total agora: 35 perguntas, 12 candidatos, 0 erros de integridade.**

**Monte Carlo re-executado (40.000 simulações) após as mudanças:**
Bolsonaro 44,13% · Zema 42,33% · Edmilson Costa 42,27% · Renan Santos
41,59% · Samara Martins 41,01% · Lula 40,20% · Caiado 40,13% · Hertz Dias
39,84% · Cury 39,44% · Grassi 39,07% · Pimenta 37,12% · Barão 30,41%.
Pimenta subiu de 35,1% → 37,1% com a nova pergunta (ganho real, não
inflado). Barão ficou estável — não foi encontrada nenhuma posição real
adicional dela que se encaixasse em pergunta existente ou nova sem
forçar; seu documento de 16 propostas continua sendo, de fato, o mais
enxuto do dataset. Detalhe completo em `monte_carlo_report.md`.

## 🔜 Próximo passo — Opção C: front-end React

Único item pendente do plano original. Dados 100% prontos para consumo:
`teses.json` (35 perguntas, 12 candidatos, `metodologia_pesos` documentada
para o algoritmo de compatibilidade). Recomendo abrir chat novo para isso
— é o início de um projeto de front-end razoavelmente grande (scaffolding
React + Vite + TypeScript + Tailwind + Recharts, questionário interativo,
gráfico radar, ranking duplo com/sem peso de importância, identidade
visual já definida em sessões anteriores).

```
Estou continuando o projeto "bússola eleitoral 2026". Anexei teses.json
(pronto: 35 perguntas, 12 candidatos, 0 erros, Monte Carlo validado),
build_data.py, LEIA-ME_handoff.md e monte_carlo_report.md. A fase de
dados está encerrada. Nesta sessão quero começar o front-end: site React
+ Vite + TypeScript + Tailwind + Recharts, inspirado no Wahl-O-Mat e no
smartvote, consumindo teses.json conforme metodologia_pesos. Ver
histórico do projeto para identidade visual (cores #32388C, #009340,
#FDC901; fonte Plus Jakarta Sans) e especificação de UX já discutida em
sessões anteriores (questionário uma pergunta por vez, resultado com
radar por eixo, ranking duplo com/sem peso de "importante para mim").
```

**Arquivos a reanexar:** `teses.json`, `build_data.py`,
`LEIA-ME_handoff.md`, `monte_carlo_report.md` (todos em
`/mnt/user-data/outputs/` desta sessão).

---

## ✅ Sessão G concluída — revisão de cobertura Barão/Pimenta

Releitura linha a linha das 20 propostas de Pimenta (PCO) e das 16 de
Barão (DC) contra as 34 perguntas de `teses.json`. Resultado: a
cobertura da Sessão F já estava majoritariamente correta — só 3 ajustes
tinham base real nos dados (q20: Pimenta realinhado de 30h para 36h,
mais próximo do seu 35h real; q25: peso do Pimenta subiu de 2 para 3,
proposta central não fraca; q22: Barão adicionada à opção de expansão
do sistema penitenciário federal sem copiar modelo salvadorenho).
Nenhuma outra posição real foi encontrada não capturada — os documentos
desses dois candidatos genuinamente não tratam da maioria dos 34 temas
(são os dois planos mais curtos do dataset: 16 e 20 propostas).

**Resultado final Monte Carlo (40.000 simulações, pós-correção):**
Bolsonaro 43,96% · Zema 42,09% · Renan Santos 41,62% · Edmilson Costa
40,94% · Samara Martins 40,49% · Lula 40,26% · Caiado 40,11% · Hertz Dias
39,83% · Cury 39,48% · Grassi 39,10% · Pimenta 35,12% · Barão 30,42%.
Variação de décimos frente ao resultado da Sessão F — confirma que a
posição de Pimenta e Barão na cauda inferior é genuína (documentos mais
curtos), não um artefato de modelagem. Detalhe completo em
`monte_carlo_report.md`.

---

**1. `analise_planos_governo.md` reescrito do zero.** A versão anterior
(chat de 14/08) tinha só 6 candidatos e 287 propostas — desatualizada
demais para reaproveitar como conteúdo. O esqueleto estrutural foi
mantido (metodologia → panorama geral → comparação por eixo → comparação
por espectro → destaques 🔴/🟣 → comparações internacionais). Cobre os 12
candidatos com dados de `build_data.py` (736 propostas). Os 60 rótulos de
eixo originais foram agrupados em 18 macro-eixos para permitir comparação
cruzada — o mapeamento eixo→macro-eixo está em `eixo_map.py` (recriar se
precisar, script simples de dicionário, não crítico salvar).

**2. `teses.json` expandido de 6 para os 12 candidatos.** O arquivo
enviado pelo usuário tinha 34 perguntas mas só posições de up, pstu,
lula, grassi, zema e missao. Foram adicionadas posições de caiado,
bolsonaro, cury, pcb (Edmilson Costa), pco (Rui Costa Pimenta) e dc
(Clariana Barão) em todas as 34 perguntas — como `sem_posicao` quando o
documento do candidato genuinamente não trata do tema (não inventar
posição), e com stance/peso quando há proposta real em `build_data.py`.
Também foram criadas 2 novas opções de múltipla escolha (q1-f e q9-g)
para capturar posições de Caiado que não cabiam bem nas opções
existentes. Validação de integridade: 0 erros (todo candidato tem entrada
em toda pergunta tese; nenhum peso fora de 1-3; nenhum id de opção
duplicado).

**3. Monte Carlo de fairness rodado (40.000 simulações, seed=42),
`monte_carlo.py` e `monte_carlo_report.md` salvos em outputs.** Um novo
bug de denominador foi encontrado e corrigido durante a auditoria (ver
detalhes completos em `monte_carlo_report.md`): perguntas
`multipla_escolha` usavam o peso máximo *global* da pergunta como
denominador para todo candidato participante, em vez do próprio peso
máximo do candidato — isso penalizava candidatos com alinhamento fraco
(peso 1) mesmo estando corretamente listados. Correção: usar
`max(pesos do próprio candidato nessa pergunta)` como denominador
individual. Efeito: Augusto Cury saiu de 22% → 39,5% de compatibilidade
média, alinhando-se ao patamar dos demais candidatos institucionais.

**Resultado final (compatibilidade média sob resposta aleatória):**
Bolsonaro 43,96% · Zema 42,09% · Renan Santos 41,62% · Edmilson Costa
40,94% · Samara Martins 40,49% · Lula 40,26% · Caiado 40,11% · Hertz Dias
39,83% · Cury 39,48% · Grassi 39,10% · Pimenta 35,44% · Barão 31,36%.

**Achado que fica pendente para a próxima sessão (não é bug, é cobertura
real de conteúdo):** Barão (DC) e Pimenta (PCO) ficam na cauda inferior
não por viés algorítmico, mas porque são os dois planos mais curtos do
dataset (16 e 20 propostas, respectivamente) e por isso participam de
menos das 34 perguntas curadas (Barão: 6/34 após correções desta sessão;
Pimenta: 12/34). Uma correção de verdade exige curadoria de conteúdo —
voltar ao `build_data.py` desses dois candidatos e mapear mais das
propostas já catalogadas para perguntas novas ou existentes. Ver seção
"Recomendação para próxima sessão" em `monte_carlo_report.md` para uma
lista específica de perguntas candidatas a revisão (q19, q17, q27, q29,
q35 — as com mais `sem_posicao` simultâneos).


## ✅ Sessão E CONCLUÍDA — releitura dos 5 candidatos menores (5/5)

**Resultado final**: `build_data.py` passou de 693 → **736 propostas**
(todos os 12 candidatos). 0 erros de integridade, 0 duplicatas, xlsx
regenerado e validado com `recalc.py` (0 erros).

**Augusto Cury (AVANTE) — concluído nesta sub-sessão final**: 37 → 43
propostas (+6). Documento estruturado em 20 "Teses" numeradas (a
numeração pula do 17 para o 19 no original — não é erro de extração) mais
18 "Projetos" temáticos nomeados. Dois capítulos inteiros estavam sem
nenhuma proposta catalogada: **Projeto 10 (Brasil Exportador)** — 5 Zonas
Francas de Exportação regionais + governança ZONE — e a maior parte do
**Projeto 18 (FATO)**, que só tinha uma menção breve via Tese 7; o
capítulo dedicado revelou dois itens juridicamente relevantes não
capturados: a criação da FOCO, força municipal de ~5% do funcionalismo
com atribuições que extrapolam o que o art. 144 §8º CF autoriza para
guardas municipais (🟡, tensiona jurisprudência do STF sobre o papel
constitucional das guardas municipais), e uso de reconhecimento facial em
tempo real integrado a rede nacional (🟡, tema de LGPD e controvérsia
internacional — comparado ao AI Act europeu, que proíbe a modalidade em
tempo real). Também adicionados: prevenção à automutilação/suicídio
(Tese 6, 🟢, já ancorado na Lei 13.819/2019), transparência salarial de
gênero (Tese 12, 🟢, já lei vigente — Lei 14.611/2023) e regulação de
conteúdo nocivo sobre padrões de beleza para adolescentes (Tese 12, 🟡,
tensiona vedação à censura prévia do art. 5º IX CF, comparado ao Digital
Services Act europeu). Nenhum 🔴 novo neste candidato — mesmo padrão
observado nos outros dois candidatos desta sub-sessão final.

**Concluídos nas sub-sessões anteriores desta mesma Sessão E**:
- **Renan Santos (Missão)**: 32 → 54 propostas (+22). Documento é um
  "resumo condensado" do Livro Amarelo integral (>500 páginas) — reúne
  apenas as seções de abertura de cada um dos 14 capítulos (problema +
  principais propostas), o que explica por que o nível de detalhe varia
  entre capítulos (alguns têm listas numeradas extensas, outros só prosa).
  Lacunas mais relevantes encontradas: Segurança Pública (Cap. II) tinha
  só 4 dos ~9 mecanismos do "Prendeu, Matou" catalogados — faltavam
  inversão do ônus da prova no confisco (🔴, viola presunção de inocência,
  art. 5º LVII CF), federalização compulsória de casos (🔴, extrapola o
  IDC do art. 109 §5º CF) e intervenção federal ampla com GLO "força
  pesada" (🟡, tensiona ADPF 635); Infraestrutura (Cap. VI) estava quase
  vazio (só 1 item genérico) e tinha o capítulo inteiro de metas
  ferroviárias/portuárias/energéticas por catalogar; Política Externa
  (Cap. XIII) tinha só 2 de 13 propostas numeradas do capítulo
  catalogadas. Também flagrado 🔴 o "Marco Gerencial Nacional" do Cap. IV
  (Tutela Gerencial com dupla assinatura de Comissário federal sobre
  gastos municipais + nova causa de cassação por "improbidade gerencial")
  por atropelar a autonomia municipal (art. 18/29 CF, cláusula pétrea
  federativa).
- **Wilson Grassi (Democrata)**: 23 → 38 propostas (+15). Documento com a
  estrutura mais limpa e "auditável" do projeto até agora: 14 eixos
  numerados no sumário, cada um fechado com quadro padronizado de
  INSTRUMENTO/COMO MEDIR/PRAZO — o autor é explícito sobre o que é lei já
  vigente vs. proposta nova, o que facilitou a auditoria. O Eixo 2
  (Trabalho, emprego e renda) estava **inteiramente ausente** da
  catalogação original apesar de ter conteúdo colorável (deferimento
  tácito com responsabilização de servidor, revisão do "degrau
  tributário" do MEI). Pilares 2 e 3 do Eixo 3 (asfixia financeira do
  crime e fechamento de fronteiras/portos) também faltavam por completo,
  apesar do Pilar 1 (RDD) e o plebiscito já estarem bem catalogados.
  Nenhum 🔴 novo neste candidato — o documento já é desenhado para evitar
  pontos de inconstitucionalidade óbvia (o próprio autor separa
  explicitamente, no Eixo 3, o que "pode ir a plebiscito" do que é
  cláusula pétrea intocável, art. 60 §4º CF).

**Concluídos anteriormente nesta sessão**:
- **Edmilson Costa (PCB)**: 29 → 37 propostas (+8). Documento tem DUAS
  numerações independentes de seção que não devem ser confundidas: um
  resumo introdutório de "5 grandes transformações" (seções 1-4: Na
  Política / Na Economia / Área Social / Serviços Públicos e Meio
  Ambiente) e uma lista detalhada separada de 21 seções numeradas
  "N – Título" (que cobre Saúde=5, Educação=6, Cultura=7, Transporte=8,
  Meio Ambiente=9, PcD=12, Segurança=13, Judiciário=14, Comunicação=15,
  Defesa=19, Memória/Verdade=20, Solidariedade Internacional=21, etc.).
  As seções detalhadas 2 (fome/emprego), 7 (cultura), 12 (PcD), 15
  (socialização dos meios de comunicação), 16 (reforma tributária), 17
  (previdência/assistência) e 18 (Petrobrás) estavam faltando por completo.
  Destaque: 🔴 monopólio estatal de telecomunicações/mídia (seção 15) —
  viola art. 220, §5º, CF, que veda monopólio ou oligopólio de
  comunicação social tanto privado quanto estatal.
- **Hertz Dias (PSTU)**: 27 → 46 propostas (+19). Documento estruturado em
  seções com cabeçalhos em CAIXA ALTA sem numeração; a lista já catalogada
  cobria os grandes blocos temáticos (estatização, financiamento,
  trabalho, serviços públicos, segurança, terra, meio ambiente, soberania
  digital), mas faltavam quase por completo os blocos de "combate às
  opressões" (Negros, Mulheres, LGBTQIAPN+, Povos Indígenas, Imigrantes,
  Pessoas com Deficiência — páginas 20-26) e itens dispersos dentro de
  blocos já parcialmente catalogados (Aposentadoria, itens novos de
  Segurança Pública como câmeras corporais e responsabilização de
  bancos/fintechs por fraude, limitação de dividendos, expropriação do
  ouro para reservas cambiais, correção da tabela do IR). Destaque: 🔴
  expropriação sem indenização da produção nacional de ouro — fora das
  hipóteses do art. 243 CF (trabalho escravo), exigiria PEC (viola art.
  5º, XXII e XXIV, CF).

Com a conclusão do Cury, **todos os 12 candidatos estão re-auditados**
pelo método "auditoria por subtítulo". Não há mais candidato pendente de
releitura completa.

## ✅ Sessão D concluída — releitura completa do Bolsonaro (PL)

**Resultado**: 42 → **80 propostas** do Bolsonaro (+38 novas), 0 erros de
integridade, 0 duplicatas. `build_data.py`: **666 propostas totais** (todos
os 12 candidatos). xlsx regenerado e validado.

**Estrutura do documento**: 2.603 linhas, formato bundle (zip). O documento
usa uma estrutura diferente dos três padrões vistos antes (caixa alta/Zema,
índice numerado/Lula, "TEMA N ·"/Caiado): 9 macro-capítulos com nomes de
slogan de campanha ("BRASIL SEM MEDO", "BRASIL POR ELAS", "BRASIL SEM FILA",
"BRASIL MAIS BARATO", "BRASIL QUE PREPARA", "BRASIL QUE PROSPERA", "BRASIL
QUE CRESCE", "BRASIL QUE CUMPRE A CONSTITUIÇÃO", "BRASIL QUE NÃO VOLTA
ATRÁS"), cada um com subtítulos em negrito não padronizados (frases de
efeito, não caixa alta). A ferramenta mais útil aqui não foi grep de
cabeçalhos, mas o **ÍNDICE TEMÁTICO** do início do documento (linhas
107-386): uma lista alfabética de ~200 itens de proposta organizados por 20
temas, cada um com página de referência — funcionou como checklist mais
confiável que os cabeçalhos do corpo do texto. **Lição para o próximo
documento com estrutura desconhecida**: verificar primeiro se existe um
índice temático/remissivo no início — quando existe, é o melhor ponto de
partida para auditoria de cobertura.

**Distribuição de cor final (80 propostas)**: 🟢 36 · 🟡 39 · 🔴 4 · 🟣 1.
As 38 propostas novas foram majoritariamente 🟢 e 🟡 — nenhum 🔴 novo (os 4
vermelhos já existiam na catalogação original: maioridade penal, castração
química, fim da progressão de regime para hediondos, pena quadruplicada
para roubo de celular). Isso é consistente com o padrão observado nas
releituras anteriores: os pontos mais graves tendem a já estar capturados
na primeira passada; a releitura completa revela sobretudo lacunas de
conteúdo técnico/administrativo (🟢) e temas legitimamente contestados ou
vagos (🟡).

**Destaques 🟡 de maior relevância desta sessão**:
- Proteção a trabalhadores de aplicativo sem intermediação sindical
  (crítica à "República Sindical") — tema ideológico, prós e contras
  apresentados (flexibilidade de renda vs. enfraquecimento de barganha
  coletiva); comparação com a diretiva europeia de 2024 sobre presunção de
  vínculo algorítmico vs. a Prop 22 da Califórnia.
- Titulação de imóveis rurais com promessa de segurança "irreversível e sem
  margem para relativizações" do direito de propriedade — tecnicamente
  impreciso, pois a CF prevê desapropriação por interesse social para
  reforma agrária (art. 184) como limite ao direito de propriedade; nenhum
  plano de governo pode tornar a propriedade "irreversível" sem PEC.
- Hidrovia do Tapajós e Ferrogrão — ambos historicamente judicializados
  (Ferrogrão tem ADI 6808 no STF sobre redução de área do Parque Nacional
  do Jamanxim; Tapajós tem múltiplas ações do MPF por ausência de consulta
  prévia a povos indígenas, exigida pela Convenção 169 da OIT).
- Eliminação de superposições entre Ibama, Funai e ICMBio — tensiona
  proteção de terras indígenas vs. eficiência administrativa.
- Estratégia de minerais críticos com meta de "agregar valor" doméstico —
  tecnicamente vago diante da concentração global de refino na China
  (~85-90%, dado IEA).
- Redução da CDE (conta de luz) — tema técnico contestado (pode pressionar
  competitividade de fontes renováveis incentivadas).
- Rastreabilidade de emendas parlamentares vinculada ao PPA — tema de
  disputa institucional Executivo-Legislativo, à luz das ADIs 7688 e
  correlatas já julgadas pelo STF sobre emendas Pix/comissão.

**Comparações internacionais pesquisadas nesta sessão**: diretiva europeia
de trabalho por plataforma (2024) vs. Prop 22 da Califórnia; Convenção 169
da OIT e caso Saramaka vs. Suriname (Corte IDH) sobre consulta prévia
indígena; Uruguai (Sistema Nacional de Cuidados, 2015) e Japão (Kaigo
Hoken) para rede de cuidados; NHS DeepMind/Streams e Clalit Health
Services (Israel) para IA preditiva em saúde; No Child Left Behind (EUA) e
Pupil Premium (Reino Unido) para financiamento educacional por resultado;
Critical Raw Materials Act (UE) e Inflation Reduction Act (EUA) para
minerais críticos; Costa Rica e Colômbia para trajetória de adesão à OCDE;
EUDR (Regulamento de Desmatamento da UE) para rastreabilidade de cadeias
agropecuárias; ADIs 7688 e correlatas (STF, 2024) sobre emendas
parlamentares.

**Arquivo fonte**: `22_FlavioBolsonaro_PL.pdf` (formato bundle/zip,
extraído com `extract_bundle.py`).

## ✅ Sessão C (parte 2) concluída — releitura completa do Caiado (PSD)

**Resultado**: 39 → **64 propostas** do Caiado (+25 novas), 0 erros de
integridade, 0 duplicatas. `build_data.py`: **628 propostas totais** (todos
os 12 candidatos). xlsx regenerado e validado.

**Método usado**: mesma auditoria por subtítulo — o documento do Caiado é o
maior do projeto (4.151 linhas) mas tem a estrutura mais limpa encontrada até
agora: 26 seções numeradas "TEMA N · TÍTULO" com cabeçalho idêntico repetido
no corpo do texto (`grep -n "^TEMA [0-9]"` localizou as 26 seções de forma
direta, sem ambiguidade). Cada seção foi lida integralmente via `sed`/`view`
e comparada contra as localizações já catalogadas.

**Distribuição de cor das 25 propostas novas**: majoritariamente 🟢 (12) e 🟡
(11), com **um destaque 🔴** e um padrão de tensão interna identificado:
- 🔴 **Reincidência qualificada com execução imediata da pena durante o
  julgamento do recurso em segunda instância** (Tema 6): o STF já pacificou
  esse ponto em controle concentrado nas ADCs 43/44/54 (concluído em
  07/11/2019) — execução da pena antes do trânsito em julgado viola a
  presunção de inocência (art. 5º, LVII, CF), cláusula pétrea. Lei ordinária
  não pode reverter esse precedente vinculante.
- Tensão interna notável entre Tema 6 (Segurança) e Tema 25 (Saúde): a
  segurança pública trata o tráfico de drogas como equiparável a terrorismo
  doméstico (linha punitivista), enquanto a saúde adota estratégias de
  **redução de danos** no cuidado a usuários — documentado como 🟡 com nota
  sobre a contradição, já que as duas lógicas não são per se incompatíveis
  mas o plano não articula a convivência entre elas.
- Outros 🟡 relevantes: novo tipo penal para uso da advocacia na transmissão
  de ordens do crime organizado (tensiona inviolabilidade da advocacia, art.
  133 CF); inversão do ônus da prova patrimonial para enriquecimento
  incompatível de membros de organização criminosa; marco legal de IA
  "leve" baseado em uso/dano/risco (contraste com o AI Act europeu);
  edição genética em melhoramento agropecuário; uso de obras protegidas por
  direitos autorais em sistemas de IA; remoção de barreiras regulatórias
  para fundos de pensão investirem diretamente em infraestrutura.

**Destaques de comparação internacional pesquisados nesta sessão**: STF ADCs
43/44/54 (presunção de inocência); Espanha — sistema VioGén (maior sistema de
avaliação de risco de violência de gênero do mundo); Itália — regime 41-bis
(restrição de comunicação advogado-cliente para chefias de máfia) e "misure
di prevenzione patrimoniali" antimáfia; Colômbia — extinción de dominio;
Europol vs. proposta de SULPOL; sistema Prüm da UE (dados biométricos/DNA);
UE Critical Raw Materials Act vs. EUA Critical Minerals Strategy; OECD Due
Diligence Guidance / Dodd-Frank §1502 (minerais de conflito); Protocolo de
Nagoya (repartição de benefícios genéticos); Islândia — certificação
obrigatória de igualdade salarial; NHS/NICE (Reino Unido) e AIFA (Itália) —
terapias avançadas e managed entry agreements; Portugal — descriminalização
de drogas (2001); Quênia/Índia — seguro rural paramétrico; Canadá — fundos
de pensão ("Maple Eight") investindo diretamente em infraestrutura; Estônia
/ UE — princípio do "não repetir" (once-only principle).

**Novo eixo criado**: "Mineração" (não existia antes; usado para as 2 novas
propostas do Tema 17 — Estratégia Nacional de Minerais Críticos e
rastreabilidade de ouro/cadeia de custódia).

## ✅ Sessão C (parte 1) concluída — releitura completa do Lula (PT e coligação)

**Resultado**: 33 → **78 propostas** do Lula (+45 novas), 0 erros de
integridade, 0 duplicatas. `build_data.py`: **3.717 linhas / 603 propostas
totais** (todos os 12 candidatos). xlsx regenerado e validado.

**Método usado**: mesma auditoria por subtítulo da Sessão B (Zema), adaptada
— o documento do Lula não usa cabeçalhos em caixa alta consistentes no
corpo do texto (só no rodapé repetido "PROGRAMA DE GOVERNO"), então a
lista de seções foi extraída do índice (13 eixos numerados) e localizada
no corpo via grep de `^[0-9]{1,2}\. [A-Z...]`. Cada uma das 13 seções
(perfil médio de ~140 linhas) foi lida integralmente via `view` e
comparada contra as localizações já catalogadas.

**Distribuição de cor das 45 propostas novas**: 🟢 (maioria — políticas já
em lei ou programas de continuidade sem controvérsia jurídica) e 🟡
(temas legitimamente contestados ou vagos: negociação coletiva no setor
público, política migratória, regulamentação de streaming/VOD, exigência
de conteúdo local para datacenters, mandato de mistura de biocombustíveis,
Imposto Seletivo sobre alimentos, reforma agrária). **Nenhum 🔴 ou 🟣
nesta releitura** — natural para um programa de governo de continuidade
de mandato, fortemente ancorado em leis e programas já vigentes (ao
contrário do Zema, que tinha propostas mais disruptivas/inconstitucionais).

**Destaques de comparação internacional pesquisados nesta sessão**: TFFF
(Fundo Florestas Tropicais para Sempre, lançado na COP30 em 06/11/2025 —
mecanismo inédito, sem precedente direto, meta de US$125bi, US$6,7bi já
comprometidos); SBCE vs. EU ETS e mercado de carbono chinês; Imposto
Seletivo sobre alimentos vs. México/Chile/Reino Unido; exigência de
conteúdo local em datacenters vs. leis de localização de dados da
Índia/China; Programa Conhecimento Brasil vs. Thousand Talents (China) e
Make Our Planet Great Again (França); câmeras corporais vs. EUA/Reino
Unido; Universidade Indígena vs. Bolívia/México.

## ✅ Sessão B concluída — releitura completa do Zema (NOVO)

**Resultado final**: 122 → **199 propostas** do Zema (+77 novas), 0 erros de
integridade, 0 duplicatas. `build_data.py`: **558 linhas totais** (todos os
12 candidatos). xlsx regenerado e validado.

**Método usado**: auditoria por subtítulo — todos os cabeçalhos em caixa
alta do PDF extraído (grep) comparados um a um contra as localizações já
catalogadas, seção por seção, em vez de amostragem. Esse método revelou:

1. **Duas seções inteiras do sumário nunca haviam sido catalogadas**:
   MINAS E ENERGIA e ESPORTE (0 propostas antes desta sessão).
2. **Todas as demais 18 seções do documento tinham lacunas parciais**
   — em média 3 a 7 propostas por seção não capturadas na catalogação
   original (2018-2019 vs texto atual pós-reexportação de 16/08).
3. **Um erro cometido e corrigido nesta própria sessão**: ao catalogar
   Minas e Energia, 3 propostas foram duplicadas porque já existiam sob o
   Eixo "Infraestrutura" (catalogação original antiga usava esse eixo para
   parte do conteúdo de energia). Corrigido via remoção das duplicatas e
   enriquecimento da análise original com a comparação internacional
   (Noruega/Gassco) que havia sido pesquisada para a versão duplicada.
   **Lição para próximas sessões de releitura**: sempre checar por
   Localização E por conteúdo textual similar antes de assumir que uma
   seção está 100% ausente — o Eixo usado na catalogação original pode não
   corresponder ao nome da seção do PDF.

**Verificação numérica de edição pontual** (script Python automatizado,
não amostragem manual) rodada sobre as 55 propostas com valores/
percentuais/prazos das 122 originais: **nenhuma divergência real
encontrada** — as 3 "divergências" que o script apontou eram números da
própria análise jurídica do Claude (art. 101 CF, estimativa fiscal,
comparação OCDE), não do texto do plano. **Conclusão: não há indício de
edição pontual de números no texto do Zema entre a catalogação original e
a versão pós-reexportação de 16/08.**

**Distribuição de cor das 77 propostas novas**: majoritariamente 🟢 e 🟡
(a maior parte das lacunas eram propostas técnicas bem formuladas ou com
vaguidão/tema contestado), com destaques 🔴: eliminar o monopólio
constitucional dos estados na distribuição de gás natural (art. 25, §2º,
CF — exigiria Emenda Constitucional, não lei ordinária). Um destaque 🟣:
"assegurar indicações técnicas ao PGR/STF" é compromisso político não
institucionalizável via mecanismo jurídico exigível de terceiros.

## Técnica de auditoria por subtítulo — recomendada para as próximas releituras

A técnica que funcionou nesta sessão (e deve ser repetida para Caiado,
Bolsonaro e os 5 menores — já foi usada com sucesso no Lula na Sessão C):

```bash
grep -n "^[A-ZÀÁÂÃÉÊÍÓÔÕÚÇ][A-ZÀÁÂÃÉÊÍÓÔÕÚÇ /,()0-9-]\{6,\}$" extracted/ARQUIVO.txt | grep -v "PLANO\|PÁGINA\|====="
```

Isso lista todos os cabeçalhos em caixa alta (títulos de seção e
subseção) do documento. Depois, para cada seção, comparar a lista de
localizações já catalogadas (`Localizacao` no build_data.py, filtrado por
candidato) contra o texto completo da seção, lido integralmente via
`view`. Muito mais confiável do que amostragem por palavra-chave, que só
detecta remoção total de um tópico, não a ausência de propostas
individuais dentro de uma seção parcialmente coberta.

## Handoff anterior (16/08/2026, sessão de mesclagem do programa longo da UP)
após: descoberta de reexportação dos PDFs pelo Larry + inclusão de 2
candidatos novos (PCO, DC) + mesclagem do programa partidário longo da
UP/Samara Martins. **12 candidatos válidos no total** (13 registrados na
Justiça Eleitoral, menos Pablo Marçal/PRTB, que não divulgou plano de
governo).

Continua a mesma lógica de sempre: nunca reconstruir do zero, sempre
`cat >> build_data.py` (append).

## ✅ xlsx regenerado nesta sessão

Larry subiu o `make_xlsx.py` que faltava. O xlsx foi regenerado com os 481
registros e validado: 0 erros de campo obrigatório vazio, 0 cores
inválidas, aba "Resumo por Eixo" com 169 combinações eixo×candidato.

## Estado atual

- **build_data.py** — **481 propostas, 12 candidatos** (448 anteriores +
  33 novas da mesclagem do programa longo da UP nesta sessão).
- **make_xlsx.py** — gera `analise_planos_governo.xlsx` a partir de
  `build_data.py`. Recuperado e salvo em outputs nesta sessão.
- **analise_planos_governo.xlsx** — **regenerado nesta sessão com os 481
  registros**, validado sem erros de integridade.
- **analise_planos_governo.md** — ainda reflete só até o PCB (7 candidatos),
  pendente reescrita.
- **teses.json** — ainda não iniciado com os dados dos 12 candidatos.

## Mesclagem do programa longo da UP (concluída nesta sessão)

O documento `80_SamaraMartins1_80.pdf` ("PROGRAMA DA UNIDADE POPULAR PELO
SOCIALISMO", 3.901 linhas extraídas, 67 páginas, cita Marx/Engels, dados do
PNUD 2025 e do Relatório de Desigualdade Mundial 2026) foi lido na íntegra
e comparado às 28 propostas já catalogadas a partir do flyer curto (que
permanecem intactas, sem nenhuma edição). Foram identificadas e catalogadas
**33 propostas novas**, concretas e "coloráveis", que vão além do que o
flyer já resumia — cobrindo eixos inteiros que o flyer não tocava
(comunicação/estatização de mídia, eleição direta de juízes, controle de
capitais, nacionalização ampla de Petrobras/Vale/Eletrobras, aborto,
maioridade penal, marco temporal indígena, guerra às drogas, política
externa sobre Israel/Venezuela/Cuba, entre outros).

Distribuição de cor das 33 novas linhas: 12 🟡, 10 🟢, 9 🔴, 2 🟣. Dois
destaques 🔴: eleição direta para toda a magistratura incluindo o STF
(comparação: reforma judicial mexicana de 2024/2025, único caso
correspondente no mundo) e estatização de TV/rádio (comparação: Venezuela/
RCTV 2007, Hungria pós-2010). Um destaque 🟣: proposta de "romper tratados"
com a OTAN, que tecnicamente não existem para o Brasil romper — imprecisão
técnica sinalizada na análise.

Validação de integridade rodada sobre o arquivo mesclado (481 linhas):
0 erros de campo obrigatório vazio, 0 cores inválidas, 61 localizações
únicas dentro do bloco UP (sem duplicação com as 28 antigas). O campo
Comparação vazio em 271/448 linhas antigas é padrão pré-existente do
projeto (regra "quando fizer sentido", nem toda proposta tem comparação
relevante) — as 33 novas linhas têm 100% de preenchimento desse campo.

## Candidatos e propostas por candidato

1. Samara Martins / Leonardo Péricles (UP) — 61 propostas (✅ concluído)
2. Romeu Zema (NOVO) — 199 propostas (✅ **CONCLUÍDO na Sessão B**)
3. Renan Santos (Partido Missão) — 32 propostas (⚠️ releitura pendente)
4. Hertz Dias (PSTU) — 27 propostas (⚠️ releitura pendente)
5. **Lula (PT e coligação) — 78 propostas (✅ CONCLUÍDO na Sessão C, 33→78)**
6. Wilson Grassi (Partido Democrata) — 23 propostas (⚠️ releitura pendente)
7. Edmilson Costa (PCB) — 29 propostas (⚠️ releitura pendente)
8. Augusto Cury (AVANTE) — 37 propostas (⚠️ releitura pendente)
9. **Ronaldo Caiado (PSD) — 39 propostas (⚠️ RELEITURA PENDENTE — próxima
   sessão, documento maior do projeto, 4.151 linhas extraídas)**
10. Flávio Bolsonaro (PL) — 42 propostas (⚠️ releitura pendente, Sessão D)
11. Rui Costa Pimenta (PCO) — 20 propostas (completo)
12. Clariana Barão (DC) — 16 propostas (completo)

**Total: 603 linhas de dados no build_data.py e no
analise_planos_governo.xlsx** (ambos regenerados e sincronizados nesta
sessão, 3.717 linhas de código no build_data.py).

## Descoberta desta rodada (16/08/2026): PDFs foram reexportados

Larry atualizou os PDFs em `/mnt/project/` no dia 16/08. Quase todos os
arquivos (exceto o do Cury/AVANTE, que segue texto puro) passaram a vir em
formato bundle (zip com `manifest.json` + `.txt` por página), sinal de
reexportação/re-render, não necessariamente de mudança de conteúdo.

**Verificação feita nesta sessão** (sem `build_data.py` de referência prévia
com hash dos PDFs antigos, então o teste foi por amostragem): para os 9
candidatos já catalogados antes desta rodada, foram sorteadas 15 propostas
por candidato e checada a presença das palavras-chave de conteúdo (não a
frase exata, já que o campo `Proposta` é resumo, não cópia literal) no texto
atual extraído. **100% das propostas amostradas continuam com o tópico
presente no PDF atual** — não há indício de remoção ou reescrita substancial
de eixos inteiros. **O que esse teste não pega**: edição pontual de números
(valor de R$, prazo, percentual) dentro de uma proposta cujo texto ao redor
não mudou. Larry pediu releitura completa dos 9 para checar isso — **ainda
pendente**, ver plano de sessões abaixo.

## Dois achados de candidatos/documentos novos

1. **PCO (Rui Costa Pimenta)** — candidato 29, não estava no escopo original
   de 10. Documento curto (238 linhas extraídas, `29_RuiCostaPimenta_PCO.pdf`).
   Analisado por completo nesta sessão: 20 propostas, cobrindo trabalho/renda,
   economia/estatizações, terra, educação, saúde, Estado/instituições,
   previdência, moradia, política externa. Destaques 🔴: fim do STF com
   eleição de juízes por voto popular e mandato revogável (comparação:
   México 2024/2025, único país do mundo a fazer isso até hoje, com forte
   controvérsia); nacionalização sem indenização (comparação: Venezuela,
   dezenas de arbitragens perdidas no CIADI); cassação de concessão da
   Globo e estatização de mídia (comparação: Equador/Correa, Hungria/Orbán);
   dissolução da PM substituída por "comitês de autodefesa" armados.

2. **Clariana Barão (DC)** — candidata 27, também fora do escopo original
   (não confundir com "Democrata"/Wilson Grassi — DC é outro partido/sigla).
   Documento muito curto e extremamente genérico (333 linhas, 6 capítulos ×
   5 subseções, cada uma com o mesmo texto-molde "Objetivo. Transformar o
   eixo em uma agenda executável..." e só indicadores sugeridos, sem metas
   numéricas — o próprio documento admite isso na nota metodológica).
   Analisada com 16 propostas representativas (uma nota metodológica + 15
   subseções cobrindo os 6 capítulos) — a maioria 🟡 por vaguidão estrutural
   do próprio documento; algumas 🟢 onde o texto já inclui salvaguarda
   jurídica explícita ("dentro do marco legal", "conforme a lei", sem
   presumir incorporação de substância específica ao SUS). **Não foram
   criadas linhas para todas as 30 subseções** — várias são repetições
   quase idênticas em estrutura (ex.: 1.2 primeira infância e 1.4 proteção
   de crianças têm o mesmo grau de generalidade que 1.1 e 1.3, já cobertas).
   Se Larry quiser cobertura subseção-a-subseção completa mesmo assim, é
   trabalho rápido de fazer numa sessão nova.

3. **UP/Samara Martins — documento longo ainda não incorporado.** As 28
   propostas já catalogadas vêm do flyer curto de 16 itens
   (`80_SamaraMartins2_80.pdf` / `80_pjePROGRAMA_SAMARA_MARTINS_AGOSTO_2026.pdf`
   — mesmo texto, apenas reexportados, confirmado por diff). Existe também
   `80_SamaraMartins1_80.pdf`, o programa partidário completo da Unidade
   Popular ("PROGRAMA DA UNIDADE POPULAR PELO SOCIALISMO", 3.901 linhas
   extraídas, cita Marx/Engels, dados do PNUD 2025, Relatório de
   Desigualdade Mundial 2026), que é **muito mais extenso e nunca foi
   analisado**. Larry confirmou: mesclar os dois (append, sem tocar nas 28
   linhas já existentes). **Pendente — não cabia nesta sessão.**

## ✅ Sessões B e C (parte 1) concluídas (histórico)

A releitura completa do Zema (NOVO) foi concluída na Sessão B via
auditoria por subtítulo. Resultado: 122 → 199 propostas, 0 erros, 0
duplicatas. A releitura completa do Lula (PT) foi concluída na Sessão C
via a mesma técnica adaptada (índice numerado em vez de caixa alta).
Resultado: 33 → 78 propostas, 0 erros, 0 duplicatas.

## 🔜 Sessão F — reescrever analise_planos_governo.md, revisar teses.json, Monte Carlo final — prompt pronto para abrir chat novo

A Sessão E está encerrada. Todos os 12 candidatos foram re-auditados pelo
método "auditoria por subtítulo", com `build_data.py` em **736
propostas**, 0 erros de integridade, 0 duplicatas, xlsx validado.

**Antes de abrir a Sessão F**, localizar (provavelmente em uma sessão
anterior a esta série de releituras, ou no histórico do projeto) as
versões existentes de `analise_planos_governo.md` e `teses.json` — elas
não estavam presentes nesta sessão nem em `/mnt/project/`. Se não forem
encontradas, a Sessão F pode começar `analise_planos_governo.md` do zero
a partir do `build_data.py` consolidado, e `teses.json` também pode ser
iniciado do zero (o handoff de sessões anteriores menciona 34 perguntas
já elaboradas em algum momento — confirmar se esse arquivo existe antes
de recriar).

```
Estou continuando o projeto "bússola eleitoral 2026" (análise comparativa
de planos de governo). Anexei build_data.py, make_xlsx.py e
LEIA-ME_handoff.md. Os 12 candidatos estão totalmente catalogados e
re-auditados (736 propostas, 0 erros de integridade, 0 duplicatas) — a
fase de extração e classificação está encerrada.

Tarefa desta sessão (Sessão F): reescrever o analise_planos_governo.md,
um documento narrativo (não a planilha) que sintetiza as descobertas do
projeto, incorporando os 12 candidatos com dados atualizados do
build_data.py, especialmente os achados dos candidatos re-auditados nas
últimas sessões (Cury, Caiado, Bolsonaro, Lula, Zema, Edmilson, Hertz
Dias, Renan Santos, Wilson Grassi). Se eu não fornecer uma versão
anterior desse arquivo, comece do zero, com uma estrutura que apresente:
(1) visão geral metodológica do projeto e do sistema de cores; (2)
comparação por eixo temático entre os 12 candidatos; (3) comparação por
espectro político; (4) destaques de propostas 🔴 e 🟣 por candidato, com
base jurídica; (5) principais comparações internacionais recorrentes no
projeto. Depois, revise ou inicie o teses.json (banco de perguntas do
compasso eleitoral) com base nas propostas mais discriminantes entre
candidatos identificadas no build_data.py — se eu fornecer uma versão
anterior com perguntas já elaboradas, revise-a para garantir que reflita
o dataset atualizado de 736 propostas; senão, comece do zero seguindo o
modelo Wahl-O-Mat/smartvote descrito no meu perfil do projeto. Por fim,
rode ou planeje a auditoria de fairness Monte Carlo (40.000 simulações)
sobre o teses.json final, verificando o bug estrutural já documentado
(candidatos ausentes de opções em perguntas multipla_escolha sendo
penalizados no denominador) antes de considerar o teses.json fechado.

Se o contexto apertar no meio, pare, salve o progresso parcial nos
arquivos de saída e atualize o LEIA-ME_handoff.md com o que falta.
```

**Arquivos a reanexar na próxima sessão:**
- `build_data.py` (desta sessão, em `/mnt/user-data/outputs/`, com 736 propostas — fonte definitiva)
- `make_xlsx.py` (desta sessão, em `/mnt/user-data/outputs/`)
- `LEIA-ME_handoff.md` (este arquivo, atualizado)
- Se existirem, as versões anteriores de `analise_planos_governo.md` e
  `teses.json` (não localizadas nesta sessão nem no project — verificar
  em sessões/uploads anteriores antes de recomeçar do zero).


## Plano de sessões seguintes

1. **Sessão A — UP/Samara (merge do doc longo)**: ✅ concluída.
2. **Sessão B — releitura Zema (NOVO)**: ✅ concluída (122 → 199 propostas).
3. **Sessão C parte 1 — releitura Lula**: ✅ concluída (33 → 78 propostas).
4. **Sessão C parte 2 — releitura Caiado (PSD)**: ✅ concluída (39 → 64 propostas).
5. **Sessão D — releitura Bolsonaro (PL)**: ✅ concluída (42 → 80 propostas).
6. **Sessão E — releitura dos 5 menores juntos**: ✅ concluída por
   completo. Edmilson Costa (PCB, 578 linhas): 29→37. Hertz Dias (PSTU,
   1.372 linhas): 27→46. Renan Santos (Missão, 1.515 linhas): 32→54.
   Wilson Grassi (Democrata, 1.841 linhas): 23→38. Cury (AVANTE, texto
   puro UTF-8/CRLF disfarçado de PDF, 5.327 linhas): 37→43. Todos os 12
   candidatos re-auditados; `build_data.py` final em 736 propostas.
7. **Sessão F em diante** (todos os pré-requisitos acima estão prontos):
   reescrever `analise_planos_governo.md` com os 12 candidatos; revisar
   ou iniciar `teses.json`; Monte Carlo final. **Próxima sessão a abrir.**

Script de extração de bundles (`extract_bundle.py`) já recriado nesta
sessão e re-anexado abaixo — recriar de novo em cada sessão nova, pois
`/home/claude` não persiste.

## Script de extração de PDFs em formato bundle (recriar se precisar)

```python
# /home/claude/extract_bundle.py
import zipfile, json, os, sys

def extract(pdf_path, out_txt_path):
    base = os.path.splitext(os.path.basename(pdf_path))[0]
    workdir = f"/tmp/bundle_{base}"
    os.makedirs(workdir, exist_ok=True)
    with zipfile.ZipFile(pdf_path) as z:
        z.extractall(workdir)
    manifest = json.load(open(os.path.join(workdir, "manifest.json"), encoding="utf-8"))
    pages = sorted(manifest["pages"], key=lambda p: p["page_number"])
    with open(out_txt_path, "w", encoding="utf-8") as out:
        for p in pages:
            tpath = os.path.join(workdir, p["text"]["path"])
            out.write(f"\n\n===== PÁGINA {p['page_number']} =====\n\n")
            if os.path.exists(tpath):
                with open(tpath, encoding="utf-8", errors="replace") as tf:
                    out.write(tf.read())

extract(sys.argv[1], sys.argv[2])
```

Uso: `python3 extract_bundle.py /mnt/project/ARQUIVO.pdf /home/claude/extracted/SAIDA.txt`

## Regras fixas do projeto (não mudam entre candidatos)

1. **Cobertura completa**: toda proposta que "chamar atenção" entra na planilha.
2. **Localização por texto**, não por página.
3. **Quatro cores**: 🟢 bem formulada/dentro do ordenamento · 🟡 legal mas
   com problema de custeio/vaguidão ou tema legitimamente contestado ·
   🔴 contraria a vida, é inconstitucional, fere direito de alguém, ou exige
   Emenda Constitucional para cláusula pétrea · 🟣 esquisita/mal redigida/impraticável.
4. **Pesquisa de comparação internacional** em qualquer proposta relevante,
   de qualquer cor.
5. **Neutralidade em temas ideológicos**, categórico só em pontos factuais/jurídicos.
6. **Nunca reconstruir do zero** — sempre append.

## Estrutura de cada linha (função `add`)

```python
add(CANDIDATO, EIXO, LOCALIZACAO, PROPOSTA, COR, ANALISE, COMPARACAO)
```

## Fontes dos documentos (nomes atuais em /mnt/project/, pós-reexportação 16/08)

- `80_SamaraMartins2_80.pdf` / `80_pjePROGRAMA_SAMARA_MARTINS_AGOSTO_2026.pdf` (flyer curto, já catalogado)
  · `80_SamaraMartins1_80.pdf` (programa longo, **pendente**)
  · `30_Zema_NOVO.pdf` · `14_RenanSantos_MISSAO.pdf` · `16_HertzDias_PSTU.pdf`
  · `13_Lula_BRASILPRONTOPRAMAIS.pdf` · `35_WilsonGrassi_DEMOCRATA.pdf`
  · `21_EdmilsonCosta_PCB.pdf` · `70_AugustoCury_AVANTE.pdf`
  · `55_RonaldoCaiado_PSD.pdf` · `22_FlavioBolsorano_PL.pdf`
  · `29_RuiCostaPimenta_PCO.pdf` (novo, catalogado nesta sessão)
  · `27_ClarianaBarao_DC.pdf` (novo, catalogado nesta sessão)
