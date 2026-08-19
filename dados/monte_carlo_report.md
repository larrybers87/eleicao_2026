# Auditoria Monte Carlo de Fairness — teses.json (12 candidatos)

**Data:** Sessão F (17/08/2026). N = 40.000 simulações, respostas aleatórias
uniformes (concorda/neutro/discorda para teses; escolha uniforme de opção
para múltipla escolha), 5% de chance de pular cada pergunta, 15% de chance
de marcar "importante para mim" em teses respondidas. Seed fixa (42) para
reprodutibilidade.

## Bug estrutural corrigido nesta sessão

O denominador de perguntas `multipla_escolha` usava o **peso máximo global
da pergunta** (geralmente 3) para todo candidato participante, em vez do
**próprio peso máximo do candidato** naquela pergunta. Isso penalizava
candidatos corretamente listados mas com alinhamento mais fraco (peso 1)
frente a candidatos com peso 3 na mesma pergunta — mecanicamente diferente
do bug documentado em sessões anteriores (candidato *ausente* de todas as
opções sendo penalizado), mas do mesmo gênero: um denominador que não é o
teto real alcançável pelo próprio candidato.

Efeito da correção: Augusto Cury (AVANTE) saiu de 22,05% → 39,48% de
compatibilidade média — o viés inflava artificialmente a diferença entre
ele e os demais candidatos institucionais, que hoje estão todos no mesmo
patamar (39–44%).

## Resultado final (N=40.000, IC 95%)

*(Atualizado após a Sessão I: 3 remapeamentos de cobertura [Cury em q33/q18,
Caiado em q13] e conversão de 4 perguntas binárias de `multipla_escolha`
para `tese` [q6, q30, q31, q32] — ver seção "Sessão I" no fim deste
documento.)*

| Candidato | Compatibilidade média | IC 95% |
|---|---|---|
| Bolsonaro (PL) | 44,16% | ±0,11 |
| Zema (NOVO) | 42,86% | ±0,08 |
| Edmilson Costa (PCB) | 42,69% | ±0,11 |
| Samara Martins (UP) | 42,04% | ±0,08 |
| Renan Santos (Missão) | 41,89% | ±0,10 |
| Lula (PT) | 40,90% | ±0,09 |
| Augusto Cury (AVANTE) | 40,89% | ±0,17 |
| Hertz Dias (PSTU) | 40,74% | ±0,09 |
| Caiado (PSD) | 40,70% | ±0,12 |
| Wilson Grassi (Democrata) | 39,72% | ±0,11 |
| Rui Costa Pimenta (PCO) | 37,31% | ±0,13 |
| Clariana Barão (DC) | 30,51% | ±0,19 |

Com N=40.000, diferenças de 0,1–0,3 pontos percentuais entre candidatos
adjacentes são estatisticamente significativas mas não são praticamente
relevantes — não interpretar a ordenação acima como ranking de qualidade.

## Cauda inferior: Pimenta (PCO) e Barão (DC) — não é bug, é cobertura real

Os dois candidatos com menor compatibilidade média são também os dois com
os **planos de governo mais curtos do dataset** (Barão: 16 propostas
catalogadas; Pimenta: 20 — contra 37–199 dos demais). Isso significa que
eles participam de menos das 34 perguntas curadas (Barão: presente em
apenas 6/34 após a correção nesta sessão; Pimenta: 12/34), o que reduz sua
compatibilidade média esperada mesmo sob simulação aleatória, já que
perguntas do tipo `tese` (que têm expectativa ~50% sob resposta aleatória)
contam mais a favor de quem tem posição declarada do que perguntas
`multipla_escolha` de baixa granularidade (expectativa ~1/nº de opções).

Isso não é um artefato do algoritmo — é uma limitação real de cobertura: o
banco de 34 perguntas foi originalmente curado a partir das propostas mais
discriminantes entre os 6 primeiros candidatos analisados (Sessão A/B), e
ainda não foi revisado especificamente para capturar os pontos de maior
convergência/divergência de Barão e Pimenta com os demais. Uma correção
real (não estatística) exigiria voltar ao `build_data.py` dos dois
candidatos e adicionar novas perguntas ou opções ancoradas em propostas
que já estão catalogadas mas não têm pergunta correspondente — trabalho de
curadoria de conteúdo, não de algoritmo.

## Recomendação para próxima sessão

1. Revisar `build_data.py` de Barão (16 propostas) e Pimenta (20
   propostas) especificamente em busca de posições que mereçam nova
   pergunta ou novo `candidatos_alinhados` em pergunta já existente —
   idealmente elevando a participação de ambos para pelo menos ~12-15/34.
2. Reconsiderar se `q19` (aborto), `q17` (piso de defesa), `q27` (fusão de
   municípios), `q29` (CLT para app) e `q35` (drogas) devem ser mantidas
   como estão — são as perguntas com mais candidatos em `sem_posicao`
   simultaneamente (6+ dos 12), o que sugere que talvez não sejam as mais
   discriminantes para o conjunto completo de 12 candidatos e possam ser
   substituídas por outras mais bem cobertas nos 736 registros do dataset.

## Revisão de cobertura (Sessão G)

Releitura completa das 20 propostas de Pimenta e das 16 de Barão contra
as 34 perguntas de `teses.json`, item por item. Resultado: a releitura
confirmou que a cobertura anterior já estava correta na maior parte —
apenas 3 ajustes tinham base real nos dados:

- **q20 (jornada de trabalho)**: Pimenta propõe 35h semanais; estava
  alinhado à opção de 30h (UP), mais distante numericamente do que a
  opção de 36h (PSTU). Corrigido para a opção de 36h.
- **q25 (política agrária)**: peso do alinhamento de Pimenta subiu de 2
  para 3 — "ocupar latifúndios para garantir terra aos trabalhadores" é
  uma proposta central e explícita, não um alinhamento fraco.
- **q22 (modelo penitenciário El Salvador)**: Barão foi adicionada à
  opção "expandir sistema penitenciário federal com regime mais rígido,
  sem copiar o modelo salvadorenho" — proposta real do documento
  (separar lideranças de facções nas prisões, controle de comunicações,
  "respeitando a legislação").

**Não foram encontradas outras posições reais não capturadas.** Os
documentos de Barão e Pimenta genuinamente não tratam da maioria dos
temas das 34 perguntas (aborto, drogas, cotas, autonomia universitária,
piso de defesa, fusão de municípios, CLT para app, licenciamento
ambiental, política cultural, meta de desmatamento, IA/soberania
digital) — isso não é uma lacuna de curadoria, é reflexo de documentos
efetivamente mais curtos e menos abrangentes que os dos demais 10
candidatos. Resultado da correção: cobertura de Barão subiu de 5/34 para
7/34; Pimenta manteve 12/34 (ajuste de precisão, não de volume).
Compatibilidade média recalculada: Pimenta 35,12% (±0,13), Barão 30,42%
(±0,19) — variação de décimos frente ao resultado anterior, confirmando
que a diferença frente aos demais candidatos é genuína (documentos mais
curtos), não um artefato de modelagem.

Caminho real para equalizar a cobertura desses dois candidatos seria
**adicionar novas perguntas** ancoradas em temas que só eles tratam com
profundidade (ex.: para Pimenta, ocupação de fábricas/proibição de
demissões, fim da independência do Banco Central; para Barão, rede
integrada de proteção à mulher, avaliação de novas tecnologias em saúde)
— mas isso alteraria o conjunto de perguntas para todos os 12
candidatos, não é uma correção pontual, e deve ser tratado como decisão
de design do questionário, não como correção de bug.

## Sessão H — revisão das perguntas esparsas + pergunta nova

**Correções por omissão real (busca exaustiva por palavra-chave em
`build_data.py`):**
- **q19 (aborto)**: PCB tinha posição explícita não capturada
  ("legalizar o aborto com atendimento garantido na rede pública") —
  adicionado `concorda`, peso 3.
- **q35 (drogas)**: UP tinha posição explícita não capturada
  ("substituir paradigma penal de guerra às drogas por paradigma de
  saúde pública") — adicionado `concorda`, peso 2.
- q17 (piso de defesa), q27 (fusão de municípios) e q29 (CLT para app)
  foram confirmadas como genuinamente esparsas após busca exaustiva —
  mantidas sem alteração.

**Pergunta nova — `q36` (Trabalho e Emprego, tipo tese):** "O Estado
deveria proteger fortemente contra demissões, incluindo restrições
legais ao desligamento de trabalhadores em massa." Ancorada em posições
reais: Pimenta (PCO) concorda fortemente (peso 3, proibição de
demissões + ocupação de empresas), Edmilson Costa (PCB) concorda
moderadamente (peso 2, estabilidade após 5 anos via Convenção 158 OIT),
Zema e Bolsonaro discordam (flexibilização CLT / negociado sobre
legislado). 8 dos 12 candidatos ficam `sem_posicao` — não foi forçada
nenhuma posição sem base documental real.

**Efeito no Monte Carlo:** Pimenta subiu de 35,12% → 37,12% (ganho real
pela nova pergunta). Barão permaneceu praticamente estável (30,42% →
30,41%) — não foi encontrada nenhuma posição real adicional dela que se
encaixasse em pergunta existente ou nova sem forçar dados. Total: 35
perguntas, 12 candidatos, 0 erros de integridade.

## Sessão I — remapeamento de cobertura (Cury/Caiado) + conversão de perguntas binárias

**Contexto:** revisão de cobertura de Cury, Barão, Caiado e Grassi (os 4
candidatos com pior % de cobertura do questionário relativo ao tamanho do
próprio plano de governo) encontrou 3 remapeamentos reais no
`build_data.py`, não capturados na curadoria original de `teses.json`.
Barão foi confirmada como não precisando de remapeamento — plano curto e
sem metas numéricas por declaração do próprio documento, cobertura baixa é
fiel ao material-fonte.

**3 remapeamentos aplicados:**
- **q33** (tese, Segurança Pública — rede de proteção à mulher): Cury tinha
  posição explícita não capturada ("Programa Mulheres Vivas: botão de
  pânico, monitoramento por aplicativo, autonomia econômica feminina",
  Tese 12 do documento) — adicionado `concorda`, peso 3.
- **q18** opção b (multipla_escolha, Infraestrutura): Cury adicionado a
  `candidatos_alinhados` com peso 2 (alinhamento parcial, não é foco
  central do plano dele).
- **q13** opção a (multipla_escolha, Meio Ambiente): Caiado adicionado a
  `candidatos_alinhados` com peso 3, baseado no Tema 16 do documento dele
  ("licenciamento por risco, prazo e objetividade com termos de referência
  padronizados").

**Conversão de perguntas binárias `multipla_escolha` → `tese`:** 5
perguntas tinham só 2 opções (fora da faixa 3-5 opções documentada em
`metodologia_pesos`), o que também as deixava sem o recurso de peso
"importante para mim" (exclusivo do tipo `tese`). Avaliação caso a caso:

- **q6, q30, q31, q32** — convertidas para `tese`. Eram oposições binárias
  limpas (concorda/discorda de uma única proposição: extinguir cotas,
  meta de desmatamento zero, revogar Novo Ensino Médio/BNCC, financiamento
  privado de campanhas), então a conversão preserva o conteúdo original
  sem distorção — só restrutura o formato e ganha o peso de "importante".
- **q13 — mantida como `multipla_escolha`.** As duas opções (via rápida
  geral de licenciamento vs. uso ostensivo da Licença Ambiental Especial)
  são dois mecanismos diferentes para acelerar o mesmo objetivo, não um
  "a favor/contra" de uma proposição única — forçar em tese distorceria o
  conteúdo real dos dois planos.

Verificado no código (`src/scoring.ts`, `src/components/QuizScreen.tsx`,
`scripts/fairness-audit.ts`) que a conversão é 100% segura: todo o
despacho de lógica é feito por `q.tipo` de forma genérica, sem nenhuma
contagem ou id de pergunta hardcoded — a mudança é puramente de dado em
`teses.json`, zero alteração de código necessária.

**Busca por material pra rebalancear eixos temáticos com só 1 pergunta**
(Política Externa, Defesa Nacional, Infraestrutura, Cultura, Combate à
Corrupção, Gestão Pública, Desenvolvimento Social e Habitação): o critério
correto acabou sendo *candidatos diferenciados por eixo*, não *perguntas
por eixo* — a maioria desses eixos "de 1 pergunta" são `multipla_escolha`
com várias opções que já diferenciam 8-10 dos 12 candidatos (ex:
Infraestrutura com 5 opções cobre 10 candidatos). Os eixos realmente
carentes de diferenciação são **Cultura** (4/12), **Defesa Nacional**
(5/12), **Gestão Pública** (6/12) e **Educação** (5/12, apesar de já ter 3
perguntas). Busca dirigida no `build_data.py` para os três primeiros:

- **Cultura**: Caiado, Bolsonaro, PCB, Cury e Missão têm propostas na área,
  mas são majoritariamente genéricas/consensuais ("aperfeiçoar leis de
  incentivo", "resgatar cultura popular") sem oposição real entre si — não
  renderia uma tese com poder discriminatório.
- **Defesa Nacional**: único ponto de divergência real encontrado foi "fim
  do serviço militar obrigatório" (PCB) — n=1, mesmo problema de baixa
  amostra já identificado em q19/q27/q33 antes dos remapeamentos.
- **Gestão Pública**: tema de "supersalários/teto constitucional" aparece
  em Zema, Missão, Caiado e Bolsonaro (n=4), mas de forma unânime — nenhum
  candidato defende manter supersalários, então seria uma tese de baixo
  poder discriminatório (mesma assinatura de q19/q27 antigas).

**Nenhuma pergunta nova foi adicionada** — não foi encontrado material que
atendesse ao critério de n≥4-5 candidatos com posições genuinamente
divergentes. Educação não foi investigada a fundo (já tem 3 perguntas,
prioridade menor que os eixos de 1 pergunta).

**Resultado:** 35 perguntas (21 tese + 14 multipla_escolha, antes 17+18),
12 candidatos, 0 erros de integridade (`npm run validate-teses`). Efeito
no Monte Carlo: Cury subiu de 39,7% → 40,9% (efeito do remapeamento q33,
sua posição mais forte no dataset) e Caiado de 40,1% → 40,7% (efeito
menor de q13). Demais candidatos oscilaram décimos, dentro do esperado
pela mudança de amostragem aleatória nas 4 perguntas convertidas.
