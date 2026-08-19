# -*- coding: utf-8 -*-
# Base de dados da análise: cada item é uma tupla
# (Candidato, Eixo, Localizacao, Proposta, Cor, Analise, ComparacaoInternacional)

ROWS = []

def add(candidato, eixo, loc, proposta, cor, analise, comp=""):
    ROWS.append(dict(Candidato=candidato, Eixo=eixo, Localizacao=loc, Proposta=proposta,
                      Cor=cor, Analise=analise, Comparacao=comp))

C_SAMARA = "Samara Martins / Leonardo Péricles (UP)"
C_ZEMA = "Romeu Zema (NOVO)"

# =========================================================================
# SAMARA MARTINS (UP) — reanálise 2026: documento-fonte foi substituído.
# O arquivo "80_Samara_UP.pdf" atual é a versão curta e oficial do programa
# (2 páginas, 16 itens numerados — falta o item 4 na numeração original do
# próprio documento), muito mais enxuta que o manifesto de 12 páginas usado
# na rodada anterior. Refeita do zero com a granularidade do documento atual.
# =========================================================================

add(C_SAMARA, "Trabalho e Emprego", "Item 1 > Reajuste de 100% do salário-mínimo",
    "Dobrar o valor do salário-mínimo nacional em relação ao patamar atual (R$1.621).",
    "🟡",
    "Fixar o salário-mínimo é competência do Executivo/Congresso via lei ordinária (art. 7º, IV, CF) — não há vício jurídico em propor um valor mais alto. Mas dobrar o mínimo de uma vez gera efeito cascata sobre a folha do INSS (benefícios são indexados ao mínimo), sobre o funcionalismo e sobre o próprio orçamento, sem indicação de fonte de custeio no documento — típico caso de proposta legal, porém com vaguidão fiscal relevante.",
    "Aumentos abruptos e expressivos de salário-mínimo já foram tentados alhures com resultados mistos: a Venezuela chavista reajustou o mínimo repetidas vezes acima da produtividade, alimentando espiral inflacionária; já a Alemanha, ao instituir seu primeiro salário-mínimo nacional em 2015, optou por um valor moderado e reajustes graduais negociados com sindicatos e patronal, evitando choques.")

add(C_SAMARA, "Trabalho e Emprego", "Item 1 > Revogação das reformas trabalhista (Lei 13.467/2017) e previdenciária (EC 103/2019)",
    "Revogar integralmente a reforma trabalhista de 2017 e a reforma da previdência de 2019.",
    "🟡",
    "Revogar a reforma trabalhista exige apenas lei ordinária (mesmo nível hierárquico da lei que a instituiu). Já revogar a reforma da previdência de 2019 não é trivial: como ela alterou o texto constitucional via Emenda Constitucional (EC 103/2019), 'revogá-la' exigiria nova PEC aprovada por 3/5 dos votos em dois turnos em Câmara e Senado — processo legislativo qualificado, não inconstitucional, mas politicamente mais difícil do que o documento sugere ao tratar as duas revogações como equivalentes. Tema legitimamente contestado entre quem defende flexibilização e quem defende proteção trabalhista/previdenciária.",
    "Nenhum país que adotou reformas de flexibilização trabalhista ou de idade mínima previdenciária as reverteu por completo depois; a França tentou avançar a idade da aposentadoria em 2023 e enfrentou forte resistência popular, mas não houve exemplo de reversão total de uma reforma previdenciária já implementada em grande economia.")

add(C_SAMARA, "Trabalho e Emprego", "Item 1 > Redução da jornada para 36h semanais; fim da escala 6x1",
    "Reduzir a jornada máxima nacional para 36 horas semanais e extinguir a escala de trabalho 6x1.",
    "🟡",
    "O art. 7º, XIII, CF fixa duração do trabalho não superior a 44h semanais como teto — reduzir esse teto por lei ordinária é possível (é redução de jornada, não ampliação de direito que exigisse EC), mas a proposta caminha em paralelo com a PEC 148/2019 ('PEC da Redução da Jornada'), sinal de que parte do Congresso entende ser necessária mudança constitucional para consolidar o novo teto nacionalmente. Tema de disputa econômica real: defensores citam ganhos de produtividade e saúde do trabalhador; críticos apontam aumento de custo da folha, sobretudo para pequenas empresas e setores de baixa margem.",
    "A jornada de 36h já é padrão de fato na Bélgica (2022, com opção de comprimir em 4 dias) e a Islândia testou a semana de 4 dias em projeto-piloto (2015-2019) com resultados positivos de produtividade; já a Grécia, na direção oposta, ampliou a jornada máxima para 48h em 2024 diante de escassez de mão de obra — mostrando que não há consenso internacional sobre a direção ideal.")

add(C_SAMARA, "Direitos", "Item 2 > Salário igual e creche no local de trabalho",
    "Garantir isonomia salarial entre homens e mulheres e instalar creches nos locais de trabalho.",
    "🟡",
    "A isonomia salarial já é lei (Lei 14.611/2023, 'Lei de Igualdade Salarial'); a proposta reforça uma política já vigente, o que a coloca no campo do factível. Já a universalização de creches em todos os locais de trabalho tem custo relevante para empresas de pequeno porte e não é detalhada no documento (quem custeia, a partir de que porte de empresa) — combinação de item já-lei (verde) com item de custeio vago (amarelo); classificado pelo componente mais incerto.",
    "A Suécia e a Noruega mantêm ampla rede de creches públicas subsidiadas (não vinculadas ao empregador) como política de Estado, com alta taxa de participação feminina no mercado de trabalho resultante — modelo diferente do proposto aqui, que delega a obrigação ao empregador individual.")

add(C_SAMARA, "Direitos", "Item 2 > Prisão de todos os agressores e assassinos de mulheres",
    "Prometer prisão de todo agressor ou assassino de mulher.",
    "🟣",
    "Proposta de resultado, não de política pública: o Estado não pode legalmente 'garantir' prisão de todo autor de um crime — isso depende de investigação, provas e devido processo legal (art. 5º, LIV e LVII, CF). Já existem tipos penais específicos para feminicídio (Lei 13.104/2015) e para violência doméstica (Lei Maria da Penha). Falta clareza sobre qual mudança concreta de política (mais investimento em perícia, delegacias especializadas, policiamento) tornaria isso mais efetivo — o enunciado é uma promessa de tom de manifesto, não um mecanismo.",
    "")

add(C_SAMARA, "Finanças Públicas", "Item 3 > Suspensão do pagamento de juros e amortização da dívida pública, com auditoria",
    "Suspender pagamento de juros/amortização da dívida pública e abrir auditoria pública.",
    "🟡",
    "Não é inconstitucional em si — a União pode legislar sobre sua dívida — mas uma moratória unilateral tem altíssimo risco: historicamente gera rebaixamento de rating, perda de acesso a crédito internacional e risco sistêmico sobre bancos, fundos de pensão e poupança que detêm títulos públicos, sem que o documento equacione essas consequências.",
    "Equador (2008) e Argentina (2001) fizeram auditoria/moratória parcial da dívida; o resultado foi queda de rating e anos de isolamento dos mercados de crédito. Não há caso de grande economia que tenha suspendido pagamentos sem custo econômico severo subsequente.")

add(C_SAMARA, "Finanças Públicas", "Item 3 > Nacionalização dos bancos",
    "Estatizar o sistema bancário privado.",
    "🔴",
    "Estatizar bancos privados sem processo de desapropriação com justa e prévia indenização em dinheiro violaria o art. 5º, XXII e XXIV, CF (direito de propriedade e devido processo expropriatório) — o texto não menciona indenização, o que caracteriza confisco, vedado constitucionalmente mesmo em nome de finalidade pública.",
    "Cuba e a Venezuela nacionalizaram seus sistemas bancários; em ambos os casos houve fuga de capitais, redução de crédito privado e, no caso venezuelano, colapso do sistema financeiro nas décadas seguintes. Não há caso recente de nacionalização bancária ampla bem-sucedida em economia de mercado consolidada.")

add(C_SAMARA, "Finanças Públicas", "Item 3 > Reestatização das empresas privatizadas",
    "Reverter privatizações realizadas nas últimas décadas.",
    "🔴",
    "Reestatizar empresas privadas sem indenização aos atuais acionistas (o texto não menciona compensação) fere o mesmo dispositivo do direito de propriedade (art. 5º, XXII, CF); se feita com indenização em valor de mercado, seria juridicamente possível, mas o custo fiscal para recomprar dezenas de empresas (bancos, siderúrgicas, telecomunicações etc.) não é dimensionado no documento.",
    "")

add(C_SAMARA, "Trabalho e Emprego", "Item 3 > Frentes emergenciais de trabalho",
    "Criar frentes de trabalho para gerar empregos emergenciais.",
    "🟢",
    "Proposta bem formulada e dentro do ordenamento — programas de obras públicas emergenciais para geração de emprego são instrumento clássico de política anticíclica, sem entrave jurídico.",
    "Equivalente ao New Deal americano (Works Progress Administration, anos 1930) e aos programas de 'frentes de trabalho' historicamente usados no semiárido nordestino em períodos de seca.")

add(C_SAMARA, "Finanças Públicas", "Item 5 > Isenção de impostos para os trabalhadores",
    "Isentar trabalhadores de impostos.",
    "🟡",
    "Ampliar faixas de isenção do Imposto de Renda para trabalhadores de baixa renda já é política em curso (o projeto de isenção do IR até R$5 mil tramitou e avançou no Congresso em 2025) — dentro do ordenamento, mas o texto não especifica limite de renda nem quais tributos além do IR seriam afetados (ICMS, contribuições?), deixando o alcance da promessa em aberto.",
    "")

add(C_SAMARA, "Finanças Públicas", "Item 5 > Taxação das grandes fortunas",
    "Instituir tributação progressiva sobre grandes fortunas.",
    "🟢",
    "O imposto sobre grandes fortunas já está previsto no art. 153, VII, CF, mas nunca foi regulamentado por lei complementar — a proposta está dentro do ordenamento e apenas cobra a regulamentação de um dispositivo constitucional já existente.",
    "Espanha e Noruega mantêm impostos sobre patrimônio líquido elevado; a França aboliu seu imposto amplo sobre fortunas em 2018 após constatar fuga de capitais e substituiu por um imposto restrito a imóveis — mostrando que o desenho técnico (alíquota, base de cálculo, mobilidade de capital) é determinante para o sucesso da medida.")

add(C_SAMARA, "Finanças Públicas", "Item 5 > Fim dos subsídios fiscais e financeiros aos monopólios",
    "Extinguir subsídios e desonerações a grandes grupos econômicos.",
    "🟡",
    "Revisão de benefícios fiscais é prerrogativa legislativa legítima e frequentemente defendida por diferentes espectros políticos (inclusive na pauta de ajuste fiscal de governos de centro e direita) — mas o texto não define quais subsídios específicos seriam cortados, tornando a proposta mais uma diretriz do que uma medida concreta.",
    "")

add(C_SAMARA, "Agropecuária", "Item 6 > Reforma Agrária Popular; fim do latifúndio",
    "Promover reforma agrária ampla e acabar com o latifúndio.",
    "🟡",
    "A desapropriação de imóveis rurais que não cumprem função social já é prevista nos arts. 184-186, CF, mediante prévia e justa indenização (em títulos da dívida agrária para a terra, e em dinheiro para benfeitorias) — dentro do ordenamento quando seguido esse rito. 'Fim do latifúndio' como meta política é legítimo, mas juridicamente a CF protege a propriedade produtiva; o texto não distingue terra produtiva de improdutiva, o que past rounds já classificaram como tema legitimamente contestado entre reforma agrária ampla e proteção à propriedade produtiva.",
    "")

add(C_SAMARA, "Agropecuária", "Item 6 > Controle estatal dos preços dos alimentos",
    "Instituir controle estatal sobre preços de alimentos.",
    "🔴",
    "Tabelamento de preços é medida excepcional (art. 173, §4º, CF trata de abuso de poder econômico, não de controle geral de preços) — experiências de tabelamento amplo e prolongado no Brasil (décadas de 1980-90, SUNAB) geraram desabastecimento e mercado paralelo; hoje é tratado pela doutrina majoritária como medida de eficácia duvidosa fora de estados de emergência pontuais, embora não haja vedação constitucional expressa a controles setoriais temporários.",
    "A Venezuela manteve controle de preços de alimentos por quase duas décadas (Lei de Precios Justos, 2011) com resultado de desabastecimento crônico e mercado paralelo; a Argentina também recorreu a tabelamentos ('Precios Cuidados') com eficácia limitada e reversões frequentes.")

add(C_SAMARA, "Agropecuária", "Item 6 > Controle e redução do uso de agrotóxicos",
    "Reduzir e controlar o uso de agrotóxicos na produção agrícola.",
    "🟢",
    "Dentro da competência regulatória do Estado (Anvisa, Ibama, MAPA já regulam registro e uso de agrotóxicos) — proposta de reforço regulatório sem vício jurídico.",
    "A União Europeia adota o princípio da precaução e bane substâncias que o Brasil ainda permite (como alguns organofosforados); redução de agrotóxicos é tendência regulatória em várias jurisdições, embora gere disputa com o setor produtivo sobre produtividade e custo.")

add(C_SAMARA, "Educação", "Item 7 > 10% do PIB para educação",
    "Elevar o investimento público em educação para 10% do PIB.",
    "🟡",
    "A meta 20 do Plano Nacional de Educação (Lei 13.005/2014) já previa aplicar 10% do PIB em educação pública até 2024 — meta que não foi cumprida (o país está na faixa de 6% do PIB). A proposta reitera uma meta legal já existente, mas sem indicar de onde viria o incremento de gasto num cenário de teto fiscal e disputa por espaço orçamentário com saúde, previdência e outras políticas.",
    "")

add(C_SAMARA, "Educação", "Item 7 > Livre acesso à universidade e fim do vestibular/ENEM",
    "Extinguir processos seletivos de acesso ao ensino superior público.",
    "🟣",
    "Sem processo seletivo de qualquer tipo, universidades públicas com vagas limitadas precisariam de outro critério de alocação (sorteio? ordem de chegada?) — o texto não explica o mecanismo substituto, o que torna a proposta de difícil operacionalização prática tal como redigida, ainda que o objetivo de democratizar o acesso seja legítimo.",
    "")

add(C_SAMARA, "Infraestrutura", "Item 8 > Estatização do transporte público com passe-livre",
    "Estatizar 100% do transporte coletivo urbano e instituir passe-livre para estudantes e trabalhadores.",
    "🟡",
    "Municípios podem prestar transporte público diretamente (sem concessão) — dentro da competência municipal (art. 30, V, CF); reverter concessões vigentes exigiria indenização às concessionárias ou aguardar o fim dos contratos, o que o texto não distingue. Passe-livre teria custo relevante não equacionado.",
    "Tallinn (Estônia) e várias cidades do Luxemburgo adotaram transporte público gratuito financiado por impostos gerais; avaliações mostram aumento de uso mas também pressão orçamentária e, em alguns casos, piora da qualidade do serviço por falta de receita tarifária complementar.")

add(C_SAMARA, "Desenvolvimento Social", "Item 9 > Moradia digna e criminalização da especulação imobiliária",
    "Garantir moradia digna a todas as famílias e tratar especulação imobiliária como crime.",
    "🟡",
    "O Estatuto da Cidade (Lei 10.257/2001) já prevê instrumentos contra a retenção especulativa de imóveis (IPTU progressivo no tempo, parcelamento/edificação compulsórios) — dentro do ordenamento. Mas criminalizar a especulação imobiliária como conduta penal (e não apenas onerá-la fiscalmente) é juridicamente mais complexo: exigiria tipificação penal específica e definição precisa do que constitui 'especulação', sob pena de violar o princípio da taxatividade penal.",
    "")

add(C_SAMARA, "Política Externa", "Item 10 > Retomada da base de Alcântara e revogação do contrato de terras raras",
    "Encerrar o Acordo de Salvaguardas Tecnológicas de Alcântara com os EUA e revogar contratos de exportação de terras raras.",
    "🟡",
    "O Acordo de Salvaguardas Tecnológicas de Alcântara (2019, ratificado pelo Congresso) não cede território brasileiro — permite lançamentos comerciais mediante remuneração e pode ser denunciado pelo Executivo como qualquer tratado internacional, dentro de sua competência (art. 84, VIII, CF), embora isso tenha custo diplomático e de receita. Quanto a terras raras, não há hoje um único 'contrato de entrega' do governo federal a ser revogado — a exploração é feita por empresas privadas (caso da Serra Verde, em Goiás) com contratos comerciais com compradores chineses e, mais recentemente, também americanos; o texto trata como se fosse um acordo estatal único, o que simplifica uma realidade mais fragmentada de contratos privados de mineração.",
    "Litígios sobre minerais críticos são hoje disputa geopolítica central entre EUA e China; vários países (Austrália, Chile, Indonésia) têm reforçado exigências de processamento local antes da exportação como forma de reter valor agregado — direção regulatória diferente da simples revogação de contratos privados proposta aqui.")

add(C_SAMARA, "Saúde", "Item 11 > Nacionalização dos planos de saúde",
    "Estatizar as operadoras de planos de saúde privados.",
    "🔴",
    "Estatizar empresas privadas de saúde suplementar sem indenização aos acionistas fere o direito de propriedade (art. 5º, XXII, CF), pelo mesmo raciocínio aplicável à nacionalização de bancos.",
    "Nenhum país com sistema de saúde dual (público universal + suplementar privada), como o Reino Unido (NHS + seguros privados) ou o Canadá, estatizou sua rede de seguros privados; a tendência internacional é regular fortemente a saúde suplementar (como faz a ANS no Brasil), não extingui-la por nacionalização.")

add(C_SAMARA, "Saúde", "Item 11 > Aumento do orçamento do SUS; políticos obrigados a usar SUS/educação pública",
    "Elevar o orçamento do SUS para funcionamento pleno e obrigar autoridades públicas a usar exclusivamente SUS e educação pública.",
    "🟣",
    "O reforço orçamentário do SUS é proposta legítima e dentro do ordenamento (🟢 em si). Já obrigar legalmente autoridades eleitas a só usar serviços públicos de saúde e educação é de constitucionalidade duvidosa: pode ser lido como restrição à liberdade individual (art. 5º, caput, CF) sem relação direta com o exercício do cargo, e de fiscalização praticamente inviável — mais um gesto simbólico do que uma política pública exequível, por isso classificado como roxo pelo componente mais problemático.",
    "")

add(C_SAMARA, "Meio Ambiente", "Item 12 > Defesa do meio ambiente/Amazônia; fim da exploração estrangeira de minérios",
    "Reforçar proteção ambiental da Amazônia e vedar exploração de minérios por empresas estrangeiras.",
    "🔴",
    "Proteção ambiental é dentro do ordenamento (🟢). Mas vedar de forma geral a exploração mineral por capital estrangeiro esbarra no art. 176, §1º, CF, que hoje permite a empresas brasileiras (inclusive de capital estrangeiro, desde que constituídas sob as leis brasileiras) obter concessão de lavra — uma vedação ampla a 'estrangeiros' exigiria mudança constitucional e poderia violar acordos de investimento e tratamento nacional assumidos pelo Brasil em foros como a OMC.",
    "")

add(C_SAMARA, "Combate à Corrupção", "Item 13 > Confisco de bens de corruptos; expropriação de empresas com trabalho escravo",
    "Confiscar bens de corruptos condenados e expropriar empresas flagradas em trabalho análogo à escravidão.",
    "🟢",
    "O confisco de bens de origem ilícita já é previsto no art. 5º, XLV e na legislação de improbidade e lavagem de dinheiro; a expropriação de propriedades onde há exploração de trabalho escravo já está prevista na EC 81/2014 (a 'PEC do Trabalho Escravo'), que alterou o art. 243 da CF — a proposta reitera instrumentos já existentes no ordenamento.",
    "")

add(C_SAMARA, "Direitos", "Item 14 > Demarcação de terras indígenas e quilombolas; defesa de reservas e florestas",
    "Acelerar demarcação de terras indígenas e quilombolas e proteger reservas e florestas nacionais.",
    "🟢",
    "Demarcação de terras indígenas está prevista no art. 231, CF, e de territórios quilombolas no art. 68, ADCT — a proposta está dentro do ordenamento, ainda que o ritmo de demarcações seja tema de disputa política recorrente entre governos.",
    "")

add(C_SAMARA, "Reforma Institucional", "Item 15 > Revisão da Lei da Anistia e punição de torturadores da ditadura",
    "Revisar a Lei da Anistia de 1979 para permitir punição de agentes que cometeram tortura durante a ditadura militar.",
    "🟡",
    "O STF, na ADPF 153 (2010), validou a interpretação ampla da Lei da Anistia (que abrange também agentes do Estado), mas a Corte Interamericana de Direitos Humanos, no caso Gomes Lund vs. Brasil (2010), condenou o Brasil por essa mesma interpretação, por violar a Convenção Americana de Direitos Humanos. Há, portanto, decisões conflitantes entre uma corte doméstica e uma corte internacional cuja jurisdição o Brasil reconhece — tema tecnicamente mais complexo do que uma simples 'revisão legislativa', pois envolve competência do STF para revisitar coisa julgada.",
    "Argentina, Chile e Uruguai revisaram ou anularam suas leis de anistia décadas após suas ditaduras e processaram militares por crimes de lesa-humanidade; a Argentina é o caso mais avançado (leis de 'Punto Final' e 'Obediencia Debida' anuladas pela Corte Suprema em 2005). O Brasil é hoje o único país do Cone Sul que manteve integralmente sua lei de anistia sem revisão judicial.")

add(C_SAMARA, "Segurança Pública", "Item 15 > Desmilitarização das polícias",
    "Extinguir o caráter militar das polícias estaduais.",
    "🔴",
    "Extinguir a natureza militar das polícias estaduais exige Emenda Constitucional, pois a Polícia Militar está prevista como força auxiliar e reserva do Exército no art. 144, §6º, CF — não pode ser feita por lei ordinária ou decreto, como sugerido de forma genérica no texto.",
    "Vários países latino-americanos mantêm modelo de polícia civil unificada (Colômbia, Argentina em algumas províncias); o Chile, por outro lado, mantém os Carabineros como força de caráter militar até hoje. Não há padrão único na região.")

add(C_SAMARA, "Desenvolvimento Econômico", "Item 16 > Socialização de todas as grandes empresas",
    "Socializar (estatizar) todas as grandes empresas do país, rumo a uma sociedade socialista.",
    "🔴",
    "Estatização geral e compulsória de 'todas as grandes empresas' sem processo individualizado de desapropriação com indenização prévia e justa fere frontalmente o direito de propriedade (art. 5º, XXII, CF) e a ordem econômica fundada na livre iniciativa (art. 170, CF) — mudança dessa magnitude exigiria não apenas lei, mas a própria reformulação da ordem constitucional econômica vigente.",
    "Cuba e a extinta União Soviética socializaram os meios de produção em grande escala; a experiência histórica é de queda de produtividade e escassez crônica de bens de consumo em ambos os casos, o que hoje é fato amplamente documentado por economistas de diferentes correntes.")

# =========================================================================
# ROMEU ZEMA (NOVO) — SEGURANÇA PÚBLICA
# =========================================================================

add(C_ZEMA, "Segurança Pública", "Segurança Pública > Classificar facções como organizações terroristas",
    "Enquadrar facções como terroristas para permitir uso das Forças Armadas, penas mais altas e vedar progressão de regime.",
    "🟡",
    "Legalmente possível (o Brasil tem a Lei Antiterrorismo, 13.260/2016, hoje não aplicada ao crime organizado comum) mas tecnicamente contestado: especialistas em segurança divergem sobre se 'terrorismo' é a categoria jurídica correta para facções criminais motivadas por lucro (não por finalidade político-ideológica, que é o elemento típico do terrorismo na maioria das legislações). Vedar toda progressão de regime pode ainda esbarrar em precedentes do STF sobre individualização da pena.",
    "El Salvador (Bukele) classificou gangues como organizações terroristas em 2022 e adotou regime de exceção, reduzindo homicídios drasticamente, mas com denúncias de detenções em massa sem provas, torturas e enfraquecimento de garantias judiciais documentadas por Human Rights Watch e Cristosal. Equador tentou reproduzir o modelo desde 2023 com resultados ainda incertos. Não há caso de aplicação do modelo em democracia consolidada de grande porte.")

add(C_ZEMA, "Segurança Pública", "Segurança Pública > Forças Armadas integradas às polícias para retomar territórios",
    "Emprego integrado de Forças Armadas, polícias estaduais e PF para retomar territórios dominados por facções.",
    "🟡",
    "Uso das Forças Armadas em segurança pública interna já é possível via GLO (Garantia da Lei e da Ordem, art. 142 CF e Lei Complementar 97/99), mas seu emprego permanente/estrutural para 'retomada de território' é uma mudança de doutrina que extrapola o caráter excepcional e temporário hoje previsto para a GLO.",
    "")

add(C_ZEMA, "Segurança Pública", "Segurança Pública > Presídios de segurança máxima para faccionados em regiões remotas",
    "Construir presídios de segurança máxima isolados para membros de facções, com regime diferenciado.",
    "🟢",
    "Já existe o RDD (Regime Disciplinar Diferenciado, Lei 10.792/2003) e presídios federais de segurança máxima — proposta é uma extensão de instrumento já validado pelo ordenamento.",
    "O CECOT de El Salvador é a referência mais citada internacionalmente, mas envolve condições de confinamento questionadas por organizações de direitos humanos (ausência de visitas, reabilitação ou individualização de pena).")

add(C_ZEMA, "Segurança Pública", "Segurança Pública > Ampliar fiscalização financeira contra facções (lavagem, garimpo, contrabando)",
    "Sufocar fontes de renda das facções via fiscalização de lavagem de dinheiro, garimpo e desmatamento ilegais.",
    "🟢",
    "Proposta consensual e dentro do ordenamento — segue o modelo de combate ao crime organizado por rastreamento financeiro (linha 'follow the money') já adotado pelo COAF/Receita Federal.",
    "")

add(C_ZEMA, "Segurança Pública", "Segurança Pública > Prisão preventiva obrigatória para reincidentes pela 3ª vez",
    "Vedar relaxamento de prisão em audiência de custódia para quem é preso em flagrante pela terceira vez.",
    "🟡",
    "Tecnicamente contestado: o STF já pacificou que a audiência de custódia e a análise individualizada da prisão preventiva (art. 312, CPP) são etapas obrigatórias; uma regra automática de conversão em preventiva por reincidência, sem análise do caso concreto, pode ser questionada por violar a individualização e a presunção de inocência — dependeria de alteração legal cuidadosa para não ser inconstitucional.",
    "")

add(C_ZEMA, "Segurança Pública", "Segurança Pública > Redução da maioridade penal para 16 anos ou menos",
    "Reduzir a maioridade penal para 16 anos, com possibilidade de imputação penal ainda mais jovem em crimes graves.",
    "🔴",
    "Ponto factual/jurídico: o art. 228 da CF ('são penalmente inimputáveis os menores de dezoito anos') é majoritariamente entendido pelo STF e pela doutrina como cláusula pétrea, por ser garantia individual (art. 60, §4º, IV, CF) — mudança exige Emenda Constitucional e enfrenta forte controvérsia sobre sua própria constitucionalidade. Vale notar que, em jun/2026, uma PEC nesse sentido avançou na CCJ da Câmara, mas o debate sobre a natureza pétrea do art. 228 segue em aberto.",
    "Argentina reduziu a maioridade penal de 16 para 14 anos em fev/2026 sob Milei. Chile e Argentina fixam a idade em 16 anos; Colômbia e Peru, como o Brasil, em 18. Nos EUA, não há idade única (varia por estado, com jurisdição de tribunal de menores geralmente até os 17, mas com transferência a tribunais de adultos em crimes graves). Irlanda e Holanda têm um dos limites mais baixos da UE, 12 anos.")

add(C_ZEMA, "Segurança Pública", "Segurança Pública > Reforma do Código Penal com penas duras a crimes hediondos",
    "Sistematizar penas para garantir punições duras a homicídio, latrocínio, pedofilia e estupro.",
    "🟢",
    "Endurecimento de penas para crimes hediondos está dentro da margem de conformação do legislador (não fere cláusula pétrea), embora a eficácia do simples aumento de pena na redução da criminalidade seja tema debatido pela criminologia.",
    "")

add(C_ZEMA, "Segurança Pública", "Segurança Pública > Fim da progressão rápida de regime; liberdade condicional com monitoramento eletrônico",
    "Substituir o sistema de progressão de regime por cumprimento efetivo seguido de condicional monitorada.",
    "🟢",
    "Alteração de regime de execução penal é matéria de lei ordinária (Lei de Execução Penal), dentro da competência do Congresso.",
    "")

add(C_ZEMA, "Segurança Pública", "Segurança Pública > Autonomia dos estados para criar novos crimes e penas",
    "Permitir que estados endureçam penas e criem novos tipos penais além da legislação federal.",
    "🔴",
    "Ponto jurídico: compete privativamente à União legislar sobre direito penal (art. 22, I, CF). Dar aos estados poder de 'instituir novos crimes e agravar penas' contraria a competência legislativa privativa federal e exigiria Emenda Constitucional para mudar a repartição de competências — hoje é inconstitucional tal como formulado.",
    "Nos EUA, cada estado de fato legisla seu próprio código penal (sistema federativo penal, diferente do brasileiro) — mas essa é uma característica estrutural distinta do desenho federativo americano desde a fundação, não algo replicável por lei ordinária no modelo brasileiro.")

add(C_ZEMA, "Segurança Pública", "Segurança Pública > Legítima defesa reforçada para policiais contra criminosos armados com fuzis",
    "Dar respaldo legal e tecnológico para atuação policial contra criminosos fortemente armados.",
    "🟡",
    "Tema legitimamente contestado: reforçar a proteção legal à legítima defesa policial tem apoio de parte da sociedade e policiais, mas críticos apontam risco de aumento de letalidade policial e execuções sumárias — ambos os lados apresentam argumentos válidos sobre segurança de agentes versus direitos humanos.",
    "")

add(C_ZEMA, "Segurança Pública", "Segurança Pública > Ampliar delegacias da mulher 24h; Patrulhas Maria da Penha; Salas Lilás",
    "Expandir rede de delegacias da mulher, patrulhas de monitoramento de agressores e salas de acolhimento.",
    "🟢",
    "Proposta consensual, já testada em vários estados, dentro do ordenamento (Lei Maria da Penha).",
    "")

# =========================================================================
# ZEMA — COMBATE À CORRUPÇÃO E AOS PRIVILÉGIOS
# =========================================================================

add(C_ZEMA, "Combate à Corrupção", "Combate à Corrupção > Limitar foro privilegiado apenas ao Presidente da República",
    "Restringir o foro por prerrogativa de função apenas ao Presidente, tirando-o dos demais políticos.",
    "🟢",
    "Já há um movimento de restrição do foro privilegiado pelo próprio STF (que em 2018 já limitou o foro a crimes cometidos no exercício do cargo e em razão dele) — a proposta aprofunda uma tendência já em curso e é constitucionalmente viável via Emenda Constitucional.",
    "A maioria das democracias não tem foro privilegiado amplo como o Brasil (França e Itália têm alguma prerrogativa restrita para o chefe de Estado; EUA não tem foro especial para membros do Congresso).")

add(C_ZEMA, "Combate à Corrupção", "Combate à Corrupção > Progressão de regime só após devolução integral do dinheiro desviado",
    "Condicionar progressão de regime em crimes de corrupção à devolução integral dos valores desviados.",
    "🟡",
    "Tecnicamente contestado: condicionar benefício de execução penal à capacidade financeira de reparação pode ser questionado por criar tratamento diferenciado conforme a situação patrimonial do condenado (quem não tem mais o dinheiro nunca progrediria), tema que provavelmente seria judicializado.",
    "")

add(C_ZEMA, "Combate à Corrupção", "Combate à Corrupção > Investigação automática de enriquecimento incompatível de agentes públicos",
    "Sindicância patrimonial automática na CGU quando há variação patrimonial incompatível com renda declarada.",
    "🟢",
    "Proposta técnica, dentro do ordenamento, reforça mecanismo já previsto na Lei de Improbidade Administrativa.",
    "")

add(C_ZEMA, "Combate à Corrupção", "Combate à Corrupção > Fim de supersalários, férias de 60 dias e aposentadoria compulsória como punição",
    "Limitar férias a 30 dias, aplicar teto constitucional a todos, extinguir privilégios da elite do funcionalismo.",
    "🟢",
    "Aplicar o teto remuneratório (art. 37, XI, CF) de forma efetiva é dentro do ordenamento — hoje o teto já existe na Constituição mas é frequentemente contornado por verbas indenizatórias; a proposta reforça o cumprimento da regra já vigente.",
    "")

add(C_ZEMA, "Combate à Corrupção", "Combate à Corrupção > Proibir uso de recursos públicos para luxo (aviões, cartões corporativos sem prestação de contas)",
    "Vedar uso de recursos públicos para fins privados/luxo pelos três Poderes.",
    "🟢",
    "Proposta de transparência e controle de gasto público, dentro do ordenamento.",
    "")

add(C_ZEMA, "Reforma Institucional", "Combate à Corrupção > Fim do sigilo de 100 anos; ampliar transparência ativa",
    "Acabar com sigilo de 100 anos sobre documentos públicos e ampliar dados abertos.",
    "🟢",
    "Proposta alinhada à Lei de Acesso à Informação (Lei 12.527/2011), dentro do ordenamento.",
    "")

# =========================================================================
# ZEMA — REFORMA DO JUDICIÁRIO E ÓRGÃOS DE CONTROLE
# =========================================================================

add(C_ZEMA, "Reforma Institucional", "Reforma do Judiciário > Aumentar requisitos e idade mínima (60 anos) para indicação de ministros do STF",
    "Exigir idade mínima de 60 anos e mecanismos contra vinculação política na indicação ao STF.",
    "🟢",
    "Alteração dos requisitos de indicação ao STF (hoje art. 101, CF, exige apenas 35-70 anos, notável saber jurídico e reputação ilibada) é matéria de Emenda Constitucional, plenamente possível de se propor.",
    "")

add(C_ZEMA, "Reforma Institucional", "Reforma do Judiciário > Proibir decisões monocráticas que suspendam leis ou imponham obrigações ao governo",
    "Acabar com decisões monocráticas de ministro isolado sobre temas de relevância nacional; prazo para pedido de vistas.",
    "🟡",
    "Tema legitimamente contestado: há um debate real e ativo (inclusive dentro do próprio Judiciário) sobre os limites das decisões monocráticas do STF. Restringi-las por lei/regimento é possível, mas encontra resistência do próprio Tribunal, que entende a prerrogativa como parte de sua autonomia (art. 96, CF).",
    "A maioria das cortes constitucionais (Alemanha - Bundesverfassungsgericht, EUA - Suprema Corte) decide por colegiado em matérias de grande repercussão, com uso mais restrito de decisões monocráticas do que o STF brasileiro pratica atualmente — comparação frequentemente citada por defensores da proposta.")

add(C_ZEMA, "Reforma Institucional", "Reforma do Judiciário > Retirar do STF competência sobre matérias tributárias e penais",
    "Restringir competências do STF à função constitucional, tirando matérias tributárias e criminais.",
    "🔴",
    "Ponto jurídico: a competência do STF para julgar controvérsias tributárias e penais com fundamento constitucional decorre diretamente do art. 102, CF — retirá-la exigiria Emenda Constitucional que, dependendo do desenho, pode esbarrar na cláusula pétrea de separação de poderes e no acesso à jurisdição (art. 5º, XXXV, CF), pois tornaria definitivas decisões de tribunais inferiores em matérias com claro conteúdo constitucional.",
    "")

add(C_ZEMA, "Reforma Institucional", "Reforma do Judiciário > Limitar reversão de decisões do Congresso pelo STF; fim do 'ativismo judicial'",
    "Impedir que o STF utilize lacunas legislativas para 'legislar' no lugar do Congresso.",
    "🟡",
    "Tema amplamente contestado no direito constitucional comparado — não há consenso técnico sobre onde termina a interpretação constitucional legítima e começa o 'ativismo'; é uma tensão institucional normal entre Poderes em muitas democracias, não uma questão puramente jurídica com resposta única.",
    "")

add(C_ZEMA, "Reforma Institucional", "Reforma do Judiciário > Proibir parentes de ministros de advogar nos mesmos tribunais",
    "Vedar que escritórios com parentes até 3º grau de ministros advoguem no mesmo tribunal.",
    "🟢",
    "Regra de prevenção a conflito de interesse, tecnicamente sólida e dentro do ordenamento (pode ser instituída por lei ou resolução do CNJ).",
    "")

add(C_ZEMA, "Reforma Institucional", "Reforma do Judiciário > Vedar que magistrados sejam sócios de empresas ou participem de eventos com conflito de interesse",
    "Proibir que membros do Judiciário/Tribunais de Contas tenham empresas ou recebam patrocínio para eventos.",
    "🟢",
    "Já há restrições semelhantes na Lei Orgânica da Magistratura (LOMAN) e resoluções do CNJ — proposta reforça regras já existentes.",
    "")

add(C_ZEMA, "Reforma Institucional", "Reforma do Judiciário > Vedar indicação de políticos/parentes para qualquer tribunal",
    "Proibir indicação de políticos, ex-ministros e parentes com vínculo partidário para tribunais.",
    "🟢",
    "Proposta técnica e consensual, dentro do ordenamento (afeta principalmente os Tribunais de Contas, hoje frequentemente ocupados por indicação política).",
    "")

add(C_ZEMA, "Reforma Institucional", "Reforma do Judiciário > Criar corregedoria independente para o STF",
    "Criar corregedoria externa e independente para investigar e responsabilizar ministros do STF.",
    "🟡",
    "Hoje o STF não se submete a corregedoria externa (diferente de outros tribunais, fiscalizados pelo CNJ, do qual o STF não faz parte como fiscalizado). Criar órgão de controle externo sobre o próprio STF é tecnicamente contestado por afetar a autonomia da mais alta corte e exigiria desenho institucional cuidadoso para não violar a separação de poderes.",
    "")

add(C_ZEMA, "Reforma Institucional", "Reforma do Judiciário > Investigação obrigatória de ministro do STF por maioria do Senado ou iniciativa popular",
    "Tornar obrigatória a investigação/votação de impeachment de ministro do STF quando requerida pela maioria do Senado.",
    "🟢",
    "Compete ao Senado processar e julgar ministros do STF por crime de responsabilidade (art. 52, II, CF) — tornar esse processo mais efetivo/obrigatório é ajuste de procedimento dentro da competência constitucional já atribuída ao Senado.",
    "")

add(C_ZEMA, "Reforma Institucional", "Reforma do Judiciário > Deslocar julgamento de senadores para 1ª instância",
    "Retirar dos ministros do STF a competência de julgar senadores, evitando coação mútua.",
    "🟢",
    "Coerente com a limitação do foro privilegiado já proposta em outro ponto do plano; matéria de Emenda Constitucional.",
    "")

# =========================================================================
# ZEMA — FINANÇAS PÚBLICAS
# =========================================================================

add(C_ZEMA, "Finanças Públicas", "Finanças Públicas > Reforma da Previdência definitiva com reajuste automático da idade mínima",
    "Reformar Previdência de estados/municípios/rural/militar; idade mínima reajustada automaticamente pela expectativa de vida.",
    "🟢",
    "Reajuste automático da idade mínima pela expectativa de vida é mecanismo usado com sucesso em outros países e tecnicamente sólido, embora politicamente sensível — dentro do ordenamento via lei/Emenda Constitucional.",
    "Suécia e Dinamarca vinculam formalmente a idade de aposentadoria à expectativa de vida, com revisões periódicas automáticas — modelo citado como referência de sustentabilidade previdenciária de longo prazo.")

add(C_ZEMA, "Finanças Públicas", "Finanças Públicas > Desengessar orçamento; revisar crescimento automático de despesas e emendas parlamentares",
    "Revisar regras de crescimento automático de despesas obrigatórias e emendas parlamentares.",
    "🟡",
    "Tema tecnicamente contestado: mexer em despesas obrigatórias vinculadas constitucionalmente (saúde, educação, previdência) frequentemente exige Emenda Constitucional; conter emendas parlamentares esbarra na resistência política do próprio Congresso, que depende desses recursos — viabilidade política incerta, não apenas técnica.",
    "")

add(C_ZEMA, "Finanças Públicas", "Finanças Públicas > Unificar CadÚnico e programas sociais para reduzir fraude",
    "Integrar bases de dados para evitar fraude e duplicidade de benefícios sociais.",
    "🟢",
    "Proposta de gestão pública, dentro do ordenamento e tecnicamente factível.",
    "")

add(C_ZEMA, "Gestão Pública", "Finanças Públicas > Reforma Administrativa: reduzir ministérios, cargos comissionados e autarquias",
    "Enxugar estrutura do Governo Federal, reduzindo ministérios e cargos comissionados.",
    "🟢",
    "Reorganização administrativa do Executivo é prerrogativa presidencial (via MP/lei) dentro do ordenamento.",
    "")

add(C_ZEMA, "Finanças Públicas", "Finanças Públicas > Privatizar todas as empresas estatais",
    "Privatizar integralmente as estatais federais restantes.",
    "🟡",
    "Privatização de estatais é instrumento legal e usado por governos de diferentes espectros no Brasil desde os anos 1990 (Lei 9.491/97). 'Todas as empresas estatais' é uma formulação ampla que incluiria ativos estratégicos (ex: Petrobras, Banco do Brasil, Caixa) cuja privatização integral é tema political e economicamente muito mais contestado do que privatizações pontuais, com argumentos relevantes dos dois lados sobre soberania energética/financeira versus eficiência.",
    "Reino Unido sob Thatcher (anos 1980) é a referência histórica mais citada de privatização em massa; resultou em ganhos de eficiência em alguns setores (telecomunicações) e problemas de investimento/qualidade em outros (ferrovias, água), debate que persiste até hoje no país.")

add(C_ZEMA, "Finanças Públicas", "Finanças Públicas > Ampliar PPPs em todos os serviços públicos, inclusive saúde e educação",
    "Ampliar parcerias público-privadas em toda administração pública, incluindo saúde e educação.",
    "🟡",
    "PPPs em saúde e educação já existem no Brasil em escala municipal/estadual (hospitais geridos por OS, escolas cívico-militares) e são legais (Lei 11.079/2004). A ampliação irrestrita 'em todos os serviços públicos' é tema legitimamente contestado entre quem defende ganhos de eficiência de gestão privada e quem teme perda de controle público sobre serviços essenciais.",
    "")

add(C_ZEMA, "Finanças Públicas", "Finanças Públicas > Vender imóveis e ativos públicos sem uso",
    "Mapear e vender imóveis federais desocupados ou subutilizados.",
    "🟢",
    "Proposta de gestão patrimonial, dentro do ordenamento.",
    "")

add(C_ZEMA, "Finanças Públicas", "Finanças Públicas > Metas de redução de impostos que forcem corte de gastos",
    "Fixar metas de redução da carga tributária que obriguem cortes de gastos.",
    "🟡",
    "Tema de política econômica legitimamente contestado — inverter a lógica de que o gasto define o imposto é uma escolha de política fiscal (mais próxima da tradição de 'starve the beast' associada a governos de direita nos EUA) com prós (disciplina fiscal, menor carga tributária) e contras (risco de cortes abruptos em serviços essenciais sem planejamento) debatidos por economistas de diferentes correntes.",
    "")

# =========================================================================
# ZEMA — DESENVOLVIMENTO ECONÔMICO
# =========================================================================

add(C_ZEMA, "Desenvolvimento Econômico", "Desenvolvimento Econômico > Choque fiscal para reduzir juros; redução do IOF",
    "Buscar queda da Selic via ajuste fiscal e reduzir o IOF sobre empréstimos.",
    "🟢",
    "Proposta de política macroeconômica convencional, dentro do ordenamento.",
    "")

add(C_ZEMA, "Desenvolvimento Econômico", "Desenvolvimento Econômico > Reduzir crédito direcionado (BNDES) para ampliar concorrência bancária",
    "Reduzir gradualmente linhas subsidiadas do BNDES para setores escolhidos politicamente.",
    "🟡",
    "Tema de política econômica legitimamente contestado — há literatura econômica dos dois lados sobre o papel do crédito direcionado no desenvolvimento industrial (defensores citam Coreia do Sul e o próprio histórico do BNDES na industrialização brasileira; críticos citam capital político mal alocado e picking winners ineficiente).",
    "")

add(C_ZEMA, "Desenvolvimento Econômico", "Desenvolvimento Econômico > Programa 'Sócios do Brasil': R$1.000 por criança ao nascer investido em fundo",
    "Depositar R$1.000 por criança nascida em fundo de ações, sacável apenas aos 18 anos.",
    "🟢",
    "Proposta concreta e bem definida, sem entraves jurídicos aparentes; efeito fiscal moderado dado o número de nascimentos/ano no Brasil (~2,6 milhões/ano, ou seja, ~R$2,6 bi/ano).",
    "Reino Unido teve o 'Child Trust Fund' (2002-2011), com lógica semelhante (depósito estatal em conta de investimento para cada criança, sacável aos 18), descontinuado por corte de gastos em 2010. Cingapura mantém programas de poupança estatal para o nascimento (Baby Bonus).")

add(C_ZEMA, "Desenvolvimento Econômico", "Desenvolvimento Econômico > Reduzir IR de empresas ao nível de países desenvolvidos",
    "Reduzir gradualmente o Imposto de Renda das empresas para aproximar de economias desenvolvidas.",
    "🟢",
    "Tecnicamente factível via lei; o Brasil hoje tem uma das maiores alíquotas nominais de IRPJ+CSLL do mundo (~34%), acima da média da OCDE (~23%) — dado objetivo que sustenta o diagnóstico da proposta, ainda que o ritmo e o impacto fiscal da redução sejam tema de debate.",
    "Média de imposto corporativo na OCDE é de aproximadamente 21-23%; Irlanda (12,5%) e países do Leste Europeu praticam alíquotas mais baixas para atrair investimento, com resultados mistos sobre concorrência fiscal predatória entre países ('race to the bottom').")

add(C_ZEMA, "Desenvolvimento Econômico", "Desenvolvimento Econômico > Reforma do IRPJ: Receita calcula imposto automaticamente pela nota fiscal eletrônica",
    "Inverter lógica de apuração: Estado calcula o imposto devido a partir da nota fiscal eletrônica, eliminando anexos e obrigações acessórias.",
    "🟢",
    "Tecnicamente sólida e alinhada à tendência internacional de 'tributação automática' viabilizada por infraestrutura digital fiscal robusta (o Brasil já tem uma das notas fiscais eletrônicas mais avançadas do mundo).",
    "Estônia é referência mundial em declaração de imposto pré-preenchida e automatizada (declaração de IR em minutos); Chile e alguns países nórdicos também usam sistemas de apuração assistida/automática.")

add(C_ZEMA, "Desenvolvimento Econômico", "Desenvolvimento Econômico > Garantir que o Brasil não restrinja o mercado de IA por regulação excessiva",
    "Evitar regulação precoce e ampla da IA, regulando apenas onde houver dano concreto comprovado.",
    "🟡",
    "Tema atualmente em disputa regulatória ativa no Brasil (PL 2338/2023 sobre IA em tramitação) e no mundo — modelo de regulação leve ('innovation-first', como nos EUA) versus regulação preventiva por risco (como a UE, com o AI Act) são duas escolas legítimas com prós e contras: menor regulação favorece investimento e inovação, mas há argumentos de especialistas sobre riscos de danos difíceis de reverter sem supervisão prévia.",
    "União Europeia adotou o AI Act (2024), abordagem baseada em categorias de risco, com regras ex-ante; Estados Unidos, até 2026, mantêm abordagem setorial e menos centralizada, mais próxima do que a proposta de Zema sugere para o Brasil.")

add(C_ZEMA, "Desenvolvimento Econômico", "Desenvolvimento Econômico > Facilitar extração de terras raras e minerais críticos",
    "Facilitar exploração privada de terras raras e minerais de alto valor do subsolo.",
    "🟢",
    "Proposta dentro do ordenamento (Código de Mineração); o Brasil de fato tem reservas relevantes de terras raras e nióbio hoje subexploradas.",
    "")

add(C_ZEMA, "Desenvolvimento Econômico", "Desenvolvimento Econômico > Modernizar marco regulatório para edição gênica de sementes (biotecnologia agrícola)",
    "Acelerar aprovação de bioinsumos e simplificar regras de propriedade intelectual sobre patrimônio genético.",
    "🟡",
    "Edição gênica de sementes (CRISPR) é tecnologia legítima e já regulamentada com marcos distintos em diferentes países; acelerar aprovações é tecnicamente factível, mas o tema de biossegurança e patrimônio genético é legitimamente contestado entre setores que priorizam inovação/produtividade e os que defendem cautela ambiental e soberania sobre recursos genéticos.",
    "")

add(C_ZEMA, "Política Externa", "Desenvolvimento Econômico > Novos acordos comerciais e entrada na OCDE",
    "Expandir acordos comerciais, diversificar parcerias e buscar entrada na OCDE.",
    "🟢",
    "O Brasil já é candidato formal à adesão à OCDE desde 2022 (pedido protocolado no governo Bolsonaro, mantido em avaliação); proposta dá continuidade a processo já em curso, dentro do ordenamento.",
    "")

# =========================================================================
# ZEMA — TRABALHO E EMPREGO
# =========================================================================

add(C_ZEMA, "Trabalho e Emprego", "Trabalho e Emprego > Regime alternativo à CLT com prevalência do negociado sobre o legislado",
    "Permitir que trabalhador e empregador ajustem jornada, remuneração variável e férias fora das regras da CLT.",
    "🟡",
    "Tema legitimamente contestado: flexibilização trabalhista com prevalência do negociado sobre o legislado já avançou na Reforma Trabalhista de 2017 (Lei 13.467) e o STF validou pontos centrais dessa prevalência (Tema 1046 de repercussão geral). Ampliá-la para um regime paralelo à CLT tem defensores (mais empregos formais, adaptação à economia de plataformas) e críticos (risco de precarização e desproteção do trabalhador em relações de poder desiguais) — ambos argumentos válidos.",
    "Reino Unido e EUA têm tradição de maior liberdade contratual trabalhista ('employment at will' nos EUA) comparada à Europa continental e ao Brasil; a 'gig economy' regulada de forma mais leve nesses países é frequentemente citada como referência, mas também gerou disputas judiciais sobre status de motoristas de apps (Uber) em ambos os países.")

add(C_ZEMA, "Trabalho e Emprego", "Trabalho e Emprego > Zerar encargos sobre contratação de quem está há mais de 1 ano na informalidade",
    "Desonerar contratação formal de trabalhadores informais há mais de um ano.",
    "🟢",
    "Proposta de desoneração fiscal focalizada, dentro do ordenamento e com desenho técnico razoável.",
    "")

add(C_ZEMA, "Trabalho e Emprego", "Trabalho e Emprego > Reduzir burocracias e contribuições sobre folha de pagamento",
    "Acabar com contribuições sem relação com o trabalho (ex: INCRA) e simplificar obrigações acessórias.",
    "🟢",
    "Proposta de simplificação tributária/administrativa, dentro do ordenamento.",
    "")

add(C_ZEMA, "Trabalho e Emprego", "Trabalho e Emprego > Encerrar monopólio sindical; liberdade de não filiação e não contribuição",
    "Acabar com contribuição sindical obrigatória e limitar poder regulatório dos conselhos profissionais.",
    "🟢",
    "O fim da contribuição sindical obrigatória já ocorreu na Reforma Trabalhista de 2017, validada pelo STF (ADI 5794) — a proposta amplia essa lógica já vigente.",
    "Modelo de 'right-to-work' nos EUA (adotado por ~27 estados) segue lógica semelhante de não obrigatoriedade de filiação/contribuição sindical; associado por estudos a menor densidade sindical e resultados mistos sobre salários médios.")

add(C_ZEMA, "Trabalho e Emprego", "Trabalho e Emprego > Acabar com reservas de mercado corporativistas; desregulamentar profissões",
    "Desregulamentar profissões sem risco à saúde/segurança, eliminando exigências corporativistas.",
    "🟡",
    "Tema legitimamente contestado entre defesa da livre concorrência profissional e defesa de padrões de qualificação por conselhos profissionais (que argumentam proteger o público, não apenas a categoria) — ambos os lados têm argumentos técnicos válidos, a depender da profissão especificamente considerada.",
    "")

add(C_ZEMA, "Trabalho e Emprego", "Trabalho e Emprego > Garantir aos indígenas direito de explorar economicamente suas terras",
    "Regulamentar agricultura, pecuária, extrativismo e turismo em terras indígenas.",
    "🔴",
    "Ponto jurídico relevante: o art. 231, §§ 2º e 7º da CF já garante aos indígenas o usufruto exclusivo das riquezas do solo, rios e lagos em suas terras — mas atividades como pecuária e agricultura comercial em larga escala por terceiros ou com fins de exploração empresarial ampla podem colidir com a vedação constitucional a que terras indígenas sejam objeto de exploração que descaracterize sua função de proteção da cultura e modo de vida tradicional, tema que o STF tem tratado com cautela (ex: Marco Temporal, julgado em 2023). A formulação 'permitir e regulamentar' atividades econômicas amplas é vaga sobre esses limites constitucionais.",
    "")

# =========================================================================
# ZEMA — INFRAESTRUTURA E SANEAMENTO
# =========================================================================

add(C_ZEMA, "Infraestrutura", "Infraestrutura > Maior portfólio de investimentos em infraestrutura da história, com capital privado",
    "Elaborar portfólio robusto de projetos com financiamento público, privado e internacional combinado.",
    "🟢",
    "Proposta de planejamento de infraestrutura, dentro do ordenamento.",
    "")

add(C_ZEMA, "Infraestrutura", "Infraestrutura > Reduzir dependência de bancos públicos; ampliar mercado de capitais no financiamento",
    "Ampliar financiamento de infraestrutura via mercado de capitais em vez de bancos públicos federais.",
    "🟢",
    "Proposta técnica, dentro do ordenamento.",
    "")

add(C_ZEMA, "Infraestrutura", "Infraestrutura > Regime de 'Projetos de Interesse Nacional' com tramitação prioritária",
    "Via rápida de licenciamento para obras estratégicas, com prazos mais céleres.",
    "🟡",
    "Tema de política regulatória legitimamente contestado: agilizar licenciamento de projetos estratégicos tem defensores (destravar investimento) e críticos que temem enfraquecimento do controle ambiental/social se os prazos forem excessivamente apertados — a nova Lei Geral do Licenciamento Ambiental (Lei 14.190/2025) já trouxe mudanças recentes nesse sentido, tema ainda em avaliação de efeitos práticos.",
    "")

add(C_ZEMA, "Infraestrutura", "Infraestrutura > Recuperar independência das agências reguladoras",
    "Blindar agências reguladoras da captura política, com dirigentes técnicos e mandatos independentes.",
    "🟢",
    "Proposta tecnicamente consensual entre especialistas em regulação, dentro do ordenamento.",
    "")

add(C_ZEMA, "Infraestrutura", "Infraestrutura > Reunificar o Ministério da Infraestrutura",
    "Concentrar planejamento e execução de todos os modais em uma única pasta.",
    "🟢",
    "Proposta de reorganização administrativa do Executivo, dentro do ordenamento.",
    "")

add(C_ZEMA, "Infraestrutura", "Infraestrutura > Ampliar concessões de ferrovias, portos, rodovias, aeroportos e hidrovias",
    "Modernizar modelos de concessão e PPP em toda a malha de infraestrutura de transporte.",
    "🟢",
    "Continuidade de política já em curso desde os anos 1990 (concessões rodoviárias, portuárias e aeroportuárias), dentro do ordenamento.",
    "")

add(C_ZEMA, "Infraestrutura", "Infraestrutura > Conectar todo o Brasil à internet de qualidade via 5G e parcerias privadas",
    "Abrir novas faixas de espectro 5G e levar conectividade a áreas isoladas.",
    "🟢",
    "Proposta técnica consensual, dentro do ordenamento.",
    "")

add(C_ZEMA, "Infraestrutura", "Infraestrutura > Acelerar universalização do saneamento básico via concessões e PPPs",
    "Ampliar concessões de saneamento para cumprir metas do Novo Marco do Saneamento.",
    "🟢",
    "Continuidade de política já sancionada (Lei 14.026/2020, Novo Marco do Saneamento), dentro do ordenamento.",
    "")

# =========================================================================
# ZEMA — MINAS E ENERGIA
# =========================================================================

add(C_ZEMA, "Infraestrutura", "Minas e Energia > Reduzir encargos setoriais da tarifa de energia elétrica",
    "Retirar da conta de luz subsídios e encargos que privilegiam setores escolhidos pelo governo.",
    "🟢",
    "Proposta técnica bem fundamentada — cerca de 44% da tarifa de energia no Brasil hoje vem de encargos e tributos, dado consensual entre especialistas do setor.",
    "")

add(C_ZEMA, "Infraestrutura", "Minas e Energia > Desverticalizar a Petrobras (unbundling entre produção, refino, transporte)",
    "Separar operações de produção, refino, transporte e logística da Petrobras em empresas distintas.",
    "🟡",
    "Tema de política econômica legitimamente contestado: desverticalização (unbundling) é instrumento clássico de política de concorrência em setores de infraestrutura de rede, mas aplicá-lo a uma companhia mista com ações negociadas em bolsa levanta questões sobre valorização de ativos e resistência política/sindical, tema onde há argumentos técnicos dos dois lados.",
    "O Reino Unido separou a British Gas em unidades de comercialização e transporte via Lei do Gás de 1995, para introduzir concorrência. Nos EUA, o caso histórico é a quebra da Standard Oil em 1911 por decisão antitruste da Suprema Corte — mas nesses casos havia monopólio privado, diferente da Petrobras, que é estatal de capital aberto com concorrentes privados já atuando no Brasil. A Noruega desverticalizou parcialmente sua cadeia de gás (Statoil/Equinor) criando a Gassco, operadora estatal neutra do transporte, mantendo os produtores livres para comercializar seu próprio gás — modelo citado como referência de desverticalização bem-sucedida sem privatização. Em sentido contrário, entidades sindicais do setor petroleiro brasileiro defendem hoje a reestatização de ativos já desinvestidos (refinarias vendidas entre 2019-2022), associando a desverticalização recente a fragmentação da cadeia e aumento de tarifas — mostrando que o tema segue em disputa ativa mesmo internamente ao setor.")

add(C_ZEMA, "Infraestrutura", "Minas e Energia > Destravar fila de autorizações da mineração (ANM)",
    "Reduzir tempo de análise de pedidos de pesquisa e lavra minerária.",
    "🟢",
    "Proposta de eficiência administrativa, dentro do ordenamento.",
    "")

add(C_ZEMA, "Segurança Pública", "Minas e Energia > Combater garimpo ilegal e mineração do crime organizado com rastreabilidade do ouro",
    "Integrar polícia, fiscalização e inteligência financeira para rastrear origem do ouro extraído ilegalmente.",
    "🟢",
    "Proposta consensual, alinhada a mecanismos já em desenvolvimento (rastreabilidade de ouro via nota fiscal eletrônica), dentro do ordenamento.",
    "")

# =========================================================================
# ZEMA — POLÍTICA EXTERNA
# =========================================================================

add(C_ZEMA, "Política Externa", "Política Externa > Sair do BRICS de forma diplomática",
    "Retirar o Brasil do BRICS preservando relações comerciais bilaterais com os membros.",
    "🟡",
    "Decisão de política externa é prerrogativa do Executivo (art. 84, CF) e, portanto, legalmente possível sem Emenda Constitucional. É, porém, um tema altamente contestado geopoliticamente: defensores argumentam alinhamento com democracias ocidentais e mercados desenvolvidos; críticos apontam perda de voz em fórum que hoje representa parcela crescente do PIB mundial e de comércio Sul-Sul. Posição legítima em disputa, sem resposta técnica única.",
    "")

add(C_ZEMA, "Política Externa", "Política Externa > Ingressar na OCDE com reformas institucionais necessárias",
    "Retomar processo de adesão à OCDE.",
    "🟢",
    "Processo já formalmente em curso desde 2022 (candidatura protocolada), dentro do ordenamento e sem entraves jurídicos.",
    "")

add(C_ZEMA, "Política Externa", "Política Externa > Transformar o Mercosul em zona de livre comércio",
    "Flexibilizar a união aduaneira do Mercosul para permitir acordos bilaterais independentes.",
    "🟡",
    "Tema tecnicamente contestado e de alta complexidade jurídica internacional: o Mercosul é uma união aduaneira consolidada por tratado internacional (Tratado de Assunção, 1991) — transformá-la em zona de livre comércio exigiria renegociação com os demais sócios (Argentina, Paraguai, Uruguai), que podem não concordar, não sendo decisão unilateral do Brasil.",
    "")

add(C_ZEMA, "Direitos", "Política Externa > Retomar participação na Aliança Internacional para Memória do Holocausto (IHRA)",
    "Reafirmar compromisso com combate ao antissemitismo e retomar participação na IHRA.",
    "🟢",
    "Proposta diplomática dentro da competência do Executivo, sem entraves jurídicos.",
    "")

add(C_ZEMA, "Política Externa", "Política Externa > Política de vistos aberta: isenção para turistas de países seguros, vistos para talentos",
    "Isentar de visto turistas de países seguros; abrir caminhos legais para imigração de profissionais qualificados.",
    "🟢",
    "Proposta dentro da competência do Executivo (art. 84, CF, e Lei de Migração 13.445/2017), tecnicamente factível.",
    "")

# =========================================================================
# ZEMA — GESTÃO PÚBLICA E EFICIÊNCIA NO GOVERNO
# =========================================================================

add(C_ZEMA, "Gestão Pública", "Gestão Pública > Avaliação de desempenho com consequência (curva forçada, demissão por baixo desempenho)",
    "Unificar modelos de avaliação e regulamentar demissão por baixo desempenho, já prevista na CF.",
    "🟡",
    "Ponto factual: a demissão de servidor estável por insuficiência de desempenho já está prevista no art. 41, §1º, III, CF desde a Emenda 19/1998, mas nunca foi regulamentada por lei complementar — a proposta é, portanto, tecnicamente viável e não depende de nova Emenda, apenas de lei complementar regulamentadora, algo politicamente sensível dada a resistência histórica de servidores e sindicatos do setor público.",
    "Nova Zelândia e Reino Unido usam avaliação de desempenho com consequências reais na carreira do funcionalismo público há décadas, sendo referências frequentemente citadas em reformas de gestão pública ('New Public Management').")

add(C_ZEMA, "Gestão Pública", "Gestão Pública > Modernizar seleção e ingresso no funcionalismo (provas de competência, não só conhecimento)",
    "Instituir provas de competências e habilidades além do teste de conhecimentos em concursos.",
    "🟢",
    "Proposta técnica dentro do ordenamento (a forma de concurso público é definida por lei/edital, respeitando o art. 37, II, CF).",
    "")

add(C_ZEMA, "Gestão Pública", "Gestão Pública > Vínculos de trabalho flexíveis: contratos por tempo determinado, sem estabilidade ampla",
    "Instituir novos vínculos de trabalho no setor público, incluindo sem estabilidade ampla.",
    "🟡",
    "Tema tecnicamente contestado: a estabilidade do servidor público (art. 41, CF) é vista por parte da doutrina como proteção contra perseguição política e descontinuidade administrativa; críticos argumentam que ela também protege baixo desempenho. Reduzi-la para novos cargos é juridicamente possível via Emenda para cargos futuros, mas é tema genuinamente contestado nos dois sentidos.",
    "")

add(C_ZEMA, "Gestão Pública", "Gestão Pública > Melhorar prestação de serviços públicos por meios digitais; transparência ativa sobre custos",
    "Digitalizar serviços públicos com prazo máximo definido; divulgar quanto custa cada serviço.",
    "🟢",
    "Proposta consensual, alinha-se ao avanço já em curso do gov.br e da Lei de Acesso à Informação.",
    "Estônia é a referência mundial em governo digital (e-Estonia), com praticamente todos os serviços públicos digitalizados desde os anos 2000.")

# =========================================================================
# ZEMA — AGRONEGÓCIO
# =========================================================================

add(C_ZEMA, "Agropecuária", "Agronegócio > Facilitar importação de fertilizantes e defensivos agrícolas",
    "Abrir mercado à concorrência para reduzir dependência externa de insumos agrícolas.",
    "🟢",
    "Proposta técnica dentro do ordenamento — o Brasil de fato importa a maior parte dos fertilizantes que consome, vulnerabilidade evidenciada na guerra da Ucrânia (2022).",
    "")

add(C_ZEMA, "Agropecuária", "Agronegócio > Reduzir entraves do licenciamento ambiental à atividade agropecuária",
    "Implementar a Nova Lei do Licenciamento Ambiental com prazos definidos para atividades de baixo risco.",
    "🟡",
    "Tema legitimamente contestado: agilizar licenciamento tem apoio do setor produtivo, mas ambientalistas questionam se prazos apertados comprometem a análise técnica de impacto — debate real em curso desde a aprovação da Lei 14.190/2025.",
    "")

add(C_ZEMA, "Agropecuária", "Agronegócio > Fundo de seguro rural com aportes públicos e privados",
    "Criar fundo para cobrir perdas agrícolas por clima, pragas e mercado.",
    "🟢",
    "Proposta técnica consensual, ampliando programas de seguro rural já existentes (PSR).",
    "")

add(C_ZEMA, "Agropecuária", "Agronegócio > Garantir porte de armas em toda extensão da propriedade rural",
    "Ampliar o direito de porte de arma do produtor rural para toda sua propriedade.",
    "🟡",
    "Tema ideológico legitimamente contestado (posse e porte de armas): defensores argumentam autodefesa em áreas isoladas sem policiamento efetivo; críticos apontam risco de aumento de conflitos fundiários armados e mortes acidentais. Já há avanços recentes nessa direção via decreto (posse estendida em propriedade rural, hoje regulamentada infralegalmente) — a proposta amplia esse regime para porte, não apenas posse, o que tem regramento mais restritivo no Estatuto do Desarmamento (Lei 10.826/2003).",
    "Nos EUA, a posse e porte de armas em propriedade rural é amplamente irrestrita na maioria dos estados, sob a 2ª Emenda; a comparação é frequentemente citada por defensores da proposta, mas os contextos institucionais (índices de violência armada, cultura de armas) são muito distintos.")

add(C_ZEMA, "Agropecuária", "Agronegócio > Código Florestal sem novas restrições sem base técnica ou compensação econômica",
    "Garantir cumprimento do Código Florestal sem impor novas restrições sem compensação.",
    "🟡",
    "Tema ambiental legitimamente contestado entre produtividade agrícola e proteção ambiental — ambos os lados apresentam dados técnicos (produtividade recorde do agro versus aumento dos alertas de desmatamento, mencionado no próprio documento do candidato).",
    "")

add(C_ZEMA, "Agropecuária", "Agronegócio > Regularizar títulos de propriedade rural com agilidade",
    "Priorizar emissão ágil de títulos de propriedade rural.",
    "🟢",
    "Proposta técnica consensual de segurança jurídica fundiária.",
    "")

add(C_ZEMA, "Agropecuária", "Agronegócio > Combater grilagem com sensoriamento remoto por satélite",
    "Monitorar território nacional para combater grilagem e entrada do crime organizado no agro.",
    "🟢",
    "Proposta técnica consensual, dentro do ordenamento.",
    "")

# =========================================================================
# ZEMA — MEIO AMBIENTE
# =========================================================================

add(C_ZEMA, "Meio Ambiente", "Meio Ambiente > Licenciamento ambiental que protege sem prejudicar desenvolvimento",
    "Garantir critérios técnicos e previsibilidade no licenciamento, com cumprimento do Código Florestal.",
    "🟡",
    "Reitera o mesmo debate legitimamente contestado entre agilidade regulatória e rigor de controle ambiental já mencionado em Infraestrutura e Agronegócio.",
    "")

add(C_ZEMA, "Meio Ambiente", "Meio Ambiente > Enfrentar grilagem e desmatamento ilegal com monitoramento por satélite",
    "Integrar segurança, órgãos ambientais e justiça para combater desmatamento ilegal.",
    "🟢",
    "Proposta técnica consensual, dentro do ordenamento.",
    "")

add(C_ZEMA, "Meio Ambiente", "Meio Ambiente > Mercado de créditos de carbono sem novos tributos",
    "Ambiente seguro para comercialização voluntária de créditos de carbono, sem novos tributos.",
    "🟢",
    "Proposta técnica dentro do ordenamento; o Brasil já regulamentou seu mercado de carbono (Lei 15.042/2024, SBCE).",
    "A UE opera o maior mercado de carbono regulado do mundo (EU ETS) desde 2005, referência internacional para desenho de mercados de carbono.")

add(C_ZEMA, "Meio Ambiente", "Meio Ambiente > Educação ambiental 'sem radicalismo', preservação e desenvolvimento como complementares",
    "Promover educação ambiental baseada em evidências, valorizando tecnologia agroambiental.",
    "🟡",
    "Formulação de conteúdo ideológico ('sem radicalismo') que reflete uma visão específica do debate ambiental — tema legitimamente contestado entre diferentes escolas de pensamento sobre a relação entre crescimento econômico e limites ambientais, sem consenso técnico único.",
    "")

# =========================================================================
# ZEMA — EDUCAÇÃO BÁSICA
# =========================================================================

add(C_ZEMA, "Educação", "Educação Básica > Ampliar vagas em creches priorizando parcerias com setor privado",
    "Aumentar acesso à educação infantil via redes públicas e parcerias privadas/comunitárias.",
    "🟢",
    "Proposta técnica dentro do ordenamento; déficit de vagas em creches (826 mil crianças na fila, segundo o documento) é diagnóstico consensual.",
    "")

add(C_ZEMA, "Educação", "Educação Básica > Recompor aprendizagem e priorizar alfabetização na idade certa",
    "Transformar o Pacto Nacional pela Recomposição das Aprendizagens em estratégia nacional clara.",
    "🟢",
    "Proposta técnica consensual entre especialistas em educação, dentro do ordenamento.",
    "")

add(C_ZEMA, "Educação", "Educação Básica > Modernizar a BNCC com foco em alfabetização, raciocínio lógico e competências digitais",
    "Revisar a BNCC para torná-la mais objetiva e focada em aprendizagens essenciais.",
    "🟢",
    "Revisão de currículo nacional é prerrogativa do MEC/CNE dentro do ordenamento.",
    "")

add(C_ZEMA, "Gestão Pública", "Educação Básica > Transferir ensino superior do MEC para o Ministério de Ciência e Tecnologia",
    "Dedicar o MEC exclusivamente à educação básica e formação de professores.",
    "🟡",
    "Reorganização ministerial é prerrogativa do Executivo, dentro do ordenamento, mas é uma escolha institucional específica (separar ensino superior da educação básica) com argumentos técnicos dos dois lados — parte dos especialistas defende integração entre os níveis de ensino para continuidade pedagógica.",
    "")

add(C_ZEMA, "Educação", "Educação Básica > Progressão docente por desempenho, não por tempo de serviço",
    "Criar diretrizes de carreira docente baseadas em desenvolvimento e desempenho pedagógico.",
    "🟡",
    "Tema tecnicamente contestado na literatura educacional: há evidências mistas sobre a eficácia de sistemas de bônus/avaliação de desempenho docente na melhoria de aprendizagem, com estudos internacionais variando por desenho de política — não é consenso automático que substituir 'tempo de serviço' por 'desempenho' melhore resultados.",
    "Reino Unido, EUA (alguns estados) e Chile implementaram sistemas de pagamento por desempenho docente com resultados mistos na literatura acadêmica sobre efetividade educacional (Performance-Related Pay).")

add(C_ZEMA, "Educação", "Educação Básica > Mais liberdade de escolha: escolas conveniadas, cívico-militares e regulamentação do homeschooling",
    "Ampliar pluralidade de modelos educacionais, incluindo escolas cívico-militares e homeschooling regulamentado.",
    "🟡",
    "Ponto factual/jurídico: o ensino domiciliar (homeschooling) hoje NÃO tem previsão legal expressa e o STF, em 2018 (RE 888.815), decidiu que cabe ao Congresso — não ao Judiciário ou diretamente às famílias — regulamentá-lo, dada a obrigatoriedade constitucional de matrícula escolar (art. 208, CF); a proposta está, portanto, tecnicamente correta ao pedir 'regulamentação' via lei. Escolas cívico-militares já existem e são legais (parceria entre secretarias de educação e Forças Armadas), mas seu modelo pedagógico é tema legitimamente contestado entre educadores.",
    "Homeschooling é regulamentado e amplamente praticado nos EUA e em diversos países europeus (com regras variando de bastante permissivas, como nos EUA, a mais restritivas, como na Alemanha, onde é proibido salvo exceções).")

add(C_ZEMA, "Educação", "Educação Básica > Ampliar atendimento a estudantes com deficiência e TEA em ambientes inclusivos",
    "Plano educacional individualizado obrigatório e opção de matrícula em escolas especializadas.",
    "🟢",
    "Proposta dentro do ordenamento (Lei Brasileira de Inclusão), com ênfase em ampliar a opção da família entre inclusão plena e escola especializada — tema tecnicamente debatido entre educadores inclusivistas e famílias que preferem atendimento especializado, mas a proposta busca acomodar ambas as visões.",
    "")

# =========================================================================
# ZEMA — EDUCAÇÃO SUPERIOR, CIÊNCIA E TECNOLOGIA
# =========================================================================

add(C_ZEMA, "Educação", "Educação Superior > Critérios técnicos para escolha de reitores, substituindo eleição interna",
    "Substituir eleição interna de reitores por processo técnico e transparente com conselhos externos.",
    "🔴",
    "Ponto jurídico: a autonomia universitária, incluindo a gestão democrática (frequentemente exercida via eleição de reitores pela comunidade acadêmica), é garantida pelo art. 207, CF ('as universidades gozam de autonomia didático-científica, administrativa e de gestão financeira e patrimonial'). Substituir integralmente a eleição por escolha técnica externa, sem participação da comunidade universitária, pode ser questionado como violação dessa autonomia constitucional — tema que já gerou disputas judiciais em casos de universidades federais.",
    "")

add(C_ZEMA, "Educação", "Educação Superior > Financiamento por desempenho acadêmico e empregabilidade de egressos",
    "Criar incentivos financeiros a universidades/institutos federais com base em indicadores de qualidade e empregabilidade.",
    "🟡",
    "Tema tecnicamente contestado: financiamento vinculado a empregabilidade favorece cursos com retorno de mercado mais imediato, mas pode penalizar áreas de humanidades e ciências básicas com retorno social não capturado por métricas de emprego — debate real na literatura de política de C&T.",
    "Reino Unido usa o REF (Research Excellence Framework) para vincular parte do financiamento universitário a avaliação de qualidade e impacto, mas com metodologia mais ampla do que apenas 'empregabilidade'.")

add(C_ZEMA, "Educação", "Educação Superior > Permitir separação entre docência e pesquisa nas universidades federais",
    "Permitir professores e pesquisadores de excelência sem exigir acúmulo das duas funções.",
    "🟢",
    "Proposta técnica dentro do ordenamento; hoje o modelo de dedicação exclusiva combina ensino e pesquisa por padrão, mas nada impede legalmente a criação de carreiras específicas.",
    "")

add(C_ZEMA, "Educação", "Educação Superior > Ampliar transparência de recursos de inovação (Lei do Bem, Finep, CNPq)",
    "Publicar em formato aberto beneficiários e resultados de recursos públicos de inovação.",
    "🟢",
    "Proposta de transparência, dentro do ordenamento (Lei de Acesso à Informação).",
    "")

# =========================================================================
# ZEMA — SAÚDE
# =========================================================================

add(C_ZEMA, "Saúde", "Saúde > Registro nacional de saúde unificado sob controle do cidadão",
    "Centralizar histórico clínico em prontuário eletrônico nacional interoperável.",
    "🟢",
    "Proposta técnica consensual, alinhada à Estratégia de Saúde Digital do Ministério da Saúde já em curso.",
    "Reino Unido (NHS) e Estônia têm sistemas de prontuário eletrônico nacional avançados, frequentemente citados como referência.")

add(C_ZEMA, "Saúde", "Saúde > Reduzir filas do SUS por meio de parcerias com clínicas e hospitais privados",
    "Contratar capacidade ociosa do setor privado para reduzir filas de consultas, exames e cirurgias do SUS.",
    "🟡",
    "Tema legitimamente contestado: uso de capacidade privada complementar ao SUS já é previsto no art. 199, §1º, CF ('as instituições privadas poderão participar de forma complementar do sistema único de saúde'), portanto dentro do ordenamento. Mas há debate real entre quem vê isso como solução pragmática para filas e quem teme que amplie a dependência estrutural do SUS ao setor privado, drenando recursos e enfraquecendo a rede pública própria no longo prazo.",
    "")

add(C_ZEMA, "Saúde", "Saúde > Expandir PPPs, concessões e OS na gestão de hospitais e UPAs",
    "Ampliar parcerias público-privadas na construção e gestão de unidades de saúde.",
    "🟡",
    "Modelo de Organizações Sociais (OS) na saúde já é amplamente usado no Brasil (ex: São Paulo desde os anos 1990) e validado pelo STF (ADI 1923) — dentro do ordenamento. Tema segue contestado entre gestores que apontam ganhos de eficiência e críticos que apontam menor transparência de contratos de OS comparado à administração direta.",
    "")

add(C_ZEMA, "Saúde", "Saúde > Modernizar regulação da ANS para ampliar opções de planos de saúde (planos segmentados, mais baratos)",
    "Permitir planos de saúde com cobertura variável e compartilhamento de custos flexível.",
    "🟡",
    "Tema legitimamente contestado: planos mais baratos com cobertura segmentada podem ampliar acesso a quem hoje não tem plano nenhum, mas críticos (incluindo associações de defesa do consumidor) temem fragmentação de cobertura e desproteção em casos graves — debate técnico real sobre desenho regulatório, não resposta única.",
    "Nos EUA, planos de saúde com franquias e coparticipação variável são o modelo dominante; a experiência americana é frequentemente citada tanto por defensores (mais opções) quanto por críticos (alto custo final e desigualdade de acesso) dessa proposta.")

add(C_ZEMA, "Saúde", "Saúde > Critérios técnicos vinculantes para decisões judiciais em saúde (reduzir judicialização)",
    "Protocolos clínicos obrigatórios para reduzir insegurança jurídica na regulação da saúde.",
    "🟡",
    "Tema tecnicamente contestado: a judicialização da saúde é reconhecida como problema de gestão (o STF já reconheceu repercussão geral sobre o tema, Tema 6), mas limitar decisões judiciais individuais por protocolo rígido pode ser questionado quando o protocolo não contempla casos excepcionais — tensão real entre previsibilidade orçamentária e direito individual à saúde (art. 196, CF).",
    "")

add(C_ZEMA, "Saúde", "Saúde > Ampliar cuidados paliativos e fim de vida humanizado",
    "Garantir acesso a cuidados paliativos com alívio da dor e suporte emocional.",
    "🟢",
    "Proposta consensual, dentro do ordenamento e amplamente recomendada por sociedades médicas.",
    "")

add(C_ZEMA, "Desenvolvimento Social", "Saúde > Internação involuntária de dependentes de drogas em situação de rua",
    "Estruturar programa para internação involuntária de dependentes químicos que impedem ressocialização.",
    "🟡",
    "Ponto factual importante: a internação involuntária de dependentes químicos JÁ é legal no Brasil desde 2019 (Lei 13.840/2019, que alterou a Lei de Drogas), mediante avaliação médica e pedido de familiar/responsável — a proposta não cria instituto novo, mas amplia/estrutura sua aplicação em nível nacional. Tema legitimamente contestado entre abordagem de redução de danos (crítica à internação forçada, defende autonomia do usuário) e abordagem de proteção compulsória (defende intervenção estatal em casos de risco grave à vida).",
    "Portugal é a referência internacional mais citada em política de drogas, mas seu modelo (desde 2001) é de descriminalização do uso com encaminhamento a tratamento voluntário, não internação compulsória — modelo distinto do proposto. Nos EUA, várias cidades (San Francisco, Nova York) vêm expandindo internação involuntária para moradores de rua com transtornos graves, em tendência similar à proposta do Zema.")

# =========================================================================
# ZEMA — DESENVOLVIMENTO SOCIAL
# =========================================================================

add(C_ZEMA, "Desenvolvimento Social", "Desenvolvimento Social > Suspender Bolsa Família de quem recusa trabalho ou não estuda",
    "Condicionar permanência de adultos saudáveis no Bolsa Família a busca de emprego/qualificação, com exceção para cuidadores.",
    "🟡",
    "Tema ideológico legitimamente contestado sobre desenho de programas de transferência de renda: condicionalidades de contrapartida têm defensores (incentivo à autonomia, combate à 'armadilha da pobreza') e críticos (risco de punir quem não encontra vaga por fatores fora de seu controle, como mercado de trabalho local ou falta de creche) — o próprio Bolsa Família já tem condicionalidades (frequência escolar, vacinação), mas não de busca ativa de emprego.",
    "Reino Unido (Universal Credit) e EUA (TANF, 'welfare to work') usam condicionalidades de busca de emprego para benefícios sociais, com resultados amplamente debatidos na literatura sobre pobreza — redução de dependência em alguns casos, mas também relatos de famílias que perdem acesso sem conseguir emprego efetivo.")

add(C_ZEMA, "Desenvolvimento Social", "Desenvolvimento Social > Prêmio de R$5 mil para famílias que saem do Bolsa Família",
    "Conceder prêmio a famílias que superam o limite de renda e deixam o programa.",
    "🟢",
    "Proposta concreta e de desenho técnico razoável, com incentivo claro à saída do programa.",
    "")

add(C_ZEMA, "Desenvolvimento Social", "Desenvolvimento Social > Proibir barracas/abrigos improvisados em espaços públicos",
    "Facilitar remoção de acampamentos de moradores de rua em vias e praças, com encaminhamento a abrigos.",
    "🟡",
    "Tema ideológico legitimamente contestado: remoção de acampamentos de rua tem defensores (ordem urbana, segurança) e críticos (organizações de direitos humanos apontam risco de criminalização da pobreza sem garantia efetiva de vaga em abrigo adequado antes da remoção) — a proposta condiciona à existência de encaminhamento, o que atenua mas não elimina a controvérsia sobre a implementação prática.",
    "Cidades como São Francisco e Nova York (EUA) adotaram políticas de remoção de acampamentos combinadas com oferta de abrigo, com resultados contestados por organizações de moradores de rua sobre a adequação da oferta de vagas antes da remoção.")

add(C_ZEMA, "Desenvolvimento Social", "Desenvolvimento Social > Moradia de interesse social 'housing first' com aluguel social",
    "Ampliar projetos de aluguel social como ponto de partida para ressocialização de pessoas em situação de rua.",
    "🟢",
    "Modelo tecnicamente bem avaliado na literatura internacional sobre política de moradia para população em situação de rua.",
    "'Housing First' é modelo desenvolvido nos EUA (Pathways to Housing, anos 1990) e adotado com sucesso documentado na Finlândia, que reduziu significativamente o número de moradores de rua ao priorizar moradia incondicional antes de outras intervenções — referência internacional de política bem-sucedida.")

add(C_ZEMA, "Desenvolvimento Social", "Desenvolvimento Social > Facilitar uso do solo urbano (revisão de zoneamento) para baratear moradia",
    "Remover restrições de zoneamento que impedem adensamento em áreas centrais estruturadas.",
    "🟢",
    "Proposta tecnicamente bem fundamentada na literatura de economia urbana sobre relação entre restrições de zoneamento e preço da moradia.",
    "Japão (Tóquio) é referência internacional de flexibilização de zoneamento associada a preços de moradia mais estáveis comparados a outras grandes metrópoles globais com regras mais restritivas (ex: São Francisco, Londres).")

add(C_ZEMA, "Desenvolvimento Social", "Desenvolvimento Social > Reformular Minha Casa Minha Vida priorizando localização com infraestrutura",
    "Priorizar investimentos do MCMV em áreas com infraestrutura e serviços já instalados.",
    "🟢",
    "Diagnóstico consensual entre urbanistas: o modelo atual do MCMV é frequentemente criticado por construir em periferias distantes de empregos e serviços — proposta tecnicamente sólida.",
    "")

# =========================================================================
# ZEMA — ESPORTE, CULTURA E TURISMO
# =========================================================================

add(C_ZEMA, "Cultura", "Esporte > Reduzir dependência de emendas parlamentares no Ministério do Esporte",
    "Ampliar captação privada e condicionar repasses a critérios de governança e resultados.",
    "🟢",
    "Proposta técnica de melhoria de gestão, dentro do ordenamento.",
    "")

add(C_ZEMA, "Cultura", "Cultura e Turismo > Concentrar Lei Rouanet em artistas locais, limitando grandes produtores consolidados",
    "Focar mecanismos de financiamento cultural em produção regional, com limites de captação para grandes nomes.",
    "🟡",
    "Tema de política cultural legitimamente contestado: limitar acesso de grandes produtores à Lei Rouanet tem defensores (redistribuição, descentralização) e críticos (setores que argumentam que grandes produções também geram emprego e vitrine internacional) — debate técnico sobre desenho de incentivo fiscal cultural.",
    "")

add(C_ZEMA, "Cultura", "Cultura e Turismo > Modernizar tombamento, reduzindo restrições desnecessárias à propriedade",
    "Revisar institutos de proteção do patrimônio histórico para equilibrar preservação e direitos de propriedade.",
    "🟡",
    "Tema legitimamente contestado entre preservacionistas do patrimônio histórico e defensores de flexibilização de restrições ao direito de propriedade sobre imóveis tombados.",
    "")

add(C_ZEMA, "Cultura", "Cultura e Turismo > Concessão de parques nacionais ao setor privado para turismo",
    "Conceder gestão de parques nacionais e atrativos naturais ao setor privado.",
    "🟡",
    "Tema legitimamente contestado: concessão de parques já é legal e praticada (ex: Parque Nacional do Iguaçu), mas ampliação da concessão privada de áreas de conservação levanta debate entre gestão profissionalizada e risco de mercantilização excessiva de áreas protegidas.",
    "Parques nacionais dos EUA usam concessões privadas para hospedagem e serviços dentro das unidades há décadas (modelo NPS concessions), com regulação rígida sobre uso da terra que segue sendo pública.")

# =========================================================================
# ZEMA — REFORMA INSTITUCIONAL
# =========================================================================

add(C_ZEMA, "Reforma Institucional", "Reforma Institucional > Descriminalizar injúria/difamação (cível) e revogar crime de desacato",
    "Deslocar injúria/difamação para esfera cível e revogar o crime de desacato.",
    "🟢",
    "O crime de desacato já é tratado como incompatível com a Convenção Americana de Direitos Humanos pela Corte Interamericana e pelo próprio STJ, que decidiu por sua descriminalização em 2016 (embora o STF não tenha pacificado definitivamente o tema em controle concentrado) — proposta alinhada a essa tendência jurisprudencial.",
    "")

add(C_ZEMA, "Reforma Institucional", "Reforma Institucional > Proibir censura nas redes sociais; vedar exclusão de perfis por decisão judicial ou de plataformas",
    "Vedar moderação de opiniões e exclusão de perfis, inclusive por ordem judicial, substituindo por retratação/indenização.",
    "🔴",
    "Ponto jurídico relevante: vedar toda remoção de conteúdo 'inclusive por determinação judicial' pode conflitar com o próprio Poder Judiciário em casos de discurso de ódio, incitação à violência, desinformação eleitoral grave ou CSAM (abuso sexual infantil), que hoje podem ser objeto de ordem judicial de remoção com base em jurisprudência do STF (ex: julgamento do Marco Civil da Internet, Tema 987/2025) — uma vedação absoluta e sem exceções, tal como redigida, tensiona com outros direitos fundamentais (proteção de crianças, honra, processo eleitoral) que o próprio ordenamento também protege.",
    "Nos EUA, a Primeira Emenda dá proteção muito ampla à liberdade de expressão, incluindo forte resistência a remoção judicial de conteúdo — mas mesmo lá há exceções bem estabelecidas (incitação iminente à violência, obscenidade envolvendo menores, difamação) que uma vedação 'absoluta' também precisaria acomodar.")

add(C_ZEMA, "Reforma Institucional", "Reforma Institucional > Proibir censura prévia constitucionalmente; despolitizar concessão de rádio/TV",
    "Reforçar proibição de censura prévia e acabar com publicidade estatal como instrumento político.",
    "🟢",
    "Proposta alinhada ao art. 220, §2º, CF, que já veda censura prévia — reforça garantia já existente.",
    "")

add(C_ZEMA, "Reforma Institucional", "Reforma Institucional > Estimular união de municípios sem sustentação financeira",
    "Programa de fusão progressiva de municípios pequenos para ganhar escala de serviços.",
    "🟡",
    "Fusão de municípios exige plebiscito local (art. 18, §4º, CF) — não pode ser imposta de cima para baixo, apenas incentivada; a proposta em si é tecnicamente correta ao falar em 'estimular', mas a experiência histórica mostra forte resistência política local a fusões, ainda que financeiramente racionais.",
    "")

add(C_ZEMA, "Reforma Institucional", "Reforma Institucional > Redistribuir vagas da Câmara por população, sem aumentar total de deputados",
    "Corrigir distorção de representação por estado sem ampliar o número total de cadeiras.",
    "🟢",
    "Tecnicamente correto: hoje há um limite constitucional de 8 a 70 deputados por estado (art. 45, §1º, CF) que gera sub-representação de estados populosos (SP) e sobre-representação de estados pequenos — redistribuição dentro do teto de 513 é possível por lei complementar, sem necessidade de Emenda.",
    "Alemanha e a maioria das democracias distribuem cadeiras parlamentares proporcionalmente à população, sem teto mínimo tão distorcivo quanto o brasileiro.")

add(C_ZEMA, "Reforma Institucional", "Reforma Institucional > Adotar voto distrital misto (dois votos, como na Alemanha)",
    "Substituir proporcional de lista aberta por sistema distrital misto com voto no distrito e no partido.",
    "🟡",
    "Reforma do sistema eleitoral é tema recorrente e legitimamente contestado no Brasil há décadas — tecnicamente viável por Emenda/lei, mas sem consenso sobre seus efeitos (aproximação do eleitor versus risco de fragmentação regional ou fortalecimento de currais eleitorais locais).",
    "Alemanha usa o sistema distrital misto (Mixed-Member Proportional) desde 1949, com metade das cadeiras por distrito e metade por lista partidária — é o modelo internacional mais citado nesse debate, embora funcione dentro de um contexto partidário e federativo distinto do brasileiro.")

add(C_ZEMA, "Reforma Institucional", "Reforma Institucional > Extinguir Fundo Partidário e Fundo Eleitoral, substituindo por financiamento privado",
    "Acabar com financiamento público de campanhas, permitindo doações de pessoas físicas e jurídicas.",
    "🔴",
    "Ponto jurídico central: o STF já decidiu, na ADI 4650 (2015), que doações de PESSOAS JURÍDICAS (empresas) a campanhas eleitorais são inconstitucionais, por violarem o princípio da igualdade política e o risco de captura do processo eleitoral pelo poder econômico. A proposta de permitir 'doações por pessoas físicas e jurídicas' contraria diretamente esse precedente vinculante e exigiria não apenas lei, mas a reversão de entendimento consolidado do próprio STF (ou Emenda Constitucional que enfrentasse a mesma objeção principiológica). A parte de extinguir o financiamento público, por si só, não tem o mesmo problema jurídico.",
    "Nos EUA, doações corporativas diretas a candidatos federais também são proibidas desde 1907 (Tillman Act), mas corporações podem gastar de forma 'independente' via PACs e Super PACs após a decisão Citizens United (2010) da Suprema Corte — um modelo que gerou décadas de debate sobre influência do dinheiro na política americana, frequentemente citado como alerta pelos críticos dessa proposta.")

add(C_ZEMA, "Reforma Institucional", "Reforma Institucional > Autorizar candidaturas independentes, sem exigência de filiação partidária",
    "Permitir que cidadãos disputem eleições sem filiação a partido político.",
    "🟢",
    "Tecnicamente possível via Emenda Constitucional (hoje o art. 14, §3º, V, CF exige filiação partidária) — o próprio STF já negou, em 2015 (RE 833.398), que existisse esse direito sem mudança constitucional, mas a via de Emenda está aberta e é usada em outras democracias.",
    "Chile e alguns países latino-americanos permitem candidaturas independentes; nos EUA também existem (embora seja estruturalmente difícil competir fora do sistema bipartidário). A Alemanha permite candidaturas independentes em distritos, mediante coleta mínima de assinaturas (200 votos no distrito).")

add(C_ZEMA, "Reforma Institucional", "Reforma Institucional > Limitar emendas parlamentares a percentual do orçamento discricionário",
    "Reduzir espaço orçamentário das emendas parlamentares e condicionar a critérios técnicos.",
    "🟡",
    "Tema politicamente sensível: emendas parlamentares hoje são tema de intenso litígio entre Executivo, Legislativo e STF (que já impôs regras de transparência às emendas Pix/relator em 2024) — limitar seu volume por lei é tecnicamente possível, mas encontra forte resistência do próprio Congresso, que aprovaria a medida.",
    "")

# =========================================================================
# ZEMA — DEFESA E SEGURANÇA NACIONAL
# =========================================================================

add(C_ZEMA, "Defesa Nacional", "Defesa e Segurança Nacional > Integração real entre Marinha, Exército e Aeronáutica via Estado-Maior Conjunto",
    "Promover doutrina de operações conjuntas entre as três Forças.",
    "🟢",
    "Proposta técnica consensual entre especialistas em defesa, dentro do ordenamento — o Estado-Maior Conjunto das Forças Armadas já existe (criado em 2010) e a proposta busca fortalecê-lo.",
    "")

add(C_ZEMA, "Defesa Nacional", "Defesa e Segurança Nacional > Segurança jurídica para agentes da Abin portarem armas e terem identidades de cobertura",
    "Garantir porte de arma e identidades falsas para agentes de inteligência em operações.",
    "🟡",
    "Tema tecnicamente sensível: identidades de cobertura para agentes de inteligência são práticas usuais em serviços de inteligência de diversos países, mas no Brasil geram debate sobre limites de controle e fiscalização (agências de inteligência tiveram episódios de uso indevido denunciados nos últimos anos) — segurança jurídica para a atividade é legítima, mas o desenho de controles é tema de disputa técnica.",
    "CIA (EUA), MI6 (Reino Unido) e a maioria dos serviços de inteligência do mundo usam identidades de cobertura como prática padrão, geralmente sob supervisão parlamentar específica — ponto que a proposta não detalha para o caso brasileiro.")

add(C_ZEMA, "Defesa Nacional", "Defesa e Segurança Nacional > Cooperação internacional (EUA e países sul-americanos) contra facções terroristas",
    "Coordenar com EUA e países vizinhos inteligência e ação contra PCC, CV e outras facções.",
    "🟡",
    "Cooperação internacional de segurança é instrumento legítimo e usado globalmente, mas cooperação estreita com os EUA em ações de segurança interna é tema politicamente sensível no Brasil, dada a tradição histórica de soberania sobre segurança pública doméstica — ponto de disputa política real, não apenas técnica.",
    "")


# =========================================================================
# RENAN SANTOS (MISSÃO) — LIVRO AMARELO
# =========================================================================

C_MISSAO = "Renan Santos (Missão)"

add(C_MISSAO, "Finanças Públicas", "I. Ajuste Fiscal > PEC de Transição (PEC do Equilíbrio Fiscal de Kataguiri): desindexar benefícios do salário mínimo",
    "Desindexar benefícios previdenciários/assistenciais do salário mínimo (corrigir só pela inflação); desvincular pisos de saúde/educação da receita.",
    "🟡",
    "Tecnicamente possível via Emenda Constitucional (é o que a própria proposta já prevê, com base em PEC já protocolada por deputado), mas desvincular os pisos constitucionais de saúde e educação da receita é tema estruturalmente contestado: pode gerar disciplina fiscal (a favor) ou abrir caminho para cortes profundos nessas áreas em anos de aperto orçamentário (contra) — ambos os argumentos são tecnicamente válidos e debatidos por economistas de diferentes correntes.",
    "Desindexação de benefícios sociais da inflação/salário mínimo foi usada em ajustes fiscais de vários países em crise (Grécia e Portugal pós-2010, sob supervisão do FMI/UE) — geralmente controversa e associada a forte custo social de curto prazo.")

add(C_MISSAO, "Gestão Pública", "I. Ajuste Fiscal > Reforma do funcionalismo com fim de supersalários; nova lei complementar das finanças públicas",
    "Racionalizar superávit financeiro, reformar funcionalismo, mudar regras de emendas parlamentares, reduzir isenções fiscais.",
    "🟢",
    "Conjunto de propostas técnicas (baseadas no caderno do CDPP com mais de 50 pesquisadores), dentro do ordenamento e com bom nível de detalhamento fiscal comparado a outros planos analisados.",
    "")

add(C_MISSAO, "Segurança Pública", "II. Segurança Pública > Adoção do Direito Penal do Inimigo (DPI) como framework jurídico contra o crime organizado",
    "Adotar a doutrina do jurista alemão Günther Jakobs, com regime penal distinto ('inimigo') para membros de facções, incluindo retirada de direitos políticos/civis, inversão do ônus da prova e restrição de liberdade de locomoção por mera afiliação comprovada.",
    "🔴",
    "Este é o ponto mais grave de todo o conjunto de planos analisados até aqui. O 'Direito Penal do Inimigo' é doutrina amplamente criticada na dogmática penal (inclusive por penalistas de direita e esquerda) por criar duas categorias de seres humanos perante a lei — cidadão e 'não-pessoa' — o que colide frontalmente com o princípio da dignidade da pessoa humana (art. 1º, III, CF, fundamento da República) e da igualdade (art. 5º, caput). Presumir ilicitude de bens 'até prova em contrário' inverte o ônus da prova em matéria penal, contrariando a presunção de inocência (art. 5º, LVII, CF), cláusula pétrea. Retirar direitos políticos e civis por mera filiação comprovada a uma organização, sem individualização da conduta e do resultado lesivo de cada membro, tensiona com o princípio da responsabilidade penal pessoal. O documento reconhece explicitamente a controvérsia e tenta justificá-la, mas a proposta, tal como redigida, dificilmente sobreviveria a controle de constitucionalidade nos termos atuais da CF/88.",
    "A doutrina de Jakobs (1985, revisitada após o 11/9) nunca foi formalmente adotada como framework jurídico integral por nenhuma democracia consolidada — é usada como referência teórica em debates acadêmicos sobre legislação antiterrorismo, mas sua aplicação prática mais próxima é o regime de exceção de Bukele em El Salvador, hoje sob investigação por 'crimes contra a humanidade' segundo ONGs de direitos humanos, com detenções em massa sem provas suficientes documentadas.")

add(C_MISSAO, "Segurança Pública", "II. Segurança Pública > Estado de Defesa e Lei Antifacção: banimento judicial, dissolução de entidades infiltradas, tribunais especializados",
    "Decretar Estado de Defesa em áreas dominadas por facções; criar Lei Antifacção com tribunais especializados e federalização de casos.",
    "🟡",
    "O Estado de Defesa já é instrumento constitucional (art. 136, CF), mas seu uso reiterado por decreto para retomada territorial permanente extrapola o caráter excepcional e temporário previsto (30 dias, prorrogável uma vez). Tribunais especializados com competência concentrada e magistrados com 'proteção especial' é tema tecnicamente contestado quanto à compatibilidade com o juiz natural (art. 5º, LIII, CF).",
    "")

add(C_MISSAO, "Segurança Pública", "II. Segurança Pública > Superprisões de segurança máxima no modelo CECOT salvadorenho",
    "Construir superpresídios remotos com blindagem eletromagnética e biometria contínua para lideranças de facções condenadas.",
    "🟡",
    "Já existe base legal para presídios federais de segurança máxima (RDD, Lei 10.792/2003); a proposta amplia esse instrumento inspirando-se explicitamente no CECOT de El Salvador, cujas condições de confinamento (sem visitas, sem programas de reabilitação) são questionadas por organizações de direitos humanos internacionais.",
    "O CECOT salvadorenho é hoje a referência mais citada globalmente para esse tipo de instalação, mas as condições de confinamento relatadas (ausência de individualização de pena e de qualquer perspectiva de reintegração social) tensionam com padrões internacionais de direitos humanos carcerários (Regras de Mandela da ONU).")

add(C_MISSAO, "Segurança Pública", "II. Segurança Pública > Monitoramento com drones, reconhecimento facial e dados genéticos",
    "Implementar rede de drones, totens de denúncia, reconhecimento facial em tempo real e uso de dados genéticos para resolução de crimes.",
    "🟡",
    "Tecnicamente factível, mas o uso de reconhecimento facial em tempo real por forças de segurança é tema ativamente contestado no mundo todo por seu histórico de alta taxa de falsos positivos em populações não-brancas, o que pode gerar prisões indevidas — debate real entre eficiência de policiamento preditivo e risco de discriminação algorítmica, sem solução técnica pacífica até o momento.",
    "Cidades como São Francisco (EUA) e países da União Europeia restringiram ou baniram o uso de reconhecimento facial em tempo real por forças policiais, citando risco de vigilância em massa e discriminação; já a China usa a tecnologia extensivamente, associada por organizações internacionais a violações de direitos humanos.")

add(C_MISSAO, "Reforma Institucional", "III. Pacto Federativo > Grande Consolidação Municipal: fusão de até 70% dos municípios (5.570 → ~1.656)",
    "Fundir municípios fiscalmente inviáveis em unidades maiores, seguindo critérios de viabilidade fiscal, geográfica, econômica e urbana, preservando sedes antigas como distritos.",
    "🟡",
    "Ponto jurídico central: a CF exige plebiscito das populações diretamente interessadas para qualquer fusão de municípios (art. 18, §4º) — a proposta reconhece isso implicitamente ('não será imposição de Brasília'), mas 'estimular' uma fusão em massa de milhares de municípios sem que cada plebiscito seja aprovado localmente esbarra num obstáculo político real: historicamente, populações locais tendem a rejeitar perda de autonomia municipal em consultas desse tipo, mesmo quando a viabilidade fiscal é claramente comprometida. Tecnicamente ambiciosa e bem fundamentada em dados, mas de viabilidade política incerta na escala proposta.",
    "Japão promoveu fusões municipais massivas nas décadas de 1950, 1960 e 2000 (Heisei Mergers), reduzindo o número de municípios de ~3.200 para ~1.700 entre 1999-2007 — mas em grande parte por forte indução financeira do governo central, não por imposição direta. Dinamarca (2007) e Portugal também promoveram fusões, sempre com desenho de incentivos graduais em vez de fusão compulsória imediata.")

add(C_MISSAO, "Combate à Corrupção", "IV. Lei de Responsabilidade Gerencial > Comissariado Federal de Gestão Pública com Comissários Municipais",
    "Autarquia federal, independente como o Banco Central, com comissários alocados em municípios para fiscalizar em tempo real o uso de recursos federais.",
    "🟡",
    "Proposta institucionalmente inovadora, mas de constitucionalidade incerta: alocar agentes federais com poder de fiscalização direta e permanente sobre a execução orçamentária municipal tensiona com a autonomia municipal (art. 18, CF) — dependendo do desenho, pode ser interpretada como intervenção federal disfarçada, instituto que a CF já disciplina de forma taxativa e excepcional (art. 34-35, CF).",
    "")

add(C_MISSAO, "Combate à Corrupção", "IV. Lei de Responsabilidade Gerencial > Cláusula Antimáfia: STJ pode dissolver administração municipal capturada pelo crime",
    "Permitir ao STJ decretar dissolução de mandato eletivo municipal capturado por facções/milícias, com gestão por comissão federal por até 24 meses.",
    "🔴",
    "Ponto jurídico: extinguir mandato eletivo de prefeito/vereadores por decisão do STJ, sem processo de cassação pelo Legislativo local ou pela Justiça Eleitoral (competência hoje atribuída ao TSE/TREs, não ao STJ, para questões de mandato) e sem processo de impeachment específico, colide com a forma federativa e o princípio de que mandatos eletivos só se extinguem por cassação, renúncia, morte ou condenação transitada em julgado com perda de direitos políticos — criar uma via sumária de dissolução por decisão de tribunal superior é uma inovação institucional grave sem precedente no ordenamento brasileiro e provavelmente inconstitucional tal como formulada.",
    "A 'Lei Antimáfia' italiana (Lei 221/1991) prevê a dissolução de câmaras municipais infiltradas pela máfia (scioglimento per infiltrazione mafiosa) por decreto do Presidente da República, mediante inquérito prefeitural e parecer de comissão — é o modelo mais citado e existe há mais de 30 anos na Itália, mas dentro de um desenho constitucional italiano distinto do brasileiro, com controle prévio por comissão de inquérito, não decisão direta e sumária de um tribunal superior.")

add(C_MISSAO, "Combate à Corrupção", "IV. Lei de Responsabilidade Gerencial > Financiamento partidário vinculado à qualidade gerencial dos prefeitos",
    "Vincular repasse do Fundo Partidário/Eleitoral ao desempenho de gestão dos prefeitos eleitos pelo partido.",
    "🟡",
    "Tecnicamente inovador e sem prejuízo jurídico evidente para o desenho do fundo em si, mas a operacionalização (o que conta como 'indicador vermelho', quem audita, com que instância de recurso) não está detalhada — sem esse desenho, o risco é de uso político-discricionário do critério contra adversários.",
    "")

add(C_MISSAO, "Desenvolvimento Econômico", "V. Economia e Assistencialismo > Frentes Cidadãs substituindo o Bolsa Família por frentes de trabalho",
    "Substituir o Bolsa Família por um modelo de frentes de trabalho para projetos de bem público, incentivando inserção no mercado formal.",
    "🟡",
    "Tema ideológico legitimamente contestado, no mesmo campo de debate já mencionado para outros planos: contrapartida de trabalho para benefício social tem defensores (incentivo à autonomia) e críticos (risco de excluir quem não consegue exercer trabalho por doença, cuidado de dependentes ou ausência de vagas) — 'substituir' integralmente o Bolsa Família, e não apenas complementá-lo com condicionalidades, é uma ruptura mais radical do que a proposta de condicionalidade de Zema no mesmo tema.",
    "Programas de 'workfare' (trabalho em troca de benefício) existem nos EUA (WPA histórico, e hoje em versões estaduais do TANF) e na Argentina (Plano Jefes y Jefas, pós-2001) — resultados mistos, com sucesso em geração de renda emergencial mas questionamentos sobre efetividade de reinserção permanente no mercado formal.")

add(C_MISSAO, "Infraestrutura", "VI. Infraestrutura > Missão Rondon: ferrovias, portos, energia, licenciamento acelerado (LAE)",
    "Ampliar malha ferroviária para 40 mil km, expandir portos do Norte/Nordeste, resolver curtailment de energia renovável, usar Licença Ambiental Especial para acelerar projetos estratégicos.",
    "🟢",
    "Conjunto de propostas tecnicamente bem fundamentado em dados (déficit de investimento em infraestrutura, curtailment de energia eólica/solar no Nordeste), dentro do ordenamento (a LAE já foi criada pela Lei Geral do Licenciamento Ambiental, Lei 15.190/2025).",
    "")

add(C_MISSAO, "Saúde", "VII. Saúde > ENER (fila de saúde por risco clínico, não ordem cronológica); PRONTO (prontuário nacional interoperável)",
    "Substituir fila cronológica por fila baseada em estratificação de risco clínico; criar prontuário eletrônico nacional interoperável; modelo Hub-and-Spoke regionalizado.",
    "🟢",
    "Reorganização de filas por critério de risco clínico já é praticada em protocolos de triagem hospitalar (Manchester, por exemplo) e não fere o princípio da universalidade do SUS (art. 196, CF) — proposta tecnicamente sólida, com precedente em prontuários eletrônicos internacionais.",
    "El Salvador é citado explicitamente como inspiração (sistema DoctorSV de telemedicina); Reino Unido (NHS) e Estônia são referências mais consolidadas internacionalmente em prontuário eletrônico nacional interoperável.")

add(C_MISSAO, "Cultura", "VIII. Cultura > Teto progressivo de captação na Lei Rouanet; reserva para novos talentos",
    "Estabelecer critérios objetivos de avaliação de projetos, teto progressivo de captação para grandes produtores e reserva de orçamento para novos talentos.",
    "🟢",
    "Proposta técnica de reforma de política de fomento cultural, dentro do ordenamento e com desenho concreto (teto, reserva de cotas para iniciantes).",
    "")

add(C_MISSAO, "Cultura", "VIII. Cultura > Fusão do Ministério da Cultura com o Ministério da Educação",
    "Reunificar Cultura e Educação em um único ministério.",
    "🟢",
    "Reorganização administrativa do Executivo, dentro do ordenamento — já foi assim entre 1985-1992 e novamente em outros períodos da história republicana, não é inédito.",
    "")

add(C_MISSAO, "Reforma Institucional", "VIII. Cultura > Código Unificado de Imprensa para preencher lacuna deixada pela não recepção da Lei de Imprensa de 1967",
    "Criar novo marco legal para a imprensa, com garantias e critérios de responsabilização, já que a antiga Lei de Imprensa não foi recepcionada pela CF/88.",
    "🟡",
    "Ponto factual correto: a Lei 5.250/1967 (Lei de Imprensa) foi de fato declarada não recepcionada pela CF/88 pelo STF (ADPF 130, 2009), deixando um vácuo regulatório real. Criar novo marco é tecnicamente viável, mas o desenho de 'critérios de responsabilização' para a imprensa é tema sensível que precisa evitar recriar controles estatais sobre o conteúdo jornalístico, sob pena de tensionar com a vedação à censura (art. 220, CF) — o próprio documento reconhece esse risco e se compromete com a liberdade de imprensa.",
    "")

add(C_MISSAO, "Educação", "IX. Educação > Modelo de escolas cívico-militares para escolas em situação crítica, com reavaliação do ECA",
    "Ampliar competência da União para impor modelo cívico-militar em escolas violentas, com código de conduta disciplinar e revisão do ECA.",
    "🔴",
    "Escolas cívico-militares já existem e são legais como opção voluntária pactuada entre secretarias estaduais/municipais e Forças Armadas — mas a proposta aqui é de 'imposição' pela União em escolas específicas, o que amplia por lei federal uma competência sobre educação básica hoje descentralizada (art. 211, CF, atribui aos municípios prioridade no ensino fundamental e aos estados no médio). Mais grave: 'reavaliação do ECA' com 'implicações punitivas' para crianças e adolescentes, no contexto de imposição de disciplina militar em escolas de regiões pobres/violentas, levanta sério risco de violação a direitos da criança e do adolescente (art. 227, CF, e ECA), que estabelecem a proteção integral como princípio, não a punição disciplinar rígida como resposta a vulnerabilidade social.",
    "El Salvador é citado explicitamente como referência ('no que dá certo no Brasil e em El Salvador'). O uso de disciplina militar em escolas de regiões violentas tem paralelo em programas de 'escolas militarizadas' em alguns estados americanos e no próprio modelo brasileiro de colégios militares, mas a combinação com revisão punitiva do ECA é um elemento sem precedente direto em democracias consolidadas.")

add(C_MISSAO, "Educação", "IX. Educação > Abolir o sistema de cotas na educação brasileira; substituir por bolsas de mérito",
    "Extinguir cotas raciais/sociais no ensino superior, substituindo por sistema de bolsas por mérito acadêmico.",
    "🔴",
    "Ponto jurídico: o STF já validou a constitucionalidade das cotas raciais e sociais no ensino superior público por unanimidade na ADPF 186 (2012), e a Lei de Cotas (Lei 12.711/2012) foi reafirmada e ampliada em 2023 com apoio de amplo espectro político. Abolir integralmente as cotas é juridicamente possível apenas por via legislativa (revogação da lei), não é per se inconstitucional fazer essa escolha de política pública, mas contraria diretamente jurisprudência consolidada do STF sobre a legitimidade de ações afirmativas como instrumento de reparação e integração — o próprio Supremo fundamentou a validade das cotas exatamente nos princípios de igualdade material (não apenas formal) da Constituição, o que a proposta de 'abolir' não enfrenta em sua justificativa.",
    "")

add(C_MISSAO, "Educação", "IX. Educação > Substituir autonomia universitária por 'alinhamento estratégico'",
    "Reformar o ensino superior substituindo a autonomia universitária por um modelo de alinhamento estratégico com prioridades nacionais.",
    "🔴",
    "Ponto jurídico direto: a autonomia universitária (didático-científica, administrativa e de gestão financeira/patrimonial) é garantia expressa do art. 207, CF. 'Substituir' esse princípio constitucional por outro modelo de gestão, tal como formulado (sem especificar mecanismo), exigiria Emenda Constitucional e enfrentaria forte resistência doutrinária, já que a autonomia universitária é historicamente entendida como proteção contra ingerência política-ideológica do governo de turno sobre a produção acadêmica — o mesmo bem jurídico que a proposta de Zema sobre eleição de reitores também tensiona, mas aqui de forma ainda mais ampla e menos especificada.",
    "")

add(C_MISSAO, "Educação", "IX. Educação > Ranking de disciplina das escolas vinculado ao VAAR (mais recursos a escolas 'ordeiras')",
    "Vincular parte do financiamento por aluno (VAAR) a indicadores de disciplina escolar, centralizando competências na União.",
    "🟡",
    "Tema tecnicamente contestado: financiamento vinculado a métricas de 'ordem'/disciplina pode criar incentivo perverso de subnotificação de casos de violência escolar pelas próprias escolas (para não perder recursos), problema já documentado na literatura sobre indicadores de desempenho com consequência financeira direta.",
    "")

add(C_MISSAO, "Educação", "IX. Educação > Adoção universal do método fônico de alfabetização; modelo do Ceará",
    "Universalizar o sistema fônico de alfabetização e replicar nacionalmente o modelo de gestão educacional do Ceará.",
    "🟢",
    "O método fônico tem forte respaldo em evidências científicas (ciência cognitiva da leitura) e já está incorporado à Política Nacional de Alfabetização; o modelo cearense de gestão por resultados é hoje amplamente reconhecido como o de melhor desempenho educacional do Brasil — proposta tecnicamente sólida e consensual entre especialistas em educação.",
    "")

add(C_MISSAO, "Desenvolvimento Econômico", "X. Zonas Econômicas Especiais > ZEEs no Nordeste com regime tributário e regulatório próprio (Suape, Pecém, Aratu-Camaçari)",
    "Criar polos industriais com suspensão de direitos aduaneiros, licenciamento em até 15 dias e infraestrutura dedicada, inspirados em Shenzhen e Shannon.",
    "🟢",
    "Zonas Econômicas Especiais são instrumento consolidado e testado internacionalmente; a proposta usa mecanismos legais já existentes no Brasil (regime de IBS/CBS da LC 214/2025, PPPs, consórcios públicos) — tecnicamente bem fundamentada, ainda que a viabilidade de replicar o sucesso de Shenzhen dependa de fatores institucionais de execução de longo prazo mais do que do desenho legal em si.",
    "Shenzhen (China, criada em 1980) é o caso mais citado de sucesso de ZEE, tendo se tornado polo tecnológico global a partir de vila pesqueira. Shannon (Irlanda, 1959) é a primeira ZEE do mundo e referência para atração de manufatura leve/serviços. Ambos os casos tiveram décadas de continuidade institucional — fator que planos de governo de ciclo eleitoral de 4 anos têm dificuldade estrutural de garantir.")

add(C_MISSAO, "Desenvolvimento Social", "X. ZEEs > Reurbanização e desfavelização via ZEE em quatro fases (segurança, limpeza, infraestrutura, ZEE)",
    "Aplicar o modelo de ZEE à reurbanização de favelas, com fases sequenciais de segurança, limpeza urbana e infraestrutura.",
    "🟡",
    "Tratar reurbanização de favelas com o mesmo ferramental de atração de investimento industrial é abordagem pouco testada; a sequência 'segurança inicial' como primeira fase (antes de infraestrutura e regularização) levanta questão sobre o que exatamente essa 'segurança inicial' envolve em termos de presença de força policial/militar em comunidades — tema sensível não detalhado o suficiente para avaliação completa.",
    "Inspirada explicitamente em Shenzhen, na reurbanização do porto de Londres (London Docklands, anos 1980) e no complexo de Tanger Med (Marrocos) — casos de reconversão urbana e portuária bem documentados, mas nenhum deles envolveu remoção/reurbanização de favelas habitadas em escala como a proposta brasileira.")

add(C_MISSAO, "Desenvolvimento Econômico", "XI. Terras Raras e Indústria > PEC declarando terras raras questão de segurança nacional",
    "Blindar a política de terras raras contra descontinuidade eleitoral via Emenda Constitucional.",
    "🟡",
    "Tecnicamente possível como Emenda, mas 'blindar' uma política setorial específica na Constituição para protegê-la de mudanças por governos futuros é uma escolha de desenho institucional contestável — tensiona com o princípio de que cada governo eleito tem legitimidade para redefinir prioridades de política industrial, ainda que a intenção de dar previsibilidade a investidores seja compreensível.",
    "")

add(C_MISSAO, "Desenvolvimento Econômico", "XI. Terras Raras > Parcerias com EUA/UE para offtake e transferência tecnológica",
    "Acordos bilaterais com EUA e UE para compra de longo prazo e transferência de tecnologia em processamento de terras raras.",
    "🟢",
    "Proposta de política externa e industrial dentro da competência do Executivo, tecnicamente bem estruturada com referência a fóruns já em curso (Fórum Brasil-EUA sobre Minerais Críticos, 2026).",
    "")

add(C_MISSAO, "Agropecuária", "XII. Agricultura e Tecnologia > AgroBrasil 2030: fim de invasões, auditoria de assentamentos, endurecimento penal do esbulho",
    "Revogar Nota Técnica do MDA, auditar produtividade de 140 milhões de hectares de assentamentos e endurecer pena de esbulho possessório.",
    "🟡",
    "Endurecer legislação sobre esbulho possessório é matéria de lei ordinária, dentro do ordenamento. Já 'auditar e produtivizar' assentamentos já consolidados, sem detalhar o que acontece com famílias que não atingirem metas de produtividade em prazo determinado, é tema tecnicamente contestado sobre segurança da posse de famílias já assentadas há anos — risco de insegurança jurídica retroativa se não houver desenho cuidadoso de transição.",
    "")

add(C_MISSAO, "Agropecuária", "XII. Agricultura e Tecnologia > Marco de exploração mineral controlada em terras indígenas (fosfato/potássio)",
    "Construir no Congresso marco legal para exploração mineral de fertilizantes em terras indígenas.",
    "🔴",
    "Ponto jurídico: o art. 231, §3º, CF condiciona o aproveitamento de recursos minerais em terras indígenas à autorização do Congresso Nacional, ouvidas as comunidades afetadas, com garantia de participação nos resultados da lavra — a CF não veda a mineração em terras indígenas de forma absoluta, mas o STF tem tratado o tema com extrema cautela (a regulamentação desse dispositivo nunca foi votada, e o PL 191/2020 sobre o tema é um dos mais controversos do Congresso). Chamar a proposta de 'exploração controlada' sem detalhar o processo de consulta prévia às comunidades (exigência também do direito internacional, Convenção 169 da OIT, ratificada pelo Brasil) é uma simplificação que esconde um dos temas mais juridicamente sensíveis do direito constitucional brasileiro atual.",
    "")

add(C_MISSAO, "Desenvolvimento Econômico", "XII. Agricultura e Tecnologia > MBIA: redução de impostos sobre tecnologia; datacenters; ZEAIs (Zonas Econômicas de Alta Inteligência)",
    "Reduzir tributação sobre empresas de tecnologia, facilitar stock options, atrair datacenters e criar zonas regulatórias especiais para IA.",
    "🟢",
    "Conjunto de propostas de política de inovação dentro do ordenamento, com desenho técnico razoável (o Brasil de fato perdeu recentemente um investimento relevante de datacenter para a Argentina, mencionado no próprio documento).",
    "")

add(C_MISSAO, "Política Externa", "XIII. Política Externa > Brasil como 'árbitro do Sul Global'; integração lusófona; pragmatismo no BRICS+",
    "Posicionar o Brasil como mediador entre África, Ásia e América Latina; fortalecer laços com países de língua portuguesa; permanecer no BRICS extraindo benefícios sem subordinação à China.",
    "🟡",
    "Conjunto de objetivos de política externa legítimos e dentro da competência do Executivo. A postura de permanecer no BRICS (diferente de Zema, que propõe sair) mas 'evitar subordinação' à China é reconhecidamente difícil de operacionalizar dado o peso econômico chinês no bloco — mais uma aspiração estratégica do que um mecanismo concreto detalhado.",
    "")

add(C_MISSAO, "Política Externa", "XIII. Política Externa > Nuclearização brasileira: domínio completo do ciclo, incluindo reprocessamento",
    "Buscar autonomia completa do ciclo de combustível nuclear, incluindo capacidade de reprocessamento, como ativo de dissuasão estratégica.",
    "🟡",
    "Ponto de atenção pouco discutido no próprio documento: o Brasil é signatário do Tratado de Tlatelolco (1967), que proíbe armas nucleares na América Latina, e do Tratado de Não-Proliferação Nuclear (TNP, 1998) — desenvolver capacidade de reprocessamento de plutônio (que pode ter aplicação dual, civil e militar) é tecnicamente permitido para fins pacíficos sob salvaguardas da AIEA/ABACC, mas historicamente gera desconfiança internacional e escrutínio redobrado por seu potencial de uso dual, ainda que a proposta fale explicitamente em 'dissuasão' — termo que usualmente se refere a capacidade militar, o que exigiria clareza sobre os limites que o Brasil pretende (ou não) observar frente a seus compromissos internacionais de não-proliferação.",
    "Apenas as potências nucleares reconhecidas e alguns países como Japão dominam o reprocessamento civil pleno; o Japão enfrenta desconfiança internacional recorrente por seu estoque de plutônio reprocessado, mesmo sendo signatário do TNP — precedente que ilustra a sensibilidade geopolítica dessa capacidade mesmo para fins declaradamente civis.")

add(C_MISSAO, "Segurança Pública", "XIV. Desfavelização > Marco Nacional da Desfavelização: título de propriedade, demolição administrativa em 48h, tipificação do 'crime de favelização'",
    "Erradicar a favela como modalidade de moradia em 10 anos, com título de propriedade individual (mortgage de 50 anos), demolição administrativa de construções não habitadas em 48h e novo tipo penal para quem organiza ocupação ilegal.",
    "🔴",
    "A proposta de 'demolição administrativa em 48 horas' de construções (mesmo que limitada a 'não habitadas, em área pública ou de risco') sem determinação judicial prévia é tecnicamente contestável frente ao devido processo legal (art. 5º, LIV, CF) e à proteção constitucional da moradia (art. 6º, CF); o próprio documento reconhece a fragilidade ao afirmar que a demolição de toda construção ilegal 'depende de nova ordem constitucional' — ou seja, os próprios autores admitem que parte central da proposta hoje não é compatível com a Constituição vigente. A tipificação penal de 'crime de favelização' dirigida a organizadores de ocupação (loteadores, grileiros, milícias) é mais defensável, mas misturada no mesmo pacote com demolição sumária, o conjunto pede cautela.",
    "Singapura (programa HDB) e Coreia do Sul (Two Million Homes) são citados como referências de investimento habitacional em % do PIB (5-9%), mas ambos os programas se basearam em construção maciça de moradia pública subsidiada, não em demolição administrativa somada a mecanismos de financiamento hipotecário como o proposto. Não há caso de erradicação de favelas em democracia de grande porte usando demolição administrativa sumária como instrumento central.")

add(C_MISSAO, "Desenvolvimento Social", "XIV. Desfavelização > Título de desfavelização (mortgage de 50 anos, parcelas R$200-500) e Cadastro Fundiário Unificado",
    "Criar hipoteca de longo prazo subsidiada para regularização fundiária e cadastro nacional unificado via drones/georreferenciamento.",
    "🟢",
    "Instrumento financeiro concreto e tecnicamente bem desenhado, ampliando a REURB (Lei 13.465/2017) já existente — parte mais sólida e bem fundamentada do capítulo, dissociável da parte de demolição sumária.",
    "")


# =========================================================================
# HERTZ DIAS (PSTU) — PROGRAMA "COM OS TRABALHADORES CONTRA O SISTEMA"
# =========================================================================

C_PSTU = "Hertz Dias (PSTU)"

add(C_PSTU, "Desenvolvimento Econômico", "Estatização de empresas estratégicas > Expropriação de Petrobras, Vale, siderurgia, agronegócio (JBS) sem indenização",
    "Expropriar/reverter privatização de empresas de mineração, petróleo, energia, siderurgia, celulose e grandes comercializadoras do agronegócio, incorporando os ativos ao patrimônio público.",
    "🔴",
    "Diferente de outros planos analisados que ao menos mencionam algum processo de compensação, o programa do PSTU é explícito ao propor expropriação 'sem indenização' em outros pontos do documento (ver item sobre agronegócio) — isso contraria diretamente a garantia constitucional de que a propriedade só pode ser desapropriada mediante 'justa e prévia indenização em dinheiro' (art. 5º, XXIV, CF), cláusula que a doutrina majoritária também trata como proteção ligada ao núcleo de direitos fundamentais. Reverter privatizações já contratadas e em operação (parte da Vale é capital pulverizado em bolsa, com milhões de acionistas, inclusive fundos de pensão de trabalhadores) sem compensação atinge inclusive patrimônio de terceiros não relacionados aos controladores originais.",
    "Nacionalizações sem indenização ocorreram em Cuba (1959-60) e, mais recentemente, em parte das expropriações na Venezuela (2007-2010) — ambos os casos resultaram em longos litígios em cortes de arbitragem internacional (CIADI) e décadas de isolamento de capital externo. Não há caso de nacionalização em massa sem indenização em democracia consolidada que não tenha gerado retaliação econômica ou embargo internacional.")

add(C_PSTU, "Desenvolvimento Econômico", "Estatização de empresas estratégicas > Petrobras 100% estatal sob controle dos trabalhadores",
    "Reverter a parte privada do capital da Petrobras, tornando-a 100% estatal, com gestão sob controle dos trabalhadores.",
    "🔴",
    "Recomprar as ações da Petrobras hoje em mãos privadas (a União já é acionista controladora, mas cerca de 60% do capital total está em bolsa) exigiria desapropriação de acionistas minoritários — sujeita à mesma exigência de indenização do art. 5º, XXIV, CF. 'Controle dos trabalhadores' na gestão, sem detalhar o desenho de governança, também é vago quanto a mecanismos de responsabilização técnica e financeira da estatal.",
    "")

add(C_PSTU, "Desenvolvimento Econômico", "Estatização de empresas estratégicas > Bancos públicos 100% estatais; estatização do sistema financeiro em banco único",
    "Estatizar o sistema financeiro e centralizar o crédito em um banco único para planejar a economia.",
    "🔴",
    "Mesmo problema jurídico da nacionalização bancária proposta pela UP: exigiria desapropriação em massa de instituições financeiras privadas sem indenização prévia (inconstitucional tal como formulado) e colide com a autonomia do Banco Central (LC 179/2021). Concentrar todo o crédito nacional em 'um banco único' é, além disso, um desenho de altíssimo risco sistêmico — qualquer falha operacional ou de gestão nesse banco único afetaria a totalidade do sistema de pagamentos do país, sem alternativa de mercado.",
    "Sistemas bancários integralmente estatais e centralizados existiram na URSS (Gosbank) e existem hoje em Cuba e Coreia do Norte — geralmente associados a repressão financeira, escassez de crédito para pequenos negócios e baixa eficiência na alocação de capital, conforme ampla literatura econômica sobre sistemas financeiros centralizados.")

add(C_PSTU, "Finanças Públicas", "Financiamento do plano > Suspensão do pagamento da dívida pública e fim da Lei de Responsabilidade Fiscal",
    "Suspender pagamento da dívida pública a grandes investidores, com auditoria, e revogar integralmente a Lei de Responsabilidade Fiscal.",
    "🟡",
    "Mesma análise já feita para a proposta equivalente da UP: moratória unilateral não é per se inconstitucional, mas historicamente gera rebaixamento de rating e isolamento de crédito (casos do Equador 2008 e Argentina 2001). Revogar integralmente a LRF (Lei Complementar 101/2000) é tecnicamente possível por lei complementar, mas eliminaria os principais mecanismos de controle de gasto público de estados e municípios, com risco real de descontrole fiscal subnacional — tema tecnicamente contestado entre disciplina fiscal e liberdade de gasto social.",
    "")

add(C_PSTU, "Finanças Públicas", "Financiamento do plano > Imposto progressivo sobre fortunas acima de R$1 bilhão; tributação de lucros e remessas ao exterior",
    "Taxação fortemente progressiva sobre lucros empresariais e sobre fortunas do topo da pirâmide (acima de R$1 bilhão).",
    "🟡",
    "O Imposto sobre Grandes Fortunas já está previsto no art. 153, VII, CF (nunca regulamentado) — proposta dentro do ordenamento, tecnicamente factível, com o mesmo ressalvo internacional já discutido para propostas equivalentes: a experiência mundial mostra arrecadação modesta (0,2%-1% do PIB) e risco de fuga de capitais quando a alíquota é muito elevada.",
    "")

add(C_PSTU, "Finanças Públicas", "Financiamento do plano > Cobrança de dívida ativa de grandes empresas sob pena de expropriação",
    "Cobrar dívida ativa de empresas como Vale, JBS, Coca-Cola, Raízen e Gerdau com a União, sob pena de expropriação em caso de não pagamento.",
    "🟡",
    "Cobrança de dívida ativa é instrumento legal já existente (execução fiscal); mas usar 'expropriação' como sanção pelo não pagamento de dívida tributária, em vez dos mecanismos already previstos (penhora de bens, protesto, inclusão em cadastros de inadimplentes), é desproporcional frente ao devido processo legal e à proporcionalidade das sanções tributárias — tema tecnicamente contestável mesmo sob a ótica de quem defende cobrança rigorosa de grandes devedores.",
    "")

add(C_PSTU, "Finanças Públicas", "Financiamento do plano > Proibição das Bets e expropriação de seu capital",
    "Proibir as casas de apostas (Bets) e expropriar capital e proprietários, revertendo os recursos a fundo de tratamento de ludopatia.",
    "🟡",
    "Proibir a atividade de apostas é política pública legítima e dentro da competência legislativa (o Brasil regulamentou recentemente as Bets pela Lei 14.790/2023, podendo alterar ou revogar essa regulamentação por nova lei). Já 'expropriar capital e proprietários' das empresas do setor, e não apenas proibir a atividade futura, tensiona novamente com a garantia de indenização prévia do art. 5º, XXIV, CF — punir retroativamente uma atividade que era legal quando exercida.",
    "")

add(C_PSTU, "Trabalho e Emprego", "Trabalho > Fim da escala 6x1 e redução da jornada para 36 horas semanais, sem redução de salário",
    "Acabar com a escala 6x1 e reduzir a jornada para 36 horas semanais (rumo à escala móvel de horas), sem redução de salários.",
    "🟡",
    "Redução de jornada é pauta legal em tramitação ativa no Congresso (PEC do Fim da Escala 6x1). A combinação de redução para 36h (mais agressiva que a PEC em tramitação, que prevê 40h) com garantia de manutenção integral de salários é tecnicamente contestada entre economistas quanto ao impacto sobre custo do trabalho e criação de vagas — mesmo debate já registrado para a proposta similar da UP (30h), com a diferença de que aqui a meta é um pouco menos radical (36h vs 30h).",
    "Portugal reduziu a jornada sem compensação às empresas e teve aumento de custo do trabalho por hora (9,2%) e queda de emprego total nas empresas afetadas (1,7%), segundo pesquisas citadas em análises anteriores deste documento. França, Bélgica e Itália tiveram reduções de jornada com diferentes desenhos de compensação (redução de contribuições patronais), o que amenizou o impacto sobre custos.")

add(C_PSTU, "Trabalho e Emprego", "Trabalho > Revogação da reforma trabalhista, da lei das terceirizações e da reforma da Previdência",
    "Revogar integralmente a Reforma Trabalhista de 2017, a Lei das Terceirizações e a Reforma da Previdência de 2019.",
    "🟢",
    "Revogação de leis ordinárias e reversão de Emenda Constitucional (Previdência) são prerrogativas legislativas plenamente dentro do ordenamento — tecnicamente possível, ainda que a Reforma da Previdência tenha sido aprovada exatamente para lidar com uma trajetória de gasto previdenciário insustentável no longo prazo, o que tornaria necessário algum planejamento fiscal alternativo não detalhado no documento.",
    "")

add(C_PSTU, "Trabalho e Emprego", "Trabalho > Vínculo empregatício para trabalhadores de aplicativo; regulamentação sem direitos é 'fraude' (contra o PLP 152)",
    "Reconhecer vínculo empregatício pleno para motoristas/entregadores de aplicativo, com todos os direitos trabalhistas, rejeitando o PLP 152.",
    "🟡",
    "Tema real e ativamente disputado no Brasil e no mundo: o reconhecimento de vínculo empregatício para trabalhadores de plataforma tem decisões judiciais em ambos os sentidos no Brasil (o TST tem precedentes que ora reconhecem, ora rejeitam o vínculo) e o PLP 152/2025 (que cria uma categoria intermediária) é hoje o principal projeto em tramitação sobre o tema — a crítica do PSTU ao PLP como 'regulamentação sem direitos' reflete uma das posições legítimas do debate (a outra defende que uma categoria intermediária preserva a flexibilidade de horário que parte dos entregadores/motoristas valoriza).",
    "Espanha aprovou a 'Riders Law' (2021), presumindo vínculo empregatício para entregadores de aplicativo — modelo mais próximo do que o PSTU propõe. Já Reino Unido (caso Uber BV v Aslam, Suprema Corte, 2021) reconheceu direitos trabalhistas parciais (salário mínimo, férias) sem enquadrar como emprego pleno CLT-símile. Nos EUA, a Califórnia tentou impor vínculo (AB5) e depois recuou parcialmente via referendo popular (Prop 22, 2020) que criou categoria intermediária — mostrando que o tema divide mesmo dentro de jurisdições que tentaram as duas abordagens.")

add(C_PSTU, "Desenvolvimento Econômico", "Trabalho > Plataformas digitais públicas (transporte, entrega, e-commerce) sob gestão de conselhos de trabalhadores",
    "Criar plataformas públicas nacionais de transporte, entrega e comércio eletrônico, financiadas por empresas expropriadas e geridas por conselhos de trabalhadores usuários.",
    "🟡",
    "Ideia de plataforma pública para reduzir dependência de monopólios estrangeiros de aplicativos é tecnicamente discutível (não há impedimento legal para o Estado operar uma plataforma de transporte/entrega), mas 'gestão por conselhos de trabalhadores usuários' sem detalhar mecanismos de responsabilização técnica, orçamentária e de atendimento ao consumidor é vago quanto à viabilidade operacional de competir com apps privados estabelecidos.",
    "")

add(C_PSTU, "Saúde", "Serviços públicos > SUS 100% estatal; fim de OS, Fundações e PPPs na saúde; nenhum investimento em Comunidades Terapêuticas",
    "Extinguir gestão privada da saúde pública (Organizações Sociais, Fundações, PPPs) e proibir investimento público em Comunidades Terapêuticas para dependentes químicos.",
    "🟡",
    "O modelo de Organizações Sociais na saúde já foi validado pelo STF (ADI 1923) e é usado amplamente no Brasil (inclusive por gestões de esquerda em vários estados/municípios) — extingui-lo integralmente é escolha de política pública legítima, mas tema tecnicamente contestado, com defensores que apontam ganhos de eficiência via OS e críticos que apontam menor transparência. A proibição de investimento em Comunidades Terapêuticas é posição do campo de redução de danos, contrária à posição de internação/tratamento residencial defendida por outros setores — ambos os lados têm argumentos válidos no debate sobre política de drogas.",
    "")

add(C_PSTU, "Educação", "Serviços públicos > Revogação da BNCC e do Novo Ensino Médio; fim de PPPs na educação; 'não à militarização das escolas'",
    "Revogar a BNCC e o Novo Ensino Médio, elaborados por 'grandes empresários da educação'; proibir PPPs e terceirização na rede pública; rejeitar escolas militarizadas.",
    "🟡",
    "Revogação da BNCC e do Novo Ensino Médio é prerrogativa legislativa/administrativa legítima (posição compartilhada, por sinal, com a UP neste conjunto de planos analisados). A oposição a escolas cívico-militares é o espelho direto das propostas de Zema e do Missão neste mesmo tema — reflete posições legitimamente contestadas sobre modelo pedagógico, sem uma resposta técnica única.",
    "")

add(C_PSTU, "Desenvolvimento Social", "Serviços públicos > Moradia: 'ocupar é um direito'; fim de despejos; expropriação de imóveis ociosos",
    "Afirmar que 'enquanto morar for privilégio, ocupar é direito'; acabar com despejos de famílias sem alternativa habitacional; expropriar imóveis urbanos abandonados/ociosos.",
    "🔴",
    "Ponto jurídico central: declarar que 'ocupar é um direito' de forma genérica, sem vinculação a processo de desapropriação por interesse social e sem prever indenização, colide com o direito de propriedade (art. 5º, XXII, CF) e pode ser lido como incentivo institucional à ocupação irregular de imóveis privados, o que hoje configura esbulho possessório passível de reintegração de posse judicial. É o inverso exato do 'crime de favelização' proposto pelo Missão — mas ambos, por caminhos opostos, tensionam o mesmo núcleo de direito de propriedade tutelado pela Constituição. A expropriação de imóveis 'ociosos' já tem instrumento constitucional (IPTU progressivo e desapropriação-sanção do art. 182, §4º, CF), mas apenas mediante indenização em títulos da dívida pública resgatáveis em até 10 anos — não a expropriação direta e imediata que o slogan sugere.",
    "")

add(C_PSTU, "Infraestrutura", "Serviços públicos > Estatização do transporte urbano; reversão de concessões; tarifa zero",
    "Estatizar sistemas de transporte urbano, reverter concessões privadas (metrôs, estradas, ferrovias) e implantar tarifa zero.",
    "🔴",
    "Reverter concessões de transporte já contratadas e em operação (metrôs, rodovias concedidas) sem processo de indenização pelos investimentos já realizados pelas concessionárias fere o equilíbrio econômico-financeiro dos contratos administrativos (princípio constitucional implícito nos arts. 37 e 175, CF, e explícito na Lei 8.987/95) — reversão sem compensação é juridicamente contestável. A tarifa zero em si (financiada por outras fontes que não a bilhetagem) é política pública legítima e já testada em municípios brasileiros, mas 'estatizar e reverter concessões' é o ponto que levanta o problema jurídico mais sério aqui.",
    "Tarifa zero no transporte público já foi implementada com sucesso em cidades de menor porte (Tallinn, capital da Estônia, desde 2013, e algumas cidades francesas como Dunquerque) — mas geralmente mantendo a operação sob concessão ou gestão mista, não necessariamente exigindo reversão prévia de todas as concessões existentes.")

add(C_PSTU, "Segurança Pública", "Segurança pública > Dissolução das PMs; unificação das polícias em instituição civil com comandantes eleitos e mandatos revogáveis",
    "Desmilitarizar e unificar as polícias em uma única instituição civil, com eleição direta de comandantes e delegados pela população e mandatos revogáveis.",
    "🟡",
    "A desmilitarização e unificação das polícias em ciclo completo é tema tecnicamente debatido há décadas (posição também defendida, com menos detalhamento, pela UP) e exigiria Emenda Constitucional, dado que as PMs estão previstas nos arts. 42 e 144, CF. A eleição direta de comandantes e delegados com 'mandatos revogáveis' vai além da desmilitarização em si: cargos de comando policial no Brasil hoje são de carreira técnica (concurso público), não eletivos — tornar posições de comando policial sujeitas a eleição popular tensiona com o modelo de profissionalização técnica da segurança pública e levanta risco de politização de investigações, ainda que o modelo do xerife eleito exista em parte dos EUA.",
    "Nos EUA, cerca de 3.000 condados elegem seus 'sheriffs' (equivalentes a chefes de polícia) diretamente pela população, com mandato fixo — modelo distinto do 'ciclo completo com comandantes eleitos e revogáveis' proposto, que se assemelha mais aos conselhos operários de controle policial defendidos historicamente pela tradição trotskista, sem precedente direto em nenhuma democracia liberal consolidada.")

add(C_PSTU, "Segurança Pública", "Segurança pública > Descriminalização das drogas e revogação da Lei Antidrogas",
    "Descriminalizar as drogas e revogar a Lei 11.343/2006 (Lei Antidrogas), combinando com políticas de prevenção, tratamento e redução de danos.",
    "🟡",
    "Tema legitimamente contestado, com prós (redução de danos, desafogamento do sistema prisional, tratamento como questão de saúde pública) e contras (preocupação com aumento do consumo, dificuldade de diferenciar usuário de traficante sem critério objetivo de quantidade) — debate real e sem resposta técnica única. O texto do PSTU fala em 'descriminalização', termo tecnicamente distinto de 'legalização' (a produção e venda continuariam sendo crime, como no modelo português) — mas ao propor 'revogação' integral da Lei Antidrogas em vez de sua reforma pontual, a proposta cria incerteza sobre o que substituiria os critérios hoje usados para diferenciar posse para uso de tráfico, o que é ambíguo na formulação.",
    "Portugal (2001) é a referência internacional mais citada: descriminalizou o uso e posse (tratados como infração administrativa, não crime), mas manteve a produção e venda como atividade criminal — resultado considerado exitoso na redução de mortes por overdose e no desafogamento do sistema prisional, embora o modelo seja mais restrito do que às vezes é descrito popularmente.")

add(C_PSTU, "Segurança Pública", "Segurança pública > Fim da Justiça Militar; punição de comandantes por crimes de agentes do Estado",
    "Extinguir a Justiça Militar e responsabilizar comandantes militares e civis por tortura, execuções e chacinas cometidas por agentes do Estado.",
    "🟡",
    "Extinguir a Justiça Militar exigiria Emenda Constitucional (prevista nos arts. 122-124, CF), tecnicamente possível mas tema contestado entre quem defende foro especializado para questões disciplinares militares e quem aponta histórico de impunidade em crimes graves cometidos por policiais militares julgados por essa jurisdição.",
    "")

add(C_PSTU, "Segurança Pública", "Segurança pública > Direito e estímulo à organização da autodefesa dos trabalhadores",
    "Estimular a população trabalhadora a se auto-organizar para garantir sua própria segurança, tanto contra o crime organizado quanto contra a violência do Estado.",
    "🔴",
    "Ponto jurídico relevante, ainda que a linguagem seja de tradição política específica (autodefesa operária, não milícia armada explícita): o monopólio estatal do uso legítimo da força é princípio estruturante do Estado de Direito, refletido no Estatuto do Desarmamento (Lei 10.826/2003) e na organização constitucional da segurança pública como dever do Estado exercido por órgãos específicos (art. 144, CF). Ainda que o documento não detalhe se essa 'autodefesa' envolveria armamento formal, a proposta de organizar estruturas paralelas de defesa da população — inclusive contra as próprias forças de segurança do Estado — é uma das formulações mais delicadas do documento do ponto de vista de ordem constitucional, por sugerir um exercício de força fora do aparato estatal regular, ainda que descrita como resposta a um contexto de violência policial real e documentado.",
    "")

add(C_PSTU, "Direitos", "Combate às opressões > Expropriação sem indenização de fazendas do agronegócio em territórios indígenas/quilombolas; expropriação de herdeiros de famílias escravocratas",
    "Expropriar imediatamente, sem indenização, fazendas do agronegócio sobre territórios indígenas/quilombolas; expropriar bilionários herdeiros de famílias escravocratas.",
    "🔴",
    "Mesmo problema constitucional já identificado: expropriação sem indenização contraria o art. 5º, XXIV, CF. O caso de terras sobre território indígena/quilombola já tem instrumento constitucional específico (demarcação, art. 231, CF, e art. 68 ADCT para quilombolas) que não depende de expropriação de terceiros sem processo — mas 'expropriar herdeiros de famílias escravocratas' é uma formulação de reparação histórica sem critério jurídico objetivo definido (quem se qualifica, com base em que registro, quantas gerações), tornando-a de difícil operacionalização prática além do problema de indenização.",
    "")

add(C_PSTU, "Direitos", "Combate às opressões > Cotas raciais e trans mantidas/ampliadas; criminalização da LGBTfobia",
    "Manter e ampliar cotas para negros e criar cotas trans em universidades e concursos; criminalizar a LGBTfobia.",
    "🟢",
    "Cotas raciais já validadas pelo STF (ADPF 186); criminalização da LGBTfobia está alinhada à decisão do STF na ADO 26/MI 4733 (2019), que equiparou homofobia/transfobia ao crime de racismo por omissão legislativa do Congresso — proposta dentro do ordenamento e da jurisprudência vigente.",
    "")

add(C_PSTU, "Direitos", "Combate às opressões > Aborto legal, seguro e gratuito pelo SUS",
    "Legalizar o aborto, com acesso gratuito e seguro pelo SUS, contra qualquer interferência religiosa.",
    "🟡",
    "Mesma análise já registrada para propostas equivalentes: tema legitimamente contestado, hoje em julgamento no STF (ADPF 442). Do ponto de vista jurídico-formal, não é inconstitucional propor — depende de decisão legislativa ou judicial ainda em aberto. Prós e contras já detalhados nas análises anteriores deste documento (autonomia reprodutiva versus proteção da vida em formação e valores religiosos/morais legítimos de parte da sociedade).",
    "Argentina, Colômbia, Cuba, México, Uruguai, Guiana e Guiana Francesa permitem aborto por decisão da mulher em algum prazo gestacional — mesmo grupo de referência já citado para as propostas equivalentes da UP.")

add(C_PSTU, "Agropecuária", "Terra > Reforma agrária: expropriação sem indenização de latifúndios, terras griladas e áreas de monoculturas de exportação",
    "Desapropriar terras devolutas, latifúndios improdutivos, áreas griladas, monoculturas de exportação e áreas sob controle do capital financeiro, transferindo controle a trabalhadores rurais.",
    "🔴",
    "A reforma agrária constitucional (art. 184, CF) já prevê desapropriação de imóveis rurais que não cumprem função social, mas exige indenização prévia em títulos da dívida agrária resgatáveis em até 20 anos (terra) e em dinheiro (benfeitorias). A proposta do PSTU fala em transferir 'controle das terras' sem mencionar esse processo indenizatório em nenhum momento do documento — tal como formulada, extrapola o modelo constitucional vigente de reforma agrária.",
    "")

add(C_PSTU, "Agropecuária", "Terra > Fim dos créditos e subsídios ao agronegócio; produção nacional de maquinário e defensivos sob controle público",
    "Acabar com créditos/subsídios estatais ao grande agronegócio e desenvolver tecnologia própria de defensivos e maquinário agrícola sob controle público.",
    "🟡",
    "Redirecionar subsídios agrícolas é escolha de política pública legítima e dentro da competência orçamentária do Executivo/Legislativo. Desenvolver maquinário agrícola nacional 'sob controle público' rompendo dependência de importações é ambicioso tecnicamente (o Brasil já tem indústria de maquinário agrícola privada relevante, como a própria fabricação nacional da John Deere e da Case) e não detalha por que a solução exigiria controle estatal em vez de fomento à indústria já existente.",
    "")

add(C_PSTU, "Meio Ambiente", "Meio ambiente > Não à exploração do petróleo na Margem Equatorial; não à privatização dos rios da Amazônia",
    "Rejeitar a exploração de petróleo na Margem Equatorial e a privatização de hidrovias/rios amazônicos.",
    "🟡",
    "Tema ambiental legitimamente contestado: a exploração da Margem Equatorial é hoje um dos temas mais controversos da política ambiental brasileira, com o próprio governo Lula dividido internamente entre o Ministério de Minas e Energia (a favor) e o Ministério do Meio Ambiente (contra) — não há resposta técnica única, e a proposta do PSTU reflete uma das posições legítimas do debate.",
    "")

add(C_PSTU, "Desenvolvimento Econômico", "Soberania digital > IA pública nacional financiada por empresas expropriadas; proibição de hospedar dados governamentais em nuvem estrangeira",
    "Desenvolver inteligência artificial pública nacional e proibir hospedagem de dados sensíveis do governo em nuvens estrangeiras.",
    "🟡",
    "A proibição de hospedar dados governamentais sensíveis em nuvem estrangeira já é prática recomendada e parcialmente exigida em política de segurança da informação de vários países (inclusive parte da administração pública brasileira já opera sob essa lógica para dados sigilosos) — tecnicamente razoável. Já 'desenvolvimento de uma IA pública nacional' financiada por empresas expropriadas depende, para ser avaliada, da viabilidade da própria proposta de expropriação que a financia (já classificada 🔴 acima).",
    "")

add(C_PSTU, "Trabalho e Emprego", "Soberania digital > Redução automática de jornada proporcional a ganhos de produtividade por IA; direito à desconexão",
    "Reduzir automaticamente a jornada de trabalho, sem redução salarial, na proporção dos ganhos de produtividade obtidos com IA; garantir direito à desconexão no trabalho remoto.",
    "🟡",
    "O 'direito à desconexão' já é regulamentado em outros países e debatido no Brasil como possível alteração da CLT — tecnicamente razoável e crescentemente consensual. Já vincular automaticamente a redução de jornada aos 'ganhos de produtividade oriundos de IA' é uma métrica de difícil mensuração objetiva (como atribuir, empresa a empresa, qual parcela do ganho de produtividade veio especificamente de ferramentas de IA versus outros fatores?), tornando a proposta tecnicamente vaga quanto à sua implementação prática.",
    "França regulamentou o 'direito à desconexão' desde 2017 (Lei El Khomri), com empresas de mais de 50 funcionários obrigadas a negociar políticas de desconexão digital — precedente direto e bem estabelecido para essa parte específica da proposta.")


# =========================================================================
# LULA (PT/PSB/PV/PCdoB/PDT/PSOL/Rede) — PROGRAMA DE GOVERNO 2026
# =========================================================================

C_PT = "Lula (PT e coligação)"

add(C_PT, "Reforma Institucional", "1. Fortalecer a Democracia > Enfrentar sistema de emendas parlamentares (R$50 bi em 2026)",
    "Debater com a sociedade uma reforma do sistema de emendas parlamentares impositivas, hoje consumindo ~1/5 dos recursos discricionários do Executivo.",
    "🟡",
    "Diagnóstico correto e tema real de disputa institucional entre Executivo e Legislativo — mas o texto do programa apenas propõe 'debater com a sociedade', sem detalhar mecanismo concreto de mudança, e enfrenta forte resistência do próprio Congresso, que depende desses recursos para sua base eleitoral. Vaguidão de implementação, não de diagnóstico.",
    "")

add(C_PT, "Reforma Institucional", "1. Fortalecer a Democracia > Regulação democrática das redes sociais e plataformas digitais",
    "Avançar na regulação de redes sociais e plataformas para impedir desinformação e discurso de ódio, preservando a liberdade de expressão.",
    "🟡",
    "Tema legitimamente contestado e em disputa ativa no Brasil (PL das Fake News) e no mundo — regulação de conteúdo tem defensores (combate a danos documentados à democracia e à saúde pública) e críticos (risco de uso da máquina estatal para controle de narrativa, especialmente sob governos futuros de outro espectro). É o espelho direto da posição oposta defendida por Zema e pelo Missão neste mesmo conjunto de planos analisados.",
    "A União Europeia aprovou o Digital Services Act (2022/2024), com obrigações progressivas conforme o tamanho da plataforma, focado em transparência e gestão de risco sistêmico mais do que em decisão sobre conteúdo específico — modelo citado como referência para a legislação brasileira em tramitação, inclusive pelo relator do PL das Fake News na Câmara.")

add(C_PT, "Segurança Pública", "3. Proteger a Vida > PEC da Segurança Pública: ampliar competência federal e criar Ministério da Segurança Pública",
    "Aprovar PEC revisando atribuições dos entes federados em segurança pública e criar Ministério da Segurança Pública para coordenar o SUSP.",
    "🟡",
    "Tecnicamente possível via Emenda Constitucional (já enviada ao Congresso pelo Executivo), mas altera o pacto federativo vigente ao ampliar o escopo de ação do poder federal sobre uma área hoje primariamente estadual (art. 144, CF) — tema de disputa política real entre governadores de diferentes partidos e o governo federal, independentemente do mérito técnico da proposta.",
    "")

add(C_PT, "Segurança Pública", "3. Proteger a Vida > Lei Antifacção (2026) e asfixia financeira do crime organizado",
    "Aplicar a Lei Antifacção sancionada em 2026, com foco em desarticulação financeira, e ampliar as Forças Integradas de Combate ao Crime Organizado (FICCOs).",
    "🟢",
    "Abordagem de 'follow the money' contra o crime organizado é consensual entre especialistas em segurança pública e está dentro do ordenamento (lei já sancionada e em vigor).",
    "")

add(C_PT, "Segurança Pública", "3. Proteger a Vida > Manutenção do controle de armas e munições; rastreabilidade",
    "Manter política de controle de armas e munições (revogação de decretos do governo anterior) e aprimorar rastreabilidade.",
    "🟡",
    "Tema ideológico legitimamente contestado (posse e porte de armas), no mesmo campo de debate já registrado para propostas de Zema e Missão sobre ampliação do acesso a armas — aqui na direção oposta (restrição). Ambos os lados têm argumentos válidos sobre segurança e autodefesa versus letalidade e acidentes.",
    "")

add(C_PT, "Segurança Pública", "3. Proteger a Vida > Protocolo nacional de classificação de presos de alta periculosidade; fortalecimento do sistema penitenciário federal",
    "Implantar protocolo nacional de classificação e transferência de presos de alta periculosidade com critérios objetivos.",
    "🟢",
    "Proposta técnica dentro do ordenamento, alinhada ao já existente RDD (Lei 10.792/2003).",
    "")

add(C_PT, "Direitos", "2. Combater as Desigualdades > Regulamentação do Estatuto da Igualdade Racial; cotas raciais no serviço público",
    "Regulamentar o Estatuto da Igualdade Racial e dar continuidade à política de cotas raciais no serviço público e nas universidades.",
    "🟢",
    "Cotas raciais já validadas pelo STF (ADPF 186); regulamentação do Estatuto da Igualdade Racial (Lei 12.288/2010) é matéria infraconstitucional dentro do ordenamento.",
    "")

add(C_PT, "Direitos", "2. Combater as Desigualdades > Titulação de territórios quilombolas e demarcação de terras indígenas",
    "Acelerar titulação de territórios quilombolas e demarcação/desintrusão de terras indígenas.",
    "🟢",
    "Dentro do ordenamento constitucional (art. 231, CF, e art. 68, ADCT) — continuidade de processo já em curso, com números concretos apresentados no documento (65 titulações e 72 decretos de desapropriação desde 2023).",
    "")

add(C_PT, "Direitos", "2. Combater as Desigualdades > Ampliação da rede de proteção às mulheres (Casas da Mulher Brasileira, Salas Lilás)",
    "Concluir 30 Casas da Mulher Brasileira e 15 Centros de Referência, ampliar Salas Lilás e monitoramento de agressores.",
    "🟢",
    "Proposta consensual, dentro do ordenamento (Lei Maria da Penha) e com metas concretas de expansão de infraestrutura já em construção.",
    "")

add(C_PT, "Desenvolvimento Social", "2. Combater as Desigualdades > Política Nacional de Cuidados: Cuidotecas, lavanderias públicas, restaurantes populares",
    "Ampliar a Política Nacional de Cuidados com Cuidotecas (acolhida de crianças de 3-12 anos), lavanderias públicas e restaurantes populares.",
    "🟢",
    "Proposta concreta e já parcialmente implementada, dentro do ordenamento — nota-se semelhança de conteúdo com propostas de socialização do trabalho doméstico da UP e do PSTU (lavanderias/restaurantes populares), embora aqui formulada como complemento e não substituição do trabalho doméstico privado.",
    "")

add(C_PT, "Direitos", "2. Combater as Desigualdades > Atendimento a pessoas idosas: PADI Brasil e fiscalização de ILPIs",
    "Expandir o Programa de Atenção Domiciliar ao Idoso (PADI Brasil) e aprimorar fiscalização de Instituições de Longa Permanência.",
    "🟢",
    "Proposta técnica de política pública, dentro do ordenamento (Estatuto do Idoso, Lei 10.741/2003).",
    "")

add(C_PT, "Educação", "4. Garantir o Direito à Educação > Meta de 80% das crianças alfabetizadas na idade certa; expansão de creches via FUNDEB",
    "Ampliar o Compromisso Nacional Criança Alfabetizada rumo a 80% de alfabetização na idade certa; incluir financiamento à educação em tempo integral no FUNDEB.",
    "🟢",
    "Metas técnicas com diagnóstico baseado em dados (66% já alcançado em 2025) e dentro do ordenamento (uso do FUNDEB já previsto em lei).",
    "")

add(C_PT, "Educação", "4. Garantir o Direito à Educação > Continuidade do Pé-de-Meia; expansão de Institutos Federais e ProUni/FIES",
    "Dar continuidade ao Pé-de-Meia (combate à evasão no ensino médio), expandir 111 novos Institutos Federais e manter ProUni/FIES.",
    "🟢",
    "Continuidade de políticas já em curso e avaliadas positivamente por indicadores (7,3 milhões de jovens beneficiados pelo Pé-de-Meia) — dentro do ordenamento.",
    "")

add(C_PT, "Saúde", "5. Fortalecer a Saúde > Fila única digital por risco clínico; prontuário único do cidadão (RNDS)",
    "Implementar fila digital ordenada por risco clínico com IA para regulação e consolidar prontuário único via Rede Nacional de Dados em Saúde.",
    "🟢",
    "Proposta tecnicamente sólida, praticamente idêntica em espírito à ENER/PRONTO propostas pelo Missão (fila por risco clínico + prontuário nacional interoperável) — convergência relevante entre programas de espectros políticos opostos sobre esse ponto técnico específico de gestão do SUS.",
    "Reino Unido (NHS) e Estônia continuam sendo as referências internacionais mais citadas para prontuário eletrônico nacional interoperável.")

add(C_PT, "Saúde", "5. Fortalecer a Saúde > Parceria com hospitais privados para exames/cirurgias do SUS em troca de créditos financeiros ou dívidas",
    "Dar continuidade à parceria com hospitais privados, oferecendo créditos financeiros ou abatimento de dívidas em troca de oferta de exames e cirurgias ao SUS.",
    "🟡",
    "Já dentro do ordenamento (art. 199, §1º, CF, participação complementar do setor privado no SUS), mas é o mesmo ponto de tensão já identificado nas análises de Zema e do Missão sobre uso do setor privado para reduzir filas — aqui aplicado pelo próprio governo que, em outros trechos do documento, valoriza o SUS '100% estatal' como princípio (posição mais próxima, nesse ponto específico, de Zema do que da UP/PSTU, que rejeitam qualquer parceria privada).",
    "")

add(C_PT, "Cultura", "6. Ampliar Cultura e Esporte > Aperfeiçoamento da Lei Rouanet e Lei Aldir Blanc; regulamentação de direito autoral em IA",
    "Aperfeiçoar os instrumentos de fomento cultural (Lei Rouanet, Lei Aldir Blanc) com transparência e desconcentração regional; regulamentar direitos autorais no uso de conteúdo por plataformas de IA.",
    "🟢",
    "Proposta técnica de aperfeiçoamento de instrumento já existente, dentro do ordenamento. A regulamentação de direitos autorais para uso de conteúdo brasileiro por IA é tema emergente com poucos precedentes legislativos consolidados no mundo, mas o princípio (remunerar criadores cujo conteúdo treina modelos de IA) é tecnicamente razoável.",
    "")

add(C_PT, "Infraestrutura", "7. Fortalecer o Direito à Cidade > Minha Casa Minha Vida ampliado para todas as faixas de renda; Compra Assistida",
    "Manter e ampliar o MCMV para todas as faixas de renda, com novos instrumentos como o Compra Assistida (compra de imóveis prontos) e uso de terrenos da União.",
    "🟢",
    "Continuidade de política habitacional já em curso, dentro do ordenamento — contrasta com a proposta do Missão de reformular o MCMV priorizando localização, mas sem tensionar diretamente pontos constitucionais.",
    "")

add(C_PT, "Infraestrutura", "7. Fortalecer o Direito à Cidade > Periferia Viva: urbanização de favelas e regularização fundiária",
    "Retomar e ampliar obras de urbanização de favelas e regularização fundiária via Periferia Viva, com investimentos continuados em periferias.",
    "🟢",
    "Proposta dentro do ordenamento (REURB, Lei 13.465/2017) — é o ponto do programa que mais se aproxima, em espírito, das demandas de fim de despejos e regularização fundiária da UP e do PSTU, mas formulado como investimento público gradual em vez de expropriação ou legitimação direta de ocupação.",
    "")

add(C_PT, "Desenvolvimento Econômico", "8. Economia Sustentável > Nova Indústria Brasil (NIB): financiamento condicionado a conteúdo local e valor agregado",
    "Continuar a política industrial da Nova Indústria Brasil, com financiamento direcionado, compras públicas e benefícios condicionados a conteúdo local.",
    "🟡",
    "Política industrial ativa é instrumento legítimo e amplamente usado (Coreia do Sul, China, EUA com CHIPS Act), mas seu sucesso depende fortemente de execução e capacidade de avaliação de resultados — tema tecnicamente contestado entre economistas sobre a eficácia de longo prazo de políticas de conteúdo local, com defensores (adensamento de cadeias produtivas) e críticos (risco de protecionismo ineficiente e captura por grupos de interesse).",
    "")

add(C_PT, "Finanças Públicas", "8. Economia Sustentável > Manutenção do Novo Arcabouço Fiscal; justiça tributária (offshores, super-ricos)",
    "Manter o Novo Arcabouço Fiscal como âncora de disciplina fiscal e aprofundar a tributação de super-ricos, offshores e fundos exclusivos.",
    "🟢",
    "Continuidade de política fiscal já em vigor (Lei Complementar 200/2023) e de medidas tributárias já aprovadas (tributação de offshores e fundos exclusivos, Lei 14.754/2023) — dentro do ordenamento.",
    "")

add(C_PT, "Desenvolvimento Econômico", "8. Economia Sustentável > Soberania digital: supercomputadores nacionais e IA pública para modelos em português",
    "Desenvolver infraestrutura computacional soberana (supercomputadores nacionais) e modelos de linguagem em português voltados a problemas do país.",
    "🟢",
    "Proposta tecnicamente razoável e menos ambiciosa/vaga que a IA pública 'sob controle dos trabalhadores' proposta pelo PSTU — aqui formulada como investimento estatal em capacidade computacional soberana, com contrapartidas socioambientais para datacenters privados, sem menção a expropriação.",
    "")

add(C_PT, "Reforma Institucional", "8. Economia Sustentável > Centro Nacional de Transparência Algorítmica; rastreabilidade de conteúdo sintético",
    "Consolidar transparência algorítmica e rastreabilidade de conteúdo sintético (deepfakes) via Centro Nacional de Transparência Algorítmica.",
    "🟡",
    "Tema tecnicamente razoável (rastreabilidade de conteúdo gerado por IA é discutida globalmente), mas a operacionalização de um órgão estatal de fiscalização algorítmica sobre plataformas privadas levanta as mesmas questões já mencionadas sobre regulação de redes sociais — equilíbrio entre transparência necessária e risco de uso político do órgão fiscalizador por governos futuros.",
    "")

add(C_PT, "Agropecuária", "9. Segurança Alimentar > Auditoria de assentamentos com foco em produtividade e crédito fundiário",
    "Continuar reforma agrária assentando famílias acampadas, com estruturação de assentamentos e ampliação do crédito fundiário.",
    "🟢",
    "Reforma agrária dentro do modelo constitucional vigente (art. 184, CF, com indenização), sem menção a expropriação sem indenização — diferente das propostas da UP e do PSTU no mesmo tema.",
    "")

add(C_PT, "Agropecuária", "9. Segurança Alimentar > Ampliação do Plano Safra da Agricultura Familiar e do PAA",
    "Ampliar o crédito do Plano Safra para agricultura familiar e o Programa de Aquisição de Alimentos (PAA), priorizando produção de alimentos básicos.",
    "🟢",
    "Continuidade de políticas já consolidadas (Pronaf, PAA), dentro do ordenamento.",
    "")

add(C_PT, "Infraestrutura", "10. Segurança Energética > Autonomia do ciclo do combustível nuclear para uso exclusivamente pacífico",
    "Avançar na autonomia do ciclo do combustível nuclear e aproveitamento de reservas de urânio, condicionado a viabilidade técnica/ambiental, para uso exclusivamente pacífico.",
    "🟢",
    "Diferente da proposta do Missão de nuclearização como 'ativo de dissuasão' (que gerava tensão com o Tratado de Tlatelolco e o TNP por sugerir capacidade dual), o programa do PT é explícito ao restringir o desenvolvimento nuclear a 'uso exclusivamente pacífico' — formulação juridicamente mais alinhada aos compromissos internacionais de não-proliferação do Brasil.",
    "")

add(C_PT, "Infraestrutura", "10. Segurança Energética > Retomada da Petrobras em refino, distribuição de combustíveis e fertilizantes",
    "Expandir investimentos da Petrobras em exploração onshore/offshore, retorno à distribuição de combustíveis e produção nacional de fertilizantes.",
    "🟢",
    "Dentro da governança normal de uma empresa de economia mista com participação estatal majoritária — não envolve estatização adicional ou reversão de privatizações, distinto das propostas de UP e PSTU sobre o mesmo tema.",
    "")

add(C_PT, "Meio Ambiente", "11. Sustentabilidade Ambiental > Meta de desmatamento líquido zero até 2030; NDC de 59%-67% de redução de emissões",
    "Reafirmar a meta de desmatamento líquido zero até 2030 e a NDC brasileira de redução de 59%-67% das emissões até 2035.",
    "🟢",
    "Metas climáticas já formalmente submetidas à ONU (Acordo de Paris), dentro do ordenamento e dos compromissos internacionais já assumidos pelo Brasil.",
    "A União Europeia (Fit for 55, meta de -55% até 2030) e o Reino Unido (-68% até 2030) têm metas climáticas de redução de emissão mais agressivas no curto prazo; a meta brasileira é considerada compatível com o Acordo de Paris pelos padrões usados pelo Climate Action Tracker.")

add(C_PT, "Trabalho e Emprego", "12. Valorizar o Trabalho > Fim da escala 6x1; jornada de 40h sem redução salarial (PEC aprovada na Câmara)",
    "Atuar junto ao Senado para aprovar o fim da escala 6x1 e a redução da jornada para 40 horas semanais, sem redução salarial, nos termos já aprovados na Câmara.",
    "🟡",
    "Posição mais moderada entre os cinco planos analisados neste conjunto sobre redução de jornada (40h, contra 36h do PSTU e 30h da UP) — ainda assim, tema de disputa econômica real sobre impacto no custo do trabalho, embora o menor grau de redução proposto mitigue parcialmente esse risco em comparação às propostas mais radicais.",
    "")

add(C_PT, "Trabalho e Emprego", "12. Valorizar o Trabalho > Regulação da proteção previdenciária e trabalhista para trabalhadores de plataforma",
    "Consolidar sistema de proteção a trabalhadores de plataforma, normatizando a relação de trabalho, remuneração e transparência algorítmica, sem detalhar se via vínculo CLT ou categoria intermediária.",
    "🟡",
    "Tema real e ativamente disputado (mesmo debate já registrado para a proposta equivalente do PSTU), mas aqui a formulação é deliberadamente aberta quanto ao modelo (vínculo pleno versus categoria intermediária como o PLP 152), refletindo cautela política diante de um tema sem consenso nem mesmo dentro da própria base governista.",
    "")

add(C_PT, "Trabalho e Emprego", "12. Valorizar o Trabalho > Combate à pejotização espúria; retomada da assistência sindical em rescisões",
    "Combater a pejotização fraudulenta com fiscalização e regras que inibam migrações fraudulentas da CLT para PJ; retomar assistência sindical nas homologações de rescisão.",
    "🟢",
    "Proposta técnica de fiscalização trabalhista, dentro do ordenamento — na direção oposta à flexibilização do regime CLT proposta por Zema.",
    "")

add(C_PT, "Política Externa", "13. Soberania Nacional > Aprofundamento do Mercosul, BRICS e Sul Global; reforma do Conselho de Segurança da ONU",
    "Aprofundar o Mercosul como plataforma de integração regional, aproximar-se do BRICS e do Sul Global, e defender reforma do Conselho de Segurança da ONU.",
    "🟡",
    "Escolha de posicionamento geopolítico legítima e dentro da competência do Executivo (art. 84, CF) — tema geopoliticamente contestado (é a posição diretamente oposta à de Zema, que propõe sair do BRICS, e mais próxima, embora menos retoricamente rupturista, da linha de aproximação Sul-Sul defendida pela UP e pelo PSTU). Nenhuma das posições tem resposta técnica única.",
    "")

add(C_PT, "Defesa Nacional", "13. Soberania Nacional > Fortalecimento da Base Industrial e Tecnológica de Defesa; defesa cibernética",
    "Fortalecer a Base Industrial e Tecnológica de Defesa (aeronaves Gripen, cargueiros KC-390, fragatas) e a defesa cibernética de infraestruturas críticas.",
    "🟢",
    "Proposta de investimento em capacidade de defesa nacional, dentro do ordenamento e sem tensão constitucional aparente — descrita com resultados concretos já entregues (7 caças Gripen, 3 cargueiros KC-390).",
    "")

add(C_PT, "Defesa Nacional", "13. Soberania Nacional > Atividade de inteligência de Estado em caráter civil, subordinada ao controle democrático",
    "Fortalecer a Inteligência de Estado em caráter civil, rejeitando seu uso para perseguição política, sob controle democrático.",
    "🟢",
    "Proposta que reforça expressamente limites democráticos ao uso da inteligência de Estado — em contraste com a proposta do Missão sobre identidades de cobertura para agentes da Abin sem o mesmo nível de detalhamento sobre controle e fiscalização.",
    "")


# =========================================================================
# WILSON GRASSI (PARTIDO DEMOCRATA) — BRASIL EM PRIMEIRO LUGAR
# =========================================================================

C_WG = "Wilson Grassi (Democrata)"

add(C_WG, "Finanças Públicas", "Eixo 1 — Reforma Tributária > Imposto Único Federal (IUF): 2% sobre débito e crédito em conta, substituindo 9 tributos federais",
    "Substituir CSLL, Cofins, contribuição previdenciária patronal, IOF, IPI, salário-educação, Cide, ITR e Sistema S por um único tributo de ~2% sobre cada lançamento bancário a débito e a crédito.",
    "🟡",
    "Proposta tecnicamente séria e bem documentada (baseada em estudo de Marcos Cintra/Luciano Bivar, com PEC de referência desde 2001), mas é a reforma estrutural mais radical do conjunto de planos analisados em matéria tributária, com uma objeção técnica que o próprio documento reconhece como 'a mais séria': tributo sobre transação é cumulativo (incide em cascata a cada etapa da cadeia produtiva), ao contrário de um IVA. As salvaguardas propostas (devolução na exportação, regime para cadeias longas, gatilho de revisão automática) mitigam mas não eliminam esse risco. Tecnicamente viável via Emenda Constitucional, exige repactuação das transferências federativas (ICMS/ISS continuam intocados) — o próprio texto reconhece que reformas anteriores do gênero morreram na briga federativa.",
    "Nenhum país desenvolvido com mercado de capitais sofisticado usa hoje um imposto sobre movimentação financeira como base principal de arrecadação — a experiência histórica (Argentina, Colômbia, Peru, Venezuela, Suécia, Austrália, Reino Unido) mostra tributos desse tipo geralmente como fonte complementar e não estrutural, com casos de abandono por fuga para mercados externos (Suécia, 1990) ou migração para dinheiro em espécie. A própria CPMF brasileira (1997-2007), citada extensamente no documento, é o precedente histórico mais direto — abandonada após forte resistência por ser vista como bitributação, não substituição.")

add(C_WG, "Finanças Públicas", "Eixo 1 — Reforma Tributária > Elevação da isenção do IRPF para 5 salários mínimos (R$8.105) com deslocamento da tabela",
    "Elevar o limite de isenção do IRPF de R$5.000 para 5 salários mínimos, com as alíquotas atuais deslocadas para começar nesse novo patamar.",
    "🟢",
    "Proposta tecnicamente bem fundamentada, com cálculo de custo fiscal detalhado por faixa de renda (usando dados reais da Receita Federal) e mecanismo de ajuste (deslocamento em vez de alíquota máxima já no primeiro real acima do limite) que evita o efeito 'degrau' — tecnicamente mais sofisticada que a maioria das propostas de isenção de IR encontradas nos outros planos analisados neste conjunto.",
    "")

add(C_WG, "Finanças Públicas", "Eixo 1 — Reforma Tributária > Restrição à circulação de dinheiro em espécie (teto para pagamento, retirada de cédulas de maior valor)",
    "Impor alíquota majorada sobre saque, teto para pagamento em espécie, retirada de circulação de cédulas de maior valor e rastreabilidade de saques elevados, como salvaguarda contra fuga do sistema bancário.",
    "🟡",
    "Tecnicamente coerente com o objetivo de viabilizar o IUF, mas é medida de alto impacto sobre a liberdade de uso de dinheiro físico, tema legitimamente contestado entre eficiência arrecadatória e privacidade financeira/autonomia do cidadão — o próprio documento reconhece isso como 'o principal ponto de ataque à proposta'.",
    "")

add(C_WG, "Segurança Pública", "Eixo 3 — Segurança Pública > Pilar 1: sistema penitenciário federal de segurança máxima para lideranças, com RDD sob controle judicial",
    "Ampliar a capacidade federal de custódia de lideranças de facção, com bloqueio de telefonia, rodízio nacional de custodiados e RDD aplicado com controle judicial periódico.",
    "🟢",
    "Proposta dentro do ordenamento (RDD já existe, Lei 10.792/2003), com ênfase explícita em manter controle judicial e revisão periódica — mais cuidadosa institucionalmente do que propostas equivalentes de outros planos analisados neste conjunto.",
    "")

add(C_WG, "Segurança Pública", "Eixo 3 — Segurança Pública > Plebiscito sobre modelo penitenciário de segurança máxima inspirado em El Salvador",
    "Submeter a plebiscito apenas o modelo arquitetônico e de custódia de segurança máxima (não a suspensão de garantias), com caderno técnico prévio mostrando prós e contras documentados do modelo salvadorenho.",
    "🟢",
    "Este é o tratamento tecnicamente mais rigoroso do 'modelo Bukele' entre os seis planos analisados até agora: o documento distingue corretamente o que pode e o que não pode ir a voto popular — direitos e garantias individuais são cláusula pétrea (art. 60, §4º, IV, CF) e não se submetem a plebiscito, e a convocação do plebiscito é ato do Congresso (art. 49, XV, CF e Lei 9.709/98), não do Presidente, distinção que o texto explicita corretamente. Também documenta de forma equilibrada os dois lados do modelo salvadorenho (queda de homicídios e aprovação popular versus alertas da CIDH e Anistia Internacional sobre prisões arbitrárias e mortes sob custódia), evitando o endosso acrítico que aparece em propostas semelhantes de outros planos.",
    "El Salvador segue sendo a referência internacional mais citada nesse tema entre os planos de direita analisados (Zema, Missão e agora Grassi) — mas este é o único dos três que separa explicitamente a arquitetura penitenciária (importável) do regime de exceção que a acompanhou no país de origem (não importável), com base em fontes primárias de direitos humanos citadas com data e origem.")

add(C_WG, "Segurança Pública", "Eixo 3 — Segurança Pública > Aplicação da condicionalidade já prevista na Lei 13.675/2018 para alimentação do Sinesp",
    "Aplicar de fato a condicionalidade legal já existente: estado que não alimentar o Sinesp no padrão e prazo perde acesso a recurso federal discricionário.",
    "🟢",
    "Proposta de execução de lei já vigente, sem necessidade de nova legislação — o documento é explícito e tecnicamente honesto ao apontar que o problema não é ausência de norma, mas de aplicação, distinguindo-se de outros planos que às vezes propõem 'criar' sistemas que já existem no papel.",
    "")

add(C_WG, "Segurança Pública", "Eixo 3 — Segurança Pública > Integração entre bases de segurança e bases não policiais (folha de pagamento, benefícios, registro empresarial)",
    "Cruzar mandados de prisão com bases de folha de pagamento pública, concessão de benefícios e registro de empresas, com registro auditável de cada consulta.",
    "🟡",
    "Tecnicamente valiosa para identificar foragidos que recebem benefícios ou salário público, mas cruzamento de bases de dados sensíveis levanta risco real de uso indevido para perseguição, que o próprio documento reconhece ao propor registro auditável e responsabilização — ainda assim, tema tecnicamente contestado sobre o desenho de controles suficientes para um cruzamento dessa amplitude.",
    "")

add(C_WG, "Segurança Pública", "Eixo 13 — Defesa > 'Guerra ao tráfico': emprego permanente das Forças Armadas na fronteira via LC 97/1999, sem substituir policiamento urbano",
    "Empregar de forma permanente as Forças Armadas na faixa de fronteira com poder de polícia já previsto na LC 97/1999, com regras de engajamento publicadas e GLO com prazo e área delimitados.",
    "🟢",
    "Ponto jurídico bem tratado: o documento distingue corretamente 'guerra ao tráfico' (expressão retórica) de declaração de guerra em sentido constitucional (art. 84, XIX, CF, que exige autorização do Congresso e é dirigida a agressão estrangeira) — evitando o uso equivocado do termo que aparece em discursos políticos sobre o tema. O emprego de Forças Armadas na fronteira já é legalmente possível e a proposta acrescenta salvaguardas explícitas (prazo determinado, relatório ao Congresso).",
    "")

add(C_WG, "Direitos", "Eixo 3 — Segurança Pública > Cadastro nacional de infratores por maus-tratos a animais, integrado à avaliação de risco de violência doméstica",
    "Criar cadastro nacional de infratores por maus-tratos a animais, usado como fator de alerta na avaliação de risco de violência doméstica, com base na 'Teoria do Elo'.",
    "🟡",
    "Proposta de baixo custo e sem entrave jurídico aparente (não depende de Emenda). A 'Teoria do Elo' (link entre crueldade animal e violência interpessoal, incluindo doméstica) tem sustentação em parte da literatura criminológica internacional, mas o próprio documento é tecnicamente honesto ao classificá-la como 'achado não fechado' e não consenso — postura de rigor pouco comum entre os planos analisados neste conjunto, que tendem a apresentar teses de apoio às próprias propostas como fato consolidado.",
    "")

add(C_WG, "Desenvolvimento Social", "Eixo 4 — Saúde Única > Abordagem 'One Health': veterinário nas equipes municipais de vigilância em saúde; vigilância de zoonoses",
    "Induzir, com cofinanciamento federal, a presença de médico veterinário nas equipes municipais de vigilância em saúde e criar programa nacional permanente de vigilância de zoonoses.",
    "🟢",
    "Proposta tecnicamente sólida e alinhada à abordagem 'One Health' já adotada pela OMS e pela Organização Mundial de Saúde Animal — tema em que a formação profissional do candidato oferece um ângulo técnico pouco explorado nos demais planos analisados, com custo-benefício bem documentado (zoonoses são mais baratas de prevenir no território do que tratar no hospital).",
    "A abordagem One Health é adotada formalmente por OMS, FAO e OMSA desde 2010; países como Estados Unidos e Reino Unido têm estruturas interministeriais dedicadas de vigilância conjunta de saúde humana e animal.")

add(C_WG, "Saúde", "Eixo 4 — Saúde Única > Origem da Covid-19: apresentação equilibrada da hipótese zoonótica versus vazamento laboratorial",
    "Discutir a origem da Covid-19 citando a avaliação da OMS (hipótese zoonótica mais sustentada pela evidência) e a divergência de agências de inteligência americanas (hipótese de acidente laboratorial, sem evidência científica publicada).",
    "🟢",
    "Tratamento factualmente preciso de um tema historicamente politizado — apresenta corretamente o estado da evidência científica disponível sem tomar partido além do que a evidência sustenta, distinguindo avaliação científica (OMS) de avaliação de inteligência (agências dos EUA, que divergem entre si e não publicam evidência científica para sua hipótese preferida).",
    "")

add(C_WG, "Direitos", "Eixo 5 — Proteção Animal > Fiscalização com poder de sanção efetiva; delegacias especializadas em crimes contra animais",
    "Estruturar fiscalização federal para dar efetividade ao Decreto 12.877/2026 (majoração de multas) e induzir, por cofinanciamento, delegacias especializadas em crimes contra animais com protocolo veterinário-forense.",
    "🟢",
    "Diagnóstico tecnicamente preciso (lei existe, capacidade operacional de fiscalização é o gargalo real) e proposta de execução dentro do ordenamento vigente — mesmo padrão de honestidade sobre o que já existe versus o que falta, já registrado em outras partes do documento.",
    "")

add(C_WG, "Agropecuária", "Eixo 6 — Agropecuária > Antecipação da rastreabilidade individual de bovinos para atender prazo do regulamento europeu antidesmatamento (2026)",
    "Antecipar voluntariamente, com apoio de custo federal, a identificação individual de bovinos nos corredores de exportação sujeitos ao regulamento europeu, cujo cronograma nacional (2025-2032) só fecha seis anos depois do prazo europeu (2026).",
    "🟢",
    "Diagnóstico tecnicamente preciso e urgente (o Plano Nacional de Identificação de Bovinos, Portaria SDA/Mapa 1.331/2025, tem cronograma que não fecha com a exigência da UE) e proposta de mitigação bem desenhada (apoio de custo ao pequeno/médio produtor, para não excluir a agricultura familiar de cria).",
    "A União Europeia exige rastreabilidade plena de produtos livres de desmatamento a partir de 2026 (EUDR, Regulamento 2023/1115) — o descompasso de cronograma identificado no documento é um risco real e documentado para as exportações brasileiras de carne.")

add(C_WG, "Saúde", "Eixo 7 — Saúde > Fila nacional única e pública de procedimentos eletivos, com posição consultável pelo paciente",
    "Criar fila nacional única e pública por procedimento, com critério clínico de prioridade e posição consultável pelo próprio paciente; auditoria pública dos tempos de espera.",
    "🟢",
    "Convergência técnica notável com propostas already registradas para outros três candidatos deste conjunto (Zema, Missão e Lula) sobre fila por critério clínico e transparência — um dos poucos pontos de consenso técnico transversal ao espectro político identificados nesta análise.",
    "")

add(C_WG, "Educação", "Eixo 8 — Educação > PEC da Pesquisa: transformar bolsista de pós-graduação/pesquisa em servidor público de carreira",
    "Enviar PEC criando carreira federal de pesquisador com concurso, vínculo, previdência e remuneração compatível com a titulação, substituindo o modelo de bolsa sem vínculo.",
    "🟡",
    "Diagnóstico bem fundamentado sobre a fuga de cérebros formados com dinheiro público (o Brasil forma e o exterior emprega), mas criar uma nova carreira de servidor público é despesa obrigatória e continuada, com custo fiscal relevante ainda não dimensionado — o próprio documento reconhece essa limitação e promete implementação por etapas, honestidade pouco comum nas propostas analisadas neste conjunto.",
    "Diversos países desenvolvidos (Alemanha, França) têm carreiras estáveis de pesquisador vinculadas a institutos públicos, diferente do modelo brasileiro de bolsa temporária sem vínculo — mas a transição de um modelo para outro em escala nacional não tem precedente direto documentado.")

add(C_WG, "Esporte", "Eixo 9 — Esporte > Inscrição individual e direta do atleta na plataforma federal do Bolsa Atleta, sem intermediação de federação",
    "Permitir inscrição individual do atleta/paratleta na plataforma federal, com comprovação por resultado oficial auditável e pagamento direto na conta, sem exigência de anuência de federação esportiva.",
    "🟢",
    "Proposta concreta que resolve um problema real de desenho institucional (dependência do atleta de boa relação política com a federação de sua modalidade) sem entrave jurídico aparente — alteração de desenho de programa já existente (Bolsa Atleta, desde 2004), dentro do ordenamento.",
    "")

add(C_WG, "Infraestrutura", "Eixo 10 — Habitação > Portabilidade do histórico de aluguel como comprovação de capacidade de pagamento para financiamento habitacional",
    "Reconhecer o histórico de pagamento de aluguel como comprovação de capacidade de pagamento, dando acesso a financiamento com parcela equivalente ao aluguel já pago, com livre escolha do imóvel pelo beneficiário.",
    "🟢",
    "Proposta tecnicamente bem desenhada, com identificação clara das três fontes de subsídio para juros baixos (FGTS/SBPE direcionado, redução de custo de originação via automação, garantia pública parcial) — mais detalhada tecnicamente do que a proposta equivalente do Missão sobre reformular o MCMV, e sem os problemas de indenização que marcam propostas de expropriação de imóveis de outros planos.",
    "Rent-to-own (aluguel com intenção de compra) é modelo consolidado nos EUA e Reino Unido no setor privado, e mais recentemente formalizado por lei na Itália (2014); no Brasil, startups como a aMORA já operam modelo semelhante em escala privada e municipal — a inovação da proposta é aplicar a lógica em escala de política pública nacional com fontes de subsídio explícitas.")

add(C_WG, "Gestão Pública", "Eixo 11 — Estado Digital > Execução com ônus da Lei 14.534/2023 (CPF como identificador único), com auditoria pública e responsabilização de dirigente",
    "Auditar e publicar o grau de cumprimento da Lei 14.534/2023 (que já obriga interoperabilidade de bases federais pelo CPF desde 2025) órgão por órgão, com efeito sobre gratificação e permanência no cargo do dirigente que não cumprir.",
    "🟢",
    "Mesmo padrão de honestidade institucional já observado em outros eixos: reconhece que o problema não é ausência de lei (a Lei 14.534/2023 já obriga isso, com prazo vencido em janeiro de 2025), mas de execução — proposta de accountability administrativa dentro do ordenamento.",
    "")

add(C_WG, "Infraestrutura", "Eixo 12 — Infraestrutura > Programa Brasil nos Trilhos: expansão ferroviária de carga com regime de autorização privada",
    "Retomar corredores ferroviários de carga prioritários e ampliar o uso do regime de autorização ferroviária (que permite ao setor privado construir e operar ferrovia própria).",
    "🟢",
    "Proposta técnica consensual sobre modal de transporte de carga, dentro do ordenamento (regime de autorização ferroviária já existe desde a Nova Lei das Ferrovias, Lei 14.273/2021).",
    "")

add(C_WG, "Agropecuária", "Eixo 12 — Infraestrutura > Mineração em terra indígena: regulamentação do art. 231, §3º com três condições (consulta prévia, participação econômica, licenciamento pleno)",
    "Enviar projeto de lei regulamentando a exploração mineral em terras indígenas, condicionado a consentimento da comunidade via Convenção 169 da OIT, participação econômica direta na lavra e licenciamento ambiental pleno sem uso de mercúrio.",
    "🟡",
    "Entre os planos analisados que tocam neste tema (Zema, com atividades econômicas amplas em terras indígenas, e Missão, com mineração de fertilizantes), este é o tratamento juridicamente mais cuidadoso: reconhece explicitamente que o art. 231, §3º, CF, exige autorização do Congresso caso a caso e oitiva das comunidades, cita a vedação específica à lavra garimpeira em terra indígena (art. 23, 'a', Lei 7.805/89) e a exigência de consulta livre, prévia e informada da Convenção 169 da OIT — e reconhece abertamente que 'o caminho jurídico é estreito e demorado' e que qualquer marco legal 'será judicializado no dia seguinte à publicação'. Mesmo com esse cuidado, o tema permanece um dos mais litigiosos do direito constitucional brasileiro, e a proposta, ainda que bem including salvaguardas, abre um debate genuinamente contestado entre exploração econômica regulada e proteção territorial indígena.",
    "")

add(C_WG, "Defesa Nacional", "Eixo 13 — Defesa > Apoio à PEC 55/2023: piso de 2% do PIB em defesa, com 35% vinculado a modernização",
    "Apoiar a aprovação da PEC 55/2023, que fixa piso de 2% do PIB para defesa com pelo menos 35% vinculado a modernização, com elevação gradual ao longo do mandato.",
    "🟡",
    "Tecnicamente possível via Emenda (já em tramitação desde 2023) e com desenho que mitiga o principal risco (captura do aumento por despesa corrente/folha, via vinculação de 35% a modernização) — mas o próprio documento cita objeção técnica legítima de economistas (Bráulio Borges, FGV IBRE) sobre o risco de vincular percentual fiscal na Constituição reduzir flexibilidade orçamentária às custas de outras áreas, reconhecendo abertamente essa tensão em vez de escondê-la.",
    "")

add(C_WG, "Defesa Nacional", "Eixo 13 — Defesa > Recomposição do soldo com prioridade para a base da hierarquia militar (piso não inferior ao salário mínimo)",
    "Elevar o piso do soldo do soldado-recruta (hoje R$1.177, abaixo do salário mínimo de R$1.621) e recompor de forma escalonada, com percentual maior para as graduações mais baixas.",
    "🟢",
    "Diagnóstico factual preciso (piso do soldo abaixo do salário mínimo nacional é uma distorção documentada) e proposta de correção dentro do ordenamento, com desenho redistributivo explícito (maior ganho percentual na base da hierarquia).",
    "")

add(C_WG, "Reforma Institucional", "Eixo 14 — Pacto Institucional > Agenda legislativa limitada a 5 prioridades por semestre; respeito a decisões judiciais desfavoráveis",
    "Limitar a agenda legislativa prioritária a cinco projetos por semestre e comprometer-se a respeitar decisões judiciais desfavoráveis ao governo, usando meios processuais em vez de embate retórico.",
    "🟢",
    "Compromisso de governança institucional sem entrave jurídico, e notavelmente na direção oposta às propostas de outros planos (Zema, Missão) que buscam reduzir o poder de revisão do Judiciário sobre o Executivo/Legislativo — aqui a postura declarada é de deferência institucional.",
    "")


# =========================================================================
# EDMILSON COSTA (PCB) — Programa "Construir o Poder Popular, rumo ao
# Socialismo": Introdução, 5 Grandes Transformações e 21 Pontos da
# Plataforma Anticapitalista e Anti-imperialista.
# =========================================================================

C_PCB = "Edmilson Costa (PCB)"

add(C_PCB, "Reforma Institucional", "1. Na Política > Assembleia Constituinte de Novo Tipo, com metade eleita por 'Encontros da Classe Trabalhadora'",
    "Convocar, em 2 anos, uma nova Assembleia Constituinte cuja metade dos membros é eleita por organizações sociais/populares (ENCLATs) e a outra metade por voto universal.",
    "🔴",
    "A Constituição vigente não prevê mecanismo de auto-substituição por uma nova assembleia constituinte com representação não-eleitoral direta e universal — uma Constituinte só pode ser convocada rompendo a ordem constitucional atual (poder constituinte originário), o que está fora do processo de reforma via PEC (poder constituinte derivado, art. 60, CF, que tem limites materiais, as cláusulas pétreas). Eleger metade dos membros por organizações sociais e não por voto direto e universal também rompe com o princípio 'um cidadão, um voto' (art. 14, CF).",
    "Rupturas constitucionais desse tipo ocorreram na Venezuela (1999, Constituinte de Chávez) e na Bolívia (2006-2009, Constituinte de Morales), ambas seguidas de forte concentração de poder no Executivo e disputas duradouras sobre a legitimidade do processo.")

add(C_PCB, "Reforma Institucional", "1. Na Política > Extinção do Senado e Parlamento Unicameral",
    "Extinguir o Senado Federal e substituí-lo por um parlamento unicameral.",
    "🔴",
    "A forma federativa de Estado é cláusula pétrea (art. 60, §4º, I, CF), e o Senado é a Casa de representação paritária dos Estados na Federação (art. 46, CF) — extingui-lo esvazia a própria lógica federativa de equilíbrio entre entes, sendo até discutível se uma PEC poderia fazer isso sem violar a cláusula pétrea, e não apenas lei ordinária como o texto sugere.",
    "A maioria das federações mantém legislativo bicameral justamente para equilibrar representação populacional (câmara baixa) e territorial/federativa (câmara alta) — casos como Alemanha, EUA, Argentina e Austrália. Países unicamerais tendem a ser Estados unitários (Portugal, Suécia, Dinamarca), não federações.")

add(C_PCB, "Reforma Institucional", "1. Na Política > Mandatos revogáveis por referendo popular (recall)",
    "Permitir revogação de mandatos executivos (após 1 ano) e legislativos (após 6 meses) mediante referendo popular, com coleta de 1% de assinaturas.",
    "🔴",
    "O recall de mandatos eletivos não existe no ordenamento brasileiro atual e alteraria a duração fixa do mandato prevista constitucionalmente (art. 82 para Presidente, por exemplo) — exigiria Emenda Constitucional, e ainda haveria debate sobre violação ao princípio da separação de poderes e da segurança do mandato representativo. Tecnicamente possível via PEC (não é cláusula pétrea em si), mas o texto trata como mudança legal simples.",
    "Recall de mandatos existe formalmente na Venezuela, Bolívia e Equador (para presidentes) e em vários Estados americanos (Califórnia, o caso mais notório, revogou o mandato do governador Gray Davis em 2003). Na América Latina, seu uso tem sido raro e frequentemente politizado, o que levanta questionamentos sobre instrumentalização partidária do mecanismo.")

add(C_PCB, "Reforma Institucional", "1. Na Política > Orçamento Popular 100% deliberativo",
    "Fazer com que trabalhadores decidam diretamente a aplicação de recursos do orçamento público.",
    "🟡",
    "O orçamento participativo já é praticado em diversos municípios brasileiros (Porto Alegre é referência histórica desde 1989) e não fere a Constituição, desde que a decisão final sobre a Lei Orçamentária Anual permaneça no Congresso (art. 165, CF, prerrogativa do Legislativo). Torná-lo '100% deliberativo' em nível federal, substituindo a competência do Congresso, é tecnicamente mais delicado.",
    "Porto Alegre é referência mundial em orçamento participativo, replicada em centenas de cidades ao redor do mundo (inclusive na Europa); nenhum país, porém, aplicou orçamento participativo direto substituindo integralmente a aprovação parlamentar do orçamento nacional.")

add(C_PCB, "Reforma Institucional", "1. Na Política > Revogação da reforma eleitoral de 2015/2016 (cláusula de barreira e financiamento privado)",
    "Revogar a Lei 13.165/2015 e a EC 91/2016, extinguindo cláusula de barreira e financiamento privado de campanhas.",
    "🟢",
    "O financiamento exclusivamente público de campanhas e a revisão da cláusula de desempenho são temas já debatidos no Congresso e não esbarram em vedação constitucional — dentro do processo legislativo ordinário/PEC conforme o caso, tema legitimamente contestado entre quem defende financiamento misto e quem defende só o público.",
    "Diversos países europeus (França, Alemanha) vedam ou limitam fortemente doações empresariais a campanhas, com financiamento público relevante; nos EUA, ao contrário, o caso Citizens United (2010) ampliou o espaço para financiamento privado, mostrando que há modelos distintos funcionando em democracias consolidadas.")

add(C_PCB, "Reforma Institucional", "1. Na Política > Estatização dos meios de comunicação privados em cooperativas de trabalhadores",
    "Transformar monopólios privados de comunicação em cooperativas de trabalhadores; fortalecer a EBC sob conselho de trabalhadores.",
    "🔴",
    "Transferir a propriedade de veículos de comunicação privados para cooperativas de trabalhadores sem processo de desapropriação com indenização fere o direito de propriedade (art. 5º, XXII, CF); além disso, o art. 220, CF veda qualquer forma de censura ou controle estatal sobre a liberdade de imprensa — estatizar/socializar compulsoriamente a mídia privada tensiona diretamente essa garantia.",
    "Países com forte concentração de mídia estatal ou 'socializada' compulsoriamente (Cuba, Venezuela sob Chávez/Maduro, que expropriou emissoras como a RCTV em 2007) registraram queda acentuada em rankings internacionais de liberdade de imprensa, como o da Repórteres Sem Fronteiras.")

add(C_PCB, "Reforma Institucional", "1. Na Política > Democratização do Judiciário com mandatos fixos revogáveis",
    "Instituir mandatos de 10 anos, eletivos e revogáveis pelo 'Poder Popular', para membros de tribunais superiores e regionais.",
    "🔴",
    "A vitaliciedade da magistratura é garantia constitucional expressa (art. 95, I, CF) ligada à independência do Judiciário, um dos pilares da separação de poderes (cláusula pétrea, art. 60, §4º, III, CF). Submeter juízes a eleição e revogação popular tensiona diretamente essa garantia, criando risco de captura política das decisões judiciais.",
    "A eleição direta de juízes existe em partes dos Estados Unidos (nível estadual, não federal) e é criticada pela doutrina majoritária de direito comparado por associar decisões judiciais a ciclos eleitorais e pressão de opinião pública, especialmente em matéria penal.")

add(C_PCB, "Finanças Públicas", "2. Na Economia > Nacionalização do sistema monetário e financeiro; Banco dos Trabalhadores",
    "Estatizar bancos privados e criar um 'Banco dos Trabalhadores' para gestão de fundos previdenciários.",
    "🔴",
    "Estatização de bancos privados sem indenização aos acionistas fere o direito de propriedade (art. 5º, XXII, CF), no mesmo raciocínio aplicável a outras propostas de nacionalização compulsória neste ciclo eleitoral.",
    "Cuba e a Venezuela nacionalizaram parte de seus sistemas bancários com resultado de contração do crédito privado e fuga de capitais; não há caso recente de nacionalização bancária ampla bem-sucedida em economia de mercado consolidada.")

add(C_PCB, "Finanças Públicas", "2. Na Economia > Suspensão do pagamento de juros/amortização da dívida durante investigação; reestruturação com títulos de longo prazo",
    "Criar comissão para investigar a dívida pública e suspender pagamentos de juros durante a investigação.",
    "🟡",
    "Não é inconstitucional per se — a União pode legislar sobre sua própria dívida — mas mesmo uma suspensão temporária tem histórico de gerar rebaixamento de rating e perda de acesso a crédito, com risco sobre poupadores e fundos de pensão que detêm títulos públicos.",
    "Equador (2008) e Argentina (2001) fizeram auditorias/moratórias parciais de suas dívidas; em ambos os casos houve queda de rating e anos de isolamento dos mercados internacionais de crédito.")

add(C_PCB, "Finanças Públicas", "2. Na Economia > Revogação do Arcabouço Fiscal, da LRF, da Lei das Estatais e fim da autonomia do BC",
    "Revogar o arcabouço fiscal, a Lei de Responsabilidade Fiscal (LC 101/2000), a Lei das Estatais (13.303/2016) e a autonomia do Banco Central (LC 179/2021).",
    "🟡",
    "Todas essas são leis ordinárias/complementares que podem ser revogadas por processo legislativo comum, sem vício de inconstitucionalidade — mas são regras desenhadas justamente para dar previsibilidade fiscal e afastar ingerência política sobre a política monetária; revogá-las em bloco é tema de forte disputa técnica e ideológica sobre o desenho da política econômica, sem resposta técnica única.",
    "A autonomia formal de bancos centrais é padrão hoje na maioria das economias desenvolvidas e emergentes (Fed, BCE, Banco Central do Chile) como forma de ancorar expectativas de inflação; países que politizaram fortemente a autoridade monetária (Turquia sob Erdogan, Argentina em diferentes períodos) enfrentaram episódios de inflação elevada e persistente.")

add(C_PCB, "Desenvolvimento Econômico", "2. Na Economia > Retomada das empresas privatizadas; Comissão da Verdade das Privatizações",
    "Reestatizar empresas privatizadas e investigar irregularidades no processo de privatização, punindo responsáveis.",
    "🔴",
    "Investigar e apurar eventuais ilegalidades em privatizações passadas está dentro do ordenamento (função de controle e responsabilização já exercida por TCU e Ministério Público). Mas a reestatização em si, sem processo individualizado de desapropriação com indenização, fere o direito de propriedade dos atuais controladores privados.",
    "")

add(C_PCB, "Trabalho e Emprego", "3. Área Social > Redução da jornada para 30h semanais sem redução salarial; fim da escala 6x1",
    "Reduzir a jornada máxima nacional para 30 horas semanais sem redução de salário e extinguir a escala 6x1.",
    "🟡",
    "Redução de jornada por lei ordinária é possível (o teto constitucional de 44h do art. 7º, XIII, CF é máximo, não mínimo), mas reduzir para 30h mantendo o mesmo salário eleva substancialmente o custo da hora trabalhada — tema de forte disputa econômica entre ganhos de produtividade/qualidade de vida e impacto sobre competitividade e emprego, sem solução técnica consensual.",
    "A Bélgica (2022) e a Islândia (piloto 2015-2019) testaram semanas reduzidas com resultados considerados positivos; a proposta brasileira, ao reduzir a 30h (bem abaixo das 36-38h típicas dessas experiências), é mais radical que qualquer experimento em curso em grande economia.")

add(C_PCB, "Trabalho e Emprego", "3. Área Social > Estabilidade no emprego após 5 anos, conforme Convenção 158 da OIT",
    "Resgatar estabilidade no emprego após 5 anos de vínculo, seguindo a Convenção 158 da OIT.",
    "🟡",
    "O Brasil ratificou a Convenção 158 em 1995 e a denunciou (saiu dela) já em 1996; em 2023 o STF validou essa denúncia (ADI 1.625), mantendo a possibilidade de demissão sem justa causa no país. Reinstituir estabilidade ampla exigiria nova lei (ou nova adesão ao tratado, com aprovação do Congresso) — não é inconstitucional, mas reverte uma política sedimentada há quase 30 anos e é tema de forte disputa entre proteção ao emprego e flexibilidade de contratação.",
    "A maioria dos países da OCDE não adota estabilidade rígida após tempo de casa, preferindo indenizações crescentes por tempo de serviço (como o próprio FGTS brasileiro); a Convenção 158 tem baixa adesão global — apenas 36 países a ratificaram, e o Brasil não é mais um deles.")

add(C_PCB, "Reforma Institucional", "3. Área Social > Reforma agrária popular com desapropriação sem indenização de latifúndios improdutivos e trabalho escravo",
    "Desapropriar latifúndios improdutivos, áreas de trabalho escravo ou fazendas sem função social, sem indenização.",
    "🔴",
    "A desapropriação de imóvel rural que não cumpre função social exige, pelo art. 184, CF, 'justa e prévia indenização em títulos da dívida agrária'; apenas a hipótese específica de propriedades com trabalho escravo comprovado pode ser expropriada sem indenização ao proprietário (art. 243, CF, EC 81/2014). Estender a ausência de indenização a todo latifúndio 'improdutivo' extrapola o texto constitucional vigente.",
    "")

add(C_PCB, "Segurança Pública", "3. Área Social > Fim da 'guerra às drogas'; desmilitarização e unificação das polícias",
    "Pôr fim à política de guerra às drogas e desmilitarizar/unificar as forças policiais estaduais.",
    "🔴",
    "A unificação das polícias com fim do caráter militar da PM exige Emenda Constitucional, pois a Polícia Militar é prevista como força auxiliar e reserva do Exército no art. 144, §6º, CF — mudança estrutural dessa natureza não pode ser feita por lei ordinária ou decreto.",
    "Portugal e Espanha descriminalizaram posse para uso pessoal sem legalizar produção/tráfico, com resultados considerados positivos em saúde pública; já a desmilitarização policial integral (Colômbia mantém polícia nacional de caráter militar, ao contrário do Brasil) não tem paralelo direto — é decisão de desenho institucional específica de cada país.")

add(C_PCB, "Direitos", "10. Combate às opressões > Legalização do aborto; criminalização da misoginia",
    "Legalizar o aborto com atendimento garantido na rede pública; criminalizar a misoginia como conduta específica.",
    "🟡",
    "Tema legitimamente contestado, com posições religiosas, morais e de saúde pública em disputa em praticamente todas as democracias — o STF já julgou casos pontuais (ADPF 54, anencefalia) sem estabelecer descriminalização geral; mudança ampla exigiria lei federal e provavelmente enfrentaria disputa judicial sobre o âmbito de proteção à vida (art. 5º, caput, CF).",
    "Argentina, Uruguai, Colômbia e México (parcialmente) legalizaram o aborto na última década na América Latina; já Polônia e El Salvador mantêm das legislações mais restritivas do mundo ocidental — não há consenso internacional, e o desenho de prazos e exceções varia enormemente entre os países que legalizaram.")

add(C_PCB, "Segurança Pública", "13. Segurança dos Direitos > Descriminalização de drogas e legalização da maconha a curto prazo",
    "Descriminalizar o uso de drogas e legalizar a maconha em curto prazo.",
    "🟡",
    "O STF já descriminalizou o porte de maconha para uso pessoal (RE 635.659, 2024, com critério objetivo de 40g/6 plantas fêmeas) — a proposta vai além, defendendo legalização plena (produção e comércio regulados), que ainda depende de lei federal específica; tema legitimamente contestado entre política de saúde pública e preocupações de segurança pública.",
    "Uruguai (2013) e Canadá (2018) legalizaram integralmente a maconha, com Estado regulando produção e venda; nos EUA, a legalização avança estado a estado apesar de a droga permanecer ilegal no nível federal — mostrando trajetórias distintas de regulação gradual.")

add(C_PCB, "Segurança Pública", "13. Segurança dos Direitos > Expropriação do sistema financeiro que financia o crime organizado ('Faria Lima')",
    "Expropriar ativos do sistema financeiro por considerá-lo financiador do crime organizado.",
    "🔴",
    "Expropriação genérica de instituições financeiras com base em alegação não individualizada de financiamento ao crime organizado, sem processo penal e civil específico contra cada instituição/pessoa responsável, viola o devido processo legal (art. 5º, LIV, CF) e o direito de propriedade — combate a lavagem de dinheiro já tem instrumentos específicos (Lei 9.613/1998, Coaf) que exigem apuração individualizada.",
    "")

add(C_PCB, "Saúde", "5. Saúde 100% pública > Estatização de todo o setor privado de saúde; proibição de comunidades terapêuticas",
    "Estatizar hospitais e planos de saúde privados; proibir comunidades terapêuticas; investir 10% do PIB no SUS.",
    "🔴",
    "Estatizar hospitais e operadoras privadas sem indenização fere o direito de propriedade (art. 5º, XXII, CF). Já elevar o investimento em saúde para 10% do PIB é factível dentro do ordenamento (🟢), mas fica prejudicado pelo componente de estatização compulsória; a proibição de comunidades terapêuticas (hoje reguladas e parcialmente financiadas pelo poder público em política de saúde mental/drogas) é tema tecnicamente contestado entre modelos de tratamento.",
    "Nenhum país com sistema de saúde dual consolidado (Reino Unido, Canadá, Alemanha) estatizou por completo seu setor de saúde suplementar; a tendência é regular fortemente a rede privada, como faz a ANS no Brasil.")

add(C_PCB, "Educação", "6. Educação > Estatização do sistema privado de ensino; fim do vestibular; ampliação de cotas",
    "Tornar toda a educação 100% pública, estatizando escolas e universidades privadas; extinguir o vestibular.",
    "🔴",
    "Estatizar compulsoriamente instituições de ensino privadas fere o direito de propriedade (art. 5º, XXII, CF) e a livre iniciativa no campo educacional (art. 209, CF garante expressamente que 'o ensino é livre à iniciativa privada'), sendo esta última uma vedação constitucional direta e específica à proposta, não apenas um problema de indenização. Extinguir totalmente processos seletivos sem mecanismo alternativo definido é de operacionalização incerta em vagas limitadas.",
    "Cuba estatizou por completo seu sistema educacional após a revolução; é hoje uma exceção rara no mundo — mesmo países com forte tradição de ensino público gratuito e de qualidade (países nórdicos) mantêm setor privado de ensino coexistindo com o público.")

add(C_PCB, "Desenvolvimento Social", "5. Saúde/8. Transporte > Estatização de portos, aeroportos, ferrovias e rodovias; tarifa zero no transporte público",
    "Reestatizar toda a infraestrutura de transporte concedida à iniciativa privada e implantar tarifa zero nacional.",
    "🔴",
    "Reverter concessões vigentes de portos, aeroportos, ferrovias e rodovias sem indenização às concessionárias fere o equilíbrio econômico-financeiro dos contratos administrativos (art. 37, XXI, CF e Lei 8.987/1995) — reversão é possível apenas ao término do prazo contratual ou mediante indenização em caso de encampação antecipada, o que o texto não prevê.",
    "Tallinn (Estônia) e Luxemburgo adotam transporte público gratuito financiado por impostos gerais, mas mantendo a operação sob empresas públicas ou concessionárias reguladas — não houve, nesses casos, ruptura unilateral de contratos de concessão de infraestrutura de grande porte como portos e aeroportos.")

add(C_PCB, "Meio Ambiente", "9. Meio Ambiente > Combate ao desmatamento e à mineração ilegal; empresa pública de serviços ambientais",
    "Reforçar fiscalização ambiental, combater desmatamento e garimpo ilegal, criar empresa pública de gestão ambiental.",
    "🟢",
    "Dentro da competência ambiental do Estado (art. 225, CF) e sem vício jurídico — fiscalização e criação de empresas públicas em áreas de interesse ambiental são instrumentos já usados (caso do Serviço Florestal Brasileiro).",
    "")

add(C_PCB, "Política Externa", "21. Solidariedade internacional > Rompimento de relações com Israel; fim da OTAN; fortalecimento de ALBA/UNASUL",
    "Romper relações diplomáticas e econômicas com Israel; defender o fim da OTAN; fortalecer blocos como ALBA e UNASUL.",
    "🟡",
    "Romper relações diplomáticas com um Estado soberano é prerrogativa do Poder Executivo (art. 84, VII, CF) e não é inconstitucional, mas é decisão de política externa de altíssimo impacto econômico e diplomático (Israel é parceiro comercial e tecnológico relevante) — tema de disputa internacional ativa, com posições fortemente divididas mesmo dentro da esquerda global sobre a forma de pressão diplomática mais eficaz.",
    "Bolívia (sob Evo Morales, 2009) e a Venezuela romperam relações diplomáticas com Israel; a maioria dos países ocidentais, incluindo governos de esquerda na América Latina (Chile, Colômbia), tem preferido suspender ou rebaixar relações sem ruptura total, mantendo canais diplomáticos abertos.")

add(C_PCB, "Defesa Nacional", "19. Nova Política de Defesa > Estatização da indústria bélica; fim de acordos militares com os EUA; fim do serviço militar obrigatório",
    "Estatizar empresas de defesa (Avibrás, Taurus), encerrar acordos militares com os EUA e extinguir o alistamento militar obrigatório.",
    "🔴",
    "O componente de estatização de empresas privadas de defesa sem indenização fere o direito de propriedade (art. 5º, XXII, CF), no mesmo raciocínio de outras propostas de nacionalização deste programa. Já o fim do serviço militar obrigatório teria de enfrentar o art. 143, CF, que trata o serviço militar como obrigatório nos termos de lei — extinguir a obrigatoriedade exigiria alterar essa lei (Lei do Serviço Militar), o que é possível por lei ordinária, mas o dispositivo constitucional trata o serviço militar como regra, com dispensas específicas já previstas.",
    "Países como Alemanha e Suécia suspenderam o serviço militar obrigatório nas últimas décadas e depois o reintroduziram parcialmente diante de tensões geopolíticas recentes (a Suécia reativou o alistamento em 2018) — mostrando que a obrigatoriedade tende a ser reavaliada conforme o contexto de segurança regional, não abolida definitivamente.")

add(C_PCB, "Reforma Institucional", "20. Memória, Verdade e Justiça > Julgamento e punição dos responsáveis por torturas da ditadura",
    "Julgar e punir responsáveis por tortura e assassinatos cometidos durante a ditadura militar (1964-1985).",
    "🟡",
    "Mesmo raciocínio já aplicável a propostas semelhantes de outros candidatos de esquerda neste ciclo: o STF, na ADPF 153 (2010), validou a interpretação ampla da Lei da Anistia, mas a Corte Interamericana de Direitos Humanos condenou o Brasil no caso Gomes Lund (2010) por essa mesma interpretação — há decisões conflitantes entre uma corte doméstica e uma corte internacional cuja jurisdição o Brasil reconhece.",
    "Argentina, Chile e Uruguai revisaram ou anularam suas leis de anistia décadas após suas ditaduras e processaram militares por crimes de lesa-humanidade; o Brasil é hoje o único país do Cone Sul que manteve integralmente sua lei de anistia sem revisão judicial.")

add(C_PCB, "Defesa Nacional", "19. Nova Política de Defesa > Retomada da base de Alcântara e revogação do contrato de terras raras",
    "Encerrar o acordo de uso da base de Alcântara com os EUA e revogar contratos de exportação de terras raras.",
    "🟡",
    "O Acordo de Salvaguardas Tecnológicas de Alcântara (2019, ratificado pelo Congresso) não cede território — permite lançamentos comerciais mediante remuneração e pode ser denunciado pelo Executivo (art. 84, VIII, CF), com custo diplomático e de receita. Sobre terras raras, não existe hoje um único 'contrato de entrega' estatal a revogar: a exploração é feita por empresas privadas (caso da mina Serra Verde, em Goiás) com contratos comerciais junto a compradores chineses e, mais recentemente, também americanos — o texto trata como acordo estatal único, simplificando uma realidade de contratos privados de mineração.",
    "Litígios sobre minerais críticos são hoje disputa geopolítica central entre EUA e China; países como Austrália, Chile e Indonésia têm reforçado exigências de processamento local antes da exportação como forma de reter valor agregado — direção regulatória diferente da simples revogação de contratos privados proposta aqui.")

add(C_PCB, "Combate à Corrupção", "14. Democratização do Judiciário > Reforma estrutural do MP e tribunais; fim de penduricalhos acima do teto",
    "Reformar estruturalmente o Judiciário e o Ministério Público; eliminar verbas que ultrapassem o teto constitucional.",
    "🟢",
    "O combate a penduricalhos que superam o teto constitucional (art. 37, XI, CF) já é pauta consolidada de controle (CNJ, TCU) e está dentro do ordenamento — reforço de transparência e controle social sobre o Judiciário não tem vício jurídico, desde que preservada a independência funcional dos magistrados (distinta da proposta de mandato eletivo revogável, tratada à parte).",
    "")

add(C_PCB, "Desenvolvimento Social", "4. Moradia > Uso de imóveis da União e reestatização da Eletrobras; revogação do marco do saneamento",
    "Usar imóveis ociosos da União para moradia; reestatizar a Eletrobras; revogar o marco legal do saneamento básico.",
    "🔴",
    "Uso de imóveis ociosos da União para habitação está dentro do ordenamento e já é praticado (programas como 'Pode Entrar'). Já reestatizar a Eletrobras (privatizada em 2022) sem indenização aos acionistas atuais — incluindo fundos de pensão e investidores minoritários que compraram ações em bolsa — fere o direito de propriedade (art. 5º, XXII, CF); reverter via recompra em bolsa seria juridicamente possível, mas tem custo bilionário não equacionado no texto.",
    "")

add(C_PCB, "Direitos", "11. Enfrentamento ao racismo > Fim do Marco Temporal; Ministério dos Povos Indígenas com poder decisório sobre demarcações",
    "Extinguir a tese do Marco Temporal e dar ao Ministério dos Povos Indígenas poder decisório sobre demarcação de terras indígenas.",
    "🟡",
    "O STF já julgou o Marco Temporal inconstitucional (2023, Tema 1.031), mas o Congresso aprovou a Lei 14.701/2023 reintroduzindo a tese por via legislativa, gerando um conflito institucional em curso entre os Poderes sobre o tema — a posição do PCB se alinha à decisão do STF, mas o processo de demarcação em si envolve múltiplos interesses fundiários regionais que tornam o tema uma disputa política real, não apenas jurídica.",
    "")


# =========================================================================
# AUGUSTO CURY (AVANTE) — "Cultura da Paz em uma Sociedade Polarizada e
# Adoecida": Introdução + 20 Teses ("Principais Teses para Construir o
# Brasil dos Nossos Sonhos") + Três Grandes Reformas + Projetos 1-18
# (leitura completa do arquivo-texto de 194 páginas).
# =========================================================================

C_CURY = "Augusto Cury (AVANTE)"

add(C_CURY, "Finanças Públicas", "Tese 1 > Déficit público próximo de zero; controle rigoroso de gastos; redução gradual da dívida",
    "Buscar déficit público próximo de zero durante o mandato, com controle de gastos por ministério e redução gradual da dívida pública via crescimento e responsabilidade fiscal.",
    "🟡",
    "Meta fiscal legítima e dentro do ordenamento (o arcabouço fiscal já estabelece regras de trajetória de resultado primário) — mas 'déficit próximo de zero' sem detalhar cortes específicos ou reformas estruturais que o viabilizem é compromisso de resultado sem mecanismo, característico de vaguidão fiscal.",
    "")

add(C_CURY, "Reforma Institucional", "Tese 1 > Revisão do pacto federativo tributário: 'menos União, mais municípios'",
    "Revisar a divisão federativa de tributos para transferir mais recursos da União para os municípios.",
    "🟡",
    "Redesenhar a repartição de receitas tributárias entre entes federativos (arts. 157-162, CF) exige Emenda Constitucional — legal, mas de tramitação politicamente difícil, pois qualquer redistribuição federativa cria disputa direta entre União, Estados e Municípios sobre quem perde receita.",
    "")

add(C_CURY, "Finanças Públicas", "Tese 1 > Simplificação tributária e compromisso com carga tributária menor ao fim da transição da Reforma Tributária",
    "Acompanhar a implementação da reforma tributária (EC 132/2023) buscando reduzir a alíquota-referência final e dar transparência ao custo de regimes diferenciados.",
    "🟢",
    "Proposta de acompanhamento e ajuste dentro do processo já em curso da reforma tributária aprovada em 2023 — não cria obrigação nova além do que já está em tramitação, e a transparência sobre custo de benefícios fiscais é boa prática já defendida por órgãos de controle.",
    "")

add(C_CURY, "Gestão Pública", "Tese 2 > Estado Eficiente e Digital: metas por ministério, avaliação permanente e IA contra desperdícios",
    "Tornar o governo totalmente digital, com metas mensuráveis por ministério e uso de IA para identificar fraudes e desperdícios.",
    "🟢",
    "Modernização administrativa e uso de tecnologia para controle de gastos estão dentro da competência do Executivo e já são praticados em graus variados (portal da transparência, TCU usa cruzamento de dados) — proposta de reforço sem vício jurídico.",
    "A Estônia é a referência mundial em governo 100% digital (e-Residency, assinatura digital universal desde os anos 2000); o uso de IA para detectar fraude em gastos públicos já é praticado pelo TCU brasileiro e por auditorias fiscais em países como o Reino Unido (HMRC).")

add(C_CURY, "Desenvolvimento Econômico", "Tese 3 > Brasil Empreendedor: 10 mil Escolas de Empreendedorismo, Banco do Empreendedor, 10 milhões de novos empreendedores",
    "Criar rede nacional de escolas de empreendedorismo, banco especializado em crédito para pequenos negócios e meta de 10 milhões de novos empreendedores.",
    "🟡",
    "Fomento ao empreendedorismo e crédito facilitado são políticas dentro da competência do Estado (BNDES e bancos públicos já cumprem função semelhante) — mas a criação de um banco novo, a rede de 10 mil escolas e a meta de 10 milhões de empreendedores não vêm acompanhadas de estimativa de custo ou fonte de financiamento no documento.",
    "")

add(C_CURY, "Desenvolvimento Econômico", "Tese 3 > Regularização fundiária urbana em massa",
    "Ampliar a regularização fundiária de imóveis sem documentação definitiva.",
    "🟢",
    "A regularização fundiária urbana já tem marco legal (Lei 13.465/2017, REURB) — proposta de ampliação de política já existente, sem vício jurídico.",
    "")

add(C_CURY, "Desenvolvimento Econômico", "Tese 4 > Reindustrialização: semicondutores, indústria farmacêutica, terras raras, Corredores Estratégicos de Exportação, ZPEs",
    "Atrair investimentos em chips e semicondutores, ampliar indústria farmacêutica nacional, industrializar terras raras e criar cinco Corredores Estratégicos de Exportação com novos benefícios tributários, além de reativar o regime de Zonas de Processamento de Exportação (ZPEs).",
    "🟢",
    "Política industrial e regimes de incentivo à exportação (ZPEs existem desde o Decreto-Lei 2.452/1988, pouco utilizado) estão dentro da competência do Executivo/Congresso e compatíveis com compromissos da OMC quando não representam subsídio proibido — proposta de reativação de instrumento já previsto em lei, sem vício jurídico, embora a criação de novos benefícios tributários dependa de aprovação orçamentária específica.",
    "Zonas de Processamento de Exportação são amplamente usadas na China (desde Shenzhen, 1980), na Coreia do Sul e no México (as 'maquiladoras') como instrumento de industrialização voltada à exportação; o Brasil tem o regime previsto em lei desde 1988 mas com baixa adesão, ao contrário desses países.")

add(C_CURY, "Educação", "Tese 5 > Prioridade à educação básica, ensino técnico, valorização de professores e 'gestão da emoção' nas escolas",
    "Priorizar alfabetização na idade certa, expandir ensino técnico, valorizar professores e implantar programas de saúde emocional nas escolas.",
    "🟢",
    "Conjunto de políticas educacionais dentro da competência do MEC e dos entes federativos, sem vício jurídico — a valorização docente e o ensino técnico já são eixos de políticas públicas em curso (Novo Ensino Médio, Piso Salarial do Magistério).",
    "")

add(C_CURY, "Saúde", "Tese 6 > Modernização do SUS, telemedicina para 80% das consultas básicas e Programa Nacional de Saúde Mental",
    "Digitalizar prontuários do SUS, expandir telemedicina para desafogar filas de especialistas e lançar política nacional de saúde mental.",
    "🟢",
    "Medidas de gestão e digitalização do SUS já em curso (RNDS, prontuário eletrônico) e ampliação de telemedicina já regulamentada (Lei 14.510/2022) — proposta de expansão de políticas já existentes, sem vício jurídico. A meta de atender 80% das consultas básicas via telemedicina é ambiciosa e carece de detalhamento sobre infraestrutura de conectividade nas regiões mais remotas.",
    "")

add(C_CURY, "Segurança Pública", "Tese 7 > Segurança Pública 4.0: recriação do Ministério da Segurança Pública, polícia FOCO municipal, Programa FATO",
    "Recriar o Ministério da Segurança Pública, converter 5% dos servidores municipais em uma nova 'Polícia FOCO' e lançar o programa de integração tecnológica FATO (Força de Alerta Total).",
    "🟡",
    "Recriar o Ministério da Segurança Pública é ato discricionário do Executivo (já existiu entre 2019-2023) e não tem vício jurídico. Já a criação de uma força policial municipal nova a partir da conversão de 5% do funcionalismo municipal ('Polícia FOCO') esbarra na competência dos municípios para organizar suas próprias guardas municipais (art. 144, §8º, CF, que já prevê guardas municipais para proteção de bens e serviços, não com poder de polícia ostensiva pleno) — o texto não deixa claro se seria uma nova guarda municipal ampliada ou uma força de segurança pública paralela, o que gera incerteza sobre o enquadramento constitucional exato.",
    "")

add(C_CURY, "Segurança Pública", "Tese 7 > Diretor-Geral da PF escolhido por lista tríplice de delegados, mandato de 2 anos renovável",
    "Instituir escolha do Diretor-Geral da Polícia Federal a partir de lista tríplice de delegados de classe especial, com mandato fixo de dois anos.",
    "🟡",
    "Hoje a nomeação do Diretor-Geral da PF é ato discricionário do Presidente (cargo de livre nomeação), sem mandato fixo — instituir lista tríplice e mandato temporal é possível por lei ordinária (não é matéria de reserva constitucional), mas reduz a discricionariedade presidencial sobre um cargo estratégico de segurança, tema de disputa política real entre quem defende mais governabilidade ao Executivo e quem defende mais blindagem técnica da PF contra ingerência política.",
    "")

add(C_CURY, "Agropecuária", "Tese 8 > Agricultura 4.0: dobrar produção agropecuária, prazos máximos de licenciamento ambiental, cooperativismo",
    "Dobrar a produção agropecuária em 10 anos, estabelecer prazos legais máximos para licenciamento ambiental/sanitário/hídrico e dobrar o número de cooperados agrícolas.",
    "🟡",
    "Fixar prazos máximos para licenciamento ambiental é tema de disputa técnica real e atual no Congresso (o novo marco do licenciamento ambiental, Lei 14.995/2024, já trouxe prazos e licença por adesão e compromisso) — a proposta de Cury caminha na mesma direção de flexibilização processual já em curso, mas sem detalhar salvaguardas específicas para grandes empreendimentos de alto impacto.",
    "")

add(C_CURY, "Infraestrutura", "Tese 9 > Ampliação de concessões e PPPs; modernização logística; saneamento universal",
    "Ampliar concessões e parcerias público-privadas, modernizar a logística nacional e cumprir o Marco Legal do Saneamento Básico.",
    "🟢",
    "Dentro do ordenamento — concessões e PPPs já têm marco legal consolidado (Lei 8.987/1995, Lei 11.079/2004) e o cumprimento do Marco do Saneamento (Lei 14.026/2020) já é meta legal vigente, não uma novidade proposta pelo candidato.",
    "")

add(C_CURY, "Meio Ambiente", "Tese 10 > Economia verde: hidrogênio verde, mercado de carbono, Pagamento por Serviços Ambientais",
    "Investir em energia renovável, hidrogênio verde, regulamentar mercado de carbono e instituir Pagamento por Serviços Ambientais (PSA) a produtores que preservam vegetação nativa.",
    "🟢",
    "O mercado de carbono já foi regulamentado no Brasil (Lei 15.042/2024, SBCE) e o PSA já tem marco legal federal (Lei 14.119/2021, Política Nacional de PSA) — a proposta reforça políticas já vigentes, sem vício jurídico.",
    "A União Europeia opera o maior mercado de carbono do mundo (EU ETS, desde 2005); o Brasil, com o SBCE aprovado em 2024, ainda está em fase de regulamentação e implementação, com entrada em vigor prevista para os próximos anos.")

add(C_CURY, "Combate à Corrupção", "Tese 11 > Programa SEO (Sociedade Está de Olho); IA no controle de gastos; fortalecimento de órgãos de controle",
    "Criar rede de controle social 'Sociedade Está de Olho', usar IA para identificar fraudes em licitações e fortalecer Tribunais de Contas e Ministério Público.",
    "🟢",
    "Controle social e uso de tecnologia para fiscalização de gastos públicos são medidas dentro da competência do Executivo e reforçam mecanismos de transparência já existentes (Lei de Acesso à Informação, portais de transparência) — sem vício jurídico.",
    "")

add(C_CURY, "Direitos", "Tese 12 > Programa Mulheres Vivas: botão de pânico, autonomia econômica feminina, indicação de mulheres ao STF",
    "Criar programa de proteção à mulher com monitoramento por aplicativo, ampliar autonomia econômica feminina e priorizar mulheres nas indicações ao STF.",
    "🟢",
    "Reforço de políticas de proteção à mulher (Lei Maria da Penha já prevê medidas protetivas) e compromisso de indicação de mulheres ao STF são discricionários do Executivo e não ferem critérios constitucionais de nomeação (art. 101, CF, exige apenas notável saber jurídico e reputação ilibada, sem vedar prioridade de gênero na escolha entre candidatos qualificados).",
    "")

add(C_CURY, "Finanças Públicas", "Tese 12 > Revisão de matrizes de risco bancário para reduzir juros mais altos cobrados de mulheres",
    "Rever critérios e matrizes de risco usados por bancos na concessão de crédito para reduzir a disparidade de juros entre homens e mulheres.",
    "🟡",
    "Regular critérios de concessão de crédito de instituições financeiras privadas é possível via CMN/Banco Central (dentro do ordenamento), mas o texto não detalha o instrumento normativo específico nem como o Estado induziria bancos privados a mudar modelos proprietários de scoring de crédito — mais diretriz do que mecanismo.",
    "")

add(C_CURY, "Desenvolvimento Social", "Tese 13 > Juventude e futuro do trabalho: primeiro emprego com incentivo fiscal, empreendedorismo jovem, saúde mental",
    "Criar programa de inserção produtiva de jovens com incentivos fiscais para contratação, ampliar acesso a crédito para empreendedorismo jovem e reforçar saúde mental na juventude.",
    "🟢",
    "Incentivos fiscais para contratação de jovens já existem (Lei da Aprendizagem, Lei 10.097/2000, e programas como o Passaporte Trabalho) — proposta de ampliação de política já existente, dentro do ordenamento.",
    "")

add(C_CURY, "Desenvolvimento Econômico", "Tese 14 > Estratégia nacional de Inteligência Artificial e Marco Legal da IA",
    "Criar política nacional de IA como infraestrutura estratégica de Estado, com marco legal específico para inovação com segurança jurídica.",
    "🟢",
    "Já existe projeto de marco legal da IA em tramitação no Congresso (PL 2338/2023) — a proposta se alinha a um processo legislativo já em curso, sem vício jurídico.",
    "A União Europeia aprovou o AI Act (2024), primeira regulação abrangente de IA do mundo, com abordagem baseada em risco; o Brasil discute modelo semelhante no PL 2338/2023, ainda não aprovado.")

add(C_CURY, "Política Externa", "Tese 15 > Brasil como potência diplomática global; Embaixada 4.0 com metas de resultado",
    "Modernizar a rede diplomática com metas anuais de abertura de mercados e atração de investimentos por embaixada, medidas por indicadores públicos.",
    "🟢",
    "Gestão por resultados na diplomacia é decisão discricionária do Executivo sobre a condução da política externa (art. 84, VII e VIII, CF) — sem vício jurídico, embora ambiciosa em termos de mudança cultural da carreira diplomática.",
    "")

add(C_CURY, "Reforma Institucional", "Tese 16 > Reforma Política e Institucional: cláusulas de desempenho, transparência partidária, democracia digital",
    "Reformar o sistema político para reduzir fragmentação partidária, com cláusulas de desempenho mais rigorosas e ampliar mecanismos de participação digital.",
    "🟡",
    "Cláusulas de desempenho já existem e podem ser endurecidas por lei ordinária/PEC conforme o caso — tema técnico já debatido no Congresso, sem vício jurídico, mas o texto não detalha os parâmetros específicos da mudança proposta.",
    "")

add(C_CURY, "Desenvolvimento Social", "Tese 17 > Desenvolvimento regional: Fundo Nacional de Desenvolvimento Regional com critérios técnicos; preservação da Zona Franca de Manaus",
    "Usar o Fundo Nacional de Desenvolvimento Regional com critérios técnicos objetivos (não políticos) e preservar integralmente os regimes da Zona Franca de Manaus.",
    "🟢",
    "O Fundo Nacional de Desenvolvimento Regional já existe (Lei Complementar 190/2022, vinculada à reforma tributária) e a Zona Franca de Manaus tem proteção constitucional expressa até 2073 (art. 92, ADCT) — a proposta reforça o que já está no ordenamento, sem vício jurídico.",
    "")

add(C_CURY, "Cultura", "Tese 19 > Cultura como ativo estratégico; economia criativa; preservação do patrimônio histórico",
    "Tratar a cultura como ativo estratégico econômico, fomentar a economia criativa e preservar o patrimônio histórico nacional.",
    "🟢",
    "Dentro da competência do Ministério da Cultura e sem vício jurídico — políticas de fomento cultural e preservação patrimonial já têm marco legal (Lei Rouanet, IPHAN).",
    "")

add(C_CURY, "Reforma Institucional", "Três Grandes Reformas > 1ª Reforma: mudança do presidencialismo para semipresidencialismo",
    "Adotar sistema semipresidencialista, no qual o Presidente mantém funções estratégicas de Estado e um Primeiro-Ministro, apoiado por maioria parlamentar, conduz a administração do governo.",
    "🟡",
    "Mudar a forma de governo de presidencialista para semipresidencialista exige Emenda Constitucional — não fere cláusula pétrea diretamente (a forma de governo, ao contrário da forma federativa de Estado, não está expressamente blindada no art. 60, §4º, CF, embora a doutrina discuta se a escolha popular direta do Executivo integraria o núcleo do voto direto protegido), mas é uma mudança estrutural profunda que exigiria também lei complementar detalhando o funcionamento da relação entre Presidente, Primeiro-Ministro e Parlamento — tema de disputa política real, recorrente em praticamente todo ciclo de reforma política brasileiro sem nunca ter avançado.",
    "O semipresidencialismo é o modelo de França, Portugal e Romênia; funciona de forma relativamente estável nesses países, mas a experiência de outras nações que tentaram a transição em meio a crises (como o Sri Lanka) mostra que o desenho da divisão de poderes entre Presidente e Primeiro-Ministro é decisivo para evitar impasses institucionais. No Brasil, o tema já foi rejeitado em plebiscito em 1993 (então como parlamentarismo).")

add(C_CURY, "Reforma Institucional", "Três Grandes Reformas > 2ª Reforma: mandato de 8 anos para ministros do STF, composição reduzida a 9 e escolha por classes profissionais",
    "Instituir mandato de 8 anos (não vitalício) para ministros do STF, reduzir a composição de 11 para 9 ministros e transferir a escolha da Presidência para as próprias classes (magistratura, Ministério Público, OAB), com cota mínima de 3 mulheres.",
    "🔴",
    "O caráter vitalício dos ministros do STF é garantia ligada à independência do Judiciário (art. 95, I, CF), tradicionalmente tratada como integrante do núcleo da separação de poderes protegido por cláusula pétrea (art. 60, §4º, III, CF) — instituir mandato fixo por PEC é hoje um debate real e ativo no Congresso (PEC 16/2019, de 8 anos; PEC 45/2025, do senador Portinho, de 10 anos), mas retirar do Presidente da República a prerrogativa de escolha, prevista no art. 101, parágrafo único, CF, e transferi-la a eleição pelas próprias classes profissionais, é uma ruptura mais profunda com o desenho de freios e contrapesos vigente do que as PECs em tramitação, que mantêm a indicação presidencial com aprovação do Senado a partir de lista.",
    "O modelo de mandato fixo para cortes constitucionais é comum: Alemanha (12 anos, sem recondução), Portugal (9 anos) e Espanha (9 anos) adotam mandatos fixos para suas cortes constitucionais, mas mantêm a indicação por Poderes eleitos (Parlamento, Executivo), não por eleição corporativa das próprias categorias profissionais do Direito — o modelo de seleção pelas próprias classes profissionais (sem intermediação de Poder eleito) não tem paralelo direto em cortes constitucionais de democracias consolidadas.")

add(C_CURY, "Política Externa", "Três Grandes Reformas > 3ª Reforma: Ministério das Relações Exteriores rebatizado 'Secretaria de Estado' e diplomacia econômica",
    "Renomear o cargo de ministro das Relações Exteriores para 'Secretário de Estado', inspirado no modelo americano, com maior projeção política e foco em diplomacia econômica.",
    "🟢",
    "Mudança de nomenclatura de cargo ministerial é ato infralegal (decreto de estrutura regimental) e reorganização de prioridades da política externa é prerrogativa do Executivo (art. 84, VII, CF) — sem vício jurídico, é essencialmente uma mudança de ênfase e rótulo institucional.",
    "")

add(C_CURY, "Desenvolvimento Social", "Projeto 4/5 > Ministério do Empreendedorismo, 10 mil Clubes de Empreendedorismo e 'Comunidades Empreendedoras' com titulação de imóveis como capital produtivo",
    "Criar Ministério/Secretaria do Empreendedorismo, rede de 10 mil clubes de empreendedorismo em comunidades de baixa renda e usar a titulação de imóveis como capital de giro para pequenos negócios.",
    "🟡",
    "Criar novo ministério é prerrogativa do Executivo mediante lei (art. 61, §1º, II, 'e', CF, é de iniciativa presidencial) — dentro do ordenamento. O uso do título de propriedade como garantia para financiamento produtivo já existe no sistema de crédito (hipoteca, alienação fiduciária); a inovação é o desenho institucional de 'comunidade empreendedora', cujo custo e escala (10 mil clubes) não são detalhados no documento.",
    "")

add(C_CURY, "Desenvolvimento Econômico", "Projeto 6/7 > Brasil Oásis (semiárido produtivo) e BEE (Corredores de Prosperidade ao longo de rodovias)",
    "Transformar o semiárido em fronteira produtiva com irrigação e energia solar distribuída, e criar polos de empreendedorismo ao longo da malha rodoviária federal.",
    "🟢",
    "Investimento em infraestrutura hídrica e energética no semiárido, e fomento a polos econômicos ao longo de rodovias federais, estão dentro da competência do Executivo federal e de políticas de desenvolvimento regional já praticadas (Codevasf, por exemplo) — sem vício jurídico.",
    "")

add(C_CURY, "Agropecuária", "Projeto 8 > Agroindústria Brasil: 10 mil agroindústrias, 100 usinas de etanol de milho, DDGS para proteína animal",
    "Instalar 10 mil agroindústrias, 100 novas usinas de etanol de milho e converter o coproduto DDGS em insumo nacional para ração animal, reduzindo importação de farelo de soja/milho para proteína.",
    "🟢",
    "Política industrial de incentivo a cadeias produtivas agroindustriais está dentro da competência do Executivo/Legislativo, sem vício jurídico — é proposta tecnicamente factível e já em expansão no país (o etanol de milho cresceu significativamente no Centro-Oeste na última década), embora as metas numéricas (10 mil agroindústrias, 100 usinas) sejam ambiciosas sem cronograma detalhado.",
    "Os EUA são o maior produtor mundial de etanol de milho e DDGS, com cadeia de biocombustíveis integrada à pecuária desde os anos 1980 — o Brasil já reproduz esse modelo em menor escala no Centro-Oeste (Mato Grosso), e a proposta de Cury essencialmente amplia uma tendência já em curso, não cria um modelo inédito.")

add(C_CURY, "Desenvolvimento Econômico", "Projeto 9 > BCOO: Brasil Cooperativismo — dobrar número de cooperados em 10 anos",
    "Estimular a criação e o fortalecimento de cooperativas agrícolas, industriais, de crédito e de serviços, com meta de dobrar o número de cooperados de 26 para 50 milhões em 10 anos.",
    "🟢",
    "Fomento ao cooperativismo está dentro da competência do Estado e tem marco legal consolidado (Lei 5.764/1971) — proposta de expansão de modelo já regulado, sem vício jurídico, ainda que a meta numérica seja ambiciosa.",
    "")

add(C_CURY, "Política Externa", "Projeto 11 > Embaixadas Empreendedoras (PEE): feiras internacionais, 'influenciadores embaixadores' e diplomatas como influenciadores institucionais",
    "Reorganizar embaixadas para função comercial ativa, promover feiras internacionais do Brasil e criar programa de diplomatas/influenciadores digitais como promotores institucionais do país.",
    "🟣",
    "A modernização da diplomacia comercial é legítima e dentro da competência do Executivo (🟢 nesse componente). Mas transformar diplomatas de carreira em 'influenciadores institucionais' digitais e criar um programa formal de 'influenciadores embaixadores' é um desenho de política pública pouco usual e de operacionalização incerta — não há precedente claro de como isso se integraria à carreira diplomática regida pela Lei 11.440/2006 (Estatuto dos Diplomatas), que não prevê essa função.",
    "")

add(C_CURY, "Política Externa", "Projeto 12 > Plano de Combate Mundial da Fome: Fundo Global para alimentar a humanidade",
    "Propor a criação de um fundo global de combate à fome, liderado pelo Brasil, com base em governança internacional cooperativa.",
    "🟡",
    "Propor a criação de mecanismos multilaterais é prerrogativa da política externa do Executivo (art. 84, VII e VIII, CF), mas a efetivação de um 'fundo global' depende de adesão de outros países e organismos internacionais, fora do controle unilateral do governo brasileiro — mais uma aspiração diplomática do que uma política com mecanismo de implementação garantido.",
    "A FAO (Organização das Nações Unidas para Agricultura e Alimentação) já opera fundos e programas globais de combate à fome (como o Programa Mundial de Alimentos, PMA); o Brasil já lidera iniciativas semelhantes, como a Aliança Global contra a Fome e a Pobreza lançada na presidência brasileira do G20 em 2024.")

add(C_CURY, "Saúde", "Projeto 13 > Tele Saúde Brasil: universalização da telemedicina com IA e rede nacional de médicos de excelência",
    "Transformar o Brasil na maior rede de telemedicina do mundo, com IA a serviço do diagnóstico e uma rede nacional de médicos especialistas de referência.",
    "🟢",
    "Já regulamentado pela Lei 14.510/2022, que tornou permanente a telemedicina após a pandemia — proposta de ampliação de política já vigente, sem vício jurídico. Uso de IA em triagem e apoio diagnóstico já é praticado em experiências-piloto no SUS.",
    "")

add(C_CURY, "Saúde", "Projeto 14 > SEA (Sociedade Está Abraçando): prevenção e detecção precoce do câncer, modelo Hospital de Amor/Barretos",
    "Ampliar a rede de prevenção e detecção precoce do câncer com base no modelo do Hospital de Amor (Barretos), criando comitês locais 'Sociedade Está Abraçando'.",
    "🟢",
    "Ampliação de política de prevenção e diagnóstico precoce de câncer, replicando um modelo filantrópico-público já existente e reconhecido (Hospital de Amor de Barretos, referência nacional) — dentro do ordenamento, sem vício jurídico.",
    "")

add(C_CURY, "Desenvolvimento Econômico", "Projeto 15/16 > PENER-BR (energias renováveis, hidrogênio verde) e PETRA BR (industrialização de terras raras)",
    "Mapear o potencial nacional de energias renováveis com foco em hidrogênio verde, e criar zonas estratégicas de industrialização de terras raras para reduzir a exportação de matéria-prima bruta.",
    "🟢",
    "Política industrial para agregar valor à exportação de minerais estratégicos está dentro da competência do Executivo/Legislativo — não há vedação constitucional a incentivos para processamento local, embora dependa de atrair investimento privado em capacidade de refino que hoje é limitada no país.",
    "Chile e Austrália, grandes exportadores de lítio e terras raras respectivamente, têm reforçado exigências de processamento local antes da exportação como forma de reter valor agregado — mesma direção regulatória proposta aqui. O Brasil hoje concentra sua produção de terras raras (mina Serra Verde, Goiás) na etapa inicial de concentrado, com separação e metalurgia avançada feitas no exterior.")

add(C_CURY, "Meio Ambiente", "Projeto 17 > Floresta Viva: detecção de queimadas por IA, drones de resposta rápida, Programa Amazônia Viva",
    "Usar IA e drones para detecção precoce e combate a queimadas, e lançar programa de desenvolvimento econômico para ribeirinhos e cidades amazônicas com banco empreendedor regional.",
    "🟢",
    "Uso de tecnologia para monitoramento e combate a incêndios florestais já é praticado pelo Ibama/Inpe (sistema de queimadas do Inpe já usa satélite) — proposta de reforço tecnológico e de política de desenvolvimento regional para a Amazônia, sem vício jurídico.",
    "")

add(C_CURY, "Direitos", "Bio > PL 5815/2025 ('Lei Augusto Cury'): acompanhamento pediátrico e psicossocial anual obrigatório de toda criança e adolescente",
    "Instituir programa nacional de acompanhamento médico e psicossocial anual obrigatório para todas as crianças e adolescentes do país, como mecanismo de prevenção a abuso, negligência e exploração infantil.",
    "🟡",
    "O Estado já tem dever de proteção integral à infância (art. 227, CF, e ECA) e políticas de triagem em saúde já existem (puericultura no SUS) — mas tornar obrigatório um acompanhamento psicossocial anual de caráter universal, coletando dados sensíveis de toda criança brasileira independentemente de indício de risco, levanta tensão entre o dever de proteção do Estado e o direito à privacidade familiar e o poder familiar (art. 1.630 e seguintes, Código Civil), exigindo desenho cuidadoso para não se tornar vigilância estatal desproporcional sobre famílias sem qualquer indício de risco.",
    "Alguns países nórdicos (Suécia, Finlândia) têm sistemas de acompanhamento pediátrico universal e frequente desde a primeira infância, mas operados por equipes de saúde locais e vistos como parte do sistema de saúde preventivo, não como programa federal centralizado de vigilância contra abuso — o desenho institucional muda bastante a percepção pública e a taxa de adesão das famílias.")

# -*- coding: utf-8 -*-
C_CAIADO = "Ronaldo Caiado (PSD)"

add(C_CAIADO, "Reforma Institucional", "Tema 2 > Propor o fim da reeleição no Poder Executivo",
    "Encaminhar PEC extinguindo a reeleição consecutiva para cargos do Executivo, com aplicação já ao mandato presidencial iniciado em 2027.",
    "🟢",
    "Caminho constitucionalmente correto (PEC) para alterar regra eleitoral que não é cláusula pétrea; a autoaplicação ao próprio mandato do proponente afasta qualquer suspeita de autobenefício, já que o efeito é autorrestritivo.",
    "O fim da reeleição já foi a regra brasileira até a EC 16/1997; países como México (mandato único) e França (agora dois mandatos) adotam desenhos variados sobre reeleição presidencial, tema sem consenso internacional.")

add(C_CAIADO, "Reforma Institucional", "Tema 3 > Liderar a adoção do sistema distrital misto",
    "Substituir o sistema proporcional de lista aberta por um modelo distrital misto (parte dos deputados eleitos por distrito, parte por lista partidária).",
    "🟡",
    "Mudança legítima e dentro da competência do Congresso via lei ordinária/complementar (não exige PEC para eleições proporcionais), mas é tema de disputa técnica e política há décadas no Brasil, sem consenso sobre desenho de distritos, tamanho de bancada e impacto sobre representação de minorias e partidos pequenos.",
    "Alemanha e Nova Zelândia adotam sistemas distritais mistos (MMP) com boa avaliação de representatividade; o Brasil já rejeitou reformas semelhantes em votações no Congresso em 2015 e 2023.")

add(C_CAIADO, "Reforma Institucional", "Tema 3 > Rastreabilidade integral do financiamento político e das emendas parlamentares",
    "Publicar em formato aberto receitas, despesas, beneficiários finais de partidos e criar painel único de autoria, execução física e resultado de cada emenda parlamentar.",
    "🟢",
    "Amplia transparência já exigida constitucionalmente (art. 37, CF) e reforça controle sobre uso de recursos públicos, sem vício jurídico.",
    "")

add(C_CAIADO, "Finanças Públicas", "Tema 4 > Orçamento da Verdade e estratégia fiscal plurianual",
    "Publicar diagnóstico completo de passivos, subsídios e riscos fiscais nos primeiros meses de governo e adotar trajetória plurianual de estabilização da dívida com metas e bandas de tolerância.",
    "🟢",
    "Medida de transparência e planejamento dentro da competência do Executivo, compatível com a LRF e a LDO.",
    "")

add(C_CAIADO, "Finanças Públicas", "Tema 4 > Fazer as despesas obrigatórias crescerem abaixo do PIB nominal",
    "Encaminhar medidas legislativas e de gestão para desacelerar o crescimento automático das despesas obrigatórias, preservando direitos adquiridos.",
    "🟡",
    "Meta legítima e já buscada por sucessivos arcabouços fiscais, mas o texto não detalha quais despesas obrigatórias específicas seriam alteradas (previdência, saúde, educação têm pisos constitucionais) — sem esse detalhamento, a proposta é mais uma diretriz do que um mecanismo com custeio definido.",
    "")

add(C_CAIADO, "Finanças Públicas", "Tema 4 > Combater supersalários e exceções ao teto constitucional",
    "Aplicar de forma efetiva o teto remuneratório constitucional em todos os Poderes e órgãos, com transparência de parcelas remuneratórias.",
    "🟢",
    "Reforça o cumprimento de dispositivo já vigente (art. 37, XI, CF), sem inovação jurídica além de melhor fiscalização.",
    "")

add(C_CAIADO, "Desenvolvimento Econômico", "Tema 5 > Estratégia Brasil 2040 — elevar investimento de ~17% para ~25% do PIB",
    "Definir visão nacional de longo prazo com meta de elevar a taxa de investimento total da economia dos atuais ~17% para cerca de 25% do PIB.",
    "🟡",
    "Meta macroeconômica ambiciosa e sem precedente recente no Brasil (a taxa de investimento não chega a 25% do PIB desde os anos 1970); o documento não detalha o mecanismo concreto de indução desse salto, tornando a meta mais aspiracional do que uma política com instrumento definido.",
    "Países como Coreia do Sul e China sustentaram taxas de investimento acima de 30% do PIB em fases de catching-up, mas com forte coordenação estatal de crédito direcionado — modelo distinto do liberal-desenvolvimentista proposto por Caiado.")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Lei do Terrorismo Doméstico — enquadrar PCC/CV/milícias como terrorismo e empregar Forças Armadas sem acionamento de GLO",
    "Criar novo regime jurídico que classifica organizações criminosas com domínio territorial como 'terrorismo doméstico' e permite o emprego das Forças Armadas no combate ao crime organizado sem a necessidade de decreto de Garantia da Lei e da Ordem (GLO).",
    "🔴",
    "O emprego das Forças Armadas em segurança interna é hoje regulado especificamente pelo instituto da GLO (art. 142, CF, c/c LC 97/1999); dispensar esse mecanismo por lei ordinária, criando uma via paralela permanente de atuação militar em segurança pública, tensiona o desenho constitucional que reserva ao Presidente, caso a caso, a decisão fundamentada de acionar a GLO como medida excepcional e temporária.",
    "O uso de Forças Armadas contra o crime organizado sem enquadramento de conflito armado interno é tema sensível no direito internacional humanitário; o México (Guerra às Drogas, desde 2006) mostra os riscos de normalizar o emprego militar permanente em segurança pública, com aumento de letalidade e poucas melhorias duradouras.")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Pena mínima de 45 anos para associação ou recrutamento em organização terrorista doméstica",
    "Fixar pena mínima de 45 anos de reclusão para o crime de associação ou recrutamento para organização terrorista doméstica, e de 35 anos para colaboração, financiamento ou lavagem de dinheiro em favor dela.",
    "🔴",
    "O art. 75 do Código Penal (com redação da Lei 13.964/2019) fixa em 40 anos o limite máximo de cumprimento de pena privativa de liberdade no Brasil. Uma pena mínima de 45 anos para um único crime supera esse teto legal e, na prática, cria uma pena de caráter perpétuo, expressamente vedada pelo art. 5º, XLVII, 'b', da Constituição.",
    "")

add(C_CAIADO, "Segurança Pública", "Tema 6 > REDAD com monitoramento obrigatório de todas as conversas com advogados",
    "Instituir o Regime Especial Disciplinar Antiterrorismo Doméstico (REDAD), com monitoramento obrigatório de todas as conversas dos presos enquadrados com seus advogados, inclusive em parlatórios.",
    "🔴",
    "A inviolabilidade da comunicação entre preso e advogado é garantia ligada à ampla defesa (art. 5º, LV, CF) e ao sigilo profissional protegido pelo Estatuto da OAB (art. 7º, III, Lei 8.906/1994); o STF já reconheceu, mesmo em regimes de exceção como o RDD, que o monitoramento indiscriminado de comunicações com a defesa técnica compromete o núcleo do direito de defesa.",
    "")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Progressão de regime somente após 90% da pena (lideranças, feminicídio, estupro de vulnerável)",
    "Exigir cumprimento de 90% da pena para progressão de regime em casos de liderança de organização terrorista doméstica, feminicídio e estupro de vulnerável menor de 13 anos.",
    "🟡",
    "O Pacote Anticrime (Lei 13.964/2019) já elevou os percentuais de progressão para até 70% em casos de reincidência em crime hediondo; um patamar único de 90% é juridicamente possível por lei ordinária (a CF não fixa percentual), mas representa um salto muito além do parâmetro vigente, com forte disputa doutrinária sobre proporcionalidade e função ressocializadora da pena.",
    "")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Confisco (perdimento) total dos bens do condenado em feminicídio e estupro de vulnerável",
    "Determinar o confisco total dos bens do condenado por feminicídio, tentativa de feminicídio, lesão corporal grave contra a mulher e estupro de vulnerável menor de 13 anos, destinados à vítima ou familiares.",
    "🔴",
    "A perda de bens como efeito da condenação, prevista no art. 5º, XLV e XLVI, CF, e regulamentada pela Lei 13.964/2019 (extinção de domínio), limita-se ao produto ou proveito do crime; confiscar a totalidade do patrimônio lícito do condenado, em crimes que não geram enriquecimento ilícito, extrapola esse limite constitucional e se aproxima de uma pena patrimonial desproporcional ao fato.",
    "")

add(C_CAIADO, "Segurança Pública", "Tema 6 > PEC da redução da maioridade penal para 16 anos",
    "Aprovar PEC reduzindo a maioridade penal para 16 anos para crimes graves específicos (homicídio, tortura, estupro de vulnerável, roubo com violência e crimes de terrorismo doméstico).",
    "🔴",
    "Parte expressiva da doutrina constitucional entende a inimputabilidade penal do menor de 18 anos (art. 228, CF) como cláusula pétrea, por estar ligada a direitos e garantias individuais (art. 60, §4º, IV, CF); ainda que o STF não tenha decidido definitivamente o mérito de uma eventual PEC, a controvérsia jurídica sobre sua admissibilidade é real e não meramente política.",
    "A maioria dos países latino-americanos mantém a maioridade penal em 18 anos, com regimes socioeducativos diferenciados para adolescentes que cometem crimes graves; poucas democracias ocidentais fixam a maioridade penal abaixo de 18 anos para crimes graves.")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Agravar furto de celular equiparando-o ao crime de roubo",
    "Alterar os arts. 155 e 157 do Código Penal para equiparar ao crime de roubo o furto de celular mediante arrebatamento direto contra a vítima.",
    "🟣",
    "A distinção entre furto e roubo no Código Penal é definida pela presença de violência ou grave ameaça (art. 157), não pelo objeto subtraído; 'arrebatamento' sem violência já pode configurar furto qualificado (art. 155, §4º-A), mas equiparar tecnicamente o crime a roubo por mero tipo de bem confunde as categorias penais e cria superposição normativa de aplicação incerta.",
    "")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Lei do Enriquecimento Ilícito com inversão do ônus da prova patrimonial",
    "Criar lei permitindo bloqueio cautelar e perda civil de bens de agentes públicos e pessoas politicamente expostas com patrimônio incompatível, cabendo ao interessado comprovar a origem lícita.",
    "🟡",
    "A inversão do ônus da prova em matéria patrimonial já tem precedente nas leis de improbidade administrativa e de lavagem de dinheiro, mas ampliar esse mecanismo para bloqueio cautelar e perda civil autônoma, sem processo penal prévio, gera tensão real com a presunção de inocência (art. 5º, LVII, CF) — tema de disputa jurídica legítima entre juristas, embora não seja instituto inédito no direito brasileiro.",
    "Modelos de 'unexplained wealth orders' existem no Reino Unido (desde 2017) e na Austrália, permitindo justamente a inversão do ônus da prova patrimonial contra agentes com indícios de enriquecimento ilícito.")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Proibição de publicidade de jogos e apostas online em veículos de massa e redes sociais",
    "Proibir a publicidade de plataformas de apostas esportivas e jogos online em veículos de comunicação de massa e redes sociais.",
    "🟡",
    "Restringir publicidade de atividade econômica lícita e regulamentada (Lei 14.790/2023) é legalmente possível por lei ordinária, mas levanta tensão com a liberdade de expressão comercial e exige desenho proporcional para não ser considerada censura prévia disfarçada; о tema já gerou disputa regulatória entre Congresso e setor de apostas em 2024-2025.",
    "Itália (2018) e Espanha (2020) já proibiram publicidade ampla de apostas esportivas por razões de saúde pública, com resultados mistos sobre migração do consumo para plataformas ilegais.")

add(C_CAIADO, "Agronegócio", "Tema 7 > Fundo garantidor de crédito agrícola e Plano Safra plurianual de 5 anos",
    "Criar fundo garantidor para o crédito agrícola privado e estruturar um Plano Safra com horizonte de cinco anos, em vez do ciclo anual atual.",
    "🟢",
    "Medida de política creditícia dentro da competência do Executivo, sem vício jurídico; amplia previsibilidade em relação ao modelo anual vigente.",
    "")

add(C_CAIADO, "Agronegócio", "Tema 7 > Regularização fundiária e mediação de conflitos territoriais com 'indenização justa quando devida'",
    "Dar estabilidade ao Código Florestal, avançar na regularização fundiária e criar soluções institucionais para conflitos territoriais, com mediação e indenização justa quando cabível.",
    "🟢",
    "Compatível com o regime constitucional de desapropriação (art. 184, CF, exige justa e prévia indenização), sem extrapolar os limites do instituto — ao contrário de propostas de desapropriação sem indenização vistas em outros planos deste levantamento.",
    "")

add(C_CAIADO, "Ciência e Tecnologia", "Tema 8 > Redução da carga tributária do smartphone de entrada como inclusão digital",
    "Reduzir a carga tributária sobre smartphones de entrada como forma de subsídio indireto e inclusão digital de população de baixa renda.",
    "🟢",
    "Medida de política tributária dentro da competência do Legislativo, sem vício jurídico.",
    "")

add(C_CAIADO, "Ciência e Tecnologia", "Tema 8 > Regime tributário estável para data centers condicionado a energia renovável",
    "Criar regime tributário estável para data centers, condicionado a uso de energia renovável, eficiência hídrica e qualificação de mão de obra local.",
    "🟢",
    "Incentivo fiscal condicionado é instrumento legal usual de política industrial, compatível com a reforma tributária em curso.",
    "Irlanda e Cingapura usam regimes tributários e ambientais condicionados para atrair data centers, com resultados mistos quanto a consumo de água e energia local.")

add(C_CAIADO, "Defesa Nacional", "Tema 10 > Atualizar a Estratégia Nacional de Defesa com foco na Amazônia, Amazônia Azul e ciberespaço",
    "Atualizar a Estratégia Nacional de Defesa priorizando fronteiras, Amazônia, Atlântico Sul, espaço aéreo, ciberespaço e infraestruturas críticas, mantendo as Forças Armadas em suas atribuições constitucionais de apoio, cabendo a investigação e a persecução penal aos órgãos competentes.",
    "🟢",
    "Diferentemente da Lei do Terrorismo Doméstico do Tema 6, aqui o texto preserva expressamente a divisão constitucional de competências entre Forças Armadas e órgãos de persecução penal, mantendo-se dentro do desenho vigente do art. 142, CF.",
    "")

add(C_CAIADO, "Educação", "Tema 11 > Elevar exigências de avaliação e fechar cursos superiores persistentemente insuficientes",
    "Elevar exigências de avaliação do MEC e fechar ou reestruturar cursos de ensino superior com desempenho persistentemente insuficiente.",
    "🟢",
    "Já é atribuição legal do MEC/Inep via Sinaes (Lei 10.861/2004); a proposta reforça aplicação de instrumento já existente.",
    "")

add(C_CAIADO, "Energia", "Tema 12 > Meta de convergência do preço do gás natural industrial para ~US$ 8/MMBtu",
    "Ter como referência de política a convergência do preço do gás natural ao consumidor industrial para patamares próximos de US$ 8 por MMBtu, com plena implementação da Nova Lei do Gás.",
    "🟡",
    "O preço do gás resulta de dinâmica de mercado, custo de transporte e concorrência, não de determinação direta do governo; fixar uma meta numérica de preço é mais um indicador de política regulatória do que um instrumento com mecanismo de cumprimento garantido.",
    "")

add(C_CAIADO, "Energia", "Tema 12 > Leilão de armazenamento de energia com conteúdo local progressivo",
    "Realizar leilão de armazenamento de energia (baterias) com calendário previsível e requisitos de conteúdo nacional como objetivo progressivo, sem travar os primeiros projetos.",
    "🟢",
    "Instrumento regulatório já usado em leilões de geração no Brasil, sem vício jurídico.",
    "")

add(C_CAIADO, "Indústria", "Tema 14 > Depreciação acelerada definitiva para modernização industrial (PL 473/2026)",
    "Estabelecer programa definitivo de depreciação acelerada para modernização industrial, incluindo pequenas e médias empresas, com base no PL 473/2026.",
    "🟢",
    "Instrumento tributário de incentivo ao investimento já usado em outras leis setoriais brasileiras (ex. Reidi), sem vício jurídico.",
    "")

add(C_CAIADO, "Indústria", "Tema 14 > Priorizar compras públicas de produtos nacionais com contrapartida de transferência de tecnologia",
    "Usar o poder de compra do Estado para priorizar produtos desenvolvidos e fabricados no Brasil, com prazo definido e contrapartida de transferência de tecnologia.",
    "🟡",
    "Compras públicas com preferência para produto nacional são legais no Brasil (Lei 14.133/2021 permite margem de preferência), mas o desenho de contrapartidas obrigatórias de transferência de tecnologia pode gerar questionamentos em acordos de compras governamentais no âmbito da OMC, tema tecnicamente contestado conforme o desenho final.",
    "")

add(C_CAIADO, "Infraestrutura", "Tema 15 > Universalização do saneamento até 2033 e autonomia decisória da ANA",
    "Cumprir e acelerar as metas do marco legal do saneamento (universalização até 2033) e assegurar à ANA autonomia decisória, orçamento e capacidade técnica para normas de referência nacionais.",
    "🟢",
    "Reforça cumprimento do Marco Legal do Saneamento (Lei 14.026/2020), já vigente, sem inovação jurídica além de reforço institucional.",
    "")

add(C_CAIADO, "Meio Ambiente", "Tema 16 > Licenciamento ambiental por risco, prazo e objetividade",
    "Implementar marco nacional de licenciamento com exigências proporcionais ao impacto, termos de referência padronizados e prazos públicos.",
    "🟡",
    "Tema legitimamente contestado: reformas de licenciamento ambiental (como a Lei Geral do Licenciamento Ambiental, sancionada com vetos em 2025) dividem opinião entre setor produtivo, que defende agilidade e previsibilidade, e organizações ambientalistas, que temem enfraquecimento da análise de impacto — disputa técnica e política real, não um vício jurídico em si.",
    "")

add(C_CAIADO, "Meio Ambiente", "Tema 16 > Mercado de carbono de alta integridade e Pagamento por Serviços Ambientais em escala",
    "Operacionalizar o sistema regulado brasileiro de carbono e ampliar o Pagamento por Serviços Ambientais, com respeito a direitos territoriais e repartição de benefícios.",
    "🟢",
    "Compatível com o marco legal já aprovado (Lei 15.042/2024, mercado de carbono; Lei 14.119/2021, PSA), sem vício jurídico.",
    "")

add(C_CAIADO, "Mobilidade Urbana", "Tema 18 > Política Nacional de Financiamento do transporte público sem novo imposto geral",
    "Enviar ao Congresso, no primeiro ano, proposta de financiamento plurianual do transporte público coletivo sem novo imposto geral, usando recursos climáticos, outorgas e recuperação de mais-valias urbanas.",
    "🟢",
    "Respeita a titularidade municipal/estadual do transporte público (art. 30, V, CF) e propõe instrumentos de financiamento já previstos em lei (Lei 15.432/2026), sem vício jurídico.",
    "")

add(C_CAIADO, "Proteção Social", "Tema 20 > Regra de transição para redução gradual de benefícios de quem ingressa no trabalho formal",
    "Criar regra de transição que reduz gradualmente benefícios de transferência de renda para quem ingressa no trabalho formal ou amplia renda, evitando a perda abrupta do benefício.",
    "🟢",
    "Corrige um problema real de desenho de política social (a chamada 'armadilha da pobreza') sem violar nenhum dispositivo legal; medida técnica já discutida em estudos do próprio governo federal sobre o Bolsa Família.",
    "")

add(C_CAIADO, "Proteção Social", "Tema 20 > Política nacional 'moradia primeiro' para população em situação de rua",
    "Adotar estratégia de moradia primeiro (housing first) combinada a saúde mental e tratamento de dependência para a população em situação de rua, quando adequada.",
    "🟢",
    "Modelo já testado internacionalmente e compatível com o SUAS, sem vício jurídico.",
    "Estados Unidos, Finlândia e Canadá adotam o modelo 'Housing First' com resultados positivos documentados de redução da situação de rua crônica em comparação com abordagens condicionadas a tratamento prévio.")

add(C_CAIADO, "Racismo", "Tema 22 > Auditoria de vieses raciais no reconhecimento facial e videomonitoramento policial",
    "Exigir auditoria permanente de sistemas de reconhecimento facial e videomonitoramento com IA usados pela segurança pública, com medidas para identificar e reduzir vieses raciais.",
    "🟢",
    "Medida técnica de controle de uma tecnologia já em uso por diversas polícias estaduais, compatível com a LGPD e sem vício jurídico; trata-se de salvaguarda, não de proibição do uso da tecnologia.",
    "")

add(C_CAIADO, "Região Amazônica", "Tema 23 > Plataforma Integrada de Governança Fundiária da Amazônia",
    "Reunir registros imobiliários, cadastros rurais e ambientais, terras públicas e terras indígenas em plataforma única para identificar sobreposições e cadeias dominiais suspeitas.",
    "🟢",
    "Medida de integração de dados e gestão administrativa, sem vício jurídico; reforça política de combate à grilagem já prevista em lei.",
    "")

add(C_CAIADO, "Relações Exteriores", "Tema 24 > Retomar a aproximação do Brasil com a OCDE",
    "Retomar, com pragmatismo, o processo de aproximação do Brasil com a OCDE.",
    "🟢",
    "Ato de política externa dentro da competência do Executivo (art. 84, VII e VIII, CF), sem vício jurídico.",
    "O Brasil formalizou pedido de adesão à OCDE em 2017; o processo está em andamento desde então, com avaliações técnicas de diversos comitês da organização.")

add(C_CAIADO, "Saúde", "Tema 25 > Sistema Nacional de Acesso e Regulação Inteligente — fila por prioridade clínica, não cronológica",
    "Substituir progressivamente a fila cronológica do SUS por um sistema de regulação com prioridade clínica dinâmica, integrando consultas, exames e cirurgias em plataforma interoperável nacional.",
    "🟢",
    "Reorganização de gestão do SUS dentro da competência do Ministério da Saúde, sem vício jurídico; já existem experiências estaduais de regulação por risco clínico (como em Goiás, citado no próprio plano).",
    "")

add(C_CAIADO, "Saúde", "Tema 25 > Cumprimento monitorado dos prazos legais de diagnóstico (30 dias) e início de tratamento oncológico (60 dias)",
    "Assegurar o cumprimento efetivo, monitorado paciente a paciente, dos prazos legais já existentes de investigação diagnóstica em até 30 dias após suspeita fundamentada de câncer e início do tratamento em até 60 dias após o diagnóstico.",
    "🟢",
    "Trata-se de aplicação de lei já vigente (Lei 12.732/2012, alterada pela Lei 13.896/2019), não de criação de novo direito — o próprio plano reconhece isso explicitamente.",
    "")

add(C_CAIADO, "Saúde", "Tema 25 > Listas nominais de acompanhamento ativo de pacientes crônicos em nível nacional",
    "Criar Programa Nacional de Crônicos com listas nominais e acompanhamento ativo de pacientes com hipertensão, diabetes, obesidade e outras condições crônicas, integradas a um Passaporte Digital do cidadão.",
    "🟡",
    "A criação de bases nominais de dados de saúde em escala nacional é legal e já ocorre em registros como o e-SUS, mas a ampliação para 'listas nominais' de condições crônicas sensíveis exige desenho cuidadoso de governança de dados sob a LGPD (Lei 13.709/2018), tema de atenção regulatória relevante mesmo sendo tecnicamente viável.",
    "")

add(C_CAIADO, "Turismo", "Tema 26 > Estratégia Nacional de Turismo 2035 com governança profissional de destinos",
    "Construir plano decenal de turismo com metas de chegadas internacionais, receita cambial e dispersão regional, condicionando o Mapa do Turismo a critérios de capacidade, produto e governança, não apenas adesão formal.",
    "🟢",
    "Medida de planejamento e gestão dentro da competência do Executivo, sem vício jurídico.",
    "")

C_BOLSONARO = "Flávio Bolsonaro (PL)"

# =========================================================================
# FLÁVIO BOLSONARO (PL) — "22_FlavioBolsorano_PL.pdf", formato bundle
# (zip com manifest.json + imagens + .txt por página), 76 páginas. Lido na
# íntegra. Documento organizado em 9 blocos temáticos (Brasil sem Medo,
# Brasil por Elas, Brasil sem Fila, Brasil Mais Barato, Brasil que Prepara,
# Brasil que Prospera, Brasil que Cresce, Brasil que Cumpre a Constituição,
# Brasil que Não Volta Atrás). Mesmo critério de granularidade já usado em
# Cury/Caiado: um item por proposta concreta e "colorável"; sub-bullets que
# só detalham "como" implementar algo já classificado foram consolidados.
# =========================================================================

add(C_BOLSONARO, "Segurança Pública", "Brasil sem Medo > Terrorista vai ser tratado como terrorista",
    "Declarar PCC, Comando Vermelho, milícias e demais facções como 'organizações narcoterroristas', bloquear seus ativos e combater com força e inteligência; bandido armado com fuzil 'vai ser abatido pelas forças de segurança'.",
    "🟡",
    "A Lei Antiterrorismo (Lei 13.260/2016) exclui expressamente de seu âmbito a 'conduta individual ou coletiva de pessoas em manifestações políticas, movimentos sociais... ou tendo por motivação... reivindicações sociais' — mas facções armadas com fins econômicos não se enquadram nessa exceção, e há debate técnico genuíno sobre se organizações criminosas com fins predominantemente econômicos (tráfico) se encaixam no tipo penal de terrorismo, que exige motivação político-ideológica ou religiosa. O uso das Forças Armadas de forma permanente contra as facções, fora do regime de GLO (Garantia da Lei e da Ordem, arts. 142 e 144, CF), também exigiria desenho jurídico específico. A retórica de 'abater' quem resiste, se lida como autorização de execução sumária além dos limites do uso proporcional da força em confronto armado, tensiona o art. 5º, LIV (devido processo legal) — mas pode também ser lida como descrição do uso legítimo da força letal em confronto, já previsto em lei.",
    "Em maio de 2026, o Departamento de Estado dos EUA classificou o PCC e o Comando Vermelho como 'Foreign Terrorist Organizations' a pedido do próprio candidato Flávio Bolsonaro, que solicitou a designação diretamente ao presidente Donald Trump; o Brasil, por sua vez, rejeitou formalmente o pedido americano de reconhecer as facções como organizações terroristas, por entender que a moldura correta é a de organização criminosa (Lei 12.850/2013), não de terrorismo. El Salvador e Equador adotaram, por lei doméstica, a designação de gangues como grupos 'terroristas', o que abriu caminho para estados de exceção e detenções em massa.")

add(C_BOLSONARO, "Segurança Pública", "Brasil sem Medo > O crime do menor não é menor — redução da maioridade penal",
    "Apoiar e sancionar a redução da maioridade penal de 18 para 16 anos, e punir maiores de 14 anos que cometerem crimes graves (estupro, tráfico, tortura, assassinato).",
    "🔴",
    "A inimputabilidade penal antes dos 18 anos está prevista no art. 228 da Constituição; o STF já decidiu (ADI 3.446 e jurisprudência correlata) que se trata de garantia fundamental do indivíduo, o que a coloca no rol de possíveis cláusulas pétreas (art. 60, §4º, IV, CF) — logo, uma alteração desse patamar por Emenda Constitucional enfrentaria forte contestação de constitucionalidade perante o próprio STF, ainda que o tema seja objeto de disputa doutrinária e político-legislativa real (há PECs em tramitação no Congresso desde os anos 1990 sem aprovação).",
    "A maioridade penal aos 18 anos é o padrão mais comum internacionalmente (adotado por a maioria dos países da OCDE); alguns países preveem regimes intermediários para adolescentes entre 16 e 18 anos com penas diferenciadas (Alemanha, Inglaterra), mas a redução pura do patamar de imputabilidade é rara entre democracias consolidadas.")

add(C_BOLSONARO, "Segurança Pública", "Brasil sem Medo > Tropa de elite nas fronteiras",
    "Criar o Sistema Nacional de Fronteira, uma tropa de elite permanente do Exército, Marinha e Força Aérea equipada com armas de guerra para vigiar as fronteiras.",
    "🟡",
    "O emprego das Forças Armadas em segurança pública interna, fora de conflito armado externo, depende do instrumento da Garantia da Lei e da Ordem (GLO, art. 142 CF e Lei Complementar 97/1999), que é episódico e decretado caso a caso pelo Presidente — transformar isso em estrutura permanente de patrulhamento de fronteira é juridicamente possível (as Forças Armadas já atuam de forma continuada em faixa de fronteira sob comando articulado com a Polícia Federal), mas o desenho institucional de uma 'tropa de elite' permanente com essa missão ainda não está definido em lei, o que é um ponto de vaguidão institucional relevante.",
    "")

add(C_BOLSONARO, "Segurança Pública", "Brasil sem Medo > Mais presídios, menos bandidos soltos — TREVA (modelo El Salvador)",
    "Construir 5 novos presídios de segurança máxima 'no modelo adotado por El Salvador' (TREVA), com presos sem celular, sem visita íntima e visitas monitoradas, além de meio milhão de novas vagas prisionais em 4 anos.",
    "🟡",
    "Presídios de segurança máxima com restrições a celular e visitas monitoradas são compatíveis com a Lei de Execução Penal (regime disciplinar diferenciado, art. 52, LEP); a vedação categórica à visita íntima, porém, tensiona resoluções do CNPCP que a reconhecem como direito do preso ligado à dignidade humana, salvo restrição individual motivada — vedá-la de forma genérica para todo um complexo prisional é mais contestável. A citação explícita do 'modelo El Salvador' é o ponto de maior atenção: não se trata de mero paralelo arquitetônico, mas de referência a uma política de encarceramento em massa sob estado de exceção.",
    "O CECOT salvadorenho, símbolo do 'modelo Bukele', tem capacidade para 40 mil detentos e cerca de 92 mil prisões registradas desde 2022; a Comissão Interamericana de Direitos Humanos e a Human Rights Watch documentaram denúncias de prisões arbitrárias, tortura e mortes sob custódia, e um painel internacional de especialistas apontou que a política pode configurar crimes contra a humanidade, ainda que o governo salvadorenho atribua à estratégia uma queda histórica nos homicídios (taxa oficial de cerca de 1,3 por 100 mil habitantes em 2026) e mantenha alto apoio popular interno.")

add(C_BOLSONARO, "Segurança Pública", "Brasil sem Medo > Cortar o mal pela raiz — castração química de estupradores e abusadores de crianças",
    "Aprovar e implementar a castração química de criminosos condenados por abuso de mulheres e crianças (estupradores e abusadores de crianças condenados pela Justiça).",
    "🔴",
    "O texto do plano não qualifica a medida como voluntária, ao contrário do PL 3.127/2019 (aprovado pelo Senado em 2024, do senador Styvenson Valentim, e apoiado por Flávio Bolsonaro) e do PL 5398/13, do então deputado Jair Bolsonaro, que preveem castração química voluntária como condição para progressão de regime ou livramento condicional, e não como pena compulsória. Doutrina majoritária considera a castração química compulsória incompatível com o art. 5º, III, CF (vedação a tratamento desumano) e com o rol de penas do art. 5º, XLVII, CF, que não a prevê; mesmo a versão voluntária enfrenta contestação doutrinária relevante sobre se o consentimento sob coação prisional é juridicamente válido — mas é a modalidade que tem avançado no Congresso, diferente do texto do plano.",
    "A castração química voluntária, geralmente como condição de liberdade condicional ou redução de pena, existe em diversos países: Estados Unidos (Califórnia foi pioneira em 1996, seguida por Flórida, Geórgia, Texas, Louisiana, Montana, Wisconsin, Iowa, Oregon), Coreia do Sul, Polônia, República Tcheca, Rússia e a província argentina de Mendoza; em nenhum desses casos a literatura consultada indica um modelo puramente compulsório e desvinculado de consentimento do condenado, como sugere o texto do plano.")

add(C_BOLSONARO, "Segurança Pública", "Brasil sem Medo > Sem desconto para a barbárie — fim da progressão de regime para hediondos",
    "Acabar com a progressão de regime para quem comete crimes hediondos, exigindo cumprimento integral da pena.",
    "🔴",
    "O STF já julgou essa exata questão: no HC 82.959/SP (2006), a Corte declarou inconstitucional o art. 2º, §1º, da Lei de Crimes Hediondos na parte que vedava totalmente a progressão de regime, por violar o princípio da individualização da pena (art. 5º, XLVI, CF); desde então a Lei 11.464/2007 já prevê progressão para hediondos, com percentuais mais rígidos. Reinstituir a vedação total colide diretamente com precedente consolidado do STF sobre o mesmo dispositivo.",
    "")

add(C_BOLSONARO, "Segurança Pública", "Brasil sem Medo > Tolerância zero para o feminicídio — tornozeleira e cumprimento integral da pena",
    "Monitorar por tornozeleira eletrônica os agressores com medida protetiva, e obrigar assassinos e agressores de mulheres a cumprir integralmente a pena.",
    "🟡",
    "O monitoramento eletrônico de agressores sob medida protetiva já é previsto em lei (Lei 12.258/2010 e alterações da Lei Maria da Penha) — parte verde, sem inovação jurídica relevante. Já a exigência de cumprimento integral da pena para feminicídio, sem progressão, enfrenta o mesmo obstáculo do HC 82.959/STF citado acima sobre individualização da pena; por misturar um componente já-lei com um componente que colide com jurisprudência consolidada, a classificação reflete o ponto de maior tensão jurídica.",
    "")

add(C_BOLSONARO, "Segurança Pública", "Brasil sem Medo > Acabar com a cocaína 'made in Brazil' — tropas nos portos",
    "Usar tropas especiais da Marinha e da Aeronáutica para ocupar e monitorar permanentemente portos e aeroportos; 'traficante que resistir... vai virar pó'.",
    "🟡",
    "O emprego das Forças Armadas na fiscalização de portos e aeroportos contra o narcotráfico é juridicamente viável via GLO ou legislação específica de cooperação com a Receita Federal e a Polícia Federal, sem vício em si; o ponto de atenção é a retórica de 'virar pó' para quem resiste, que — a depender de como for operacionalizada — pode ultrapassar os limites do uso proporcional da força em confronto (art. 5º, caput, CF, direito à vida, e regras internacionais de uso da força), tema recorrente em críticas a políticas de segurança de 'mão dura' na região.",
    "")

add(C_BOLSONARO, "Segurança Pública", "Brasil sem Medo > Menos verbo mais verba — dobrar investimento federal em segurança",
    "Dobrar os investimentos federais em segurança pública ao longo do mandato.",
    "🟡",
    "Compromisso orçamentário dentro da competência do Executivo/Congresso, sem vício jurídico, mas sem indicação de fonte de custeio específica no documento — vaguidão fiscal típica de metas de dobrar investimento sem detalhar de onde sairá o recurso adicional.",
    "")

add(C_BOLSONARO, "Segurança Pública", "Brasil sem Medo > Luz, câmara, prisão — Muralha Brasileira (reconhecimento facial)",
    "Implantar sistema nacional de reconhecimento facial integrado a bancos de dados criminais ('Muralha Brasileira'), com mais de 1 milhão de novas câmeras em portos, aeroportos e áreas públicas.",
    "🟡",
    "Uso de reconhecimento facial e videomonitoramento em massa é legal no Brasil e já praticado por estados (Smart Sampa, Muralha Paulista, citados como referência no próprio plano), mas levanta questões regulatórias sob a LGPD (Lei 13.709/2018) e risco de viés racial em sistemas de reconhecimento facial documentado pela literatura técnica; o plano não menciona salvaguardas de auditoria de viés, diferentemente do que outros planos (como o de Caiado) preveem explicitamente para tecnologia semelhante.",
    "A União Europeia, no AI Act (2024), classificou o reconhecimento facial biométrico em tempo real em espaços públicos como uso de 'alto risco', sujeito a restrições e exceções estritas — uma abordagem mais cautelosa que a de expansão ampla proposta aqui.")

add(C_BOLSONARO, "Segurança Pública", "Brasil sem Medo > Roubo de celular — pena quadruplicada",
    "Quadruplicar a pena inicial de quem furta, rouba ou comercializa celulares roubados, sem benefícios.",
    "🔴",
    "Quadruplicar a pena mínima de um crime patrimonial (furto simples ou receptação) por causa da natureza do objeto (celular) tensiona o princípio da proporcionalidade da pena e da individualização (art. 5º, XLVI, CF): tratar-se-ia de aumento expressivo desvinculado de violência ou grave ameaça (que já são tipificadas separadamente como roubo, com pena maior), criando desproporção entre furto de celular e outros furtos de bens de valor equivalente ou maior — mesma lógica de tensão observada na proposta de equiparação furto-roubo de outros planos.",
    "")

add(C_BOLSONARO, "Direitos das Mulheres", "Brasil por Elas > Central da Mulher e aplicativo",
    "Criar rede física de Centrais da Mulher (acolhimento, orientação jurídica, saúde, qualificação, crédito) e aplicativo integrado, com unidades itinerantes.",
    "🟢",
    "Ampliação de estrutura de assistência social e atendimento à mulher, dentro da competência do Estado (SUAS, políticas de enfrentamento à violência doméstica), sem vício jurídico.",
    "")

add(C_BOLSONARO, "Direitos das Mulheres", "Brasil por Elas > ClarIA — assistente de IA e Denúncia facilitada",
    "Criar assistente de inteligência artificial ('ClarIA') que acompanha a mulher, integra canais de denúncia (Ligue 180, delegacias online) e implanta sistema de avaliação de risco.",
    "🟢",
    "Modernização de canais já existentes de denúncia, compatível com a Lei Maria da Penha; uso de IA para triagem de risco não cria direito novo nem colide com legislação, desde que observada a LGPD, como o próprio texto menciona.",
    "")

add(C_BOLSONARO, "Direitos das Mulheres", "Brasil por Elas > Ganha, Ganha — pontuação de crédito social por comportamento",
    "Criar sistema de pontuação em que atitudes como concluir cursos, trabalhar de forma regular, poupar e pagar contas em dia geram pontos convertíveis em juros menores, cashback e crédito facilitado, de adesão voluntária.",
    "🟡",
    "Sistema de scoring privado/voluntário de reputação financeira é legal e semelhante ao cadastro positivo (Lei 12.414/2011, alterada pela LC 166/2019); por ser voluntário e vinculado a benefícios de crédito, não hierarquiza acesso a serviços públicos essenciais, o que o distingue de sistemas de crédito social compulsórios. Ainda assim, a ampliação de bases de dados comportamentais exige desenho cuidadoso de governança sob a LGPD, e o caráter 'voluntário' de sistemas de pontuação historicamente tende a se tornar de fato necessário para acesso a condições de mercado competitivas.",
    "O sistema de crédito social da China (ainda em implementação fragmentada por município desde 2014) é o exemplo mais citado internacionalmente, mas se distingue por seu caráter compulsório e por vincular a pontuação a restrições de direitos (viagens, empregos); o Ganha-Ganha proposto aqui é estruturalmente mais próximo do cadastro positivo de crédito já existente em várias economias (EUA, com FICO score privado; Reino Unido).")

add(C_BOLSONARO, "Direitos das Mulheres", "Brasil por Elas > Creche garantida e voucher-creche",
    "Ampliar oferta de creches em período integral e, onde não houver vaga pública, oferecer voucher-creche para rede privada credenciada até a vaga pública surgir.",
    "🟡",
    "A educação infantil em creche é direito constitucional (art. 208, IV, CF) e dever do Estado; o voucher para rede privada como solução temporária à falta de vaga pública é legal (já praticado por municípios), mas é tema de disputa técnica real: defensores veem como resposta pragmática ao déficit de vagas, críticos apontam risco de o Estado transferir permanentemente ao setor privado uma obrigação que deveria expandir a rede pública, sem detalhamento de prazo ou fonte de custeio no documento.",
    "")

add(C_BOLSONARO, "Esporte", "Brasil que Prepara > Categoria feminina restrita a atletas do sexo feminino",
    "Assegurar que a categoria feminina do esporte, da base ao alto rendimento, seja disputada exclusivamente por atletas do sexo feminino.",
    "🟡",
    "Tema legitimamente contestado e ideológico, sem solução jurídica pacificada no Brasil: de um lado, entidades esportivas internacionais (World Athletics, FINA/World Aquatics) restringiram a participação de atletas trans mulheres em categorias femininas de alto rendimento citando vantagens biológicas residuais mesmo após terapia hormonal; de outro, organizações de direitos humanos e parte da comunidade científica contestam a generalização dessas vantagens para todos os esportes e nível de competição, e defendem o direito à participação esportiva sem discriminação de identidade de gênero (compatível com a leitura que o STF deu ao reconhecimento da identidade de gênero na ADI 4.275). Não há, no Brasil, lei federal que discipline a questão para o esporte amador e escolar.",
    "Reino Unido, Suíça, Espanha e as federações internacionais de atletismo e natação adotaram nos últimos anos regras mais restritivas à participação de atletas trans mulheres no esporte feminino de elite; já o Comitê Olímpico Internacional, desde 2021, delega a decisão a cada federação esportiva, sem regra unificada.")

add(C_BOLSONARO, "Tecnologia e Estado Digital", "Brasil sem Fila > Estado Digital, prontuário eletrônico único e IA no atendimento",
    "Digitalizar 100% dos serviços públicos federais, criar identidade digital única, prontuário eletrônico único vinculado ao CPF e assistentes de IA que antecipam serviços ao cidadão.",
    "🟢",
    "Continuidade e ampliação de políticas já em curso (Gov.br, Conecte SUS); o texto condiciona expressamente o prontuário eletrônico ao consentimento do paciente, à LGPD e ao sigilo médico, o que reduz o risco jurídico da medida.",
    "")

add(C_BOLSONARO, "Previdência e Desburocratização", "Brasil sem Fila > INSS sem fila, desburocratização e Lei da Liberdade Econômica nacional",
    "Digitalizar e profissionalizar a gestão do INSS, estender a Lei da Liberdade Econômica (dispensa de alvarás para baixo risco) a todos os estados e municípios, e promover revogaço regulatório.",
    "🟢",
    "Ampliação de política já vigente (Lei 13.874/2019, Lei da Liberdade Econômica) e medidas de gestão administrativa dentro da competência do Executivo, sem vício jurídico.",
    "")

add(C_BOLSONARO, "Finanças Públicas", "Brasil Mais Barato > Revisão da reforma tributária em curso, redução do IVA",
    "Rever e redimensionar a reforma tributária aprovada (EC 132/2023), reduzindo o IVA (hoje projetado perto de 30%) e assegurando não cumulatividade plena.",
    "🟡",
    "A estrutura do novo IVA dual (CBS/IBS) foi constitucionalizada pela EC 132/2023; alterar a alíquote-teto ou a arquitetura já definida constitucionalmente exigiria nova Emenda Constitucional ou, para pontos definidos em lei complementar (como a própria alíquota de referência, ainda a ser calculada e ajustada por lei complementar), alteração por LC — não há vício de inconstitucionalidade em revisar por essa via, mas é tema de disputa técnica real sobre o desenho de uma reforma recém-aprovada e ainda em transição (2026-2033).",
    "Com a reforma em curso, o Brasil projeta um dos IVAs mais altos do mundo (próximo de 28-30%), ante uma média de cerca de 19% nos países da OCDE — comparação citada no próprio documento e consistente com estudos independentes sobre a reforma brasileira.")

add(C_BOLSONARO, "Finanças Públicas", "Brasil Mais Barato > Proibir uso de recursos de programas sociais para apostas",
    "Proibir o uso de recursos de programas sociais para apostas online.",
    "🟣",
    "Juridicamente possível (o dinheiro transferido por programas sociais já pode ter uso restrito por regulamento), mas de baixa exequibilidade prática: dinheiro é fungível — uma vez depositado na conta do beneficiário, não há como tecnicamente impedir que ele seja usado para apostas em vez de outras despesas, a menos que se crie um sistema de conta segregada ou bloqueio de transações específicas (como já ocorre parcialmente com o Bolsa Família e apostas via regulamentação da Lei 14.790/2023), o que o documento não detalha.",
    "")

add(C_BOLSONARO, "Educação", "Brasil que Prepara > Método fônico obrigatório e Programa Acolher",
    "Priorizar o método fônico de alfabetização e criar o Programa Acolher, em que alunos com bom desempenho são remunerados para dar reforço a colegas.",
    "🟢",
    "O método fônico tem respaldo em evidências científicas de neurociência da leitura e já é adotado como política oficial em vários estados brasileiros (como São Paulo desde 2023); não há vício jurídico em nenhuma das duas medidas.",
    "O Reino Unido adotou o método fônico ('synthetic phonics') como política nacional obrigatória desde 2006, com avaliação padronizada ('phonics screening check') aos 6 anos, citado como referência internacional de melhoria em taxas de alfabetização.")

add(C_BOLSONARO, "Educação", "Brasil que Prepara > Escolas Cívico-Militares e voucher educacional",
    "Ampliar as Escolas Cívico-Militares e oferecer voucher educacional às famílias quando faltar vaga na rede pública.",
    "🟡",
    "Ambas as políticas são legais (Programa Nacional das Escolas Cívico-Militares já existe desde 2019; vouchers educacionais já são usados por alguns municípios), mas são temas de disputa técnica e ideológica real: defensores citam ganhos de disciplina e desempenho em unidades avaliadas; críticos apontam falta de evidência causal robusta isolando o efeito da presença militar do efeito de seleção de alunos, e no caso do voucher, risco de esvaziamento da rede pública sem fortalecimento equivalente.",
    "Programas de 'school choice' com vouchers existem no Chile (desde 1981) e em partes dos EUA (Milwaukee, Indiana); avaliações de impacto mostram resultados mistos, com ganhos concentrados em famílias que já tinham mais informação e mobilidade para trocar de escola.")

add(C_BOLSONARO, "Educação", "Brasil que Prepara > Empréstimo Contingente à Renda para financiamento estudantil",
    "Substituir o modelo atual de financiamento estudantil por Empréstimo Contingente à Renda, em que o estudante só paga quando estiver empregado e a parcela é proporcional ao que recebe.",
    "🟢",
    "Redesenho de política de crédito educacional dentro da competência do Executivo/Congresso, sem vício jurídico; resolve um problema real de desenho do FIES atual (medo de dívida travando o acesso), com modelo já testado internacionalmente.",
    "A Austrália opera desde 1989 o sistema HECS-HELP (Higher Education Contribution Scheme), empréstimo contingente à renda considerado referência mundial: o egresso só começa a pagar quando sua renda ultrapassa um piso definido, e o valor da parcela cresce com a renda — resultado em geral avaliado como bem-sucedido em ampliar acesso sem inadimplência descontrolada.")

add(C_BOLSONARO, "Saúde", "Brasil que Prepara > Correção da tabela SUS, telessaúde e entrega de remédio a domicílio",
    "Assegurar correção efetiva da tabela SUS, ampliar telessaúde/teleatendimento, e criar sistema de entrega de remédio em domicílio para idosos, pessoas com deficiência e doentes crônicos.",
    "🟢",
    "Medidas de gestão do SUS dentro da competência do Ministério da Saúde; a correção da tabela SUS já tem previsão legal (o próprio texto reconhece isso), faltando apenas execução orçamentária efetiva — sem vício jurídico.",
    "")

add(C_BOLSONARO, "Trabalho e Emprego", "Brasil que Prospera > Redução do custo do trabalho e contratos para jovens e 50+",
    "Reduzir gradualmente o custo do trabalho sem retirar direitos, com contrato de menor custo na folha para jovens de 18-24 anos e contrato mais atrativo para maiores de 50 anos desempregados há 12+ meses.",
    "🟡",
    "Os contratos diferenciados por faixa etária para primeiro emprego e recolocação de trabalhadores maduros são juridicamente viáveis (similar à Lei do Aprendiz e a programas de desoneração já existentes), mas 'reduzir gradualmente o custo do trabalho sem retirar direitos' é uma meta vaga sem detalhamento de mecanismo (desoneração de folha, redução de encargos, etc.) ou fonte de compensação fiscal.",
    "Programas de subsídio à contratação de jovens (como o 'Ausbildung' alemão, ligado ao sistema dual de aprendizagem) e de trabalhadores maduros (como incentivos fiscais em França e Alemanha para contratação de +55 anos) são comuns na OCDE e costumam ter avaliação de impacto positiva, embora modesta.")

add(C_BOLSONARO, "Trabalho e Emprego", "Brasil que Prospera > Negociado sobre o legislado e crítica à 'República Sindical'",
    "Defender a prevalência do negociado sobre o legislado e criticar a 'República Sindical', incluindo o modelo de trabalho por aplicativos sem intermediação de interesses sindicais.",
    "🟡",
    "A prevalência do negociado sobre o legislado já é princípio consolidado desde a reforma trabalhista de 2017 (art. 611-A, CLT) e validado pelo STF (Tema 1046 de repercussão geral, 2022) para os temas nela listados — não há vício jurídico em reafirmá-lo. É, porém, tema legitimamente contestado entre quem defende maior flexibilidade contratual (ganhos de emprego formal, adaptação a diferentes realidades produtivas) e quem defende a função protetiva do sindicato e da negociação coletiva como equalizador de poder entre patrão e empregado, especialmente para trabalhadores de aplicativo, cuja regulamentação ainda está em disputa no Congresso (o próprio texto menciona que o projeto do governo sobre o tema não avançou).",
    "")

add(C_BOLSONARO, "Habitação", "Brasil que Prospera > Casa Verde e Amarela e retomada de áreas sob domínio de facções",
    "Retomar o programa habitacional Casa Verde e Amarela com meta de 2,5 milhões de residências, e retomar áreas hoje sob domínio de facções como parte da política habitacional.",
    "🟢",
    "Programa habitacional já testado (originalmente Minha Casa Minha Vida, renomeado no governo anterior); retomada de territórios dominados pelo crime organizado é dever do Estado (monopólio da força, art. 144, CF), sem vício jurídico na formulação, embora a articulação prática entre segurança pública e política habitacional dependa de execução.",
    "")

add(C_BOLSONARO, "Infraestrutura", "Brasil que Cresce > Licenciamento ambiental por prazo — aprovação tácita por decurso de prazo",
    "Estabelecer prazo definido para análise de licenciamento ambiental; se o órgão não decidir nem se manifestar dentro do prazo, a licença deve ser concedida automaticamente.",
    "🟡",
    "Tema legitimamente contestado e com histórico de disputa recente: mecanismos de aprovação tácita por silêncio da administração em matéria ambiental foram um dos pontos mais controversos da Lei Geral do Licenciamento Ambiental (Lei 15.190/2025, sancionada com vetos), com o setor produtivo defendendo previsibilidade e agilidade contra a morosidade estatal, e organizações ambientalistas e o próprio Ibama alertando que o licenciamento tácito por omissão pode autorizar empreendimentos sem análise técnica de impacto — o STF já é acionado recorrentemente sobre pontos desse tipo em outras leis setoriais.",
    "")

add(C_BOLSONARO, "Infraestrutura", "Brasil que Cresce > Estabilidade regulatória de até 20 anos e responsabilidade do Estado por mudança de regra",
    "Criar mecanismos de estabilidade de regras por até 20 anos para grandes projetos de infraestrutura, com responsabilização do Estado se voltar atrás após concessão regular de licença.",
    "🟢",
    "Compatível com o princípio da segurança jurídica e da responsabilidade objetiva do Estado (art. 37, §6º, CF) por danos causados a terceiros; contratos de estabilidade regulatória de longo prazo já existem em setores regulados (energia, telecomunicações), sem vício jurídico na proposta.",
    "")

add(C_BOLSONARO, "Povos Indígenas e Quilombolas", "Brasil que Cresce > Autonomia para atividades produtivas em terras indígenas e quilombolas",
    "Conferir autonomia a povos indígenas e quilombolas para decidir sobre atividades produtivas em suas terras, com indenização por eventuais restrições ao usufruto.",
    "🟡",
    "Tema de forte disputa jurídica atual: o usufruto exclusivo das terras indígenas é garantido pelo art. 231, CF, e há controvérsia sobre até que ponto a 'autonomia produtiva' proposta é compatível com as restrições ambientais e com a proteção especial dessas terras, especialmente após a disputa sobre o marco temporal (Lei 14.701/2023, com ADIs ainda em tramitação no STF questionando sua constitucionalidade). A indenização por restrição ao usufruto tem base constitucional (mesmo art. 231, §6º, que já prevê indenização por benfeitorias), mas o desenho de 'autonomia decisória' ampla sobre uso da terra pode colidir com a exigência constitucional de que o aproveitamento de recursos nessas terras dependa de autorização do Congresso Nacional (art. 231, §3º, CF).",
    "")

add(C_BOLSONARO, "Infraestrutura", "Brasil que Cresce > Investimento de R$900bi em infraestrutura com fundo de securitização",
    "Investir R$ 900 bilhões em quatro anos em rodovias, hidrovias, portos, aeroportos e ferrovias, com fundo lastreado na securitização de ativos e imóveis da União.",
    "🟡",
    "Securitização de ativos públicos como mecanismo de financiamento de infraestrutura é legal e já usada em outros contextos, mas o valor anunciado (R$900bi em 4 anos) não vem acompanhado de detalhamento suficiente de quais ativos seriam securitizados nem de projeção de receita, o que caracteriza vaguidão de custeio típica de metas de investimento de grande porte.",
    "")

add(C_BOLSONARO, "Energia", "Brasil que Cresce > Exploração de gás não convencional (fracking)",
    "Permitir a exploração do gás não convencional (fracking) 'com responsabilidade ambiental e cumprindo a lei'.",
    "🟡",
    "O fracking não é proibido por lei federal no Brasil, mas alguns estados (como Paraná e Santa Catarina) têm leis estaduais restringindo ou proibindo a técnica por risco de contaminação de lençóis freáticos — tema de disputa técnica e ambiental real, sem consenso científico ou político definitivo sobre os riscos em diferentes formações geológicas.",
    "França, Alemanha e Bulgária proíbem o fracking por lei nacional, citando riscos ambientais; Estados Unidos e Reino Unido (este último com moratória de fato desde 2019) permitiram a técnica em diferentes graus, com o boom do fracking americano sendo um caso central no debate energético internacional da última década.")

add(C_BOLSONARO, "Tecnologia e Inovação", "Brasil que Cresce > Estratégia Nacional de Inteligência Artificial e minerais críticos",
    "Difundir a IA para pequenas e médias empresas via Estratégia Nacional de Inteligência Artificial, e transformar minerais críticos (lítio, nióbio, terras-raras) em cadeia produtiva nacional com valor agregado.",
    "🟢",
    "Continuidade de políticas industriais e tecnológicas dentro da competência do Executivo, sem vício jurídico; o texto explicita que o Estado atuará como 'regulador e coordenador, não como empresário', o que reduz riscos de intervencionismo direto contestável.",
    "")

add(C_BOLSONARO, "Meio Ambiente", "Brasil que Cresce > Mercado de carbono, PSA e meta de zerar desmatamento ilegal até 2029",
    "Consolidar o mercado regulado de carbono, ampliar o Pagamento por Serviços Ambientais e assumir meta de zerar o desmatamento ilegal até 2029.",
    "🟢",
    "Compatível com o marco legal já aprovado (Lei 15.042/2024, mercado de carbono; Lei 14.119/2021, PSA); meta de desmatamento zero é compromisso já assumido pelo Brasil em fóruns internacionais (COP26, 2021), sem vício jurídico.",
    "")

add(C_BOLSONARO, "Meio Ambiente", "Brasil que Cresce > Exigir transparência de financiadores de ONGs ambientais internacionais",
    "Exigir transparência de financiadores e projetos de ONGs que recebem recursos internacionais e judicializam ações contra a União.",
    "🟡",
    "Exigência de transparência sobre fontes de financiamento de organizações da sociedade civil é legal em princípio (já existe dever de prestação de contas para entidades que recebem recursos públicos ou benefícios fiscais), mas o enquadramento retórico — vincular financiamento estrangeiro a 'riscos ao interesse nacional' sobre organizações que 'judicializam ações contra a União' — se aproxima do desenho de leis de 'agentes estrangeiros' adotadas em outros países para restringir a atuação de ONGs críticas ao governo, tema sensível sob a ótica da liberdade de associação (art. 5º, XVII, CF) caso vá além da mera transparência financeira.",
    "Leis desse tipo, sob o rótulo de 'transparência sobre agentes estrangeiros', foram adotadas pela Rússia (2012, ampliada em 2022) e pela Geórgia (2024) e usadas para restringir e estigmatizar ONGs críticas ao governo, gerando protestos e condenação de organismos internacionais de direitos humanos; os EUA têm uma lei antiga com finalidade semelhante mas de aplicação mais restrita (FARA, de 1938, voltada a agentes que atuam em nome de governos estrangeiros, não a ONGs em geral).")

add(C_BOLSONARO, "Reforma do Estado", "Brasil que Cumpre a Constituição > Reforma do Judiciário — STF como Corte Constitucional",
    "Acabar com o foro por prerrogativa de função para parlamentares no STF, limitar decisões monocráticas, revisar o rol de legitimados para ADI/ADPF/ADC, e criar quarentena de 1 ano para ministros de Estado indicados ao STF.",
    "🟡",
    "O foro por prerrogativa de função de parlamentares está previsto no art. 102, I, 'b', CF — sua supressão exigiria Emenda Constitucional (processo legislativo qualificado, não inconstitucional em si). Limitar decisões monocráticas e rever o rol de legitimados ativos para ações de controle concentrado são mudanças de desenho institucional tecnicamente viáveis por EC ou mesmo por alteração no Regimento Interno do STF em parte dos pontos, mas o tema — reduzir competências do STF — é objeto de disputa política e institucional intensa, com reformas do Judiciário historicamente travadas no Congresso brasileiro por resistência do próprio Judiciário e por desacordo sobre o desenho ideal.",
    "Cortes constitucionais como o Tribunal Constitucional Federal alemão e a Corte Constitucional espanhola têm competência mais restrita que o STF, concentrada em controle de constitucionalidade, sem a vasta competência criminal originária e a multiplicidade de instrumentos processuais (ADI, ADPF, ADC, ADO, mandado de injunção) acumulada pelo STF brasileiro — comparação frequentemente citada em favor de reformas que redesenhem o papel da Corte.")

add(C_BOLSONARO, "Reforma Política", "Brasil que Cumpre a Constituição > Fim da reeleição para Presidente da República",
    "Propor o fim da reeleição para o cargo de Presidente da República (já há PEC protocolada no Senado de autoria de Flávio Bolsonaro).",
    "🟡",
    "Mudança juridicamente viável por Emenda Constitucional (a própria reeleição foi instituída por EC 16/1997, podendo ser revertida pelo mesmo instrumento) e não fere cláusula pétrea, já que não elimina a soberania popular nem o voto direto — apenas altera regra de elegibilidade. O ponto de atenção jurídica é o art. 16 da Constituição (princípio da anterioridade eleitoral): mudanças no processo eleitoral que alterem a elegibilidade só podem valer para eleições ocorridas até um ano após sua entrada em vigor, o que limitaria a aplicação imediata da mudança ao próprio mandato do proponente, se eleito.",
    "A maioria das democracias presidencialistas da América Latina permite algum tipo de reeleição (com regras variadas), mas países como México (mandato único de 6 anos, sem reeleição, desde 1917) e Paraguai adotam a vedação total à reeleição presidencial como salvaguarda histórica contra a perpetuação no poder.")

add(C_BOLSONARO, "Liberdade de Expressão", "Brasil que Cumpre a Constituição > Tesouraço na Censura",
    "Acabar com qualquer estrutura estatal que funcione como 'Ministério da Verdade' e revogar atos do governo atual voltados a combater desinformação.",
    "🟡",
    "Tema ideológico legitimamente contestado, sem solução jurídica pacificada: de um lado, a liberdade de expressão (art. 5º, IV e IX, CF) veda censura prévia, e há preocupação legítima com órgãos estatais que definam autoritativamente o que é 'verdade' e punam divergência; de outro, o combate à desinformação em larga escala (deepfakes, campanhas coordenadas de desinformação eleitoral) é reconhecido internacionalmente como desafio real à integridade do processo democrático, e o TSE e outros órgãos brasileiros têm respaldo legal (Lei das Eleições, jurisprudência do próprio TSE) para atuar sobre desinformação eleitoral especificamente — o documento não distingue claramente entre medidas de combate à desinformação eleitoral (com base legal) e uma genérica 'estrutura de censura', o que dificulta avaliar com precisão o alcance da proposta.",
    "")

add(C_BOLSONARO, "Reforma do Estado", "Brasil que Não Volta Atrás > Corte de no mínimo 10 ministérios e combate a supersalários",
    "Cortar no mínimo 10 ministérios, reduzir cargos comissionados e despesas administrativas, e combater penduricalhos e supersalários no funcionalismo.",
    "🟢",
    "A estrutura ministerial é definida por lei de iniciativa do Executivo (art. 61, §1º, II, 'e', CF) — reduzir o número de ministérios está dentro da prerrogativa presidencial, sem vício jurídico; combate a supersalários acima do teto constitucional (art. 37, XI, CF) já é dever do poder público, não inovação.",
    "")

add(C_BOLSONARO, "Reforma do Estado", "Brasil que Não Volta Atrás > Lei das Estatais fortalecida e blindagem de fundos de pensão",
    "Fortalecer a Lei das Estatais (indicações técnicas) e blindar os fundos de pensão das estatais da indicação política, retomando o Programa Nacional de Desestatização caso a caso.",
    "🟢",
    "Reforço de mecanismos já existentes (Lei 13.303/2016, Lei das Estatais) e prosseguimento de política de desestatização já testada em governos anteriores; sem vício jurídico.",
    "")

add(C_BOLSONARO, "Finanças Públicas", "Brasil que Não Volta Atrás > Nova regra fiscal com superávit primário",
    "Apresentar reformulação das regras fiscais, com foco em estabilização e redução da dívida pública, superávits primários e controle de gastos discricionários dos três Poderes.",
    "🟡",
    "Competência do Executivo/Congresso para propor novo arcabouço fiscal (como já ocorreu com o Novo Arcabouço Fiscal, Lei Complementar 200/2023), sem vício jurídico; a meta, porém, é enunciada em termos genéricos ('regras claras', 'no menor prazo possível'), sem os parâmetros numéricos que uma nova âncora fiscal normalmente exige para ser avaliável — vaguidão técnica típica desse tipo de compromisso em plano de governo.",
    "")

add(C_BOLSONARO, "Previdência", "Brasil que Não Volta Atrás > Pacote antifraude na Previdência e revisão do consignado do INSS",
    "Reeditar pacote antifraude na Previdência (nos moldes da MP 871/2019) e revisar a governança do consignado do INSS para coibir descontos não autorizados.",
    "🟢",
    "Medida de gestão e controle administrativo dentro da competência do INSS/Ministério da Previdência, sem vício jurídico; responde a problema real e amplamente documentado (a chamada 'Farra do INSS', que motivou a CPMI do INSS em 2025 e levou à aprovação do fim dos descontos associativos em novembro de 2025).",
    "")

# ===================== CANDIDATO 11: Rui Costa Pimenta (PCO) =====================
add("Rui Costa Pimenta (PCO)", "Trabalho e Renda", "Item 01 > Reajuste emergencial de 50% e escala móvel de salários",
    "Repor 100% das perdas salariais, aumentar emergencialmente todos os salários em 50% e instituir escala móvel de salários com reajuste automático a cada 3% de inflação.",
    "🟡",
    "Fixar índices de reajuste salarial e instituir indexação automática à inflação é matéria de política econômica, dentro da competência do Executivo/Congresso (art. 7º, IV, CF) — não há vício jurídico em propor. Mas mecanismos de indexação automática ampla ('escala móvel') são historicamente associados à retroalimentação inflacionária: o próprio Brasil pré-Plano Real (1986-1994) operou com gatilhos salariais automáticos que, somados à indexação generalizada de preços, alimentaram a espiral hiperinflacionária que só foi rompida com a desindexação da economia em 1994.",
    "A experiência brasileira da 'escala móvel' nos anos 1980 (Decreto-Lei 2.302/1986, gatilho salarial) é o próprio contraexemplo histórico mais citado por economistas: o mecanismo foi abandonado justamente por realimentar a inflação. A Argentina manteve indexação salarial e de preços por décadas com resultado inflacionário crônico similar; países que romperam com hiperinflação (Israel 1985, Brasil 1994) o fizeram desindexando a economia, não reforçando gatilhos automáticos.")

add("Rui Costa Pimenta (PCO)", "Trabalho e Renda", "Item 01 > Salário mínimo vital de R$7.500 deliberado por 'organizações operárias'",
    "Instituir salário mínimo vital não inferior a R$7.500, deliberado pelas organizações operárias (não pelo Congresso).",
    "🔴",
    "A fixação do salário-mínimo é competência privativa da União mediante lei (art. 7º, IV c/c art. 22, I, CF), com processo legislativo que passa por Congresso Nacional e sanção presidencial. Transferir a deliberação do valor para 'organizações operárias' fora do processo legislativo constitucional é incompatível com a separação de poderes e o princípio da legalidade — não é apenas uma proposta de valor alto, é uma proposta de retirar a competência do Poder Legislativo eleito.",
    "Não há precedente de país democrático em que o salário-mínimo nacional seja fixado por conselhos operários à margem do parlamento; mesmo em economias com forte concertação social (Alemanha, países nórdicos), o mínimo/piso setorial resulta de negociação coletiva tripartite cujo resultado é homologado por lei ou tem eficácia jurídica reconhecida pelo Estado — não substitui o processo legislativo.")

add("Rui Costa Pimenta (PCO)", "Trabalho e Renda", "Item 01 > Anulação de todas as dívidas dos trabalhadores com o sistema financeiro",
    "Anular integralmente as dívidas dos trabalhadores com bancos e financeiras.",
    "🔴",
    "Cancelamento estatal unilateral e retroativo de contratos privados de crédito viola o ato jurídico perfeito (art. 5º, XXXVI, CF) e o direito de propriedade dos credores (art. 5º, XXII), além de gerar risco sistêmico para o setor financeiro. Diferente de uma renegociação de dívidas por lei geral (ex.: Desenrola Brasil, que usa incentivo e deságio negociado), a anulação compulsória e unilateral de todos os contratos é medida confiscatória sem base constitucional.",
    "Programas de alívio de endividamento como o 'Desenrola Brasil' (2023) usam deságio negociado com credores e recursos do FGC, não anulação por decreto; não há exemplo de democracia constitucional que tenha cancelado por lei a integralidade da dívida privada de pessoas físicas com o sistema bancário — a medida mais próxima são moratórias temporárias (ex. Grécia 2015 para depósitos, não para dívidas de terceiros).")

add("Rui Costa Pimenta (PCO)", "Trabalho e Renda", "Item 02 > Jornada de 35h semanais e proibição de demissões",
    "Reduzir a jornada máxima para 35 horas semanais (7h/dia, 5 dias) e proibir demissões, com ocupação de empresas que demitam ou ameacem fechar.",
    "🔴",
    "Reduzir a jornada por lei ordinária é possível (art. 7º, XIII, CF fixa apenas o teto de 44h, nada impede reduzi-lo). Mas 'proibição de demissões' com 'ocupação e controle dos trabalhadores' sobre empresas que demitam viola o direito de propriedade (art. 5º, XXII) e a livre iniciativa (art. 1º, IV e art. 170, CF), e a ocupação de empresas por trabalhadores sem base legal específica configura esbulho possessório, não instrumento de política pública.",
    "A jornada de 35h é o padrão legal da França desde a Lei Aubry (2000) — mas sem proibição geral de demissões; a França mantém regras de demissão coletiva com negociação e indenização, não vedação. Não há democracia de mercado com proibição geral e permanente de demissões; os regimes que tentaram controle operário direto de empresas privadas (Iugoslávia titista, Venezuela pós-2007 com empresas 'ocupadas') registraram quedas acentuadas de produtividade e investimento.")

add("Rui Costa Pimenta (PCO)", "Economia e Estatizações", "Item 04 > Cancelamento de todas as privatizações e nacionalização sem indenização",
    "Cancelar todas as privatizações já realizadas (Eletrobras, Vale, bancos, telefonia) e nacionalizar/estatizar sem indenização todas as reservas minerais e refinarias entregues a capital estrangeiro.",
    "🔴",
    "A desapropriação no direito brasileiro exige 'justa e prévia indenização em dinheiro' (art. 5º, XXIV, CF), com exceção estrita apenas para a reforma agrária de imóveis que descumprem a função social (art. 184, indenização em títulos) e para confisco de glebas com culturas ilícitas (art. 243). Reverter privatizações já concluídas e estatizar ativos privados 'sem indenização' fora dessas hipóteses é inconstitucional; alcançar isso exigiria não apenas lei, mas ruptura do próprio texto constitucional vigente sobre direito de propriedade.",
    "A Venezuela nacionalizou dezenas de empresas estrangeiras de petróleo, mineração e siderurgia entre 2007-2012 sem indenização prévia (ou com indenização unilateralmente fixada abaixo do valor de mercado); o resultado foram dezenas de arbitragens no CIADI/Banco Mundial contra o país — a Venezuela perdeu praticamente todos os casos de maior vulto (Exxon, ConocoPhillips, Gold Reserve, Crystallex), acumulando bilhões de dólares em indenizações determinadas por tribunais internacionais, com efeito de isolamento do país do investimento estrangeiro por mais de uma década.")

add("Rui Costa Pimenta (PCO)", "Economia e Estatizações", "Item 04 > Redução de 50% no preço dos combustíveis; fim da paridade com o dólar",
    "Reduzir imediatamente o preço dos combustíveis em 50% e acabar com a política de preços com paridade internacional (PPI).",
    "🟡",
    "Definir a política de preços da Petrobras é decisão de governança corporativa/acionária dentro da legalidade (a própria Lei das Estatais, Lei 13.303/2016, prevê que o Estado pode orientar a política da empresa respeitando seu interesse social); não há vício jurídico em abandonar a paridade internacional. Mas fixar corte de 50% por decreto, sem mecanismo de sustentação de receita, pressiona a lucratividade da estatal e pode gerar desabastecimento por desestímulo à produção/importação, repetindo o problema vivido entre 2021-2022 quando a defasagem de preços gerou prejuízo bilionário à Petrobras.",
    "A Argentina manteve por décadas controle de preços de combustíveis abaixo do valor internacional ('atraso cambiário/tarifário'), o que gerou desinvestimento crônico em Vaca Muerta e desabastecimento recorrente até a liberalização parcial pós-2023; o México, com a Pemex estatal, também amargou anos de defasagem de preços com prejuízo fiscal crescente até ajustar a política em 2017.")

add("Rui Costa Pimenta (PCO)", "Terra e Reforma Agrária", "Item 06 > Ocupação de latifúndios e armamento dos trabalhadores rurais",
    "Ocupar latifúndios para garantir terra aos trabalhadores e reconhecer 'direito de autodefesa e armamento' para trabalhadores do campo e povos indígenas.",
    "🔴",
    "A desapropriação de imóvel rural que não cumpre função social já é prevista constitucionalmente (art. 184 CF, Lei 8.629/1993), com processo administrativo e indenização em TDA — a via legal para reforma agrária já existe. 'Ocupar' terra fora desse processo é invasão de propriedade (conduta tipificada penalmente), e 'armar' civis para autodefesa fora do Estatuto do Desarmamento (Lei 10.826/2003) e da exclusividade do uso legítimo da força pelo Estado (art. 144 CF) é diretamente incompatível com o monopólio estatal da força e favorece a formação de milícias armadas paralelas.",
    "Movimentos de ocupação de terra existem em vários países (o próprio MST no Brasil desde os anos 1980), mas operam no campo da desobediência civil sujeita a repressão e judicialização, não como política de Estado oficial; nenhuma democracia constitucional adota como programa de governo o armamento de grupos civis para 'autodefesa' fundiária — a experiência mais próxima, as autodefesas mexicanas contra o narcotráfico (Michoacán, 2013), acabou em conflitos entre milícias e Estado e posterior tentativa de desarmamento forçado pelo governo federal.")

add("Rui Costa Pimenta (PCO)", "Educação", "Item 08 > Fim dos vestibulares; livre ingresso nas universidades",
    "Acabar com vestibulares e o ENEM como critério de seleção, garantindo livre ingresso nas universidades públicas.",
    "🟣",
    "Não há vício de inconstitucionalidade em mudar o critério de acesso ao ensino superior público (autonomia universitária do art. 207 CF admite outros critérios). O problema é de desenho: universidades públicas têm número de vagas fisicamente limitado (salas, docentes, laboratórios); 'livre ingresso' sem qualquer mecanismo de alocação das vagas escassas é logisticamente inviável tal como redigido — falta resposta a 'o que acontece quando mais candidatos que vagas se apresentam'.",
    "Países com acesso quase irrestrito ao ensino superior público, como a França (droit à l'inscription na maioria das licenças via Parcoursup) ou a Argentina (ingresso irrestrito nas universidades públicas), resolvem o problema com alto índice de evasão no primeiro ano ('filtro invisível' pós-matrícula) em vez de seleção prévia — ou seja, mesmo esses modelos têm um mecanismo de ajuste entre demanda e vagas, que a proposta do PCO não explicita.")

add("Rui Costa Pimenta (PCO)", "Educação", "Item 08 > Piso salarial nacional dos professores de R$8,5 mil",
    "Instituir piso salarial nacional de, no mínimo, R$8.500 para professores.",
    "🟡",
    "Fixar piso salarial nacional por categoria profissional via lei complementar já tem precedente e é constitucional (o piso do magistério já existe desde a Lei 11.738/2008, hoje bem abaixo de R$8,5 mil; o piso da enfermagem, Lei 14.434/2022, seguiu modelo semelhante e teve parte de sua vigência suspensa pelo STF por falta de fonte de custeio para municípios). O valor proposto representa salto expressivo sobre o piso vigente sem indicação de fonte de custeio para os milhares de municípios responsáveis pela maior parte da rede básica — mesmo problema de sustentabilidade fiscal que already levou o STF a modular a aplicação do piso da enfermagem.",
    "Não é incomum países fixarem piso nacional para a categoria docente (Portugal, Chile têm tabelas nacionais); a diferença está na capacidade fiscal centralizada desses países frente à fragmentação municipal brasileira, em que ~60% das matrículas de ensino fundamental estão sob redes municipais com arrecadação própria muito díspar.")

add("Rui Costa Pimenta (PCO)", "Saúde", "Item 09 > Validação imediata de diplomas médicos estrangeiros e abertura de cursos sem vestibular",
    "Validar imediatamente todos os diplomas de médicos brasileiros e estrangeiros e abrir centenas de cursos de medicina/enfermagem com livre acesso, sem vestibular.",
    "🟡",
    "Regular o exercício profissional da medicina é competência da União (art. 22, XVI, CF) e existe todo um arcabouço de validação (Revalida, resoluções do CFM/MEC) cuja finalidade é proteger a segurança do paciente. Dispensar por completo a avaliação de diplomas estrangeiros é tema legitimamente contestado: de um lado, o argumento de suprir rapidamente a carência de médicos em áreas remotas (linha adotada pelo próprio Mais Médicos em 2013, que dispensou o Revalida para médicos cubanos/estrangeiros do programa); de outro, o risco de queda de qualidade assistencial sem qualquer exame de equivalência, preocupação levantada pelo próprio CFM à época.",
    "O programa Mais Médicos original (2013) já testou uma versão mais moderada dessa ideia — trazer médicos estrangeiros (majoritariamente cubanos) sem exigir o Revalida individual, mediante supervisão — e foi bem-sucedido em ampliar cobertura em municípios carentes, mas enfrentou questionamentos sobre formação e ficou circunscrito a um programa supervisionado, não a validação irrestrita e definitiva de qualquer diploma.")

add("Rui Costa Pimenta (PCO)", "Estado e Instituições", "Item 10 > Cassação da concessão da Rede Globo e estatização dos meios de comunicação",
    "Cancelar a concessão da Rede Globo e dos demais grandes meios de comunicação 'por crimes contra o País' e estatizar as empresas sob controle dos trabalhadores.",
    "🔴",
    "A cassação de concessão de radiodifusão já existe como instituto jurídico (art. 223 CF, Código Brasileiro de Telecomunicações), mas depende de processo administrativo com contraditório, motivo específico e, em geral, aprovação do Congresso Nacional para o cancelamento — não pode ser decisão unilateral do Executivo por motivação política genérica ('crimes contra o país' sem tipificação). Revogar em bloco a concessão de todos os 'grandes meios' e estatizá-los sob controle de 'trabalhadores' viola a proibição constitucional de monopólio/oligopólio estatal de mídia e a liberdade de expressão e de imprensa (art. 5º, IX e XIV; art. 220, CF), inclusive a vedação à censura prévia.",
    "Governos que estatizaram ou cassaram concessões de grandes veículos de oposição por decisão política enfrentaram forte contestação internacional por violação à liberdade de imprensa: o Equador de Rafael Correa (Lei de Comunicação de 2013) e a Hungria de Orbán (concentração da mídia sob aliados do governo) são citados recorrentemente por organizações como Repórteres Sem Fronteiras e CIDH como casos de captura ou perseguição à imprensa crítica, com queda mensurável nos índices de liberdade de imprensa desses países no período.")

add("Rui Costa Pimenta (PCO)", "Estado e Instituições", "Item 10 > Dissolução da Polícia Militar e formação de comitês de autodefesa popular",
    "Dissolver a Polícia Militar e todo o 'aparato repressivo', substituindo por comitês de autodefesa dos trabalhadores.",
    "🔴",
    "A Polícia Militar é órgão de existência constitucionalmente prevista (art. 144, §5º e §6º, CF), integrante do sistema de segurança pública organizado pela própria Constituição; extingui-la por completo exige Emenda Constitucional, não lei ordinária. Substituí-la por 'comitês de autodefesa' populares fora da estrutura estatal contraria o monopólio estatal do uso legítimo da força, princípio estruturante de qualquer Estado de Direito, e pode configurar organização paramilitar.",
    "Propostas sérias de desmilitarização da polícia (unificar PM e Polícia Civil em corporação única de ciclo completo, como fizeram Chile, França e a maioria dos países europeus) são debate legislativo real no Brasil (PEC da desmilitarização), mas nenhuma delas prevê extinguir a função policial e substituí-la por milícias civis — o precedente histórico mais próximo de 'comitês de autodefesa' armados paralelos ao Estado são as guardas revolucionárias de regimes socialistas (Cuba, Nicarágua sandinista), associadas a repressão política e ausência de controle judicial sobre o uso da força.")

add("Rui Costa Pimenta (PCO)", "Estado e Instituições", "Item 11 > Estatização do sistema financeiro; fim da independência do Banco Central",
    "Estatizar o sistema financeiro em banco estatal único sob controle dos trabalhadores e acabar com a autonomia do Banco Central.",
    "🟡",
    "Revogar a autonomia do BC (Lei Complementar 179/2021) é possível por lei complementar — não é cláusula pétrea. Estatizar todo o sistema bancário privado, por outro lado, esbarra no direito de propriedade (art. 5º, XXII CF) se feita sem indenização (o texto não menciona indenização, o que reforça o vício); mesmo com indenização, monopolizar 100% do crédito em um banco estatal é tema de policy legitimamente contestado, com argumentos técnicos fortes contra (histórico de repressão financeira e má alocação de crédito em sistemas bancários estatizados) e a favor (redução de spread bancário, hoje um dos mais altos do mundo).",
    "Sistemas bancários majoritariamente estatizados existiram na Índia (nacionalização de 1969) e na maior parte do bloco soviético; a experiência indiana é hoje citada como caso de ineficiência alocativa e represamento de crédito ao setor privado, motivo pelo qual o país promoveu liberalização parcial a partir de 1991 — sem abandonar bancos públicos, mas reabrindo espaço à concorrência privada.")

add("Rui Costa Pimenta (PCO)", "Estado e Instituições", "Item 12 > Fim do STF; eleição de juízes e procuradores por voto popular com mandato revogável",
    "Extinguir o Supremo Tribunal Federal e eleger todos os juízes e procuradores por voto popular, com mandatos revogáveis.",
    "🔴",
    "A separação de poderes e a existência de um órgão de cúpula do Judiciário com competência de controle de constitucionalidade são cláusulas pétreas (art. 60, §4º, III, CF — 'separação dos Poderes'). Extinguir o STF e submeter toda a magistratura a eleição popular com revogação de mandato elimina a garantia de vitaliciedade (art. 95, I, CF) e a independência judicial frente a maiorias políticas conjunturais — não é reformável nem por Emenda Constitucional, exigiria ruptura constitucional.",
    "O México aprovou em 2024 (vigência a partir de 2025) a eleição por voto popular de toda a magistratura federal, incluindo a Suprema Corte — caso inédito no mundo. A reforma gerou forte controvérsia interna e externa: críticos (incluindo associações de magistrados e observadores internacionais) apontam risco à independência judicial e possível infiltração do crime organizado no processo eleitoral judicial, já documentada em candidaturas de risco identificadas na própria eleição de 2025. A Bolívia, desde 2011, elege apenas os cargos das cortes superiores (não toda a magistratura) por voto popular, com participação eleitoral historicamente baixa e desconfiança pública no modelo.")

add("Rui Costa Pimenta (PCO)", "Política Fiscal", "Item 05 > Fim do teto de gastos e da Lei de Responsabilidade Fiscal",
    "Acabar com o teto de gastos e com a Lei de Responsabilidade Fiscal (LRF).",
    "🟡",
    "O antigo teto de gastos (EC 95/2016) já foi substituído pelo novo arcabouço fiscal (LC 200/2023); revogar a LRF (LC 101/2000) é juridicamente possível por lei complementar, sem exigir PEC — não há vício jurídico em propor. É tema de disputa técnica real: defensores de regras fiscais argumentam que âncoras de gasto/dívida sustentam a credibilidade e os juros do país; críticos apontam que regras rígidas demais podem sufocar investimento público em ciclos de baixo crescimento.",
    "Países sem regra fiscal formal rígida (como o Japão, com dívida/PIB acima de 250%) sustentam essa posição com taxa de juros historicamente baixa e moeda de reserva internacional — condição que o Brasil não replica; já a experiência argentina de décadas sem âncora fiscal efetiva coincidiu com crises inflacionárias e cambiais recorrentes.")

add("Rui Costa Pimenta (PCO)", "Política Fiscal e Institucional", "Item 03/11 > Fim dos privilégios de militares/juízes e cancelamento das dívidas externa e interna",
    "Acabar com privilégios de oficiais militares e juízes, e cancelar as dívidas externa e interna do país com bancos e grandes credores.",
    "🟡",
    "Rever privilégios previdenciários de categorias específicas (regras diferenciadas de aposentadoria militar, por exemplo) é possível por lei/EC conforme a hipótese, dentro da competência do Congresso — tema já debatido em reformas anteriores. Já o calote unilateral da dívida pública (interna e externa) é uma decisão soberana que o Estado pode juridicamente tomar (não há norma constitucional que proíba o default), mas gera consequências práticas severas: perda de acesso a crédito internacional, litígios em cortes estrangeiras e anos de isolamento dos mercados de capitais.",
    "A Argentina decretou moratória da dívida externa em 2001 (maior default soberano da história até então) e levou mais de uma década para normalizar o acesso ao mercado internacional de crédito, incluindo litígios até a Suprema Corte dos EUA (caso dos 'fundos abutres'); o Equador também deu calote parcial em 2008 sob Correa, com resultado de deságio na renegociação mas custo de reputação de crédito por anos.")


add("Rui Costa Pimenta (PCO)", "Previdência", "Item 03 > Aposentadoria aos 25 anos (mulheres) e 30 anos (homens) de trabalho",
    "Instituir aposentadoria por tempo de contribuição de no máximo 25 anos para mulheres e 30 para homens, revertendo a reforma da Previdência de 2019.",
    "🔴",
    "As regras de aposentadoria hoje vigentes decorrem da EC 103/2019 — alterar drasticamente o tempo mínimo de contribuição para baixo exigiria nova Emenda Constitucional (mesmo procedimento qualificado: 3/5 dos votos, dois turnos, Câmara e Senado), não lei ordinária, e teria impacto atuarial expressivo sobre o já deficitário RGPS, sem indicação de fonte de custeio compatível no documento — o texto trata a mudança como se fosse decisão administrativa simples.",
    "Reduções tão acentuadas do tempo de contribuição (25/30 anos) destoam até de sistemas previdenciários mais generosos da OCDE; a maioria dos países europeus caminhou na direção oposta nas últimas duas décadas (aumento da idade mínima), diante do envelhecimento populacional — a França enfrentou fortes protestos em 2023 só para elevar a idade mínima de 62 para 64 anos, mostrando o tamanho do ajuste fiscal que uma redução na direção contrária implicaria no Brasil.")

add("Rui Costa Pimenta (PCO)", "Moradia", "Item 07 > Expropriação de imóveis vagos e proibição de despejos",
    "Expropriar imóveis vagos de especuladores e proibir despejos e desocupações, com plano nacional de construção de moradias populares.",
    "🟡",
    "O instrumento de combate à especulação sobre imóvel urbano não edificado, subutilizado ou não utilizado já existe no ordenamento (art. 182, §4º, CF e Estatuto da Cidade, Lei 10.257/2001): parcelamento/edificação compulsórios, IPTU progressivo no tempo e, só então, desapropriação — com pagamento em títulos da dívida pública, nunca 'sem indenização'. A proposta, ao não mencionar esse rito prévio nem indenização, sugere expropriação direta e imediata, o que fere o devido processo legal previsto no próprio instrumento constitucional que trata do tema. Já a proibição geral e permanente de despejos, inclusive em casos de inadimplência ou necessidade legítima do proprietário, colide com o direito de propriedade e pode desestimular a oferta de imóveis para locação.",
    "Moratórias de despejo foram usadas pontualmente durante a pandemia de Covid-19 em diversos países (EUA, parte da Europa) como medida emergencial temporária, não permanente; a experiência mostrou efeitos colaterais de retração da oferta de aluguel quando prolongadas além do período de emergência, tema estudado inclusive pelo Urban Institute nos EUA.")

add("Rui Costa Pimenta (PCO)", "Política Externa e Soberania", "Item 13/15 > Fim da 'ingerência imperialista' na Amazônia e apoio armado a Palestina, Irã e Rússia",
    "Rejeitar qualquer internacionalização da Amazônia e declarar apoio 'de armas na mão' às lutas da Palestina, do Irã e da Rússia contra o que chama de imperialismo.",
    "🟡",
    "A defesa da soberania sobre a Amazônia está alinhada ao texto constitucional (art. 20, II c/c art. 91, §1º, III — Amazônia Legal como área de segurança nacional) e não gera controvérsia jurídica relevante; é ponto de consenso amplo no espectro político brasileiro. Já o alinhamento explícito e unilateral a Estados em conflito armado ('de armas na mão') tensiona com os princípios constitucionais de política externa (art. 4º CF: não-intervenção, autodeterminação dos povos, solução pacífica dos controvérsias, repúdio ao terrorismo) — é possível defender laços diplomáticos e solidariedade política com esses países (matéria de escolha soberana de governo), mas apoio armado declarado extrapola a moldura de não-intervenção que a própria Constituição adota como princípio.",
    "Não há paralelo de política externa formal de nenhuma democracia constitucional que declare apoio armado unilateral a conflitos de terceiros países fora de tratados de defesa mútua formalizados (como a OTAN ou pactos bilaterais); mesmo países com histórico de solidariedade internacionalista de esquerda, como Cuba (apoio a movimentos africanos nos anos 1970-80) fizeram isso via acordo de cooperação militar formal, não como plataforma eleitoral de política externa unilateral.")

add("Rui Costa Pimenta (PCO)", "Estado e Instituições", "Item 12 > Cancelamento da Lei Ficha Limpa e da cláusula de barreira",
    "Cancelar a Lei da Ficha Limpa (LC 135/2010) e a cláusula de barreira, sob o argumento de que são 'leis restritivas'.",
    "🟡",
    "Revogar a LC 135/2010 e a cláusula de desempenho (EC 97/2017) é juridicamente possível pelo mesmo processo legislativo que as criou. É tema legitimamente contestado: de um lado, argumento de que a Ficha Limpa impede a candidatura de condenados em segunda instância por colegiado antes do trânsito em julgado, tensionando com a presunção de inocência; de outro, argumento consolidado de que a inelegibilidade por decisão colegiada é instrumento legítimo de moralidade eleitoral, validado pelo STF (ADCs 29 e 30, 2012) como compatível com a Constituição.",
    "A maioria das democracias ocidentais tem alguma forma de inelegibilidade por condenação criminal ou administrativa, embora os critérios de trânsito em julgado variem; a Ficha Limpa brasileira, ao aceitar condenação por órgão colegiado (não exigindo esgotamento de todos os recursos), é mais rigorosa que boa parte dos sistemas europeus, o que resulta em debate doméstico recorrente sobre o tema, mas sem que isso configure incompatibilidade com padrões internacionais de integridade eleitoral.")


# ===================== CANDIDATO 12: Clariana Barão (DC) =====================
add("Clariana Barão (DC)", "Nota Metodológica", "Introdução > Plano sem metas numéricas definidas",
    "O documento se apresenta como 'versão estruturada para desenvolvimento programático', com metas numéricas finais a serem calibradas posteriormente com diagnóstico oficial, base fiscal e avaliação jurídica.",
    "🟡",
    "Não há vício jurídico algum — o formato de plano de governo por eixos com indicadores sugeridos, sem metas fechadas, é escolha legítima de redação. Mas é uma característica que atravessa e condiciona a leitura de todo o restante do documento: virtualmente nenhuma das quase 30 subseções que seguem contém instrumento legal específico, valor, prazo ou fonte de custeio — o plano se posiciona deliberadamente no nível de 'objetivos e indicadores', não de política pública desenhada. Por isso, a classificação 🟡 (legal, mas com vaguidão) se repete de forma quase idêntica nas linhas seguintes, refletindo o próprio formato escolhido pela candidata, não uma falha pontual de redação.",
    "Manifestos-quadro orientados a indicadores (sem metas fechadas) existem em plataformas eleitorais de vários países como estágio inicial de campanha, mas normalmente evoluem para versões com metas antes do primeiro turno; o Wahl-O-Mat alemão e o smartvote suíço, referências do próprio compasso eleitoral deste projeto, dependem de posições specíficas dos candidatos para funcionar — um documento majoritariamente principiológico como este é o que gera mais 'sem posição' (sem_posicao) ao ser convertido em teses de bússola eleitoral.")

add("Clariana Barão (DC)", "Mulheres e Crianças", "1.1 > Rede nacional de proteção e resposta à violência contra a mulher",
    "Criar rede nacional integrada entre saúde, assistência, segurança e justiça para atendimento a mulheres em situação de violência, com protocolos de risco e acompanhamento de reincidência.",
    "🟡",
    "Integração de políticas de proteção à mulher já tem base legal na Lei Maria da Penha (Lei 11.340/2006) e na Lei do Feminicídio (Lei 13.104/2015); criar uma 'rede nacional' de coordenação entre entes federativos é medida de articulação federativa que exige acordo com estados e municípios (que respondem pela execução de segurança e assistência), não apenas ato federal — o documento não detalha o desenho institucional dessa coordenação nem fonte de custeio, mantendo-se no nível de objetivo geral.",
    "Sistemas integrados de resposta à violência doméstica com corredor único entre polícia, saúde e justiça existem na Espanha (Sistema VioGén, criado em 2007, com avaliação de risco padronizada nacionalmente) e são citados como referência internacional de redução de reincidência — modelo próximo do que a proposta sugere, mas que na Espanha levou anos de implementação com investimento contínuo em tecnologia e capacitação policial.")

add("Clariana Barão (DC)", "Mulheres e Crianças", "1.3 > Autonomia econômica das mulheres",
    "Promover qualificação profissional, acesso a crédito responsável e rede de cuidado para ampliar a participação das mulheres no mercado de trabalho.",
    "🟡",
    "Medida dentro da competência do Executivo federal (linhas de crédito, PRONATEC/qualificação, expansão de creches em parceria com municípios), sem vício jurídico. Fica em nível de diretriz: não especifica volume de recursos, público-alvo prioritário nem articulação com a rede de creches (tratada separadamente no eixo 1.2), tema historicamente citado como principal gargalo à participação econômica feminina no Brasil.",
    "Programas de microcrédito orientado a mulheres empreendedoras (Grameen Bank, Bangladesh, desde os anos 1970) são referência internacional consolidada de política de autonomia econômica feminina com evidência de impacto, embora a literatura mais recente aponte resultados mistos quando o crédito não vem acompanhado de rede de cuidado infantil — exatamente a combinação que a proposta sugere, mas sem detalhar a articulação entre as duas frentes.")

add("Clariana Barão (DC)", "Mulheres e Crianças", "1.4 > Ambiente digital seguro e busca ativa de crianças fora da escola",
    "Prevenir abuso e exploração infantil, promover ambiente digital seguro e realizar busca ativa de crianças fora da escola.",
    "🟢",
    "Alinhado a obrigações já existentes no ECA (Lei 8.069/1990) e à recente Lei 15.211/2025 (regras de uso de celular em escolas) e ao debate legislativo sobre segurança digital infantil (ex.: PL 2628/2022, 'ECA Digital'); busca ativa escolar já é política pública consolidada (Busca Ativa Escolar, parceria UNICEF/Undime). Não há vício jurídico e o eixo está bem ancorado em instrumentos legais e institucionais já existentes, ainda que sem detalhamento de execução.",
    "A regulação de segurança digital infantil tem avançado internacionalmente: o Reino Unido aprovou o Online Safety Act (2023), impondo deveres de proteção a plataformas digitais quanto a menores, e a Austrália aprovou em 2024 lei restringindo acesso de menores de 16 anos a redes sociais — ambos citados como parâmetros comparativos ao debate brasileiro sobre regulação de plataformas para proteção infantil.")

add("Clariana Barão (DC)", "Economia", "2.1 > Ambiente de negócios simples e previsível",
    "Simplificar regulação, digitalizar e agilizar abertura de empresas, com segurança jurídica e avaliação de normas.",
    "🟡",
    "Medida de desburocratização já em curso via Redesim e a Lei da Liberdade Econômica (Lei 13.874/2019); não há vício jurídico, mas o eixo não indica quais normas específicas seriam revisadas nem prazos — repete o objetivo genérico de 'ambiente de negócios' sem propor instrumento novo além do que já existe.",
    "O indicador internacional mais citado nesse tema — o extinto 'Doing Business' do Banco Mundial — colocava o Brasil historicamente mal rankeado em tempo de abertura de empresa frente a países como Nova Zelândia e Singapura, que praticamente zeraram a burocracia de abertura via balcão único digital; a Redesim brasileira, criada em 2013, busca replicar esse modelo de balcão único, mas segue com implementação desigual entre municípios.")

add("Clariana Barão (DC)", "Economia", "2.3 > Concessões, PPPs e planejamento de infraestrutura de longo prazo",
    "Ampliar concessões e PPPs em rodovias, ferrovias, hidrovias, portos e cabotagem, com manutenção baseada em desempenho.",
    "🟢",
    "Instrumento já consolidado no ordenamento (Lei de Concessões 8.987/1995, Lei de PPP 11.079/2004, Lei do Marco Regulatório do Saneamento e portuário/ferroviário correlatos); manutenção rodoviária por desempenho já é modelo usado em concessões federais (ANTT). Proposta de continuidade de política já testada, sem vício jurídico.",
    "Concessões rodoviárias com pagamento por desempenho ('performance-based contracts') são modelo consolidado desde os anos 1990 no Chile e replicado por diversos países em desenvolvimento com apoio do Banco Mundial, considerado boa prática por reduzir custo de manutenção frente ao modelo tradicional por preço unitário de obra.")

add("Clariana Barão (DC)", "Economia", "2.5 > Responsabilidade fiscal com foco em resultado",
    "Revisar gastos e subsídios, com planejamento plurianual orientado a metas e avaliação de impacto de benefícios fiscais.",
    "🟡",
    "Está em linha com o novo arcabouço fiscal (LC 200/2023) e com a Lei de Diretrizes Orçamentárias; não há vício jurídico. Fica em nível de diretriz genérica ('revisar gastos e subsídios') sem indicar quais subsídios seriam revistos — tema sensível porque a maior parte dos gastos tributários (subsídios fiscais) beneficia setores organizados com forte capacidade de veto político (agronegócio, Zona Franca de Manaus, setor automotivo), então o resultado prático depende inteiramente de detalhamento ausente no documento.",
    "Revisões amplas de gastos tributários ('tax expenditure reviews') são prática recomendada pelo FMI e OCDE e foram implementadas com sucesso parcial no Chile e na Colômbia nos últimos 15 anos, mas em ambos os casos o processo revelou forte resistência de setores beneficiados, resultando em cortes bem menores do que os originalmente propostos.")

add("Clariana Barão (DC)", "Educação", "3.2 > Alfabetização na idade certa e recomposição de aprendizagem",
    "Garantir alfabetização na idade adequada, recompor aprendizagens perdidas e avaliar frequentemente com intervenção pedagógica.",
    "🟢",
    "Alinhado à Política Nacional de Alfabetização (Decreto 9.765/2019) e ao Compromisso Nacional Criança Alfabetizada, já em vigor; não há vício jurídico e a proposta segue diretriz técnica consolidada, com respaldo em evidência (métodos estruturados de alfabetização, avaliação formativa contínua).",
    "O 'método da ciência da leitura' (science of reading), que embasa políticas de alfabetização por método fônico estruturado com avaliação frequente, foi amplamente adotado nos EUA (mais de 30 estados desde 2019) e é o mesmo racional por trás do Programa Ceará, hoje referência nacional brasileira nesse tema.")

add("Clariana Barão (DC)", "Educação", "3.4 > Tecnologia e inteligência artificial na escola com uso responsável",
    "Incorporar tecnologia e IA de forma responsável, com foco em pensamento crítico, ciência e competências digitais.",
    "🟡",
    "Não há vício jurídico; a Lei Geral de Proteção de Dados (Lei 13.709/2018) já impõe limites ao tratamento de dados de menores em plataformas educacionais que usem IA, e a proposta se declara alinhada a isso ('uso responsável'). O ponto de vaguidão é não especificar salvaguardas concretas (auditoria de vieses, transparência algorítmica, proteção de dados de crianças) além da menção genérica.",
    "A UNESCO publicou em 2023 diretrizes específicas sobre uso de IA generativa na educação, recomendando idade mínima de uso, supervisão docente e avaliação de impacto antes da adoção em larga escala — parâmetro que documentos de plano de governo raramente incorporam com esse nível de detalhe, incluindo este.")

add("Clariana Barão (DC)", "Segurança Pública", "4.1 > Fronteiras inteligentes com sensores, radares e drones",
    "Monitorar fronteiras com sensores, radares, drones e análise de imagens 'dentro do marco legal', em centros integrados de comando.",
    "🟢",
    "A ressalva expressa 'dentro do marco legal' e a exigência de centros integrados de compartilhamento de dados é redação juridicamente cautelosa, compatível com a LGPD e com a jurisprudência do STF sobre uso de reconhecimento facial e vigilância (que exige base legal específica, finalidade determinada e avaliação de impacto). Sem vício jurídico aparente.",
    "Sistemas de vigilância de fronteira com sensores e drones integrados a centros de comando são usados pela Frontex na União Europeia (sistema EUROSUR) e pelos EUA na fronteira sul; a experiência europeia mostra ganhos de detecção mas também questionamentos de organismos de direitos humanos sobre uso de vigilância biométrica em fronteiras, tema que a candidata acena reconhecer ao mencionar 'marco legal'.")

add("Clariana Barão (DC)", "Segurança Pública", "4.3 > Sufocamento financeiro das facções",
    "Usar inteligência financeira e patrimonial para rastrear lavagem de dinheiro e recuperar ativos de organizações criminosas, com devido processo.",
    "🟢",
    "Alinhado à Lei de Lavagem de Dinheiro (Lei 9.613/1998) e à atuação do COAF; a menção expressa a 'devido processo' na recuperação de ativos evita o vício de confisco sem base legal presente em propostas de outros candidatos sobre o mesmo tema. Linha de política já em curso e juridicamente sólida.",
    "O modelo de 'seguir o dinheiro' (asset forfeiture com devido processo) para desarticular organizações criminosas tem como referência a Itália no combate à máfia desde os anos 1980 (Lei Rognoni-La Torre, 1982, que criou o confisco de bens de origem mafiosa mediante processo judicial), citado internacionalmente como caso de sucesso relativo quando combinado a garantias processuais.")

add("Clariana Barão (DC)", "Segurança Pública", "4.5 > Sistema prisional com separação de lideranças criminosas 'conforme a lei'",
    "Separar e gerir lideranças de facções nas prisões, com inteligência penitenciária e controle de comunicações ilícitas, respeitando a legislação.",
    "🟢",
    "A ressalva 'conforme a lei' evita o vício presente em propostas de outros candidatos que preveem regimes de isolamento sem fundamento legal expresso; separação de lideranças criminosas já é prática prevista na Lei de Execução Penal (regime disciplinar diferenciado, art. 52, Lei 7.210/1984) e amplamente aplicada em presídios federais de segurança máxima.",
    "O modelo de isolamento de lideranças criminosas mediante processo legal e revisão periódica é próximo ao 'supermax' dos EUA (ex.: ADX Florence) e ao regime diferenciado italiano do art. 41-bis (aplicado a chefes da máfia) — ambos operam sob controle judicial, diferente de modelos sem due process como o CECOT salvadorenho, citado por outros candidatos deste levantamento.")

add("Clariana Barão (DC)", "Saúde", "5.3 > Incorporação de novas terapias ao SUS com avaliação científica",
    "Criar via transparente de avaliação de novas tecnologias em saúde, incorporando ao SUS com base em segurança, eficácia e custo-efetividade — sem presumir incorporação de substância específica (nota sobre peptídeos).",
    "🟢",
    "Reproduz exatamente o rito já previsto na Lei 12.401/2011 (incorporação de tecnologias no SUS via CONITEC), com critérios de eficácia, segurança e custo-efetividade. A nota explícita recusando presumir a incorporação de 'peptídeos' (referência a substâncias como semaglutida/tirzepatida, tema popular no debate público de saúde) sem passar por avaliação regulatória é postura tecnicamente cautelosa, evitando o populismo terapêutico presente em promessas de outros candidatos.",
    "O modelo de avaliação de tecnologia em saúde (HTA — Health Technology Assessment) usado como base pela CONITEC segue diretamente o modelo do NICE britânico (National Institute for Health and Care Excellence), referência internacional de avaliação custo-efetividade para incorporação de novos medicamentos em sistemas públicos de saúde.")

add("Clariana Barão (DC)", "Estado e Gestão Pública", "6.1 > Governo digital: pedir dados do cidadão uma única vez",
    "Integrar identidade e serviços digitais, com princípio de 'pedir dados uma única vez' e atendimento multicanal para quem está offline.",
    "🟢",
    "Alinhado à Lei do Governo Digital (Lei 14.129/2021), que já prevê o princípio da não-obrigatoriedade de repetição de dados já fornecidos ao poder público. A ressalva de manter atendimento multicanal para quem está offline evita o vício de exclusão digital presente em propostas de digitalização mais radicais de outros candidatos.",
    "O 'princípio do dado único' ('once-only principle') é a base da política de governo digital da Estônia desde os anos 2000 (X-Road), replicada pela União Europeia como diretriz (Single Digital Gateway Regulation, 2018) — é hoje um padrão internacional consolidado de e-government, e a proposta está tecnicamente alinhada a ele.")

add("Clariana Barão (DC)", "Estado e Gestão Pública", "6.3 > Integridade, compras rastreáveis e dados abertos",
    "Tornar compras públicas rastreáveis, publicar dados abertos em linguagem simples e gerir riscos de fraude.",
    "🟢",
    "Alinhado à Lei de Acesso à Informação (Lei 12.527/2011) e à Nova Lei de Licitações (Lei 14.133/2021), que já preveem transparência de compras e gestão de risco em contratações públicas. Proposta de continuidade/aprofundamento de política já existente, sem vício jurídico.",
    "Portais de compras públicas totalmente rastreáveis e auditáveis (open contracting) são recomendação da Open Contracting Partnership, com casos de sucesso documentados na Ucrânia (sistema ProZorro, criado em 2016), citado internacionalmente como referência de redução de sobrepreço em licitações via transparência total do processo.")

add("Clariana Barão (DC)", "Estado e Gestão Pública", "6.5 > Federalismo de resultados com transferências condicionadas a indicadores",
    "Firmar pactos com estados e municípios, condicionando transferências a indicadores 'quando juridicamente cabível'.",
    "🟡",
    "A ressalva 'quando juridicamente cabível' já reconhece a limitação central do instrumento: grande parte das transferências constitucionais obrigatórias (FPE, FPM, SUS, FUNDEB) tem partilha vinculada pela própria Constituição e não pode ser condicionada a desempenho por ato infraconstitucional — o campo de manobra real para 'transferências por resultado' fica restrito a programas voluntários/convênios, não ao grosso do federalismo fiscal brasileiro. Reconhecer essa limitação no texto é positivo, mas o eixo não detalha quais transferências específicas seriam afetadas.",
    "Transferências condicionadas a indicadores de desempenho ('performance-based fiscal transfers') são usadas para o repasse de recursos da saúde na Colômbia e para o financiamento da educação básica na experiência do próprio Brasil (índice de qualidade do FUNDEB desde 2007), mas sempre dentro de parcela vinculada específica, nunca substituindo o piso constitucional de partilha automática entre entes.")


# ===================================================================
# BLOCO NOVO — Samara Martins / Leonardo Péricles (UP) — Programa
# longo "PROGRAMA DA UNIDADE POPULAR PELO SOCIALISMO"
# (80_SamaraMartins1_80.pdf), mesclado ao flyer curto já catalogado.
# Localização usa prefixo "Programa longo > Pág. N" para diferenciar
# das 28 linhas já existentes (prefixo "Item N >", vindas do flyer).
# ===================================================================

add("Samara Martins / Leonardo Péricles (UP)", "Trabalho e Emprego",
    "Programa longo > Pág. 10-11 > Garantia de emprego e trabalho obrigatórios",
    "Instituir garantia de emprego e trabalho obrigatórios para todas as pessoas adultas capazes de trabalhar, com proibição do trabalho infantil.",
    "🔴",
    "A proibição do trabalho infantil já está na CF (art. 7º, XXXIII) e é consenso jurídico. O problema está na outra metade da proposta: tornar o trabalho 'obrigatório' para todo adulto capaz colide com a proibição de trabalho forçado ou obrigatório prevista na Convenção 29 da OIT (ratificada pelo Brasil em 1957) e no art. 5º, caput, da CF (liberdade em sentido amplo, da qual decorre a liberdade de não trabalhar). Ainda que a intenção declarada seja garantir emprego (um direito), o texto usa a palavra 'obrigatórios' para o trabalho em si, o que juridicamente aproxima a proposta, na literalidade, de trabalho compulsório — typo ou não, o documento não esclarece punição para quem não trabalhar, mas a redação, tal como está, é incompatível com o ordenamento sem uma reformulação profunda.",
    "Regimes que tornaram o trabalho formalmente obrigatório para adultos aptos (com sanções para o 'parasitismo social') existiram na URSS (art. 12 da Constituição soviética de 1936) e em Cuba; a OIT classifica esse tipo de dispositivo como trabalho forçado quando acompanhado de sanção penal ao não-trabalho, distinto de políticas de pleno emprego via garantia de posto de trabalho (como o Job Guarantee proposto por economistas pós-keynesianos nos EUA), que garantem o direito ao emprego sem tornar o trabalho compulsório.")

add("Samara Martins / Leonardo Péricles (UP)", "Trabalho e Emprego",
    "Programa longo > Pág. 11 > Regime de 30h/escala 4x3 e trabalho por aplicativo",
    "Reduzir a jornada para 30 horas semanais (escala 4x3 ou turnos de 6h), regulamentar o trabalho em plataformas com remuneração mínima e proibir propriedade estrangeira sobre aplicativos como Uber e 99.",
    "🟡",
    "A redução de jornada é matéria de lei ordinária/CLT, sem vício jurídico (o próprio documento é inconsistente internamente: o texto corrido defende 36h, mas o bullet de proposta fala em 30h — vaguidão sobre qual é de fato a meta). A regulamentação de trabalho por app é pauta já em debate no Congresso (PL 12/2024) e não fere direitos. Já a proibição de propriedade estrangeira sobre plataformas de aplicativo esbarra no art. 172 da CF, que permite ao legislador regular o capital estrangeiro mas não veda genericamente sua atuação em setores não estratégicos — vedar por completo empresas estrangeiras de operar apps de transporte é medida de constitucionalidade discutível e sem precedente nesse setor específico.",
    "A regulamentação de trabalho de plataforma com piso mínimo por hora foi implementada na Califórnia (Prop 22, com ajustes posteriores) e na União Europeia (Diretiva 2024/2831), sem banir empresas estrangeiras — a experiência internacional trata a nacionalidade do capital como irrelevante, focando na relação de trabalho em si.")

add("Samara Martins / Leonardo Péricles (UP)", "Reforma Institucional",
    "Programa longo > Pág. 13 > Fim dos altos salários e supersalários",
    "Extinguir altos salários e privilégios de altos executivos do Estado, juízes, parlamentares e generais, eliminando penduricalhos, verbas indenizatórias e emendas secretas.",
    "🟢",
    "Medida alinhada ao teto constitucional (art. 37, XI, CF) e à própria jurisprudência do STF, que já reconhece a ilegalidade de 'supersalários' e penduricalhos que extrapolam o subsídio de ministro do STF (Tema 1224 do STF, sobre limitação de parcelas indenizatórias). Emendas parlamentares secretas foram declaradas inconstitucionais pelo STF na ADPF 854 (2022). A proposta, portanto, reforça controle já reconhecido como devido, sem inovação que exija emenda constitucional.",
    "Tetos remuneratórios rígidos para o funcionalismo público, incluindo o Judiciário, existem em diversos países (ex.: Reino Unido, onde o salário de juízes é público e revisado por órgão independente), mas o combate a supersalários via 'penduricalhos' invisíveis ao teto é um problema identificado especificamente no Brasil por relatórios do CNJ, sem paralelo direto de mesma escala em democracias comparáveis.")

add("Samara Martins / Leonardo Péricles (UP)", "Finanças Públicas",
    "Programa longo > Pág. 16-17 > Reforma do ICMS/IVA e imposto sobre herança",
    "Reduzir a alíquota do ICMS/IVA para todos os produtos e isentar itens de higiene, medicamentos e roupas; instituir imposto progressivo sobre grandes fortunas, lucros, dividendos e heranças de bilionários.",
    "🟡",
    "Tributação progressiva sobre herança já existe no Brasil via ITCMD estadual (art. 155, I, CF), e a CF permite lei complementar para imposto sobre grandes fortunas (art. 153, VII) — nunca regulamentado. Não há vício jurídico em tornar essas alíquotas mais progressivas. O ponto de vaguidão é técnico: a Reforma Tributária (EC 132/2023) já está em implementação com sistema de cesta básica nacional (alíquota zero) definido em lei complementar própria (LC 214/2025); a proposta não esclarece se pretende revisar essa lei já promulgada ou se ignora sua existência, e não indica a fonte de compensação de receita para a redução geral de alíquotas.",
    "Impostos sobre grandes fortunas com desenho técnico consolidado existem na Espanha (Impuesto sobre el Patrimonio) e na França até 2017 (ISF, substituído por imposto apenas sobre patrimônio imobiliário após fuga de capitais); a experiência francesa é citada com frequência como alerta sobre elisão fiscal e fuga de capital quando a alíquota é alta e não há coordenação internacional — tema que o documento não aborda.")

add("Samara Martins / Leonardo Péricles (UP)", "Finanças Públicas",
    "Programa longo > Pág. 17-18 > Fim da autonomia do Banco Central",
    "Nacionalizar/fundir o sistema bancário sob controle estatal e extinguir a autonomia do Banco Central, submetendo a política monetária e cambial aos interesses do desenvolvimento social.",
    "🔴",
    "A autonomia do Banco Central foi instituída pela Lei Complementar 179/2021, então é matéria de lei complementar, revogável por outra lei complementar — não há vício de inconstitucionalidade em revertê-la (diferente de estatizar bancos privados, que exigiria desapropriação com indenização prévia e justa, art. 5º, XXIV, CF, ou confisco, vedado fora das hipóteses do art. 243 CF). O ponto crítico é a nacionalização compulsória de todo o sistema bancário privado: sem indicação de mecanismo indenizatório, a medida, tal como descrita ('fusão do sistema bancário sob controle do Estado'), viola o direito de propriedade e a garantia de indenização prévia, exigindo desenho legal detalhado inexistente no documento.",
    "A perda de independência do banco central esteve associada a episódios de hiperinflação na Argentina (financiamento do déficit via emissão monetária, décadas de 1980-1990) e na Venezuela (BCV subordinado ao Executivo desde 2000s); em sentido oposto, a autonomia formal do banco central é hoje padrão em economias desenvolvidas (Fed, BCE) exatamente para evitar esse tipo de captura política da política monetária — a literatura econômica majoritária associa autonomia do BC a menor inflação de longo prazo, ainda que a discussão sobre seus efeitos distributivos seja legítima e contestada.")

add("Samara Martins / Leonardo Péricles (UP)", "Saúde",
    "Programa longo > Pág. 20 > SUS 100% estatal, fim das OS",
    "Encerrar a gestão hospitalar por Organizações Sociais (OSs), fundações privadas e cooperativas, tornando toda a rede do SUS de gestão direta e pública.",
    "🟡",
    "Constitucionalmente possível: o STF já validou o modelo de OS na saúde (ADI 1923/2015), mas essa mesma decisão confirma que também é lícito o modelo de gestão direta, cabendo a escolha ao gestor público — não há vício jurídico em optar por extinguir as OS. O ponto de vaguidão é o custo de transição: substituir milhares de contratos de gestão por concursos públicos e estrutura direta em curto prazo tem impacto orçamentário e de pessoal não dimensionado no documento (o modelo de OS foi adotado, entre outros motivos, para contornar limites da Lei de Responsabilidade Fiscal sobre despesa com pessoal).",
    "O Reino Unido opera seu sistema público de saúde (NHS) majoritariamente com gestão direta estatal, enquanto países como a Alemanha combinam financiamento público com prestadores privados e sem fins lucrativos regulados — a literatura de saúde pública não aponta um modelo único superior; a eficácia depende mais do financiamento adequado e da regulação do que da natureza jurídica do prestador.")

add("Samara Martins / Leonardo Péricles (UP)", "Educação",
    "Programa longo > Pág. 22 > Revogação do Novo Ensino Médio",
    "Revogar o Novo Ensino Médio e as reformas curriculares empresariais, restaurando matriz curricular humanística, científica e crítica.",
    "🟡",
    "Medida de competência do Congresso via lei ordinária (a Lei 13.415/2017 alterou a LDB), sem vício jurídico em revogá-la ou substituí-la. O documento não detalha o que substituiria o atual modelo de itinerários formativos além da retomada genérica de currículo 'humanístico e crítico' — o Novo Ensino Médio já vem sendo objeto de revisão pelo próprio MEC desde 2023 (Lei 14.945/2024, que reduziu a carga de itinerários e ampliou a base comum), então a proposta chega parcialmente defasada em relação ao debate legislativo já em curso.",
    "Reformas curriculares do ensino médio com forte oposição de educadores por 'esvaziamento' de disciplinas tradicionais também ocorreram no Chile (reforma de 1998) e depois foram parcialmente revertidas; o debate sobre flexibilização curricular vs. currículo comum robusto é internacional e não tem consenso técnico definitivo.")

add("Samara Martins / Leonardo Péricles (UP)", "Educação",
    "Programa longo > Pág. 22-23 > Estatização progressiva do ensino privado e anistia do FIES",
    "Suspender repasses públicos ao ensino privado, estatizar progressivamente grandes conglomerados educacionais, federalizar universidades endividadas e anistiar dívidas do FIES.",
    "🔴",
    "A suspensão de repasses (Prouni, isenções fiscais) é decisão de política pública sem vício jurídico. Já a 'estatização progressiva dos grandes conglomerados educacionais' de capital privado, sem menção a processo de desapropriação com indenização prévia e justa (art. 5º, XXIV, CF), incorre no mesmo problema da nacionalização bancária: confisco de patrimônio privado fora das hipóteses constitucionais (art. 243 CF, restrito a culturas ilegais de psicotrópicos e trabalho escravo) exige emenda constitucional ou desenho indenizatório detalhado, ausente no texto. A anistia de dívidas do FIES é possível via lei, mas tem custo fiscal direto sobre o Tesouro (o FIES é financiado com recursos públicos) não dimensionado.",
    "A Venezuela estatizou universidades e editoras privadas na década de 2000 sem indenização adequada, gerando dezenas de arbitragens internacionais por expropriação; já a absorção pública de instituições de ensino superior privadas em dificuldade financeira, com processo negociado e indenizatório, ocorreu de forma pontual em Portugal e na Grécia durante crises financeiras, mas sempre mediante compra ou insolvência regular, não confisco direto.")

add("Samara Martins / Leonardo Péricles (UP)", "Direitos",
    "Programa longo > Pág. 27 > Criminalização da misoginia",
    "Criminalizar a misoginia como parte do enfrentamento à violência machista, além de expandir Delegacias da Mulher, casas-abrigo e suporte jurídico.",
    "🟡",
    "A expansão de delegacias, casas-abrigo e suporte é execução orçamentária da Lei Maria da Penha (Lei 11.340/2006), sem vício jurídico. Já 'criminalizar a misoginia' como tipo penal autônomo é juridicamente problemático em sua vaguidão: o Direito Penal exige tipicidade estrita (art. 5º, XXXIX, CF — não há crime sem lei anterior que o defina) e 'misoginia' é uma atitude ou opinião, não uma conduta objetivamente descritível; criminalizar convicções ou discursos genéricos (sem vinculação a um ato concreto de violência, ameaça ou discriminação, já tipificados) esbarra na liberdade de expressão (art. 5º, IV e IX, CF). O Brasil já tipifica injúria de gênero (Lei 14.245/2021) e feminicídio (Lei 13.104/2015) como qualificadora — a proposta não deixa claro se seria um tipo penal novo ou reforço de tipos já existentes.",
    "Nenhuma democracia consolidada criminaliza 'misoginia' como atitude em si; o que existe são tipos penais para condutas específicas motivadas por misoginia (crimes de ódio de gênero, como no Reino Unido, que desde 2021 passou a tratar motivação misógina como agravante em certos crimes, não como crime autônomo) — modelo de agravante, não de tipo penal próprio, evita o problema de tipicidade vaga.")

add("Samara Martins / Leonardo Péricles (UP)", "Direitos",
    "Programa longo > Pág. 27-28 > Rede pública de cuidados",
    "Universalizar creches e pré-escolas em tempo integral, lavanderias comunitárias e restaurantes populares para redistribuir o trabalho de cuidado não remunerado.",
    "🟢",
    "Compatível com a CF (art. 208, IV, educação infantil como dever do Estado) e com a chamada 'economia do cuidado', tema já presente em políticas públicas brasileiras (Política Nacional de Cuidados, em debate desde 2023). Não há vício jurídico; o desafio é orçamentário e de escala (universalizar creches em tempo integral tem custo per capita elevado), não mencionado no documento, mas isso não descaracteriza a proposta como legalmente viável.",
    "Sistemas nacionais de cuidado com creches universais e gratuitas são a base do modelo nórdico (Suécia, Dinamarca), associados a maior participação feminina no mercado de trabalho; o Uruguai criou em 2015 o Sistema Nacional Integrado de Cuidados, citado como referência latino-americana mais próxima da proposta da UP, embora com cobertura ainda parcial mesmo uma década depois.")

add("Samara Martins / Leonardo Péricles (UP)", "Direitos",
    "Programa longo > Pág. 28 > Descriminalização e legalização do aborto",
    "Garantir atenção integral à saúde sexual e reprodutiva, com descriminalização e legalização do aborto, tratando a saúde da mulher como questão de saúde pública.",
    "🟡",
    "Tema legitimamente contestado, sem posição categórica cabível aqui. A favor: descriminalizar amplia acesso seguro e é apontado por entidades médicas (FEBRASGO) e pela OMS como medida de saúde pública que reduz mortalidade materna por procedimentos clandestinos, e o STF já debate o tema na ADPF 442 (ainda sem julgamento de mérito concluído), sem que exista vedação constitucional expressa ao aborto. Contra: o direito à vida (art. 5º, caput, CF) é invocado por parte da doutrina e da sociedade para proteger o nascituro desde a concepção, e mudança de tal magnitude — hoje tratada via Código Penal de 1940 com exceções (estupro, risco de vida, anencefalia por decisão do STF na ADPF 54/2012) — envolve valores morais e religiosos legitimamente divergentes na sociedade brasileira, sendo tema de Congresso, não apenas de governo.",
    "O aborto é legal a pedido em praticamente toda a Europa Ocidental, Canadá, Argentina (Lei 27.610/2020, até a 14ª semana), Colômbia (despenalizado até 24 semanas pela Corte Constitucional em 2022) e Uruguai (2012); permanece proibido ou muito restrito no Chile (parcialmente), em El Salvador (proibição total) e nos EUA a regulação voltou a ser estadual após a reversão de Roe v. Wade pela Suprema Corte em 2022 — não há padrão internacional único, e mesmo países vizinhos da América Latina adotaram soluções distintas nos últimos anos.")

add("Samara Martins / Leonardo Péricles (UP)", "Juventude",
    "Programa longo > Pág. 30 > Contra a redução da maioridade penal",
    "Rejeitar a redução da maioridade penal e defender o fim da repressão à organização e luta da juventude.",
    "🟡",
    "Tema legitimamente contestado. A favor de manter os 18 anos (posição da proposta): o ECA (Lei 8.069/1990) já prevê medidas socioeducativas até 3 anos de internação para adolescentes infratores, e estudos do Ipea associam redução da maioridade a maior reincidência sem redução comprovada da criminalidade juvenil, além de a maioridade penal aos 18 anos ser cláusula pétrea implícita segundo entendimento consolidado do STF, que já rejeitou PECs de redução (ex.: PEC 171/1993 arquivada), por violar o art. 228 CF combinado com o rol de direitos fundamentais do art. 60, §4º, IV. Do lado favorável à redução (não adotada aqui): argumenta-se que o aumento de participação de menores de 18 anos em crimes graves organizados por facções justificaria endurecimento penal como fator dissuasório — posição de parte da sociedade e de setores políticos que impulsionam PECs recorrentes sobre o tema.",
    "A maioria dos países da OCDE mantém a maioridade penal em 18 anos, com sistemas socioeducativos diferenciados para adolescentes (ex.: Alemanha, com Direito Penal Juvenil até 21 anos em casos específicos); países como o Reino Unido têm idade de responsabilidade penal mais baixa (10 anos), mas com procedimentos e sanções distintos dos adultos — o debate sobre reduzir a maioridade para regime adulto pleno, como no Brasil, não tem paralelo direto na experiência de democracias comparáveis.")

add("Samara Martins / Leonardo Péricles (UP)", "Combate à Corrupção",
    "Programa longo > Pág. 31-32 > Reparação histórica e cotas raciais ampliadas",
    "Estabelecer políticas de reparação histórica e cultural (substituição de nomes de ruas/monumentos ligados a escravistas) e ampliar vagas reservadas à população negra no setor público.",
    "🟢",
    "Compatível com a CF: cotas raciais no serviço público já foram declaradas constitucionais pelo STF (ADC 41/2017), e políticas de reparação simbólica (nomenclatura de logradouros) são competência municipal/estadual sem vício jurídico. Ampliar percentuais além dos atuais (Lei 12.990/2014, 20% em concursos federais) é decisão de política pública dentro da margem de conformação do legislador, já validada pela jurisprudência.",
    "Políticas de reparação simbólica via remoção de monumentos ligados à escravidão ocorreram nos EUA (remoção de estátuas confederadas após 2015-2020) e na África do Sul pós-apartheid; cotas raciais em concursos públicos têm paralelo direto na 'affirmative action' histórica dos EUA (hoje restrita após decisão da Suprema Corte em 2023 sobre admissão universitária, mas ainda vigente para contratação pública federal em bases mais limitadas) e no sistema de reservas na Índia (Constituição indiana, arts. 15 e 16), este último com décadas de aplicação e debate sobre seus efeitos.")

add("Samara Martins / Leonardo Péricles (UP)", "Direitos",
    "Programa longo > Pág. 33-34 > Casas de acolhimento e educação livre de LGBTfobia",
    "Criar casas de acolhimento para jovens LGBTI+ expulsos de casa e garantir educação pública livre de LGBTfobia, com formação de professores e protocolos de prevenção.",
    "🟡",
    "Sem vício jurídico quanto às casas de acolhimento (medida de assistência social, art. 203 CF). Já 'educação livre de LGBTfobia' com formação obrigatória de professores é tema legitimamente contestado no debate público brasileiro: a favor, alinha-se ao combate à discriminação (art. 3º, IV, CF) e ao dever do Estado de proteger crianças e adolescentes contra toda forma de discriminação (art. 227, CF, e ECA); contra, setores religiosos e conservadores argumentam que currículos sobre orientação sexual/identidade de gênero conflitam com a autoridade parental sobre a educação moral dos filhos (art. 229 CF) — o STF já decidiu que municípios não podem proibir por lei a discussão de gênero nas escolas (RE 888.815, repercussão geral, 2020, mas ainda sem trânsito em julgado definitivo sobre o mérito), então o tema segue em disputa institucional.",
    "Currículos escolares inclusivos sobre diversidade sexual e de gênero são política de Estado em países como Canadá, Reino Unido e diversos países da União Europeia; por outro lado, leis que restringem esse conteúdo nas escolas foram aprovadas em estados dos EUA (ex.: Flórida, 'Parental Rights in Education Act', 2022) e na Hungria (2021, proibição de conteúdo LGBTQ+ para menores) — o tema é um dos mais polarizados internacionalmente na política educacional contemporânea.")

add("Samara Martins / Leonardo Péricles (UP)", "Direitos",
    "Programa longo > Pág. 34 > BPC e cotas de trabalho para PCD",
    "Ampliar o critério de renda de acesso ao Benefício de Prestação Continuada (BPC) e fortalecer as cotas de trabalho para pessoas com deficiência.",
    "🟡",
    "As cotas de emprego para PCD já existem (Lei 8.213/1991, art. 93) e ampliar fiscalização é legal. A mudança do critério de renda do BPC (hoje 1/4 do salário mínimo per capita pela LOAS, Lei 8.742/1993) é possível via lei ordinária, sem vício jurídico — mas tem impacto direto e não dimensionado sobre a Previdência/Assistência Social, cujo financiamento já é tema de disputa orçamentária recorrente no Congresso (o próprio critério de 1/4 do salário mínimo já foi objeto de ações no STF por ser considerado defasado, RE 567.985).",
    "Critérios de renda para benefícios assistenciais a pessoas com deficiência variam amplamente: países europeus com Estado de bem-estar social mais amplo (Alemanha, França) usam critérios de necessidade combinados a avaliação de capacidade laboral, sem um teto de renda familiar tão restritivo quanto o brasileiro — a literatura de proteção social aponta o critério per capita de 1/4 do salário mínimo como um dos mais restritivos entre países de renda média.")

add("Samara Martins / Leonardo Péricles (UP)", "Direitos",
    "Programa longo > Pág. 35-36 > Fim do marco temporal e autodeterminação indígena",
    "Extinguir o marco temporal e qualquer medida que restrinja o direito originário dos povos indígenas às suas terras, garantindo controle indígena sobre políticas que lhes dizem respeito.",
    "🟢",
    "Alinhado à jurisprudência do STF: o Tema 1031 (RE 1.017.365, 2023) já declarou inconstitucional a tese do marco temporal, por violar o art. 231 da CF (direito originário dos indígenas às terras que tradicionalmente ocupam, independente de ocupação em 1988). O Congresso reagiu aprovando a Lei 14.701/2023, que reintroduziu o marco temporal por lei ordinária, gerando conflito federativo entre Poderes ainda não pacificado — a proposta da UP está alinhada à posição já fixada pelo STF, e não à lei ordinária posterior, hoje objeto de ADIs em tramitação (ADI 7.582 e outras). O direito de consulta prévia, livre e informada aos povos indígenas sobre políticas que os afetam tem base na Convenção 169 da OIT, ratificada pelo Brasil (Decreto 5.051/2004).",
    "O conceito de consentimento livre, prévio e informado (FPIC) é padrão internacional consolidado pela Convenção 169 da OIT e pela Declaração da ONU sobre os Direitos dos Povos Indígenas (2007); países como Canadá (após a Declaração de Reconciliação, pós-2015) e Bolívia (Constituição de 2009) incorporaram esse padrão de forma mais ampla que o Brasil atual, ainda em disputa sobre o marco temporal.")

add("Samara Martins / Leonardo Péricles (UP)", "Reforma Institucional",
    "Programa longo > Pág. 36-37 > Democracia direta com poder orçamentário",
    "Criar Conselhos Populares com poder orçamentário e realizar plebiscitos, referendos e consultas públicas vinculantes sobre temas de amplo interesse popular.",
    "🟢",
    "Plebiscitos e referendos já são instrumentos previstos na CF (art. 14, I e II, regulamentados pela Lei 9.709/1998), sem vício jurídico em ampliar seu uso. Conselhos com poder orçamentário direto (orçamento participativo) também são compatíveis com a autonomia municipal (art. 29 CF) e já foram praticados em diversas gestões municipais brasileiras. O documento não detalha como esse modelo funcionaria em escala federal, mas isso é vaguidão de desenho, não vício jurídico.",
    "O Orçamento Participativo nasceu em Porto Alegre (1989) e se tornou referência internacional de democracia direta municipal, replicado em centenas de cidades ao redor do mundo (relatório do Banco Mundial de 2008 já contabilizava mais de 1.500 experiências); a escala nacional de conselhos com poder orçamentário vinculante, porém, não tem paralelo direto em democracias de grande porte — mecanismos de democracia direta em escala nacional (Suíça, com referendos frequentes) operam sobre legislação, não sobre execução orçamentária direta.")

add("Samara Martins / Leonardo Péricles (UP)", "Comunicação",
    "Programa longo > Pág. 37-38 > Estatização de TV, rádio e fim do monopólio estrangeiro em redes digitais",
    "Estatizar os monopólios de TV e rádio, democratizar os meios de comunicação e acabar com o monopólio estrangeiro sobre as redes digitais no Brasil.",
    "🔴",
    "A CF veda monopólio ou oligopólio dos meios de comunicação social (art. 220, §5º) — mas a solução constitucional para isso é regulação antitruste e pluralização das outorgas, não estatização. Transformar emissoras privadas de TV e rádio em propriedade estatal, sem indicação de processo indenizatório, viola a proteção à propriedade privada (art. 5º, XXII e XXIV, CF) e, mais grave, colide frontalmente com a liberdade de imprensa e a vedação expressa a qualquer forma de censura ou embaraço à liberdade de informação jornalística (art. 220, §1º e §2º, CF) — a concentração de todos os grandes veículos sob controle estatal é o cenário que a própria Constituinte de 1988 quis evitar ao redigir esses dispositivos, na memória recente da censura da ditadura militar.",
    "A estatização de meios de comunicação privados por governos ideologicamente hostis à oposição foi praticada na Venezuela (não renovação da concessão da RCTV em 2007) e na Hungria (concentração de mídia sob aliados do governo Orbán desde 2010), e é citada por organizações como Repórteres Sem Fronteiras como fator de recuo na liberdade de imprensa nesses países; nenhuma democracia consolidada com liberdade de imprensa considerada plena (Noruega, Dinamarca, Finlândia, no ranking da RSF) opera com TV e rádio majoritariamente estatizados por decisão de governo — mesmo emissoras públicas fortes como a BBC britânica têm governança independente do Executivo, não controle direto de governo.")

add("Samara Martins / Leonardo Péricles (UP)", "Desenvolvimento Econômico",
    "Programa longo > Pág. 39-40 > Nacionalização de gravadoras e produtoras cinematográficas",
    "Nacionalizar as grandes gravadoras e produtoras cinematográficas, fortalecendo a produção nacional de cinema, música, literatura e audiovisual.",
    "🔴",
    "O fomento à produção nacional (linha de financiamento público, cotas de tela) é constitucional e já praticado via Ancine e Lei Rouanet (Lei 8.313/1991). A nacionalização compulsória de gravadoras e produtoras — empresas privadas que não prestam serviço público essencial — sem processo indenizatório previsto no documento, incorre no mesmo vício de confisco de propriedade privada fora das hipóteses do art. 243 da CF (culturas ilegais de psicotrópicos e trabalho escravo), exigindo desapropriação com indenização prévia e justa (art. 5º, XXIV) ou emenda constitucional para ir além disso.",
    "Não há paralelo relevante de nacionalização de gravadoras/produtoras privadas em democracias contemporâneas; políticas de soberania cultural bem-sucedidas costumam operar via cotas e subsídio (como a 'exceção cultural' francesa, que financia cinema nacional via taxação de bilheteria desde os anos 1940, sem estatizar os estúdios privados) — o modelo francês é o que mais se aproxima do objetivo declarado sem o vício jurídico da nacionalização compulsória.")

add("Samara Martins / Leonardo Péricles (UP)", "Desenvolvimento Social",
    "Programa longo > Pág. 41-42 > Sistema Nacional Público de Esporte e Lazer",
    "Criar Sistema Nacional Público de Esporte e Lazer, com construção de quadras e centros esportivos públicos, esporte nas escolas e democratização das entidades esportivas.",
    "🟢",
    "Compatível com o art. 217 da CF, que trata o esporte como dever do Estado de fomentar práticas desportivas. Condicionar recursos públicos a entidades esportivas à transparência e eleições democráticas já é linha adotada pela Lei Geral do Esporte (Lei 14.597/2023, que trouxe a governança das SAFs). Não há vício jurídico; o documento não avança em mecanismos concretos além de diretrizes gerais, mas isso não compromete a viabilidade legal.",
    "Sistemas públicos amplos de esporte de base e lazer comunitário são políticas centrais na Alemanha (clubes esportivos subsidiados, modelo 'Sportverein') e em Cuba (histórico de investimento estatal massivo em esporte de base, com resultados olímpicos per capita elevados); a diferença central é o volume de recurso e continuidade institucional ao longo de décadas, não a existência legal do modelo.")

add("Samara Martins / Leonardo Péricles (UP)", "Agropecuária",
    "Programa longo > Pág. 44 > Expropriação por trabalho escravo e cultivo ilegal de psicotrópicos",
    "Aplicar a expropriação constitucional de propriedades onde forem constatados trabalho escravo ou cultivo ilegal de plantas psicotrópicas.",
    "🟢",
    "Esta é uma das propostas mais solidamente ancoradas do documento: reproduz literalmente o art. 243 da CF, que já prevê a expropriação sem indenização de propriedades onde se constate exploração de trabalho escravo ou cultivo de plantas psicotrópicas não autorizadas, com destinação à reforma agrária. Não há vício jurídico algum; é apenas a aplicação mais rigorosa de um dispositivo constitucional pouco efetivado na prática (segundo a Comissão Pastoral da Terra, poucas propriedades flagradas com trabalho escravo de fato sofrem expropriação definitiva, por conta de recursos judiciais e morosidade processual).",
    "A expropriação sem indenização como sanção a trabalho escravo é um instrumento jurídico relativamente incomum internacionalmente — a maioria dos países trata o trabalho forçado exclusivamente como ilícito penal, sem consequência automática sobre a propriedade rural; a norma brasileira do art. 243 é citada pela OIT como um dos instrumentos legais mais avançados do mundo no combate ao trabalho escravo contemporâneo, embora sua efetividade prática seja questionada pela mesma razão apontada na análise.")

add("Samara Martins / Leonardo Péricles (UP)", "Agropecuária",
    "Programa longo > Pág. 45 > Proibição de exportar alimentos básicos sem atender a demanda interna",
    "Proibir a exportação de alimentos de primeira necessidade sem antes atender a demanda interna da população a preços baixos.",
    "🔴",
    "Medida de restrição a exportações é matéria infraconstitucional em tese possível (art. 237 CF trata de fiscalização de comércio exterior pelo Ministério da Fazenda), mas uma proibição geral e permanente de exportar 'alimentos de primeira necessidade' até saciar a demanda interna colide com compromissos do Brasil na Organização Mundial do Comércio (Acordo sobre Agricultura da OMC) e pode configurar quebra de contratos privados de exportação já firmados, gerando passivo bilionário em arbitragens comerciais internacionais — a CF garante livre iniciativa (art. 170) e a intervenção do Estado na economia deve respeitar os limites do art. 174 (Estado como agente normativo e regulador, não substituto da atividade privada, salvo hipóteses excepcionais).",
    "Restrições à exportação de alimentos básicos em momentos de crise de abastecimento foram adotadas pela Índia, Argentina e Rússia em diferentes períodos (ex.: proibições pontuais de exportação de trigo/arroz durante picos de preço internacional, como em 2008 e 2022), mas o Banco Mundial e a FAO frequentemente apontam esse tipo de medida como fator que agrava a volatilidade global de preços de alimentos e prejudica países importadores dependentes, sendo geralmente adotada como medida emergencial e temporária, não como política permanente — o texto da UP não indica caráter emergencial, sugerindo política estrutural.")

add("Samara Martins / Leonardo Péricles (UP)", "Agropecuária",
    "Programa longo > Pág. 44 > Atualização dos índices de produtividade do INCRA",
    "Atualizar os índices de produtividade agrícola usados para caracterizar terras improdutivas, congelados desde 1964, ampliando a base de imóveis passíveis de desapropriação para reforma agrária.",
    "🟡",
    "Juridicamente possível: a CF (art. 185, parágrafo único, c/c Lei 8.629/1993) prevê que a produtividade seja aferida por índices técnicos, atualizáveis por ato infralegal do Incra — não há vício em revisá-los. A vaguidão está em não especificar a nova metodologia proposta: é um tema tecnicamente complexo e genuinamente contestado (produtores rurais argumentam que os índices atuais já subestimam ganhos de produtividade por hectare de décadas recentes em sentido favorável ao proprietário, e uma atualização abrupta pode ampliar radicalmente o universo de imóveis desapropriáveis de forma imprevisível para o setor).",
    "Índices de produtividade agrícola desatualizados por décadas são uma singularidade relativamente brasileira; a maioria dos países que usam critérios de função social da terra para reforma agrária (como a África do Sul pós-apartheid) revisam parâmetros técnicos com mais regularidade, mas enfrentam o mesmo desafio de equilibrar segurança jurídica do produtor com efetividade da política redistributiva.")

add("Samara Martins / Leonardo Péricles (UP)", "Desenvolvimento Social",
    "Programa longo > Pág. 45-46 > Reforma urbana com instrumentos do Estatuto da Cidade",
    "Ampliar produção pública de moradia, usar imóveis ociosos da União e apoiar estados/municípios no uso de instrumentos constitucionais e urbanísticos para função social da propriedade.",
    "🟢",
    "Proposta bem ancorada: reproduz instrumentos já existentes no Estatuto da Cidade (Lei 10.257/2001) e na CF (art. 182, §4º — parcelamento/edificação compulsórios, IPTU progressivo no tempo e desapropriação-sanção com pagamento em títulos da dívida pública para imóveis urbanos que não cumprem função social). Diferente de outras propostas do mesmo documento, aqui há indicação de mecanismo legal específico e já testado, com processo indenizatório previsto na própria Constituição.",
    "O uso de IPTU progressivo e desapropriação-sanção para combater vazios urbanos e especulação imobiliária é prática consolidada em cidades como São Paulo (aplicação do PEUC — Parcelamento, Edificação ou Utilização Compulsórios, desde os anos 2010) e tem paralelo na experiência colombiana de 'plusvalía' urbana; é um dos raros instrumentos radicais de reforma urbana com aplicação prática mundial documentada e sem contestação de constitucionalidade.")

add("Samara Martins / Leonardo Péricles (UP)", "Segurança Pública",
    "Programa longo > Pág. 48 > Fim da guerra às drogas",
    "Substituir o paradigma penal de guerra às drogas por um paradigma de saúde pública e prevenção, com foco no combate à lavagem de dinheiro do crime organizado.",
    "🟡",
    "Tema legitimamente contestado, sem posição categórica cabível. A favor da descriminalização/despenalização (linha da proposta): o STF já decidiu, no RE 635.659 (2024, repercussão geral, Tema 506), que é inconstitucional criminalizar o porte de maconha para uso pessoal, fixando critérios objetivos de quantidade para diferenciar usuário de traficante — a proposta da UP está alinhada a essa tendência jurisprudencial. Contra: setores da segurança pública e parte da sociedade argumentam que o afrouxamento penal, sem uma política robusta de saúde e prevenção efetivamente implementada, pode ampliar o consumo e fortalecer economicamente organizações criminosas que também atuam em outros mercados ilícitos — argumento presente no debate legislativo sobre a regulamentação da nova lei de drogas (Lei 11.343/2006) após a decisão do STF.",
    "Portugal descriminalizou o porte para uso pessoal de todas as drogas em 2001, tratando dependência como questão de saúde pública, com resultados considerados positivos por boa parte da literatura (redução de overdoses e infecções por HIV), embora o efeito sobre o crime organizado atacado pelo tráfico em si seja mais limitado, já que a produção e o tráfico continuam sendo crime — distinção que a proposta da UP, ao focar 'lavagem de dinheiro', parece reconhecer implicitamente.")

add("Samara Martins / Leonardo Péricles (UP)", "Reforma Institucional",
    "Programa longo > Pág. 49 > Eleição direta para juízes e Tribunais Superiores",
    "Instituir eleição direta para juízes e Tribunais Superiores, além de ampliar cotas para cargos do Judiciário.",
    "🔴",
    "A forma de investidura dos ministros do STF (indicação do Presidente da República, aprovação pelo Senado, art. 101, parágrafo único, CF) e a vitaliciedade da magistratura como garantia de independência (art. 95, I, CF) integram o desenho de separação de poderes da Constituição. Substituir esse modelo por eleição direta popular para toda a magistratura, incluindo tribunais superiores, exige Emenda Constitucional, e uma mudança dessa profundidade na garantia de independência judicial pode esbarrar no art. 60, §4º, III, da CF, que veda proposta de emenda tendente a abolir a separação dos Poderes — a independência do Judiciário frente a maiorias eleitorais é elemento estrutural desse desenho, então uma eleição direta ampla para toda a magistratura, sem desenho que preserve essa independência, é candidata a cláusula pétrea violada, dependendo de como implementada.",
    "A eleição popular de juízes é praticada em nível estadual em partes dos EUA (não para as cortes federais, que seguem indicação presidencial vitalícia, como o Brasil), mas o único país a eleger toda sua magistratura, incluindo a Suprema Corte, por voto popular direto é o México, em reforma aprovada em 2024 e implementada em 2025 — medida sem precedente global até então, fortemente contestada por organizações como a Comissão Interamericana de Direitos Humanos e associações de magistrados por risco à independência judicial, e cujos resultados práticos (juízes eleitos com pouca experiência técnica, financiamento de campanhas judiciais por grupos de interesse) ainda estão sendo avaliados.")

add("Samara Martins / Leonardo Péricles (UP)", "Reforma Institucional",
    "Programa longo > Pág. 53-54 > Julgamento sem anistia para golpistas do 8 de janeiro",
    "Rejeitar qualquer anistia a envolvidos nos atos golpistas de 8 de janeiro de 2023, incluindo financiadores e agentes do Estado.",
    "🟢",
    "Posição alinhada à jurisprudência já fixada pelo STF nas ações penais sobre a trama golpista (AP 2668 e conexas, com condenações de membros da cúpula golpista em 2025), que tratou os atos de 8 de janeiro como crimes contra o Estado Democrático de Direito (Lei 14.197/2021). Não há vício jurídico em o governo defender publicamente a ausência de anistia — trata-se de posição política sobre matéria em tramitação no Congresso (o chamado PL da Anistia), que se aprovado e sancionado seria, em tese, submetido a controle de constitucionalidade pelo próprio STF, dada a jurisprudência da Corte de que anistias amplas a crimes contra a ordem democrática vigente podem ser incompatíveis com o núcleo do Estado de Direito.",
    "Processos de responsabilização de autores de tentativas de golpe ocorreram, com desfechos distintos, em democracias recentes: a Turquia processou milhares de envolvidos na tentativa de golpe de 2016 (com críticas internacionais por excessos e perseguição política mais ampla), enquanto nos EUA, após o ataque ao Capitólio em 6 de janeiro de 2021, houve centenas de condenações judiciais, mas o presidente eleito em 2024 concedeu indultos amplos a condenados já em seu primeiro dia de mandato em 2025 — mostrando que o desfecho da responsabilização de tentativas de golpe depende fortemente da correlação de forças política subsequente, não apenas do desenho jurídico.")

add("Samara Martins / Leonardo Péricles (UP)", "Soberania Nacional",
    "Programa longo > Pág. 58-60 > Reestatização nominal de Eletrobras, Petrobras, Vale, ferrovias e saneamento",
    "Estatizar imediatamente Eletrobras, Petrobras (com controle 100% estatal), Vale, malhas ferroviárias, companhias de saneamento e telecomunicações, com monopólio público em energia, mineração e defesa.",
    "🔴",
    "A reversão de privatizações é politicamente legítima e já ocorreu pontualmente em outros países, mas o texto não menciona qualquer processo indenizatório para acionistas privados e minoritários (muitos deles fundos de pensão de trabalhadores e pequenos investidores, no caso da Vale e da Petrobras, que têm ações negociadas em bolsa). A CF exige desapropriação com prévia e justa indenização em dinheiro (art. 5º, XXIV) para retomada de controle acionário de empresas privadas; fazer isso 'imediatamente' e sem indenização, como sugere o texto, é inconstitucional. Vale-se notar que a Petrobras já é uma sociedade de economia mista com controle acionário da União (não uma empresa totalmente privada) — 'estatizá-la com controle 100%' significaria recomprar as ações em bolsa de milhões de acionistas minoritários, operação bilionária não dimensionada no documento.",
    "Nacionalizações de grandes empresas de recursos naturais com indenização abaixo do valor de mercado (ou sem indenização) geraram dezenas de arbitragens internacionais contra a Venezuela (nacionalização do setor petrolífero em 2007) e a Bolívia (nacionalização de hidrocarbonetos em 2006, que teve indenização parcial negociada); o México nacionalizou seu petróleo em 1938 (criação da Pemex) com indenização às empresas estrangeiras, processo hoje visto como bem-sucedido em termos de soberania energética, mas que também levou décadas de disputas diplomáticas — o desenho do processo indenizatório é o que historicamente diferencia nacionalizações consideradas legítimas internacionalmente das tratadas como confisco.")

add("Samara Martins / Leonardo Péricles (UP)", "Soberania Nacional",
    "Programa longo > Pág. 57-58 > Controle de capitais e proibição de remessas ao exterior",
    "Proibir a remessa de qualquer recurso financeiro ao exterior sem autorização do Estado e romper relações de dependência comercial, militar ou financeira com qualquer empresa ou Estado estrangeiro.",
    "🔴",
    "Controle de capitais (exigência de autorização estatal para remessas ao exterior) é instrumento de política econômica que outros países já usaram legalmente, mas a forma como está redigida — proibição geral e não uma autorização/registro regulatório específico — colide com o art. 5º, XV (livre locomoção de bens, no sentido amplo de livre disposição patrimonial) e pode configurar quebra unilateral de tratados bilaterais de investimento e de compromissos no âmbito da OMC e do FMI (art. VIII do Convênio Constitutivo do FMI, que veda restrições a pagamentos correntes sem autorização do Fundo) — o Brasil é signatário desses acordos, e uma ruptura unilateral tem consequências diplomáticas e de acesso a crédito internacional não mencionadas no documento. 'Romper relações de dependência com qualquer Estado estrangeiro' é declaração de política externa de competência do Presidente da República (art. 84, VII e VIII, CF) e do Congresso para determinados atos (art. 49, I), sem vício formal, mas de redação extremamente ampla e imprecisa.",
    "Controles de capital mais rígidos foram usados pela Argentina ('cepo cambiario', vigente por longos períodos entre 2011-2015 e 2019-2025) e são a norma na China (controle de capitais desde a reforma de 1978, com liberalização parcial e gradual); a experiência argentina é amplamente documentada como geradora de mercados paralelos de câmbio e fuga de capitais por vias informais, enquanto o modelo chinês funciona dentro de um sistema político e institucional muito distinto do brasileiro, com décadas de capacidade de fiscalização estatal que o Brasil não constrói da noite para o dia.")

add("Samara Martins / Leonardo Péricles (UP)", "Soberania Nacional",
    "Programa longo > Pág. 57 > Proibição total de atuação do capital estrangeiro na economia nacional",
    "Proibir qualquer atuação do capital estrangeiro dentro da economia nacional, encerrando a associação da burguesia brasileira com o capital internacional.",
    "🟣",
    "Proposta mal formulada e impraticável tal como redigida: a CF permite regular e restringir o capital estrangeiro em setores específicos considerados estratégicos (mídia, mineração em faixa de fronteira, saúde em alguns contextos), mas uma vedação total e genérica a qualquer capital estrangeiro na economia contraria o próprio texto constitucional, que trata empresa brasileira de capital estrangeiro como categoria juridicamente reconhecida e regulada (art. 172, CF), não vedada. Levada ao pé da letra, a proposta inviabilizaria desde investimento estrangeiro direto em qualquer setor até a atuação de organismos multilaterais dos quais o Brasil é membro (Banco Mundial, BID), sendo inconsistente inclusive com outras partes do mesmo documento, que defendem cooperação internacional 'entre os povos' e solidariedade com outros países.",
    "Nenhuma economia de porte médio ou grande do mundo contemporâneo opera com proibição total de capital estrangeiro — mesmo modelos historicamente mais fechados, como a Coreia do Norte (juche, autossuficiência) ou a Albânia sob Enver Hoxha (isolamento quase total até 1991), pagaram um preço alto em estagnação tecnológica e produtiva; a experiência histórica sugere que restrição seletiva a setores estratégicos (o modelo chinês ou o indiano em certos setores) é mais viável que uma vedação absoluta e desconectada de qualquer análise setorial.")

add("Samara Martins / Leonardo Péricles (UP)", "Meio Ambiente",
    "Programa longo > Pág. 63 > Banimento de agrotóxicos já proibidos no exterior",
    "Banir o uso de pesticidas já proibidos em outros países, incentivando a transição para produção agroecológica.",
    "🟢",
    "Sem vício jurídico: a Lei de Agrotóxicos (Lei 14.785/2023, que revisou a antiga Lei 7.802/1989) já prevê reavaliação toxicológica pela Anvisa e pode levar ao banimento de substâncias com base em risco à saúde — a proposta está alinhada ao próprio marco regulatório vigente, ainda que o Brasil, na prática, mantenha registrados alguns produtos já banidos na União Europeia, tema recorrente de críticas de entidades de saúde pública e do próprio Ministério Público Federal.",
    "A União Europeia opera com uma das regulações mais restritivas do mundo para agrotóxicos (Regulamento CE 1107/2009), banindo substâncias como certos neonicotinoides já proibidos lá mas ainda registrados no Brasil; a proposta de alinhar o Brasil ao padrão de países com regulação mais restritiva é tecnicamente viável e já defendida por relatórios da Fiocruz sobre uso de agrotóxicos no país.")

add("Samara Martins / Leonardo Péricles (UP)", "Política Externa",
    "Programa longo > Pág. 64-65 > Rompimento de relações com Israel",
    "Romper relações diplomáticas, militares e comerciais com Israel enquanto persistir o que o documento caracteriza como genocídio do povo palestino e regime de apartheid.",
    "🟡",
    "Tema legitimamente contestado no plano internacional, sem posição categórica cabível quanto ao mérito factual/político (a caracterização jurídica de 'genocídio' está sob análise da Corte Internacional de Justiça desde 2024, com medidas provisórias determinadas mas sem julgamento de mérito concluído; a caracterização de 'apartheid' também é contestada, usada por relatores da ONU e organizações como Human Rights Watch e Anistia Internacional, mas rejeitada pelo governo israelense e por parte da comunidade internacional). Do ponto de vista jurídico-formal brasileiro, romper relações diplomáticas é ato de competência do Presidente da República (art. 84, VII, CF), sem vício de forma — o Brasil já rompeu relações diplomáticas com outros países no passado (ex.: com a então Alemanha nazista, 1942) sem necessidade de lei específica.",
    "A Bolívia rompeu relações diplomáticas com Israel em 2023 durante a guerra em Gaza, e a Colômbia e a África do Sul adotaram medidas diplomáticas duras similares (a África do Sul levou o caso a genocídio contra Israel na Corte Internacional de Justiça); em sentido oposto, países como Alemanha e EUA mantêm forte aliança militar e diplomática com Israel — não há consenso internacional sobre a caracterização do conflito nem sobre a resposta diplomática adequada, sendo um dos temas mais divididos da política externa contemporânea.")

add("Samara Martins / Leonardo Péricles (UP)", "Política Externa",
    "Programa longo > Pág. 65 > Apoio a Venezuela, Cuba, Irã e rompimento de tratados com EUA/OTAN",
    "Apoiar governos da Venezuela, Cuba, Irã, Saara Ocidental e Iêmen contra sanções internacionais, e romper tratados de submissão militar e econômica aos EUA, à OTAN ou à China.",
    "🟣",
    "Tecnicamente impreciso: o Brasil não é membro da OTAN nem parte de tratado de submissão militar formal a essa organização, então 'romper tratados' com a OTAN é uma afirmação sem objeto jurídico real — não há o que romper. Quanto aos EUA e à China, o Brasil possui acordos comerciais e de cooperação bilateral (não tratados de 'submissão'), cuja denúncia unilateral é ato de política externa possível (art. 84, VIII, CF) mas com consequências diplomáticas e comerciais relevantes não mensuradas no texto. Chama atenção a inconsistência de incluir a China na lista de rompimentos, já que o restante do documento não trata a China como potência imperialista da mesma forma que trata os EUA, e o Brasil integra o bloco BRICS justamente com a China, o que o texto não reconcilia.",
    "Apoio diplomático a governos sob sanções ocidentais (Venezuela, Cuba, Irã) é posição historicamente adotada por parte dos países do Movimento dos Não-Alinhados e, mais recentemente, pelo bloco BRICS ampliado (que inclui o próprio Irã desde 2024); a imprecisão sobre romper 'tratados' inexistentes com a OTAN, porém, não tem paralelo em documentos de política externa de outros países candidatos a este mesmo pleito, sendo um ponto de fragilidade técnica específico deste programa.")

# ===== ZEMA (NOVO) — Sessão B: releitura completa pós-reexportação =====
# Seções inteiras do sumário ("MINAS E ENERGIA" e "ESPORTE") ainda não
# haviam sido catalogadas na rodada original. Verificação numérica automatizada
# (script) não encontrou nenhum caso de edição pontual de valores nas 55
# propostas com números já catalogadas — as únicas 3 "divergências" apontadas
# pelo script eram números da própria análise jurídica do Claude (ex: art. 101
# CF, estimativa fiscal, comparação OCDE), não do texto do plano.

add("Romeu Zema (NOVO)", "Energia", "Minas e Energia > Reestruturar formação de preço de energia elétrica",
    "Modernizar regras de formação de preços e contratação de energia para o sistema escolher a fonte mais barata, sem privilegiar tecnologias.",
    "🟡",
    "Diretriz correta na literatura de regulação energética (formação de preço marginal/custo de oportunidade), mas a proposta não especifica o desenho concreto (leilões, pool, PLD), o que é o ponto mais controverso tecnicamente. Dentro da alçada infralegal (CNPE/ANEEL), sem entrave constitucional.",
    "Mercados de energia com formação de preço marginal são padrão em PJM (EUA) e no mercado único europeu de eletricidade; a experiência mostra ganhos de eficiência mas também volatilidade de preço que exige desenho cuidadoso de mecanismos de capacidade.")

add("Romeu Zema (NOVO)", "Energia", "Minas e Energia > Acabar com desperdício de energia solar/eólica gerada em excesso",
    "Alocar aos próprios geradores os custos da energia limpa gerada em excesso e não aproveitada (curtailment), inclusive no mercado regulado.",
    "🟡",
    "Medida tecnicamente correta (internalizar externalidade do desperdício), mas de implementação regulatória complexa, pois pode elevar custo de novos projetos renováveis e gerar judicialização por parte de geradores com contratos já firmados sob regras antigas.",
    "Alocação de custo de curtailment ao gerador é praticada em mercados como o texano (ERCOT) e partes da União Europeia, geralmente com regras de transição para não penalizar retroativamente projetos já contratados.")

add("Romeu Zema (NOVO)", "Energia", "Minas e Energia > Calendário regular de leilões de exploração e produção de petróleo/gás",
    "Manter calendário regular e previsível de leilões de áreas de exploração, com análise ambiental prévia para áreas estratégicas.",
    "🟢",
    "Formaliza prática já adotada pela ANP; previsibilidade regulatória é reconhecida como fator relevante para atrair investimento em E&P. Sem entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Energia", "Minas e Energia > Modernizar conteúdo local no petróleo e gás (trocar exigência rígida por incentivo a desempenho)",
    "Substituir exigências rígidas de conteúdo local e penalidades por incentivos baseados em desempenho.",
    "🟢",
    "Proposta bem formulada, alinhada a críticas técnicas conhecidas ao modelo de conteúdo local brasileiro (custos elevados de exploração sem necessariamente desenvolver a cadeia nacional). Dentro da alçada regulatória do CNPE/ANP.",
    "Reino Unido e Noruega usam mecanismos de incentivo e parceria tecnológica em vez de exigência mandatória rígida de conteúdo local, com resultados mistos mas geralmente menos distorcivos que modelos obrigatórios.")

add("Romeu Zema (NOVO)", "Energia", "Minas e Energia > Tirar o preço dos combustíveis das mãos da política (seguir referências de mercado)",
    "Assegurar que preços dos combustíveis sigam referências de mercado, livres de interferência política.",
    "🟡",
    "Tema legitimamente contestado: de um lado, a política de preços atrelada a referência internacional (PPI) é vista como necessária para evitar prejuízo à Petrobras e desincentivo a investimentos, reduzindo risco de desabastecimento; de outro, críticos apontam que a paridade internacional transmite integralmente a volatilidade cambial e do petróleo ao consumidor doméstico, com efeitos inflacionários e sociais relevantes — foi o estopim da greve dos caminhoneiros de 2018 e de intervenções políticas em 2021-2022. Não há solução tecnicamente neutra; é escolha de política econômica.",
    "")

add("Romeu Zema (NOVO)", "Energia", "Minas e Energia > Eliminar monopólio dos estados na distribuição de gás natural",
    "Racionalizar tarifas de transporte e eliminar o monopólio dos estados na distribuição do gás natural.",
    "🔴",
    "A competência para explorar diretamente ou mediante concessão os serviços locais de gás canalizado é atribuída constitucionalmente aos Estados (art. 25, §2º, CF) — é monopólio estadual de estatura constitucional, não uma escolha infralegal. Um governo federal não pode 'eliminar' esse monopólio por lei ordinária ou decreto; isso exigiria Emenda Constitucional, com toda a dificuldade política de reunir apoio dos 27 estados para abrir mão de competência própria. A crítica de fundo (preço do gás distribuído elevado por ineficiência/monopólio estadual) é procedente, mas o caminho jurídico indicado é inviável como descrito.",
    "Nos EUA e na Europa a distribuição de gás é regulada por agências estaduais/nacionais mas sem reserva constitucional de monopólio subnacional como no Brasil — o desenho institucional brasileiro é mais rígido de reformar por essa via.")

add("Romeu Zema (NOVO)", "Energia", "Minas e Energia > Energia limpa e barata para atrair indústria, IA e data centers",
    "Aproveitar abundância de energia limpa para acelerar eletrificação e atrair indústrias intensivas em energia, IA e data centers.",
    "🟢",
    "Proposta de política industrial coerente com a matriz elétrica brasileira (majoritariamente renovável); não há entrave jurídico, depende de execução (infraestrutura de transmissão, atratividade tributária).",
    "Islândia e Noruega usaram excedente de energia limpa/barata para atrair indústrias eletrointensivas (alumínio, data centers) com sucesso; é estratégia replicável mas depende de infraestrutura de transmissão robusta.")

add("Romeu Zema (NOVO)", "Energia", "Minas e Energia > Capturar mercados internacionais para combustíveis limpos (biocombustíveis, hidrogênio verde)",
    "Engajar institucionalmente Europa, EUA e Japão para posicionar o Brasil como fornecedor de biocombustíveis avançados e hidrogênio verde.",
    "🟢",
    "Diplomacia econômica sem entrave jurídico; Brasil já é líder mundial em etanol e tem potencial reconhecido em hidrogênio verde dada a matriz renovável.",
    "")

add("Romeu Zema (NOVO)", "Energia", "Minas e Energia > Brasil como maior fornecedor global de remoção de carbono",
    "Engajar compradores dos mercados voluntário e regulado de carbono, alinhando o país a exigências de certificação para reflorestamento, sequestro de carbono e biocarvão.",
    "🟡",
    "Objetivo ambicioso mas vago quanto a mecanismos concretos ('engajar' não é uma política pública específica); mercado de carbono já tem marco legal brasileiro recente (Lei 15.042/2024, SBCE), que a proposta não menciona.",
    "Mercados voluntários e regulados de carbono são disputados por dezenas de países (Austrália, Colômbia, Indonésia) com programas florestais de remoção; o diferencial competitivo do Brasil é reconhecido mas depende de infraestrutura de MRV (monitoramento, relato e verificação) que a proposta não detalha.")

add("Romeu Zema (NOVO)", "Energia", "Minas e Energia > Retomar levantamento geológico nacional com dados abertos",
    "Retomar levantamento geológico do território nacional com dados abertos e padrão internacional.",
    "🟢",
    "Proposta bem formulada; retoma função histórica da CPRM (Serviço Geológico do Brasil), hoje com mapeamento defasado em grande parte do território.",
    "")

add("Romeu Zema (NOVO)", "Energia", "Minas e Energia > Combater garimpo ilegal com rastreabilidade do ouro",
    "Enfrentar mineração ilegal como política de segurança pública, com rastreabilidade da origem do ouro e responsabilização de compradores.",
    "🟢",
    "Alinhado à legislação já em vigor/avanço recente sobre rastreabilidade do ouro no Brasil; medida reforça fiscalização já prevista em lei, sem inovação problemática.",
    "")

add("Romeu Zema (NOVO)", "Energia", "Minas e Energia > Transformar rejeito de mineração em minério (descomissionar barragens antigas)",
    "Destravar aproveitamento econômico de rejeitos com regras claras de titularidade, descomissionando barragens antigas.",
    "🟡",
    "Tecnicamente viável e ambientalmente positiva se bem regulada, mas tema sensível pós-Brumadinho/Mariana — qualquer flexibilização de regras sobre barragens de rejeito precisa preservar integralmente a Política Nacional de Segurança de Barragens (Lei 12.334/2010) e a fiscalização da ANM, o que a proposta não detalha explicitamente.",
    "Reaproveitamento de rejeitos de mineração ('tailings reprocessing') é prática crescente na Austrália e no Chile, com ganhos ambientais quando acompanhada de regras rígidas de segurança geotécnica.")

add("Romeu Zema (NOVO)", "Esporte", "Esporte > Atrair investimentos privados para confederações e federações",
    "Ampliar capacidade de confederações e federações de atrair investimento privado, reduzindo dependência de subsídios públicos.",
    "🟢",
    "Proposta bem formulada, sem entrave jurídico; direção coerente com o diagnóstico do próprio documento sobre dependência excessiva de emendas parlamentares no orçamento do esporte.",
    "")

add("Romeu Zema (NOVO)", "Esporte", "Esporte > Condicionar repasses públicos à gestão profissional (governança) das federações",
    "Tornar mais rigorosos os critérios de governança, transparência e impacto social para repasses públicos a confederações e federações.",
    "🟢",
    "Medida bem formulada e tecnicamente consolidada internacionalmente; condicionar recursos públicos a padrões de governança não fere autonomia das entidades esportivas (que continuam livres para não captar recurso público), dentro do poder discricionário do Estado como financiador.",
    "O Reino Unido tem o 'Code for Sports Governance' (UK Sport/Sport England, 2016, revisado em 2021), que condiciona todo financiamento público — inclusive de elite — a padrões de transparência, diversidade de conselho e controles financeiros, com resultado de melhoria mensurável de governança nas entidades financiadas.")

add("Romeu Zema (NOVO)", "Esporte", "Esporte > Otimizar recursos do esporte via parceria com clubes e universidades públicas",
    "Otimizar recursos do esporte por meio de parcerias com clubes brasileiros e universidades públicas.",
    "🟡",
    "Diretriz genérica sem mecanismo concreto de implementação (tipo de parceria, contrapartidas, critérios de seleção de clubes/universidades).",
    "")

add("Romeu Zema (NOVO)", "Esporte", "Esporte > Priorizar projetos esportivos formativos nos investimentos públicos",
    "Focalizar recursos públicos do esporte em projetos com missão de formar cidadãos e atletas, fortalecendo captação privada para eventos.",
    "🟡",
    "Objetivo válido mas vago quanto a critérios objetivos de priorização, o que na prática de orçamento público (hoje dominado por emendas parlamentares, segundo o próprio diagnóstico do documento) pode não se traduzir em mudança efetiva sem regra de alocação vinculante.",
    "")

add("Romeu Zema (NOVO)", "Esporte", "Esporte > Conectar esporte às políticas de saúde para prevenção de doenças",
    "Conectar políticas de esporte e saúde pública, com metas mensuráveis em todos os projetos, para prevenção de doenças crônicas.",
    "🟢",
    "Proposta bem formulada, baseada em evidência consolidada sobre o papel da atividade física na prevenção de doenças crônicas e redução de custo do sistema de saúde.",
    "")

add("Romeu Zema (NOVO)", "Esporte", "Esporte > Conectar esporte à educação básica para reduzir evasão escolar",
    "Aproximar esporte da educação básica via parcerias com organizações sociais e setor privado, para reduzir evasão escolar e exposição à violência.",
    "🟢",
    "Proposta bem formulada; uso do esporte como ferramenta de retenção escolar tem respaldo em literatura de política educacional, sem entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Cultura", "Cultura e Turismo > Fortalecer autonomia de estados e municípios na gestão da cultura",
    "Reformar mecanismos de financiamento para ampliar autonomia de estados e municípios na definição de prioridades culturais.",
    "🟢",
    "Proposta bem formulada e alinhada ao pacto federativo cultural já previsto no Sistema Nacional de Cultura (EC 71/2012); descentralização de recursos é medida técnica sem entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Cultura", "Cultura e Turismo > Fundos patrimoniais (endowments) para museus e equipamentos culturais",
    "Apoiar tecnicamente estruturação de fundos patrimoniais (endowments) para instituições culturais, com parcerias ao terceiro setor.",
    "🟢",
    "Instrumento já previsto em lei brasileira (Lei 13.800/2019, 'Lei dos Fundos Patrimoniais'), que expressamente contempla a cultura entre as finalidades apoiáveis e permite dedução de IR para doações a fundos vinculados a instituições culturais. Proposta consolida uso de mecanismo já existente, sem inovação jurídica problemática.",
    "Modelo de endowment é consolidado em instituições culturais dos EUA (museus como MoMA e Met) e do Reino Unido; a legislação brasileira de 2019 foi inspirada nesse modelo, mas ainda tem adoção limitada no país.")

add("Romeu Zema (NOVO)", "Cultura", "Cultura e Turismo > Cultura como soft power e diplomacia cultural",
    "Projetar internacionalmente elementos da cultura brasileira via programa permanente de exportação cultural e diplomacia cultural.",
    "🟢",
    "Proposta sem entrave jurídico, alinhada a prática consolidada de política externa cultural (Itamaraty já opera centros culturais no exterior); depende de execução e orçamento.",
    "França (Institut Français/Alliance Française) e Coreia do Sul (política de 'Hallyu'/soft power cultural via KOCCA) são referências internacionais de uso estruturado de diplomacia cultural como ferramenta de projeção econômica e geopolítica.")

add("Romeu Zema (NOVO)", "Cultura", "Cultura e Turismo > Infraestrutura turística via concessões (aeroportos, portos, rodovias, terminais)",
    "Desenvolver infraestrutura turística por meio de concessões e parcerias privadas em aeroportos, portos, rodovias e equipamentos turísticos.",
    "🟢",
    "Modelo já consolidado no Brasil desde as rodadas de concessão de aeroportos (a partir de 2011) e rodovias; extensão a equipamentos turísticos é tecnicamente factível e sem entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Cultura", "Cultura e Turismo > Segurança nos destinos turísticos com metas verificáveis",
    "Enfrentar a insegurança pública nos destinos turísticos com policiamento ostensivo integrado e monitoramento tecnológico e metas verificáveis.",
    "🟡",
    "Objetivo legítimo e coerente com o diagnóstico do documento (segurança pública como maior obstáculo ao turismo), mas a proposta não detalha o mecanismo de definição e cobrança das 'metas verificáveis', nem a fonte de financiamento do policiamento adicional focado em áreas turísticas.",
    "")

add("Romeu Zema (NOVO)", "Trabalho e Emprego", "Trabalho e Emprego > Direcionar ensino técnico às demandas reais do mercado (vouchers)",
    "Conectar trabalhadores a cursos técnicos com vagas reais via vouchers e parcerias com setor privado/Sistema S, condicionando repasses a metas de empregabilidade.",
    "🟢",
    "Proposta bem formulada; modelo de voucher educacional condicionado a resultado de empregabilidade é tecnicamente consolidado, sem entrave jurídico.",
    "Modelos de 'training vouchers' vinculados a resultado de empregabilidade são usados na Alemanha (Bildungsgutschein) e no Reino Unido, com resultados mistos que dependem fortemente da qualidade da oferta de cursos credenciados.")

add("Romeu Zema (NOVO)", "Infraestrutura", "Infraestrutura > Simplificar licenciamento conforme a nova Lei Geral do Licenciamento Ambiental",
    "Fazer valer na prática a nova Lei Geral do Licenciamento Ambiental, garantindo cumprimento dos novos prazos por órgãos ambientais.",
    "🟡",
    "Refere-se a lei federal já em vigor (Lei 15.190/2025, LGLA, vigente desde fevereiro de 2026) e à Licença Ambiental Especial (LAE, instituída pela Lei 15.300/2025) para obras estratégicas com prazos reduzidos (até 12 meses, ou 90 dias para rodovias estratégicas). A proposta em si é apenas 'fazer cumprir' lei já vigente, sem inovação — mas o regime de LAE que a sustenta é objeto de Ação Direta de Inconstitucionalidade em tramitação no STF, que questiona a definição política (não técnica) de empreendimentos 'estratégicos' e prazos considerados incompatíveis com análise ambiental responsável. O resultado dessa ADI pode alterar significativamente o que 'fazer cumprir a lei' significará na prática.",
    "")

add("Romeu Zema (NOVO)", "Infraestrutura", "Infraestrutura > Institucionalizar mediação e arbitragem em contratos de infraestrutura",
    "Institucionalizar mesas de conciliação, mediação, arbitragem e dispute boards em contratos de infraestrutura entre poder concedente, reguladoras e concessionárias.",
    "🟢",
    "Proposta bem formulada e já amparada pela Lei de Arbitragem (Lei 9.307/1996, com alterações que passaram a permitir expressamente arbitragem envolvendo a Administração Pública) e pela própria Lei de Concessões; institucionalizar dispute boards é prática internacionalmente consolidada em grandes contratos de infraestrutura.",
    "Dispute boards são padrão em grandes projetos de infraestrutura financiados por bancos multilaterais (Banco Mundial, BID) e amplamente usados no Reino Unido e Austrália para reduzir judicialização em contratos de longo prazo.")

add("Romeu Zema (NOVO)", "Infraestrutura", "Infraestrutura > Modernizar Leis de Concessões e PPPs para permitir concessões integradas",
    "Atualizar legislação para permitir reunião de serviços públicos complementares numa mesma concessão ou PPP.",
    "🟢",
    "Proposta tecnicamente bem formulada; concessões integradas ('bundling') já são usadas pontualmente no Brasil (ex. blocos de rodovias com trechos de menor viabilidade agrupados a trechos rentáveis) e a modernização da Lei 8.987/1995 e Lei 11.079/2004 é medida infralegal viável via projeto de lei ordinária.",
    "")

add("Romeu Zema (NOVO)", "Infraestrutura", "Infraestrutura > Fortalecer a ANA como reguladora nacional do saneamento",
    "Consolidar a ANA como coordenadora nacional da regulação do saneamento, condicionando acesso a recursos federais à observância de suas diretrizes regulatórias pelos entes subnacionais.",
    "🟡",
    "Medida institucionalmente coerente com o papel já atribuído à ANA (Agência Nacional de Águas e Saneamento Básico) pelo Novo Marco do Saneamento (Lei 14.026/2021), que já prevê normas de referência nacionais. O ponto sensível é 'condicionar acesso a recursos federais' à adesão dos municípios/estados às diretrizes da ANA — os municípios têm titularidade constitucional dos serviços de saneamento local (art. 30, V, CF), então o incentivo federal deve ser desenhado como indução via política de transferências voluntárias, não como imposição direta, para não incorrer em interferência indevida na autonomia municipal.",
    "")

add("Romeu Zema (NOVO)", "Infraestrutura", "Infraestrutura > Integrar mobilidade urbana ao planejamento nacional de infraestrutura",
    "Integrar planejamento da mobilidade urbana ao Ministério da Infraestrutura, com cofinanciamento federal de sistemas de transporte coletivo de alta capacidade.",
    "🟢",
    "Proposta bem formulada; cofinanciamento federal de mobilidade urbana já tem histórico (PAC Mobilidade, Estatuto da Cidade), e mudança de arranjo institucional (integração ao Ministério da Infraestrutura) é decisão organizacional do Executivo, sem entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Política Externa", "Política Externa > Recuperar protagonismo regional do Brasil na América do Sul",
    "Restabelecer parcerias estratégicas com países do Mercosul, especialmente Argentina, e com a bacia do Pacífico.",
    "🟢",
    "Diretriz de política externa sem entrave jurídico; retomada de liderança regional é objetivo tradicional da diplomacia brasileira, com espaço de execução variável conforme o governo.",
    "")

add("Romeu Zema (NOVO)", "Política Externa", "Política Externa > Retomar participação do Brasil na IHRA (Aliança Internacional para Memória do Holocausto)",
    "Reafirmar compromisso brasileiro com combate ao antissemitismo, retomando participação na IHRA.",
    "🟢",
    "Medida de política externa sem entrave jurídico; o Brasil já foi observador/membro em processo de adesão à IHRA em governos anteriores, então a proposta é de retomada, não de inovação institucional.",
    "")

add("Romeu Zema (NOVO)", "Política Externa", "Política Externa > Protagonismo em meio ambiente, segurança alimentar e transição energética",
    "Estreitar cooperação com países da bacia amazônica para o Brasil liderar agendas de meio ambiente, segurança alimentar e transição energética.",
    "🟢",
    "Diretriz de diplomacia ambiental/econômica coerente com as vantagens comparativas já diagnosticadas em outras seções do plano (matriz elétrica renovável, agronegócio); sem entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Política Externa", "Política Externa > Cooperação internacional para combater facções criminosas transnacionais (PCC, CV)",
    "Coordenar com EUA e países sul-americanos o combate a PCC, CV e demais facções, compartilhando inteligência e redes financeiras.",
    "🟡",
    "Coerente com a classificação de facções como organizações terroristas já proposta na seção de Segurança Pública, e replica a lógica de cooperação de inteligência já usada contra o narcotráfico transnacional. Ponto de atenção jurídica: cooperação com os EUA em ações de combate a organizações classificadas como terroristas levanta questões sobre jurisdição extraterritorial e uso de força em solo brasileiro que precisam respeitar a soberania nacional — a proposta não detalha limites dessa cooperação.",
    "Cooperação EUA-Colômbia no combate ao narcotráfico (Plano Colômbia, desde 1999) é o precedente mais próximo na região, com resultados mistos e controvérsia sobre presença militar estrangeira; a classificação de cartéis mexicanos como organizações terroristas estrangeiras pelos EUA em 2025 é outro precedente direto e recente, com desdobramentos jurídicos ainda em disputa sobre uso de força unilateral.")

add("Romeu Zema (NOVO)", "Gestão Pública", "Gestão Pública > Contrato de desempenho com autonomia de gestão em troca de metas",
    "Colocar em uso efetivo o contrato de desempenho, ampliando autonomia de gestão de órgãos em troca de metas objetivas e indicadores.",
    "🟢",
    "Instrumento já previsto desde a Reforma Gerencial de 1995 (Plano Diretor da Reforma do Aparelho do Estado) e no art. 37, §8º da CF (contratos de gestão com órgãos e entidades da administração indireta); a proposta é dar efetividade prática a mecanismo já constitucionalmente amparado, sem inovação jurídica problemática.",
    "")

add("Romeu Zema (NOVO)", "Gestão Pública", "Gestão Pública > Reorganizar carreiras do setor público (unificar e eliminar cargos obsoletos)",
    "Unificar carreiras e eliminar cargos obsoletos, com tabela remuneratória transparente e mobilidade entre órgãos.",
    "🟡",
    "Direção correta diante da fragmentação hoje existente (mais de 300 tabelas salariais só na União, segundo diagnóstico do próprio documento), mas mudanças de carreira do funcionalismo público em geral exigem lei específica por carreira (art. 61, §1º, II, 'a', CF — iniciativa privativa do Presidente para lei sobre servidores públicos da União) e enfrentam historicamente forte resistência corporativa, tornando a execução politicamente mais difícil do que o texto sugere.",
    "")

add("Romeu Zema (NOVO)", "Gestão Pública", "Gestão Pública > Conectar estados e municípios ao governo digital (base de dados única)",
    "Padronizar sistemas e integrar bases de dados entre União, estados e municípios para atendimento único ao cidadão.",
    "🟢",
    "Proposta bem formulada, alinhada à Lei do Governo Digital (Lei 14.129/2021) e ao princípio do 'documento único'/'não me pergunte de novo' já adotado em plataformas como o gov.br; depende de adesão voluntária de estados/municípios dada sua autonomia federativa.",
    "A Estônia é a referência internacional mais citada de integração de bases de dados públicas via plataforma única (X-Road), com o princípio do 'ask only once' que inspira propostas similares em vários países.")

add("Romeu Zema (NOVO)", "Agropecuária", "Agronegócio > Reorientar Embrapa para inovação aplicada e capital privado em P&D agrícola",
    "Facilitar entrada de capital internacional/privado para P&D no campo, conectar centros de pesquisa e reorientar a Embrapa para inovação aplicada.",
    "🟢",
    "Proposta bem formulada; Embrapa já opera parcerias de pesquisa com setor privado, e ampliar esse modelo não encontra entrave jurídico — depende de decisão de governança institucional da empresa pública.",
    "")

add("Romeu Zema (NOVO)", "Agropecuária", "Agronegócio > Condicionar repasses às EMATERs a metas de produtividade",
    "Ampliar acesso de pequenos e médios produtores a assistência técnica, condicionando repasses às EMATERs a metas de produtividade.",
    "🟡",
    "Direção correta (hoje a assistência técnica pública é reconhecidamente insuficiente para pequenos produtores), mas condicionar repasse a 'metas de produtividade' sem detalhar a métrica pode gerar incentivo perverso a concentrar atendimento nos produtores já mais produtivos, justamente o oposto do objetivo declarado de alcançar pequenos e médios.",
    "")

add("Romeu Zema (NOVO)", "Agropecuária", "Agronegócio > Reconhecimento internacional dos padrões sanitários e ambientais do agro brasileiro",
    "Abrir novos mercados e reconhecer internacionalmente os padrões sanitários e ambientais do setor produtivo nacional para acelerar exportações.",
    "🟢",
    "Diplomacia comercial sem entrave jurídico; equivalência sanitária e ambiental é instrumento já usado em acordos comerciais (ex. protocolos fitossanitários bilaterais).",
    "")

add("Romeu Zema (NOVO)", "Agropecuária", "Agronegócio > Expandir barragens e irrigação com parceria privada",
    "Expandir reservatórios e sistemas de irrigação via parcerias com setor privado, com acesso garantido a pequenos e médios produtores.",
    "🟡",
    "Medida tecnicamente positiva para mitigar risco climático, mas construção de barragens no Brasil está sujeita ao mesmo arcabouço de segurança de barragens (Lei 12.334/2010) que rege barragens de mineração — tema sensível após Brumadinho/Mariana, exigindo rigor técnico não detalhado na proposta.",
    "Israel é a referência internacional mais citada em irrigação de alta eficiência com parceria público-privada em contexto de escassez hídrica, embora a escala e o contexto climático brasileiro sejam bastante distintos.")

add("Romeu Zema (NOVO)", "Agropecuária", "Agronegócio > Brasil como protagonista global em biocombustíveis (agro)",
    "Posicionar o Brasil como protagonista na produção e exportação de biocombustíveis, atraindo investimento privado e novos mercados.",
    "🟢",
    "Proposta consistente com vantagem comparativa real do Brasil (maior programa de etanol do mundo, matriz de cana-de-açúcar consolidada); sobreposição parcial com proposta similar já catalogada na seção de Energia, mas aqui com foco específico na cadeia agrícola.",
    "")

add("Romeu Zema (NOVO)", "Meio Ambiente", "Meio Ambiente > Simplificar regras para bioeconomia (açaí, castanhas, fármacos vegetais)",
    "Simplificar regras e remover empecilhos a indústrias e startups de biodiversidade e manejo sustentável de espécies nativas.",
    "🟢",
    "Proposta bem formulada, coerente com potencial já reconhecido do Brasil em bioeconomia; sem entrave jurídico, desde que a simplificação preserve o regime de repartição de benefícios da Lei 13.123/2015 (Lei da Biodiversidade), que a proposta não menciona explicitamente.",
    "")

add("Romeu Zema (NOVO)", "Meio Ambiente", "Meio Ambiente > Infraestrutura de contenção e monitoramento contra desastres climáticos",
    "Atrair investimento privado em infraestrutura de contenção e sistemas de monitoramento climático, prevenção e resposta rápida a desastres.",
    "🟢",
    "Proposta bem formulada e diretamente relacionada ao diagnóstico do próprio documento sobre as enchentes do Rio Grande do Sul em 2024; sem entrave jurídico, depende de execução orçamentária e coordenação federativa (defesa civil é competência compartilhada).",
    "")

add("Romeu Zema (NOVO)", "Meio Ambiente", "Meio Ambiente > Planos diretores modernos e drenagem urbana contra enchentes",
    "Apoiar estados e municípios na elaboração de planos diretores modernos, com adensamento urbano seguro e investimento em drenagem urbana.",
    "🟢",
    "Proposta bem formulada; planos diretores são instrumento já previsto no Estatuto da Cidade (Lei 10.257/2001), e apoio técnico federal a municípios não encontra entrave jurídico — depende de adesão municipal dada a autonomia local sobre uso do solo (art. 30, VIII, CF).",
    "")

add("Romeu Zema (NOVO)", "Educação", "Educação Básica > Integração multissetorial de políticas de primeira infância",
    "Coordenar estratégia nacional de integração entre educação, saúde, assistência social e segurança pública pela primeira infância.",
    "🟢",
    "Proposta bem formulada, coerente com evidência internacional sobre retorno de investimento em primeira infância (economia do desenvolvimento humano, ex. estudos de James Heckman); depende de coordenação federativa voluntária.",
    "")

add("Romeu Zema (NOVO)", "Educação", "Educação Básica > Fortalecer o Saeb como instrumento orientador de política educacional",
    "Fortalecer o Sistema de Avaliação da Educação Básica (Saeb) com foco em competências analíticas e resolução de problemas.",
    "🟢",
    "Proposta bem formulada; o Saeb já é instrumento consolidado (desde 1990) e seu aprimoramento é medida técnica sem entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Educação", "Educação Básica > Expandir ensino médio integral (EMI) e educação profissional técnica",
    "Ampliar ensino integral e cursos técnicos concomitantes/subsequentes ao Ensino Médio, alinhados às vocações regionais.",
    "🟢",
    "Proposta bem formulada e alinhada à Política de Fomento à Implementação de Escolas de Ensino Médio em Tempo Integral já existente; expansão de parcerias com Sistema S e institutos federais não encontra entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Educação", "Educação Básica > Vincular pagamento do Pé-de-Meia à nota mínima no Enem",
    "Elevar exigência de frequência e condicionar o valor máximo do Pé-de-Meia à nota mínima no Enem, premiando estudantes de excelência.",
    "🟡",
    "O desenho original do Pé-de-Meia (Lei 14.818/2024) já condiciona parcelas a frequência e conclusão, mas exigir nota mínima no Enem para o valor integral é mudança de desenho que pode reduzir o caráter de transferência de renda focalizada em evasão escolar (alunos mais vulneráveis, com mais dificuldade de alcançar nota alta, podem receber menos), tensionando o objetivo dual do programa (permanência x mérito acadêmico) — tema de desenho de política pública legitimamente contestado, sem inconstitucionalidade.",
    "Programas de transferência condicionada com componente de desempenho acadêmico (não apenas frequência) são mais raros internacionalmente que os puramente condicionados à frequência (como o Bolsa Família original ou o Oportunidades/Prospera mexicano); a literatura de avaliação de impacto geralmente recomenda cautela com condicionalidades de desempenho por risco de aprofundar desigualdade entre alunos.")

add("Romeu Zema (NOVO)", "Educação", "Educação Superior > Vincular bolsas de pós-graduação (Capes/CNPq) à relevância científica aplicada",
    "Reformular critérios de bolsas de mestrado/doutorado para priorizar pesquisas com impacto mensurável ou aplicação de mercado, inclusive dentro de empresas.",
    "🟡",
    "Tema legitimamente contestado na comunidade científica: de um lado, vincular financiamento a resultado aplicado/mensurável responde à baixa conversão de ciência em patentes e inovação (diagnóstico correto do próprio documento); de outro, pesquisa básica ('ciência sem aplicação imediata') historicamente gera avanços que só se mostram valiosos décadas depois, e um critério de 'aplicação prática' explícito pode desfinanciar áreas fundamentais (matemática pura, física teórica, humanidades) que não têm retorno de mercado de curto prazo.",
    "Modelos de financiamento científico com componente de aplicação e transferência tecnológica (como o Horizon Europe da UE ou o NSF americano) normalmente mantêm linhas paralelas para pesquisa básica justamente para evitar esse efeito colateral, o que a proposta não menciona explicitamente.")

add("Romeu Zema (NOVO)", "Educação", "Educação Superior > Facilitar centros de P&D privados dentro de universidades públicas",
    "Criar ambiente regulatório que facilite instalação de centros de pesquisa e desenvolvimento de empresas dentro das universidades públicas.",
    "🟢",
    "Proposta bem formulada; já há base legal para esse tipo de parceria no Marco Legal de Ciência, Tecnologia e Inovação (Lei 13.243/2016), que a proposta pode aprofundar sem inovação jurídica problemática.",
    "")

add("Romeu Zema (NOVO)", "Educação", "Educação Superior > Facilitar entrada de especialistas estrangeiros em áreas de fronteira tecnológica",
    "Simplificar reconhecimento de qualificações e concessão de vistos para especialistas em tecnologia de ponta.",
    "🟢",
    "Proposta bem formulada, coerente com política de vistos abertos já proposta na seção de Política Externa; simplificação de reconhecimento de diplomas estrangeiros é medida administrativa sem entrave jurídico relevante.",
    "Programas de visto para talentos em tecnologia (ex. 'Global Talent Visa' do Reino Unido, 'O-1' dos EUA) são amplamente usados por países que competem por mão de obra qualificada em IA e tecnologia de ponta.")

add("Romeu Zema (NOVO)", "Saúde", "Saúde > Registro nacional de saúde com interoperabilidade público-privada",
    "Fazer sistemas de saúde públicos e privados se comunicarem, alimentando o registro nacional, mediante autorização do cidadão.",
    "🟢",
    "Proposta tecnicamente bem formulada, condicionada à autorização do paciente — ponto relevante para conformidade com a LGPD (Lei 13.709/2018), que trata dados de saúde como categoria sensível exigindo consentimento específico. A menção explícita a essa autorização evita o principal risco jurídico do tema.",
    "Sistemas nacionais de prontuário eletrônico interoperável existem em países como Estônia (e-Health) e Dinamarca, com resultados positivos em coordenação de cuidado, mas exigem investimento de longo prazo em padronização técnica.")

add("Romeu Zema (NOVO)", "Saúde", "Saúde > Fortalecer atenção primária (Estratégia Saúde da Família e vacinação)",
    "Ampliar cobertura da Estratégia de Saúde da Família e garantir que programas de vacinação alcancem todo o território nacional.",
    "🟢",
    "Proposta bem formulada, baseada em evidência consolidada de que atenção primária forte reduz custo do sistema no longo prazo (o próprio documento cita estimativa de 3 milhões de internações evitáveis); sem entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Saúde", "Saúde > Fortalecer atenção à saúde indígena com respeito à língua e cultura",
    "Capacitar profissionais para saúde indígena com respeito à língua e cultura, logística de medicamentos e transporte para centros de maior complexidade.",
    "🟢",
    "Proposta alinhada ao Subsistema de Atenção à Saúde Indígena já previsto na Lei 9.836/1999 (Lei Arouca) e ao respeito à diversidade cultural exigido pela Constituição (art. 231, CF); reforça política já existente sem inovação jurídica problemática.",
    "")

add("Romeu Zema (NOVO)", "Saúde", "Saúde > Fortalecer rede de saúde mental com financiamento estável compartilhado",
    "Capacitar profissionais de CAPS, CRAS, CREAS e escolas para identificar e encaminhar casos de saúde mental, com financiamento estável entre União, estados e municípios.",
    "🟢",
    "Proposta bem formulada, reforça a Rede de Atenção Psicossocial (RAPS) já prevista na Política Nacional de Saúde Mental (Lei 10.216/2001); financiamento tripartite compartilhado é modelo já usado no SUS, sem entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Saúde", "Saúde > Financiar credenciamento privado para tratamento de pessoas com TEA",
    "Expandir credenciamento de clínicas e profissionais especializados em TEA, com financiamento por recursos públicos, sem depender exclusivamente da oferta estatal.",
    "🟢",
    "Proposta alinhada à Lei Berenice Piana (Lei 12.764/2012), que já reconhece a pessoa com TEA como pessoa com deficiência para fins legais e prevê direito a atendimento multiprofissional; ampliar o credenciamento privado financiado com recursos públicos é mecanismo já usado em outras políticas de saúde (ex. Programa Farmácia Popular) e não encontra entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Desenvolvimento Social", "Desenvolvimento Social > Programa 'Casas da Cidadania' com Plano de Desenvolvimento Social familiar",
    "Oferecer a cada família vulnerável um plano individualizado integrando capacitação, trabalho, renda, moradia e outros serviços sociais.",
    "🟡",
    "Objetivo bem intencionado, mas modelo de atendimento individualizado e integrado ('case management') em escala nacional é operacionalmente complexo e caro de implementar bem — a proposta não detalha capacidade de atendimento, custo estimado ou cronograma, o que é comum em políticas sociais amplas mas relevante dado o histórico de programas similares mal executados no Brasil.",
    "Modelos de 'case management' individualizado para superação da pobreza são usados no Reino Unido (Universal Credit com 'work coaches') e nos EUA (TANF), com resultados mistos que dependem fortemente da qualidade e quantidade de profissionais capacitados disponíveis.")

add("Romeu Zema (NOVO)", "Desenvolvimento Social", "Desenvolvimento Social > Unificar critérios de pobreza e concentrar transferências de renda no Bolsa Família",
    "Unificar critérios de pobreza usados nas políticas de assistência social e concentrar programas federais similares no Bolsa Família.",
    "🟢",
    "Proposta técnica bem formulada; unificação de critérios e programas é medida de eficiência administrativa reconhecida na literatura de políticas sociais (evita sobreposição e fraude), sem entrave jurídico — depende de lei ordinária para reorganizar programas.",
    "")

add("Romeu Zema (NOVO)", "Desenvolvimento Social", "Desenvolvimento Social > Modernizar o CadÚnico com dados alternativos (ex. consumo de energia)",
    "Integrar fontes alternativas de dados, como consumo de energia elétrica, para captar com mais precisão a vulnerabilidade das famílias no CadÚnico.",
    "🟡",
    "Uso de dados alternativos para aferir vulnerabilidade socioeconômica é tecnicamente promissor (reduz autodeclaração e fraude), mas cruzar dados de consumo de energia com cadastro social envolve dado de comportamento doméstico que pode ser sensível — a proposta precisa observar os princípios de finalidade e necessidade da LGPD (Lei 13.709/2018) para evitar uso desproporcional desses dados além do fim declarado.",
    "")

add("Romeu Zema (NOVO)", "Desenvolvimento Social", "Desenvolvimento Social > Condicionar repasses federais a Instituições de Longa Permanência para Idosos (ILPIs)",
    "Condicionar repasses federais às ILPIs à adoção de procedimentos de fiscalização e capacitação de equipes.",
    "🟢",
    "Proposta bem formulada, coerente com o Estatuto do Idoso (Lei 10.741/2003), que já prevê fiscalização de ILPIs; condicionar repasse federal a padrões de qualidade é mecanismo de indução já usado em outras políticas do SUS/assistência social.",
    "")

add("Romeu Zema (NOVO)", "Desenvolvimento Social", "Desenvolvimento Social > Fortalecer Programa Criança Feliz com condicionalidade de visitas domiciliares",
    "Condicionar repasses de outros programas de transferência de renda ao cumprimento de visitas domiciliares do Criança Feliz, integrando a saúde e educação infantil.",
    "🟡",
    "Objetivo de proteção à primeira infância é consensual e bem fundamentado (evidência robusta sobre retorno de investimento nessa fase), mas condicionar benefícios de OUTROS programas de transferência de renda (ex. Bolsa Família) ao cumprimento de atividades de um programa distinto (Criança Feliz) pode gerar insegurança jurídica sobre o direito à renda básica das famílias mais vulneráveis, que é o público que o próprio programa social pretende proteger — desenho que exige regulamentação cuidadosa para não penalizar duplamente quem já está em maior vulnerabilidade.",
    "")

add("Romeu Zema (NOVO)", "Desenvolvimento Social", "Desenvolvimento Social > Expandir casas-abrigo e centros de referência para vítimas de violência",
    "Expandir oferta de casas-abrigo, centros de referência e acolhimento especializado para vítimas de diferentes tipos de violência.",
    "🟢",
    "Proposta bem formulada, alinhada à Lei Maria da Penha (Lei 11.340/2006) e à rede de enfrentamento à violência já prevista em lei; expansão de estrutura já existente, sem entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Reforma Institucional", "Reforma Institucional > Fortalecer a autonomia dos estados na federação",
    "Ampliar autonomia dos estados sobre receitas, competências administrativas e capacidade legislativa, reduzindo dependência de repasses federais.",
    "🟡",
    "Diretriz de descentralização federativa consistente com diagnóstico do documento (concentração de receita e poder em Brasília), mas 'ampliar autonomia sobre receitas' pode esbarrar no sistema de repartição de competências tributárias definido na própria Constituição (art. 155 a 162, CF), especialmente após a reforma tributária de 2023 (EC 132/2023) que já redesenhou a partilha do novo IBS. Mudanças mais profundas de competência tributária estadual exigiriam nova Emenda Constitucional, não apenas lei ordinária.",
    "")

add("Romeu Zema (NOVO)", "Reforma Institucional", "Reforma Institucional > Restringir publicidade estatal a campanhas de interesse público",
    "Restringir publicidade do governo a campanhas essenciais (educação, saúde, segurança), acabando com autopromoção paga com dinheiro público.",
    "🟢",
    "Proposta bem formulada; já há precedente de limitação legal à publicidade institucional em período eleitoral (Lei das Eleições, art. 73), e ampliar essa lógica para fora do período eleitoral é medida de transparência sem entrave jurídico relevante.",
    "")

add("Romeu Zema (NOVO)", "Reforma Institucional", "Reforma Institucional > Reduzir gastos do Legislativo e Judiciário (verba de gabinete, cota parlamentar)",
    "Reduzir excesso de pessoal e salários acima da média no Legislativo e Judiciário, moralizando despesas como verba de gabinete e cota parlamentar.",
    "🟢",
    "Proposta de contenção de gastos sem entrave jurídico direto, mas de execução politicamente difícil por depender de autorreforma dos próprios Poderes afetados (Legislativo/Judiciário definindo seus próprios orçamentos e regras).",
    "")

add("Romeu Zema (NOVO)", "Defesa Nacional", "Defesa e Segurança Nacional > Otimizar orçamento da Defesa priorizando capacitação e tecnologia",
    "Racionalizar o gasto em defesa, priorizando investimentos em capacitação, equipamentos e desenvolvimento tecnológico.",
    "🟢",
    "Diretriz orçamentária genérica mas sem entrave jurídico; reorientação de gasto de defesa para capacitação e tecnologia é medida de gestão dentro da alçada do Poder Executivo (Ministério da Defesa) e do orçamento aprovado pelo Congresso.",
    "")

add("Romeu Zema (NOVO)", "Defesa Nacional", "Defesa e Segurança Nacional > Formar quadros civis qualificados para gestão estratégica da Defesa",
    "Promover formação de quadros civis para atuar em planejamento estratégico das Forças Armadas, com gestão orientada a resultados.",
    "🟢",
    "Proposta bem formulada; fortalecer o controle civil sobre a gestão estratégica de Defesa é prática consolidada em democracias consolidadas e coerente com o princípio de subordinação das Forças Armadas ao poder civil (art. 142, CF).",
    "Controle civil da gestão de defesa é padrão em democracias como Alemanha e Reino Unido, onde ministérios da Defesa contam com quadro técnico civil robusto para planejamento estratégico, complementando a hierarquia militar operacional.")

add("Romeu Zema (NOVO)", "Defesa Nacional", "Defesa e Segurança Nacional > Modernizar e integrar sistemas de inteligência entre órgãos e ministérios",
    "Modernizar capacidade institucional e governança do sistema de inteligência brasileiro, integrando órgãos e ministérios.",
    "🟢",
    "Proposta bem formulada; integração de inteligência entre órgãos é reconhecida como lacuna institucional recorrente no Brasil (ex. falta de integração entre Abin, Polícia Federal e forças estaduais já apontada em diagnósticos de segurança pública), sem entrave jurídico — depende de coordenação institucional.",
    "")

add("Romeu Zema (NOVO)", "Combate à Corrupção", "Combate à Corrupção > Indicar PGR e ministros do STF tecnicamente comprometidos com combate à corrupção",
    "Assegurar que indicações para PGR e STF sejam técnicas e de profissionais comprometidos com combate à corrupção.",
    "🟣",
    "Proposta mal formulada do ponto de vista de desenho institucional: a escolha do PGR e dos ministros do STF é, por desenho constitucional, prerrogativa política do Presidente da República com aprovação do Senado (arts. 84, XIV e 128, §1º, CF) — não há mecanismo jurídico que 'assegure' que as indicações sejam 'técnicas' sem alterar essas regras constitucionais. Na prática, a proposta descreve um compromisso político do próprio candidato (a quem cabe a indicação), não uma mudança institucional exigível de terceiros.",
    "")

add("Romeu Zema (NOVO)", "Combate à Corrupção", "Combate à Corrupção > Acesso anônimo a dados do governo sem restrição por 'segurança pessoal'",
    "Permitir solicitações de informação em anonimato e vedar uso de proteção de dados pessoais ou 'segurança pessoal' como justificativa genérica para negar acesso a dados de agentes públicos e contratos.",
    "🟢",
    "Proposta bem formulada e alinhada à Lei de Acesso à Informação (Lei 12.527/2011), que já veda negativa de acesso sem motivação legítima; a vedação explícita ao uso de justificativas genéricas de 'segurança pessoal' fecha uma brecha de interpretação que hoje é usada para negar pedidos legítimos de transparência sobre agentes públicos.",
    "")

add("Romeu Zema (NOVO)", "Desenvolvimento Econômico", "Desenvolvimento Econômico > Portabilidade de dívida via Open Finance",
    "Facilitar portabilidade do crédito com uso do Open Finance para o cliente comparar propostas e migrar para bancos com juros menores.",
    "🟢",
    "Proposta bem formulada; Open Finance já é infraestrutura regulatória existente no Brasil (implementado pelo Banco Central desde 2021), e ampliar seu uso para portabilidade de dívida é extensão natural sem entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Desenvolvimento Econômico", "Desenvolvimento Econômico > Garantir implementação da Reforma Tributária sem recriar complexidade",
    "Evitar que a regulamentação da Reforma Tributária (EC 132/2023) replique a complexidade atual via regimes especiais e exceções, com neutralidade tributária verificável.",
    "🟡",
    "Preocupação tecnicamente fundamentada: a EC 132/2023 já entrou em vigor e sua regulamentação infralegal (leis complementares) é hoje o principal ponto de disputa entre setores que buscam regimes especiais e alíquotas reduzidas — o risco de complexificação por exceções setoriais é amplamente discutido por especialistas tributários. A proposta é reativa (monitorar e resistir a exceções) mais do que uma mudança estrutural nova, já que a reforma em si já foi aprovada.",
    "")

add("Romeu Zema (NOVO)", "Desenvolvimento Econômico", "Desenvolvimento Econômico > Integração à REDESIM e regulamentação da Lei de Liberdade Econômica em estados/municípios",
    "Avançar a integração dos municípios à REDESIM e incentivar que estados/municípios regulamentem a Lei de Liberdade Econômica nos moldes federais.",
    "🟢",
    "Proposta bem formulada; REDESIM e Lei de Liberdade Econômica (Lei 13.874/2019) já são marcos legais vigentes, e a proposta busca ampliar sua adesão subnacional — depende de adesão voluntária dada a autonomia municipal, sem entrave jurídico de fundo.",
    "")

add("Romeu Zema (NOVO)", "Desenvolvimento Econômico", "Desenvolvimento Econômico > Alinhar tarifas de importação à média de países em desenvolvimento",
    "Alinhar gradualmente tarifas de importação brasileiras à média de países em desenvolvimento, à medida que o Custo Brasil for reduzido.",
    "🟡",
    "Tema de política comercial legitimamente contestado: abertura tarifária gradual é defendida por reduzir custo de insumos e aumentar competitividade, mas setores industriais nacionais historicamente argumentam que redução tarifária sem contrapartida de redução do Custo Brasil (a proposta reconhece essa ordem, mas não garante que a redução do Custo Brasil ocorra antes) pode expor a indústria doméstica à concorrência externa em desvantagem.",
    "")

add("Romeu Zema (NOVO)", "Desenvolvimento Econômico", "Desenvolvimento Econômico > Atrair investimento no setor aeroespacial (lançamento de satélites/foguetes)",
    "Atrair empresas do setor aeroespacial aproveitando localização geográfica privilegiada para lançamento de satélites e foguetes.",
    "🟢",
    "Proposta bem formulada; o Brasil já opera o Centro de Lançamento de Alcântara, reconhecido internacionalmente por sua localização próxima à linha do Equador (vantagem de menor consumo de combustível em lançamentos); atrair investimento privado nesse setor é medida sem entrave jurídico relevante.",
    "Guiana Francesa (Kourou, operado pela Arianespace/ESA) é o principal concorrente direto de localização equatorial para lançamentos espaciais; o Brasil tenta competir nesse nicho há décadas com avanços limitados por burocracia e restrições de tecnologia sensível (MTCR).")

add("Romeu Zema (NOVO)", "Desenvolvimento Econômico", "Desenvolvimento Econômico > Fortalecer concorrência e ambiente antitruste na economia",
    "Reduzir barreiras à entrada e ampliar inserção comercial em todos os setores, usando concorrência como motor de inovação.",
    "🟢",
    "Diretriz de política de concorrência coerente com o arcabouço já existente (CADE, Lei 12.529/2011); proposta genérica de reforço institucional, sem entrave jurídico.",
    "")

add("Romeu Zema (NOVO)", "Desenvolvimento Econômico", "Desenvolvimento Econômico > Aprimorar mercado de capitais para venture capital (vesting e equity)",
    "Aperfeiçoar regras de venture capital, estruturação de fundos e segurança jurídica para vesting e equity, atraindo capital para setores estratégicos.",
    "🟢",
    "Proposta tecnicamente relevante: o Brasil ainda carece de segurança jurídica específica para instrumentos de vesting e stock options amplamente usados em startups, tema que já é objeto de discussão regulatória (CVM, projetos de lei sobre tributação de stock options); modernizar essas regras é medida sem entrave constitucional.",
    "Estados Unidos e Israel têm os arcabouços jurídicos mais maduros para vesting, SAFE (Simple Agreement for Future Equity) e opções de compra de ações para startups, frequentemente citados como referência para reformas regulatórias em mercados emergentes de venture capital.")

# ===== Sessão C: releitura completa Lula (PT e coligação) — auditoria por subtítulo =====
add("Lula (PT e coligação)", "Reforma Institucional", "1. Fortalecer a Democracia > Base de Dados do Brasil: tratamento de dados dos brasileiros como 'ativos estratégicos' para políticas públicas",
    "Consolidação de uma infraestrutura nacional de dados pessoais (Base de Dados do Brasil) para orientar políticas públicas e IA governamental.", "🟡",
    "Legal em tese (a LGPD permite tratamento de dados pessoais por órgãos públicos para execução de políticas), mas o texto usa a expressão 'ativos estratégicos' sem detalhar salvaguardas de minimização, anonimização e finalidade específica exigidas pela LGPD (art. 23-30) — vaguidão que pode gerar litígio sobre uso secundário dos dados.",
    "Reino Unido (One Login/GOV.UK data sharing) e Estônia (X-Road) têm infraestruturas nacionais de dados com auditoria de acesso e finalidade explícita definida em lei; a Estônia é referência de transparência (cada cidadão vê quem acessou seus dados).")
add("Lula (PT e coligação)", "Reforma Institucional", "1. Fortalecer a Democracia > Política Nacional de Letramento Digital e Conselho Nacional pela Soberania Digital",
    "Criação de política de letramento digital para combater desinformação e proteger privacidade, e de conselho participativo sobre soberania digital.", "🟢",
    "Proposta bem formulada — política educativa e órgão consultivo, sem impacto normativo direto sobre terceiros.", "")
add("Lula (PT e coligação)", "Desenvolvimento Econômico", "1. Fortalecer a Democracia > Poder de compra do Estado como instrumento de desenvolvimento (Contrata+ Brasil)",
    "Uso do poder de compra estatal para indução de desenvolvimento territorial e descentralização de contratações públicas via plataforma digital.", "🟢",
    "Instrumento já amparado pela Lei 14.133/2021 (nova Lei de Licitações), que permite margens de preferência e critérios de desenvolvimento nacional sustentável nas compras públicas.", "")
add("Lula (PT e coligação)", "Infraestrutura", "1. Fortalecer a Democracia > Fundo Imobiliário da União e 'Imóvel da Gente' — destinação de imóveis públicos à habitação",
    "Uso do patrimônio imobiliário da União para políticas habitacionais, saúde e educação, com criação de fundo dedicado à gestão desses ativos.", "🟢",
    "Instrumento já institucionalizado (Fundo Imobiliário da União) sem entraves jurídicos aparentes — trata-se de gestão patrimonial ordinária da União.", "")
add("Lula (PT e coligação)", "Reforma Institucional", "1. Fortalecer a Democracia > Plano de Integridade e Combate à Corrupção 2025-2027 e modernização do Portal da Transparência com IA",
    "Continuidade de plano de integridade e evolução do Portal da Transparência para plataforma de dados abertos com inteligência artificial.", "🟢",
    "Consistente com a Lei de Acesso à Informação (12.527/2011) e a Lei Anticorrupção (12.846/2013).", "")
add("Lula (PT e coligação)", "Direitos", "2. Combater as Desigualdades > PNEERQ e primeiro campus quilombola dos Institutos Federais",
    "Política Nacional de Equidade, Educação para Relações Étnico-Raciais e Educação Escolar Quilombola, com expansão de campi quilombolas dos IFs.", "🟢",
    "Regulamenta mandato constitucional de proteção às comunidades quilombolas (art. 68 ADCT) e a Lei de Diretrizes e Bases (educação das relações étnico-raciais, Lei 10.639/2003 e 11.645/2008).", "")
add("Lula (PT e coligação)", "Direitos", "2. Combater as Desigualdades > Continuidade da demarcação/homologação de terras indígenas e Universidade Indígena",
    "Manutenção do ritmo de homologação de terras indígenas (20 novas terras homologadas, 3,2 milhões de hectares) e implantação da Universidade Indígena criada em 2026.", "🟢",
    "Cumprimento de mandato constitucional expresso (art. 231 CF, demarcação de terras tradicionalmente ocupadas) — tema recorrentemente contestado politicamente por setores do agronegócio, mas juridicamente amparado. A Universidade Indígena é iniciativa educacional sem controvérsia jurídica.",
    "Comparável a políticas de universidades indígenas na Bolívia (Universidad Indígena Boliviana) e no México (Universidad Autónoma Indígena de México) — poucos países da região têm instituições de ensino superior dedicadas.")
add("Lula (PT e coligação)", "Direitos", "2. Combater as Desigualdades > Lei da Igualdade Salarial — obrigatoriedade de Planos de Ação com metas progressivas de redução de disparidade salarial",
    "Tornar obrigatória a execução de Planos de Ação em empresas com desigualdades salariais identificadas entre homens e mulheres, com metas progressivas.", "🟢",
    "A Lei 14.611/2023 já prevê essa obrigatoriedade para empresas com 100+ empregados; a proposta é continuidade e ampliação da fiscalização de uma lei já vigente.",
    "A União Europeia aprovou em 2023 a Diretiva de Transparência Salarial, com mecanismo semelhante de planos de ação corretivos, com prazo de implementação até 2026 nos Estados-membros.")
add("Lula (PT e coligação)", "Direitos", "2. Combater as Desigualdades > Regulamentação do uso de telas por faixa etária e regulamentação de plataformas de jogos (ECA Digital)",
    "Aprimoramento do ECA Digital com regulamentação de uso de telas por faixa etária e regulamentação das plataformas de jogos e ambientes digitais voltados a crianças e adolescentes.", "🟡",
    "Tema legitimamente contestado: de um lado, a proteção de crianças no ambiente digital tem amparo no ECA e na Lei 14.811/2024 (ECA Digital); de outro, regras de uso de telas por faixa etária levantam debate sobre o limite entre proteção infantil e responsabilidade parental, além de risco de regulação excessivamente ampla sobre conteúdo lícito.",
    "A União Europeia (DSA) e o Reino Unido (Online Safety Act 2023) adotaram regras de verificação de idade e restrição de conteúdo para menores; Austrália aprovou em 2024 banimento de redes sociais para menores de 16 anos, medida mais restritiva que a proposta brasileira.")
add("Lula (PT e coligação)", "Direitos", "2. Combater as Desigualdades > Regulamentação do direito de negociação coletiva no setor público",
    "Implementação de regulamentação para negociação coletiva de servidores públicos, ampliando o modelo já usado com a Mesa Nacional de Negociação Permanente.", "🟡",
    "Tema legitimamente contestado: negociação coletiva no setor público não tem vedação constitucional explícita, mas historicamente encontra resistência por impactar diretamente a Lei de Responsabilidade Fiscal e o teto de gastos com pessoal (art. 169 CF); depende de desenho que preserve o controle orçamentário.",
    "Países como França, Espanha e Reino Unido têm longa tradição de negociação coletiva no setor público; nos EUA, o direito varia por estado (alguns proíbem greve de servidores). A OIT (Convenção 151) recomenda mecanismos de negociação coletiva para servidores públicos.")
add("Lula (PT e coligação)", "Segurança Pública", "3. Proteger a Vida > Programa Brasil Contra o Crime Organizado (R$10 bi via FIIS) e Pacto Nacional de Execução Penal",
    "Programa de R$ 10 bilhões do Fundo Nacional de Investimento em Infraestrutura Social para estados e municípios investirem em segurança, e novo pacto para o sistema prisional.", "🟢",
    "Programa de investimento e cooperação federativa, sem conflito jurídico aparente — mecanismo de repasse de recursos já usual entre entes federados.", "")
add("Lula (PT e coligação)", "Segurança Pública", "3. Proteger a Vida > Ampliação do uso de câmeras corporais por policiais, com padrões nacionais de gestão das imagens",
    "Estímulo ao uso de câmeras corporais pelas forças de segurança, com padronização nacional de gestão e preservação das imagens.", "🟢",
    "Medida de transparência e controle da atividade policial já testada e validada judicialmente em diversos estados brasileiros (STF determinou uso obrigatório no Rio de Janeiro na ADPF 635).",
    "Amplamente adotado nos EUA desde 2014-2015 (pós-Ferguson) com evidências mistas de redução de uso da força; Reino Unido e Austrália também adotam. Estudos (Cambridge, Ariel et al.) mostram redução de reclamações contra policiais quando o uso é consistente.")
add("Lula (PT e coligação)", "Segurança Pública", "3. Proteger a Vida > Segurança na Amazônia Legal — Forças Integradas de Combate ao Crime Organizado (FICCOs) e cooperação via OTCA",
    "Consolidação das FICCOs como política de Estado, com Forças Armadas nas fronteiras amazônicas e cooperação internacional via Organização do Tratado de Cooperação Amazônica.", "🟢",
    "Cooperação internacional institucionalizada por tratado já vigente (OTCA, 1978) e mobilização das Forças Armadas amparada pela LC 97/1999 (atribuições subsidiárias).", "")
add("Lula (PT e coligação)", "Direitos", "3. Proteger a Vida > Política Nacional de Migrações, Refúgio e Apatridia (PNMRA) — política migratória humanista",
    "Plena implementação da PNMRA, com acolhimento de migrantes e refugiados e combate à xenofobia.", "🟡",
    "Tema legitimamente contestado: a Lei de Migração (13.445/2017) já ampara uma política de acolhimento baseada em direitos humanos; o debate sobre o grau de abertura migratória é uma escolha de política pública legítima, com defensores apontando ganhos demográficos e econômicos, e críticos levantando preocupações sobre capacidade de absorção de serviços públicos em regiões de fronteira.",
    "Comparável às políticas de acolhimento do Canadá e da Alemanha (2015-16); contrasta com o enrijecimento migratório nos EUA e em parte da União Europeia desde 2016.")
add("Lula (PT e coligação)", "Educação", "4. Garantir Direito à Educação > Piso Nacional do Magistério, Pé-de-Meia Licenciatura e Bolsa Mais Professores",
    "Manutenção do piso salarial do magistério e programas de incentivo à formação e fixação de professores em regiões carentes.", "🟢",
    "Piso Nacional do Magistério já é lei (Lei 11.738/2008); os demais são programas de fomento sem entrave jurídico.", "")
add("Lula (PT e coligação)", "Educação", "4. Garantir Direito à Educação > Expansão de 111 novos Institutos Federais e criação do Partiu IF",
    "Expansão da rede de institutos federais de educação técnica com 111 novos campi e cursinho preparatório gratuito (Partiu IF) para ingresso nos IFs.", "🟢",
    "Expansão de rede pública de ensino técnico, sem controvérsia jurídica.", "")
add("Lula (PT e coligação)", "Educação", "4. Garantir Direito à Educação > MEC Livros e MEC Idiomas — acesso via celular a leitura e idiomas",
    "Plataformas digitais gratuitas de acesso a livros e cursos de idiomas (inglês e espanhol) via celular.", "🟢",
    "Iniciativa de política educacional sem controvérsia.", "")
add("Lula (PT e coligação)", "Saúde", "5. Fortalecer a Saúde > Farmácia Popular ampliado para 41 medicamentos gratuitos + inclusão de exames laboratoriais",
    "Ampliação do programa Farmácia Popular, 100% gratuito, incluindo exames laboratoriais e de monitoramento de doenças crônicas.", "🟢",
    "Ampliação de política pública consolidada desde 2004, sem entrave jurídico — trata-se de execução orçamentária.", "")
add("Lula (PT e coligação)", "Saúde", "5. Fortalecer a Saúde > Programa Dignidade Menstrual e ampliação de métodos contraceptivos de longa duração no SUS",
    "Distribuição gratuita de absorventes (dignidade menstrual) e ampliação do acesso a métodos contraceptivos modernos e de longa duração (implante subdérmico) pelo SUS.", "🟢",
    "A Lei 14.214/2021 (Programa de Proteção e Promoção da Saúde Menstrual) já ampara a distribuição gratuita de absorventes; a ampliação de métodos contraceptivos está dentro do escopo constitucional do planejamento familiar (art. 226, §7º CF).",
    "Escócia foi pioneira mundial (2020) em garantir acesso universal e gratuito a absorventes por lei; Quênia e Nova Zelândia adotaram políticas similares em escolas.")
add("Lula (PT e coligação)", "Saúde", "5. Fortalecer a Saúde > Complexo Econômico-Industrial da Saúde (CEIS) e soberania sanitária — Hemobrás e nacionalização de hemoderivados",
    "Fomento ao CEIS para reduzir dependência externa em insumos de saúde, incluindo conclusão da fábrica Hemobrás para produção nacional de hemoderivados.", "🟢",
    "Política industrial de saúde amparada pela Lei 13.833/2019 (Estratégia Nacional de Saúde do CEIS) — trata-se de política de substituição de importações em setor estratégico, sem entrave jurídico.",
    "A Índia é referência mundial em soberania farmacêutica via produção nacional de genéricos (sua indústria farmacêutica supre boa parte do mercado global de medicamentos essenciais); a pandemia de Covid-19 acelerou políticas similares na UE e nos EUA para reduzir dependência de insumos farmacêuticos ativos importados da China e da Índia.")
add("Lula (PT e coligação)", "Cultura", "6. Ampliar Cultura e Esporte > Regulamentação do streaming (VOD) para assegurar cota nacional de conteúdo",
    "Aprovação, no Congresso, de regulamentação do streaming (vídeo sob demanda) que assegure o Brasil como produtor e exportador de obras audiovisuais.", "🟡",
    "Tema legitimamente contestado: regulação de cotas de conteúdo nacional em plataformas de streaming é modelo já adotado em outros países e amparado pela competência da União para legislar sobre radiodifusão e serviços audiovisuais, mas gera debate entre defensores (proteção da produção nacional, geração de emprego no setor) e críticos (risco de encarecer serviços, ingerência regulatória sobre conteúdo digital).",
    "A União Europeia exige, desde a Diretiva de Serviços de Comunicação Audiovisual (2018), que ao menos 30% do catálogo de plataformas de streaming seja de conteúdo europeu; a França vai além, exigindo investimento direto de até 25% da receita local em produção nacional/europeia.")
add("Lula (PT e coligação)", "Cultura", "6. Ampliar Cultura e Esporte > Marco Legal dos Games — equiparação a criações culturais",
    "Reconhecimento legal dos jogos eletrônicos como criações culturais, com acesso a mecanismos de fomento da Lei Rouanet e Lei do Audiovisual.", "🟢",
    "Já sancionado como lei; trata-se de continuidade regulatória sem controvérsia jurídica.", "")
add("Lula (PT e coligação)", "Cultura", "6. Ampliar Cultura e Esporte > Bolsa Atleta e Universidade do Esporte",
    "Continuidade e ampliação do Bolsa Atleta (11 mil atletas contemplados) e implementação da Universidade do Esporte, já aprovada pelo Congresso.", "🟢",
    "Programas de fomento esportivo sem entraves jurídicos.", "")
add("Lula (PT e coligação)", "Infraestrutura", "7. Fortalecer o Direito à Cidade > Universalização do saneamento básico (água tratada e esgotamento sanitário)",
    "Continuidade dos investimentos (R$ 23,3 bi desde 2023) para universalizar acesso à água tratada e esgotamento sanitário, priorizando periferias.", "🟡",
    "O Marco Legal do Saneamento (Lei 14.026/2020) já estabelece meta de universalização até 2033 com 99% de cobertura de água e 90% de esgoto; a proposta reafirma a meta legal já existente sem detalhar mecanismo adicional de aceleração além do já previsto em lei — vaguidão quanto a como acelerar o cumprimento do marco vigente.", "")
add("Lula (PT e coligação)", "Infraestrutura", "7. Fortalecer o Direito à Cidade > Expansão de metrô/BRT e renovação de frotas de ônibus elétricos (233 km de metrôs/trens/VLT + 296 km de BRT)",
    "Investimentos em transporte coletivo de alta capacidade e eletrificação progressiva das frotas municipais (3.942 ônibus Euro 6, 203 elétricos).", "🟢",
    "Investimento em infraestrutura de transporte público, sem controvérsia jurídica.", "")
add("Lula (PT e coligação)", "Finanças Públicas", "8. Economia Sustentável > Regras de responsabilidade na concessão de crédito e controle de gastos em apostas online",
    "Manutenção de mecanismos de controle de gastos excessivos em apostas on-line e aprimoramento das regras de concessão responsável de crédito ao consumidor.", "🟡",
    "Tema legitimamente contestado: a regulamentação das apostas esportivas (Lei 14.790/2023) já existe, mas o controle de 'gastos excessivos' individuais em apostas online é medida ainda pouco detalhada — o texto não especifica se será via limites de valor, cadastro negativo ou autoexclusão, o que gera vaguidão sobre o mecanismo concreto e sua compatibilidade com a livre iniciativa.",
    "O Reino Unido implementa desde 2024 limites de aposta por faixa etária e verificação obrigatória de capacidade financeira (affordability checks) via UK Gambling Commission; a Itália proíbe publicidade de apostas desde 2018 (Decreto Dignità).")
add("Lula (PT e coligação)", "Desenvolvimento Econômico", "8. Economia Sustentável > Política de minerais críticos e terras raras — evitar exportação de matéria-prima sem beneficiamento",
    "Desenvolvimento de política específica para minerais críticos e terras raras, com estratégia de beneficiamento e agregação de valor para inserção soberana nas cadeias globais.", "🟡",
    "Legítima política industrial (não há vedação jurídica), mas o texto é vago quanto aos instrumentos concretos — não especifica se haverá restrição à exportação de minério bruto, cotas ou apenas incentivos fiscais ao beneficiamento local, o que pode gerar atrito com regras da OMC sobre restrições à exportação caso avance para medidas restritivas.",
    "A União Europeia aprovou o Critical Raw Materials Act (2024) com metas de 10% de extração, 40% de processamento e 25% de reciclagem doméstica até 2030; os EUA lançaram incentivos similares via Inflation Reduction Act. A China domina hoje ~90% do processamento global de terras raras, o que motiva essas políticas de diversificação em várias economias.")
add("Lula (PT e coligação)", "Meio Ambiente", "8. Economia Sustentável > Regulamentação do Sistema Brasileiro de Comércio de Emissões (SBCE) — mercado regulado de carbono",
    "Avanço na regulamentação do SBCE, já aprovado, articulado com os objetivos da Nova Indústria Brasil.", "🟢",
    "Já é lei (Lei 15.042/2024); a proposta trata da regulamentação infralegal necessária para operacionalização, sem entrave jurídico.",
    "O SBCE segue o modelo do EU Emissions Trading System (ETS), pioneiro desde 2005 e maior mercado de carbono do mundo; a China lançou seu próprio mercado nacional de carbono em 2021, hoje o maior em volume de emissões cobertas.")
add("Lula (PT e coligação)", "Desenvolvimento Econômico", "8. Economia Sustentável > Programa Conhecimento Brasil — repatriação e fixação de talentos científicos",
    "Programa para repatriar e fixar cientistas brasileiros no exterior (599 pesquisadores já aprovados de 2.500 interessados).", "🟢",
    "Programa de fomento científico sem controvérsia jurídica.",
    "Programas de 'brain gain' similares incluem o Thousand Talents Plan da China (desde 2008) e o Make Our Planet Great Again da França (2017, voltado a cientistas climáticos dos EUA pós-saída do Acordo de Paris); a Alemanha tem a Humboldt Professorship para atrair pesquisadores estrangeiros.")
add("Lula (PT e coligação)", "Infraestrutura", "8. Economia Sustentável > Exigência de conteúdo local e contrapartidas de capacidade computacional para instalação de datacenters em solo brasileiro",
    "Instalação de datacenters de IA no Brasil condicionada a contrapartidas de conteúdo local e reserva de capacidade computacional para o mercado interno, além de salvaguardas socioambientais obrigatórias (eficiência energética, fontes renováveis).", "🟡",
    "Tema legitimamente contestado: a exigência de conteúdo local e reserva de capacidade computacional para investidores estrangeiros pode ser questionada perante a OMC (Acordo TRIMs, que veda medidas de investimento com efeito de restrição ao comércio) caso implementada como condição obrigatória, e não como incentivo; defensores argumentam que soberania digital e proteção de recursos hídricos/energéticos locais justificam a exigência, dado o alto consumo de água e energia de datacenters de IA.",
    "A Índia exige armazenamento local de dados financeiros e fiscais (data localization) desde 2018; a China exige que dados de cidadãos chineses sejam processados em território nacional (Lei de Segurança de Dados, 2021). Datacenters de IA nos EUA e Irlanda já geram disputas locais por consumo de água e energia.")
add("Lula (PT e coligação)", "Reforma Institucional", "8. Economia Sustentável > Fundo Nacional de Desenvolvimento Regional — substituição da guerra fiscal do ICMS",
    "Regulamentação do Fundo Nacional de Desenvolvimento Regional, criado pela reforma tributária, para substituir incentivos fiscais estaduais (guerra fiscal do ICMS) por transferências federais.", "🟢",
    "Já previsto na EC 132/2023 (reforma tributária); trata-se de regulamentação infraconstitucional de dispositivo constitucional já aprovado.", "")
add("Lula (PT e coligação)", "Agropecuária", "9. Segurança Alimentar > Imposto Seletivo sobre produtos nocivos à saúde (reforma tributária) e regras de publicidade infantil de alimentos",
    "Uso do Imposto Seletivo, previsto na reforma tributária, para desestimular consumo de produtos nocivos à saúde, além de regras de publicidade que evitem indução ao consumo desses produtos.", "🟡",
    "O Imposto Seletivo já está previsto na EC 132/2023 e será regulamentado por lei complementar — a aplicação a alimentos ultraprocessados depende de definição ainda pendente no Congresso, e regras de publicidade voltadas a crianças esbarram no debate legítimo entre proteção à saúde pública e liberdade de expressão comercial (ADI já discutiu tema similar com a Resolução Anvisa/CONANDA 163/2014).",
    "O México cobrou imposto sobre bebidas açucaradas desde 2014, com redução de consumo estimada em 7-12%; o Reino Unido tem o Soft Drinks Industry Levy desde 2018; o Chile adota rotulagem de advertência ('sellos negros') combinada com restrição de publicidade infantil desde 2016, modelo frequentemente citado como referência regional.")
add("Lula (PT e coligação)", "Agropecuária", "9. Segurança Alimentar > Continuidade da reforma agrária — assentamento de famílias acampadas e estruturação de assentamentos",
    "Continuidade da política de reforma agrária, com assentamento de famílias acampadas e ampliação do crédito fundiário.", "🟡",
    "Tema legitimamente contestado: a reforma agrária tem amparo constitucional expresso (art. 184-186 CF, função social da propriedade), mas o ritmo, os critérios de desapropriação e o método de assentamento são objeto de disputa política recorrente entre defensores da reforma agrária como instrumento de justiça social e setores que veem insegurança jurídica para a produção rural.", "")
add("Lula (PT e coligação)", "Agropecuária", "9. Segurança Alimentar > Rastreabilidade individual do rebanho do nascimento ao abate",
    "Implementação de sistemas de rastreabilidade individual do rebanho para atender exigências de mercados internacionais.", "🟢",
    "Medida técnica sem controvérsia jurídica, alinhada a exigências sanitárias internacionais de exportação.",
    "A União Europeia exige rastreabilidade individual bovina desde 1997 (pós-crise da 'vaca louca'); a Austrália opera o National Livestock Identification System (NLIS) como padrão-ouro mundial de rastreabilidade pecuária.")
add("Lula (PT e coligação)", "Infraestrutura", "10. Segurança Energética > Luz do Povo — gratuidade da conta de luz até 80 kWh/mês para famílias do Cadastro Único",
    "Ampliação da Tarifa Social de energia (Luz do Povo), com gratuidade da conta de luz para famílias de baixa renda com consumo até 80 kWh/mês (60 milhões de pessoas atendidas).", "🟢",
    "Ampliação de política de tarifa social já amparada pela Lei 12.212/2010, dentro da competência regulatória do setor elétrico.", "")
add("Lula (PT e coligação)", "Infraestrutura", "10. Segurança Energética > Gás do Povo — recarga gratuita de botijão de GLP para famílias de baixa renda",
    "Substituição e ampliação do Auxílio Gás pelo Gás do Povo, com recarga gratuita de botijão de 13kg para famílias de baixa renda (15 milhões de famílias atendidas).", "🟢",
    "Programa de transferência de benefício em espécie, sem controvérsia jurídica — trata-se de política de combate à pobreza energética.", "")
add("Lula (PT e coligação)", "Infraestrutura", "10. Segurança Energética > Lei do Combustível do Futuro — ampliação do mandato de mistura obrigatória (E32 e B15)",
    "Ampliação do mandato de mistura obrigatória de biocombustíveis: etanol na gasolina de 27% para 32% (E32) e biodiesel no diesel de 10% para 15% (B15).", "🟡",
    "Já é lei (Lei 14.993/2024, Combustível do Futuro); a discussão sobre o ritmo de elevação do mandato é legitimamente contestada entre a indústria automotiva (compatibilidade de motores, custo de adaptação) e o setor de biocombustíveis (segurança energética, redução de emissões e apoio ao agronegócio).",
    "Os EUA têm o Renewable Fuel Standard (RFS) com mandatos de mistura desde 2005; a União Europeia estabelece metas via Diretiva de Energias Renováveis (RED II/III). O Brasil já tem um dos mandatos de mistura de etanol mais altos do mundo.")
add("Lula (PT e coligação)", "Meio Ambiente", "11. Sustentabilidade Ambiental > Fundo Florestas Tropicais para Sempre (TFFF) — mecanismo de remuneração por floresta em pé",
    "Lançamento na COP30 do TFFF, fundo multilateral que remunera países por hectares de floresta tropical conservada, com piso de 20% dos recursos para povos indígenas.", "🟢",
    "Mecanismo multilateral voluntário, sem impacto normativo interno controverso — depende de adesão de países investidores e captação de capital privado, com governança ainda em estruturação.",
    "É um mecanismo inédito no mundo — não há precedente direto de fundo global de remuneração por floresta em pé nessa escala (meta de US$ 125 bi). Mobilizou US$ 6,7 bi em compromissos iniciais (Noruega, Brasil, Indonésia, entre outros) e terá o Banco Mundial como fiduciário provisório.")
add("Lula (PT e coligação)", "Meio Ambiente", "11. Sustentabilidade Ambiental > Lei do RG Animal, ProPatinhas, SinPatinhas e Lei AMAR — arcabouço de proteção animal",
    "Conjunto de leis e programas de proteção animal: RG Animal (identificação), ProPatinhas (castração), SinPatinhas (cadastro de cães/gatos) e Lei AMAR (proteção em emergências), com aumento de multas por maus-tratos a até R$ 1 milhão.", "🟢",
    "Arcabouço já sancionado, consistente com a proteção constitucional contra crueldade animal (art. 225, §1º, VII, CF).", "")
add("Lula (PT e coligação)", "Meio Ambiente", "11. Sustentabilidade Ambiental > Pagamento por Serviços Ambientais (PSA) e reconhecimento legal da restauração biocultural",
    "Aprimoramento de programas de PSA voltados à biodiversidade e reconhecimento legal da restauração biocultural como estratégia de Estado distinta da restauração florestal convencional.", "🟢",
    "PSA já é instrumento previsto na Política Nacional de Pagamento por Serviços Ambientais (Lei 14.119/2021); reconhecimento da restauração biocultural é inovação conceitual sem entrave jurídico aparente.", "")
add("Lula (PT e coligação)", "Trabalho e Emprego", "12. Valorizar o Trabalho > Plataforma Pública Nacional de Empregabilidade com IA (rede SINE)",
    "Expansão da rede SINE com plataforma de empregabilidade baseada em IA, integrando vagas, cursos, certificações e orientação profissional.", "🟢",
    "Modernização de serviço público de emprego já existente, sem controvérsia jurídica.", "")
add("Lula (PT e coligação)", "Trabalho e Emprego", "12. Valorizar o Trabalho > Fortalecimento da Economia Popular e Solidária — Lei Paul Singer",
    "Fortalecimento da economia popular e solidária (cooperativas, catadores, economia do cuidado) com base na Lei Paul Singer, recém-aprovada.", "🟢",
    "Já é lei; trata-se de continuidade regulatória e de fomento, sem entrave jurídico.", "")
add("Lula (PT e coligação)", "Finanças Públicas", "12. Valorizar o Trabalho > Reestruturação da base de financiamento da Previdência Social",
    "Busca por diversificação das fontes de custeio da Previdência e mecanismos contributivos mais flexíveis para trajetórias ocupacionais descontínuas.", "🟡",
    "Tema legítimo mas vago: o texto não especifica quais novas fontes de financiamento serão adotadas nem como equacionar a sustentabilidade fiscal da Previdência após a Reforma de 2019 (EC 103), deixando em aberto se haverá aumento de alíquotas, novas contribuições ou apenas reorganização administrativa.", "")
add("Lula (PT e coligação)", "Política Externa", "13. Soberania Nacional > Reforma da OMC e da arquitetura financeira internacional (FMI, Banco Mundial, bancos multilaterais)",
    "Defesa da reforma e fortalecimento da OMC (retomada do mecanismo de solução de controvérsias) e democratização do FMI, Banco Mundial e fortalecimento de bancos como NDB (BRICS) e CAF.", "🟡",
    "Posição de política externa legítima e sem vinculação jurídica interna — depende inteiramente de negociação multilateral e não é implementável unilateralmente pelo Brasil; trata-se de objetivo diplomático de longo prazo, não de proposta com efeito jurídico direto.", "")
add("Lula (PT e coligação)", "Política Externa", "13. Soberania Nacional > Governança internacional para tecnologias digitais e IA baseada em soberania digital",
    "Liderança na construção de governança internacional para IA e tecnologias digitais, baseada em soberania digital, proteção de dados e regulamentação democrática de plataformas.", "🟡",
    "Objetivo de política externa vago quanto a mecanismos concretos — não especifica se buscará tratado internacional, fórum multilateral existente (ONU, G20) ou coalizão de países; a regulamentação de IA por si é tema ainda em disputa global, sem consenso sobre modelo (UE com AI Act restritivo vs. EUA com abordagem mais permissiva).", "")

# ===== Sessão C parte 2 — releitura completa de Ronaldo Caiado (PSD), 16/08/2026 =====
# Auditoria por subtítulo (26 TEMAS numerados, cabeçalho "TEMA N · TÍTULO" no corpo).
# 39 propostas catalogadas anteriormente + propostas novas identificadas nesta sessão.

add(C_CAIADO, "Reforma Institucional", "Tema 1 > Princípio do 'não repetir' — identidade digital única e direito de não reapresentar ao governo informação já constante em base pública",
    "No método de governo, compartilhar cadastros, serviços administrativos e dados entre órgãos, dando ao cidadão identidade digital, canal único de atendimento e direito de não reapresentar informação que o governo já possua, observadas privacidade e segurança.",
    "🟢",
    "Consistente com a LGPD e com a infraestrutura já existente do gov.br; não há entrave jurídico à obrigação de reaproveitamento de dados entre órgãos públicos, desde que respeitados os limites de proteção de dados pessoais.",
    "Conhecido como 'princípio do não repetir' (once-only principle) na União Europeia, formalizado no Single Digital Gateway Regulation (2018); a Estônia implementa o mesmo conceito desde os anos 2000 via sua infraestrutura X-Road.")

add(C_CAIADO, "Reforma Institucional", "Tema 3 > Padrões de integridade, quarentena e verificação prévia de conflitos de interesse para altas autoridades e dirigentes de estatais",
    "Instituir verificação prévia de integridade e conflitos de interesse, quarentena quando necessária, agenda pública, declaração de interesses e acompanhamento de conduta para dirigentes superiores e empresas estatais.",
    "🟢",
    "Medida de governança já parcialmente prevista em normas de conflito de interesses (Lei 12.813/2013) para o Executivo federal; a proposta amplia o escopo a dirigentes de estatais, sem inconstitucionalidade aparente.",
    "Comparável aos períodos de 'cooling-off' (quarentena) previstos no Ethics in Government Act dos EUA e ao Advisory Committee on Business Appointments (ACOBA) do Reino Unido, que regulam a transição de altos funcionários públicos para o setor privado.")

add(C_CAIADO, "Finanças Públicas", "Tema 4 > Revisão de subsídios, subvenções e benefícios tributários com prazo, avaliação independente e extinção automática quando sem resultado",
    "Exigir prazo, objetivo, beneficiário, estimativa de custo, contrapartida e avaliação independente para subsídios e benefícios tributários; os sem resultado ou incompatíveis com prioridades nacionais serão reduzidos ou encerrados.",
    "🟢",
    "Mecanismo de 'sunset clause' (cláusula de expiração automática) é tecnicamente viável via lei ordinária ou mesmo via LDO/PLOA, sem entrave constitucional; depende de vontade política para ser efetivamente implementado, já que o Brasil tem histórico de renovar benefícios tributários sem reavaliação.",
    "Prática consolidada em países da OCDE: o Chile publica anualmente um 'Informe de Gasto Tributario' com avaliação sistemática; nos EUA, diversas leis orçamentárias estaduais preveem sunset clauses obrigatórias para incentivos fiscais.")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Criação do Ministério da Segurança Pública e do Sistema Integrado de Proteção à Soberania Nacional",
    "Criar o Ministério da Segurança Pública e o Conselho Estratégico Nacional de Segurança Pública e Combate ao Terrorismo Doméstico, além do Sistema Integrado de Proteção à Soberania Nacional (comandos de combate ao terrorismo doméstico, de fronteiras, inteligência criminal e academia de formação).",
    "🟢",
    "Reorganização institucional viável por lei ordinária e reforma administrativa; a criação de um ministério dedicado não encontra óbice constitucional, cabendo ao Congresso aprovar a estrutura e o orçamento correspondentes.",
    "Reorganização análoga à criação do Department of Homeland Security nos EUA após os atentados de 11/9/2001, que consolidou agências de segurança e fronteira sob um único guarda-chuva institucional.")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Reincidência qualificada com execução imediata da pena durante o julgamento do recurso em segunda instância",
    "Instituir a reincidência qualificada com aumento das penas mínimas, regime inicial fechado obrigatório e execução imediata da pena durante o julgamento do recurso em segunda instância, com forte restrição a saída temporária, livramento condicional e progressão de regime.",
    "🔴",
    "O STF já pacificou esse ponto em controle concentrado: nas ADCs 43, 44 e 54 (julgamento concluído em 07/11/2019), a Corte decidiu que a execução da pena antes do trânsito em julgado viola o princípio da presunção de inocência (art. 5º, LVII, CF), cláusula pétrea. Uma lei ordinária que reintroduza a execução provisória da pena colidiria frontalmente com essa jurisprudência vinculante; a via juridicamente cabível para reverter o entendimento seria uma nova composição do STF alterar seu próprio precedente, não legislação ordinária.",
    "Não há paralelo internacional relevante a comparar aqui — trata-se de um conflito interno entre a proposta e jurisprudência constitucional brasileira já consolidada, não de uma escolha de desenho institucional em aberto.")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Novo tipo penal para uso da advocacia na transmissão de ordens de organização criminosa, com pena mínima de 35 anos e perda do diploma",
    "Criar o crime de utilização da advocacia para transmissão de ordens de organização criminosa (novo tipo penal), com pena mínima de 35 anos de reclusão e perda do diploma de Direito, associado ao REDAD com monitoramento obrigatório de conversas com advogados.",
    "🟡",
    "O combate à cooptação da advocacia por organizações criminosas é legítimo e já encontra parâmetros em precedentes do STF sobre limitação excepcional do sigilo advogado-cliente em casos de indícios de participação delituosa. Mas o desenho amplo do tipo penal, somado ao monitoramento obrigatório e indiscriminado de todas as conversas com advogados, tensiona a inviolabilidade do exercício da advocacia (art. 133, CF, e art. 7º, Lei 8.906/94-EOAB) e o direito de defesa; o risco é capturar comunicação técnica legítima sob o mesmo regime da comunicação criminosa, exigindo desenho legislativo mais cirúrgico.",
    "A Itália adota o regime prisional especial 41-bis para chefias de máfia, que inclui restrições às comunicações com advogados sob supervisão — medida que gerou décadas de litígio perante a Corte Europeia de Direitos Humanos (CEDH) por tensionar o direito de defesa.")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Crime de enriquecimento incompatível para membros de organização criminosa com inversão do ônus da prova patrimonial",
    "Criar o crime de enriquecimento incompatível (20 anos de pena, dobrando para líderes) e a inversão do ônus da prova patrimonial para membros de organizações criminosas, cabendo ao interessado comprovar a origem lícita dos bens quando houver incompatibilidade patrimonial relevante.",
    "🟡",
    "A inversão do ônus da prova em matéria penal/patrimonial é tema legitimamente contestado: o STF já validou mecanismos de perdimento de bens com lógica similar em contextos específicos (ex.: Lei de Lavagem de Dinheiro), mas a generalização ampla da inversão do ônus levanta questionamentos sobre presunção de inocência e direito de propriedade, sendo compatível com a Constituição apenas se limitada a procedimento cível de perda de bens (in rem), não como prova de culpa penal.",
    "A Itália possui as 'misure di prevenzione patrimoniali' antimáfia, que permitem confisco de bens de suspeitos com inversão do ônus da prova em processo autônomo; a Colômbia tem a 'extinción de dominio', mecanismo similar validado por sua Corte Constitucional desde os anos 1990.")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Fundo Nacional de Combate ao Terrorismo Doméstico e Ramificações, com vedação a contingenciamento",
    "Instituir fundo financiado majoritariamente por bens recuperados de organizações criminosas, com recursos vinculados obrigatoriamente a segurança, prevenção às drogas e proteção de testemunhas, vedado o contingenciamento e a entrada no orçamento discricionário geral.",
    "🟡",
    "Legalmente viável via lei específica, mas cria mais uma vinculação orçamentária rígida, tema classicamente contestado por especialistas em finanças públicas que apontam o excesso de despesas vinculadas e fundos protegidos de contingenciamento como fator de rigidez fiscal no orçamento federal brasileiro.", "")

add(C_CAIADO, "Segurança Pública", "Tema 6 > SULPOL — agência permanente de cooperação policial sul-americana",
    "Propor aos países vizinhos a criação da SULPOL, agência permanente de cooperação policial sul-americana, integrando dados e formando núcleos conjuntos de investigação contra tráfico de drogas, armas, lavagem de dinheiro, cibercrime e tráfico de pessoas.",
    "🟢",
    "Proposta de cooperação internacional voluntária, sem entrave jurídico interno; depende de negociação diplomática e adesão dos países vizinhos, sem que o Brasil possa impor unilateralmente sua criação.",
    "Modelo direto da Europol, agência de cooperação policial da União Europeia criada em 1998, que integra dados criminais e coordena investigações conjuntas entre os países-membros.")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Sistema Nacional de Inteligência Criminal com integração de perfis genéticos e dados biométricos entre União, estados, Ministério Público e Judiciário",
    "Integrar bancos de dados da União, estados, DF, Ministério Público e Judiciário, reunindo antecedentes, mandados, vínculos criminosos, informações penitenciárias, perfis genéticos e dados biométricos, com uso de IA para cruzamento.",
    "🟡",
    "Perfis genéticos e dados biométricos são categoria de dado pessoal sensível sob a LGPD (art. 5º, II), exigindo salvaguardas robustas de finalidade, retenção e acesso; a proposta não detalha esses controles, o que é legitimamente contestável do ponto de vista de proteção de dados, embora o objetivo investigativo em si seja legítimo.",
    "O sistema Prüm da União Europeia permite o intercâmbio automatizado de perfis de DNA, impressões digitais e dados de registro de veículos entre países-membros para fins de cooperação policial, sob supervisão de proteção de dados.")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Secretaria Nacional da Segurança da Mulher e monitoramento nacional de agressores com botão de pânico",
    "Criar a Secretaria Nacional da Segurança da Mulher, da Criança e Minorias, e implantar monitoramento nacional de agressores submetidos a medidas protetivas, com botão de pânico, cadastro nacional e integração de boletins de ocorrência, decisões judiciais e chamadas de emergência.",
    "🟢",
    "Medida institucional e de política pública sem entrave jurídico, alinhada à Lei Maria da Penha e ao arcabouço já existente de medidas protetivas.",
    "A Espanha opera o VioGén, maior sistema de avaliação de risco de violência de gênero do mundo, com mais de três milhões de casos registrados desde 2007, integrando avaliação de risco algorítmica, monitoramento eletrônico de agressores e alertas automatizados entre forças policiais.")

add(C_CAIADO, "Segurança Pública", "Tema 6 > Lei Nacional do Gestor Público de Boa-Fé, protegendo decisões técnicas fundamentadas",
    "Aprovar Lei Nacional do Gestor Público de Boa-Fé, protegendo decisões técnicas regularmente fundamentadas e mantendo a responsabilização por dolo, fraude, corrupção, desvio de finalidade ou erro grosseiro.",
    "🟢",
    "Consolida e amplia lógica já introduzida pela reforma da Lei de Improbidade Administrativa (Lei 14.230/2021), que passou a exigir dolo específico para responsabilização por improbidade, criando uma espécie de 'porto seguro' (safe harbor) para decisões técnicas de boa-fé.", "")

add(C_CAIADO, "Agronegócio", "Tema 7 > Seguro rural paramétrico baseado em índices e monitoramento por satélite",
    "Desenvolver resseguro para eventos climáticos extremos e seguros paramétricos baseados em índices e monitoramento por satélite, com indenizações mais rápidas e objetivas, modernizando o Programa de Subvenção ao Prêmio do Seguro Rural.",
    "🟢",
    "Instrumento técnico-financeiro sem entrave jurídico, compatível com a regulação de seguros já existente no Brasil (SUSEP); depende de regulamentação técnica e capacidade orçamentária de subvenção.",
    "O seguro paramétrico via satélite é usado em larga escala em países em desenvolvimento: o Kilimo Salama (hoje ACRE Africa) no Quênia foi pioneiro, e a Índia opera o PMFBY (Pradhan Mantri Fasal Bima Yojana) com componente de índice climático para acelerar indenizações a pequenos agricultores.")

add(C_CAIADO, "Agronegócio", "Tema 7 > Modernizar regras para edição genética e novas técnicas de melhoramento vegetal e animal",
    "Implantar Programa Nacional de Biotecnologia Tropical e modernizar as regras para edição genética e novas técnicas de melhoramento, fortalecendo cultivares adaptadas às mudanças climáticas.",
    "🟡",
    "Tema legitimamente contestado internacionalmente: não há consenso científico-regulatório único sobre como tratar organismos com edição genética (sem inserção de DNA exógeno) frente aos transgênicos tradicionais.",
    "A União Europeia, por decisão do Tribunal de Justiça (TJUE, 2018), equipara organismos geneticamente editados aos transgênicos, sujeitando-os ao regime mais restritivo da Diretiva de OGMs; já os EUA, a Argentina e o próprio Brasil (via CTNBio, desde 2018) adotam abordagem mais permissiva quando não há inserção de material genético exógeno, tratando-os fora do regime transgênico.")

add(C_CAIADO, "Ciência e Tecnologia", "Tema 8 > Marco legal de IA centrado no uso, no dano e no risco concreto, com coordenação central leve",
    "Adotar marco legal de inteligência artificial centrado no uso, no dano e no risco concreto, com transparência, responsabilização e não discriminação, supervisão de reguladores setoriais e coordenação central leve, evitando 'licenciar a matemática'.",
    "🟡",
    "Opção regulatória legítima, mas contestada globalmente: não há modelo único consolidado de regulação de IA. A escolha por regulação setorial leve, em vez de um regime unificado baseado em categorias de risco pré-definidas, é uma decisão de desenho institucional em aberto, com prós (menos custo de conformidade, mais espaço para inovação) e contras (menor previsibilidade e proteção uniforme de direitos).",
    "Contrasta com o AI Act da União Europeia, que estabelece categorias de risco pré-definidas com obrigações ex ante (inclusive proibições para certos usos); a proposta do Caiado se aproxima mais da abordagem setorial e menos prescritiva historicamente adotada pelos EUA. O Brasil discute o tema no PL 2338/2023, ainda sem modelo definido.")

add(C_CAIADO, "Ciência e Tecnologia", "Tema 8 > Autoridade nacional de cibersegurança com independência técnica, mandato e orçamento próprios",
    "Criar autoridade nacional de cibersegurança com independência técnica, mandato e orçamento; estabelecer padrões auditáveis e notificação de incidentes para infraestruturas críticas.",
    "🟢",
    "Reorganização institucional sem entrave jurídico, compatível com a Estratégia Nacional de Segurança Cibernética (E-Ciber) já existente; depende de lei criando o órgão com autonomia efetiva.",
    "Modelo comparável à CISA (Cybersecurity and Infrastructure Security Agency) dos EUA e ao NCSC (National Cyber Security Centre) do Reino Unido, ambas autoridades nacionais dedicadas com mandato de proteção de infraestrutura crítica.")

add(C_CAIADO, "Cultura", "Tema 9 > Regras para uso de obras protegidas por direitos autorais em sistemas de Inteligência Artificial",
    "Modernizar regras de licenciamento, transparência de remuneração e gestão coletiva de direitos autorais, estabelecendo regras para uso de obras em sistemas de IA, respeitando inovação e liberdade de criação.",
    "🟡",
    "Tema legitimamente contestado e ainda sem solução consolidada em nenhuma jurisdição relevante quanto ao uso de obras protegidas para treinamento de modelos de IA.",
    "A União Europeia permite mineração de texto e dados (text and data mining) com direito de 'opt-out' dos titulares (Diretiva 2019/790, art. 4º); nos EUA, o tema segue em disputa judicial sob a doutrina do fair use, com casos emblemáticos como The New York Times vs. OpenAI/Microsoft ainda em tramitação.")

add(C_CAIADO, "Energia", "Tema 12 > Revisão de subsídios e encargos da conta de luz com transferência progressiva para o orçamento público",
    "Rever, de forma gradual e transparente, os subsídios e encargos embutidos na conta de luz, com prazo de vigência e avaliação periódica, transferindo progressivamente para o orçamento público, mediante decisão do Congresso, as políticas de natureza social ou setorial não vinculadas ao funcionamento do sistema elétrico.",
    "🟢",
    "Medida tecnicamente sólida e já defendida por reguladores e especialistas do setor elétrico brasileiro (ANEEL, EPE); não há entrave jurídico, mas depende de aprovação legislativa para migrar despesas de fora da tarifa para o orçamento geral.",
    "Prática de separação ('unbundling') entre custo técnico da energia e políticas sociais/setoriais é recomendada por reguladores europeus para reduzir distorções tarifárias, sendo adotada em graus variados em reformas de mercado de energia na UE.")

add(C_CAIADO, "Infraestrutura", "Tema 15 > Remoção de barreiras regulatórias para investimento direto de fundos de pensão e seguradoras em infraestrutura",
    "Remover barreiras que impedem fundos de pensão e seguradoras de investir diretamente em infraestrutura por decisão própria, com governança técnica protegida de indicações políticas e tratamento regulatório e tributário adequado ao investidor de longo prazo.",
    "🟡",
    "Tema legitimamente contestado: a flexibilização das regras prudenciais de investimento de fundos de pensão (hoje reguladas pela Resolução CMN/CNPC) para permitir maior exposição direta a projetos de infraestrutura envolve trade-off entre diversificação de financiamento de longo prazo e risco de concentração/governança para os participantes dos fundos.",
    "O modelo canadense dos grandes fundos de pensão públicos (conhecidos como 'Maple Eight': CPPIB, CDPQ, OTPP, entre outros) é referência mundial em investimento direto de fundos de pensão em infraestrutura global, com governança técnica blindada de ingerência política.")

add(C_CAIADO, "Mineração", "Tema 17 > Estratégia Nacional de Minerais Críticos e Materiais Avançados",
    "Definir minerais prioritários, vulnerabilidades, reservas, demanda industrial e metas de processamento, reciclagem e pesquisa, integrando MME, MDIC, MCTI, Defesa, Itamaraty, BNDES, Finep e Serviço Geológico em governança permanente.",
    "🟢",
    "Política industrial e de planejamento estratégico sem entrave jurídico, dentro da competência do Executivo para coordenar política mineral e industrial.",
    "Equivalente ao Critical Raw Materials Act da União Europeia (2024) e à Critical Minerals Strategy dos Estados Unidos, ambos voltados a reduzir dependência externa em minerais essenciais para transição energética, defesa e tecnologia.")

add(C_CAIADO, "Mineração", "Tema 17 > Sistema de origem e cadeia de custódia para ouro e minerais de alto risco",
    "Criar sistema de origem e cadeia de custódia para ouro e minerais de alto risco, integrando notas fiscais, imagens, logística e inteligência financeira, e responsabilizar compradores e financiadores do garimpo ilegal.",
    "🟢",
    "Medida de rastreabilidade sem entrave jurídico, alinhada ao combate ao garimpo ilegal em terras indígenas e unidades de conservação já previsto em lei; depende de capacidade de fiscalização efetiva para funcionar.",
    "Modelo comparável à OECD Due Diligence Guidance for Responsible Supply Chains of Minerals e à Seção 1502 da lei Dodd-Frank dos EUA (conflict minerals rule), que exigem rastreabilidade de minerais provenientes de zonas de conflito ou extração ilegal.")

add(C_CAIADO, "Direitos das Mulheres", "Tema 19 > Selo 'Empresa pela Igualdade' para reconhecer equidade de gênero nas empresas",
    "Criar o Selo 'Empresa pela Igualdade', com critérios públicos, para reconhecer empresas que promovam equidade de gênero e condições dignas, inclusive na contratação e permanência de mulheres periféricas, mães atípicas e mulheres acima de 50 anos.",
    "🟢",
    "Instrumento de certificação voluntária sem entrave jurídico, complementar à legislação de igualdade remuneratória (Lei 14.611/2023).",
    "A Islândia exige certificação obrigatória de igualdade salarial (Equal Pay Certification) desde 2018 para empresas com mais de 25 funcionários; a União Europeia aprovou em 2023 a Diretiva de Transparência Salarial, com obrigações de divulgação de disparidades de remuneração entre gêneros.")

add(C_CAIADO, "Região Amazônica", "Tema 23 > Rede Amazônica de Biotecnologia, Nanotecnologia, Propriedade Intelectual e Repartição de Benefícios",
    "Criar rede conectando universidades, institutos, empresas, comunidades tradicionais e órgãos federais para bioprospecção, pesquisa aplicada e transferência tecnológica, respeitando patrimônio genético, conhecimento tradicional e repartição de benefícios.",
    "🟢",
    "Proposta institucional alinhada à legislação já existente sobre acesso ao patrimônio genético e repartição de benefícios (Lei 13.123/2015), sem entrave jurídico adicional.",
    "Corresponde ao arcabouço do Protocolo de Nagoya, tratado internacional no âmbito da Convenção sobre Diversidade Biológica (CDB) que regula acesso a recursos genéticos e repartição justa e equitativa de benefícios, já internalizado no ordenamento brasileiro.")

add(C_CAIADO, "Saúde", "Tema 25 > Estratégias de redução de danos e prevenção de intoxicações no cuidado a álcool e outras drogas",
    "Incorporar estratégias de redução de danos, vigilância epidemiológica, monitoramento de novas substâncias e fortalecimento da capacidade de resposta das emergências no enfrentamento ao uso prejudicial de álcool e outras drogas.",
    "🟡",
    "Tema legitimamente contestado e, notavelmente, em tensão interna com a linha punitivista adotada no Tema 6 (Segurança Pública), que trata o tráfico de drogas como equiparável a terrorismo doméstico. A saúde pública adota aqui uma abordagem de redução de danos, enquanto a segurança pública do mesmo plano de governo adota abordagem repressiva — as duas lógicas não são per se incompatíveis (podem coexistir como repressão ao tráfico + cuidado ao usuário), mas o plano não explicita como articulá-las.",
    "Portugal descriminalizou a posse de drogas para uso pessoal em 2001, com foco em tratamento e redução de danos, modelo frequentemente citado como referência internacional; contrasta com abordagens mais punitivas historicamente adotadas nos EUA ('guerra às drogas').")

add(C_CAIADO, "Saúde", "Tema 25 > Rede Nacional de Terapias Avançadas (CAR-T e terapia gênica) e acordos de compartilhamento de risco para medicamentos de alto custo",
    "Criar Rede Nacional de Terapias Avançadas, com centros credenciados para pesquisa, produção, infusão e seguimento de terapia celular e gênica (CAR-T), e adotar acordos de compartilhamento de risco e pagamento por desempenho para terapias de alto custo com incerteza de efetividade.",
    "🟢",
    "Proposta de organização assistencial e negociação de preços sem entrave jurídico, compatível com a Lei 8.080/90 (SUS) e com o arcabouço de incorporação tecnológica pela Conitec.",
    "O NHS britânico oferece terapias CAR-T por meio de centros credenciados desde 2018; managed entry agreements (acordos de compartilhamento de risco) são usados de forma consolidada pelo NICE (Reino Unido) e pela AIFA (Itália) para viabilizar acesso a medicamentos de alto custo com incerteza de efetividade.")

# ===== Sessão D: releitura completa Bolsonaro (PL) — lacunas identificadas via auditoria índice temático =====

add("Flávio Bolsonaro (PL)", "Direitos das Mulheres",
    "Brasil por Elas > Bônus de internet, Escola Brasil por Elas e Mais Trabalho para Elas",
    "Oferecer pacotes de internet subsidiados a mulheres, criar a 'Escola Brasil por Elas' (maior programa gratuito de capacitação feminina da América Latina, com cursos em parceria com o Sistema S) e um sistema de intermediação de emprego integrado a banco de dados de RH de empresas.",
    "🟡",
    "Programas de subsídio e capacitação direcionados por gênero são juridicamente viáveis (ações afirmativas são compatíveis com o princípio da igualdade material, art. 5º CF, conforme jurisprudência do STF sobre políticas de cotas). O ponto fraco é técnico: não há indicação de fonte de custeio para o subsídio de internet nem meta numérica de capacitação, o que é comum a praticamente todo o eixo 'Brasil por Elas'.",
    "Programas de conectividade subsidiada por gênero têm paralelo no México (Internet para el Bienestar, embora não segmentado por sexo) e no Quênia (DigiFarm, com foco em mulheres rurais). Bancos de dados de RH integrados ao Estado para intermediação de emprego seguem o modelo do serviço público de emprego alemão (Bundesagentur für Arbeit)."
    )

add("Flávio Bolsonaro (PL)", "Finanças Públicas",
    "Brasil por Elas / Brasil Mais Barato > Orientação financeira via CAIXA (mulheres e famílias endividadas)",
    "Ampliar a orientação financeira pela rede da CAIXA para ajudar mulheres e famílias endividadas a organizar o orçamento, sair do endividamento e se proteger do impacto das apostas online.",
    "🟢",
    "Educação financeira estatal via banco público é medida legalmente simples, sem controvérsia jurídica relevante, e já existe em programas do Banco Central (Programa de Educação Financeira, ENEF).",
    "Reino Unido (MoneyHelper, serviço público de orientação financeira gratuita) e Cingapura (MoneySense) são referências internacionais de programas estatais de educação financeira em larga escala."
    )

add("Flávio Bolsonaro (PL)", "Direitos das Mulheres",
    "Brasil por Elas > Casa Segura (acolhimento a mulheres em situação de violência e escritura da casa própria no nome da mulher)",
    "Ampliar espaços de acolhimento para mulheres em situação de violência doméstica e assessorar a obtenção da escritura da casa própria no nome da mulher como instrumento de autonomia patrimonial.",
    "🟢",
    "Medida já testada: o próprio texto cita que, no governo Bolsonaro, 90% dos títulos de propriedade rural entregues foram destinados a mulheres. Titulação preferencial em nome da mulher é prática já adotada em programas habitacionais brasileiros (Minha Casa Minha Vida) sem contestação jurídica relevante.",
    "Titulação de terra em nome da mulher como política de proteção patrimonial contra violência doméstica é recomendada pela ONU Mulheres e foi usada em larga escala na reforma agrária colombiana pós-acordo de paz de 2016."
    )

add("Flávio Bolsonaro (PL)", "Saúde",
    "Brasil por Elas > Saúde para Elas (prevenção, prontuário integrado, unidades móveis)",
    "Ampliar atendimento preventivo à saúde da mulher (câncer, menopausa, gestação, endometriose, saúde bucal), com prontuário eletrônico integrado e Unidades Móveis de Saúde da Mulher (ônibus/barcos adaptados) para regiões de difícil acesso.",
    "🟢",
    "Expansão de atenção primária à saúde da mulher dentro do SUS não exige mudança legislativa; unidades móveis de saúde já são usadas em programas estaduais (ex.: Amazônia Legal). O prontuário eletrônico integrado depende de sua interoperabilidade observar a LGPD, o que o texto já menciona.",
    "Unidades móveis de saúde da mulher têm paralelo em programas de saúde itinerante na Austrália rural e no Canadá (regiões árticas), usados para levar exames preventivos a populações dispersas."
    )

add("Flávio Bolsonaro (PL)", "Assistência Social",
    "Brasil por Elas / Brasil que Prepara > Rede Nacional de Cuidado (centros-dia e atendimento domiciliar para idosos e pessoas com deficiência)",
    "Estruturar uma Rede Nacional de Cuidado, com centros-dia e atendimento domiciliar para idosos e pessoas com deficiência, em parceria com estados, municípios e organizações sociais.",
    "🟡",
    "Cuidado de longa duração não é hoje um direito social estruturado em lei federal brasileira (diferente da saúde e educação, que têm SUS e SUAS/FUNDEB como sistemas). Criar uma 'rede nacional' sem detalhar fonte orçamentária nem desenho institucional (novo sistema? ampliação do SUAS?) é tecnicamente vago, embora a necessidade seja real diante do envelhecimento populacional.",
    "Sistemas nacionais de cuidado de longa duração existem no Japão (Kaigo Hoken, seguro obrigatório desde 2000) e na Alemanha (Pflegeversicherung). O Uruguai criou o Sistema Nacional de Cuidados em 2015, primeiro da América Latina — referência mais próxima para o Brasil."
    )

add("Flávio Bolsonaro (PL)", "Assistência Social",
    "Brasil que Prepara > Casa Segura para Envelhecer, aplicativo de companhia e ampliação de instituições de longa permanência",
    "Criar o programa 'Casa Segura para Envelhecer' com subsídio à acessibilidade domiciliar para idosos de baixa renda, desenvolver aplicativo de companhia com alertas de perigo, e ampliar instituições de longa permanência (asilos).",
    "🟡",
    "Politicamente contestado apenas quanto à suficiência de recursos; juridicamente, subsídios habitacionais a idosos vulneráveis são compatíveis com o Estatuto do Idoso (Lei 10.741/2003, art. 3º). Falta detalhamento de valor do subsídio e critério de elegibilidade.",
    "Programas de adaptação domiciliar para idosos (aging in place) são política consolidada nos EUA (via Medicaid Home and Community-Based Services) e em Portugal (Rede Nacional de Cuidados Continuados Integrados)."
    )

add("Flávio Bolsonaro (PL)", "Pessoas com Deficiência",
    "Brasil que Prepara > Políticas transversais para pessoas com deficiência e doenças raras, Centros de Referência em TEA",
    "Implementar políticas transversais de garantia de direitos, inclusão e integração social para pessoas com deficiência e doenças raras, incluindo Centros de Referência em Transtorno do Espectro Autista (TEA).",
    "🟡",
    "O texto usa linguagem genérica ('políticas transversais', 'ações concretas') sem detalhar mecanismos, o que dificulta avaliação jurídica de viabilidade. A Lei Berenice Piana (Lei 12.764/2012) já garante direitos a pessoas com TEA; Centros de Referência regionais são medida de implementação, não inovação legislativa.",
    "Modelos de rede nacional de referência em autismo existem no Reino Unido (NHS Autism Diagnostic Pathways) e na Austrália (NDIS - National Disability Insurance Scheme), este último citado internacionalmente como referência de financiamento robusto para deficiência."
    )

add("Flávio Bolsonaro (PL)", "Saúde",
    "Brasil que Prepara > Saúde mental (TDAH, depressão, ansiedade, Alzheimer e apoio a cuidadores)",
    "Fortalecer e ampliar a atenção à saúde mental, incluindo diagnóstico precoce de TDAH em crianças, atenção à depressão e ansiedade, e cuidado com idosos com Alzheimer e outras doenças neurológicas, incluindo apoio a quem cuida deles.",
    "🟡",
    "Compromisso genérico de ampliação sem meta numérica ou fonte de custeio — mesmo padrão do restante do capítulo de saúde do documento. Já existe a Rede de Atenção Psicossocial (RAPS) no SUS; o texto não indica se a proposta é expandir a rede existente ou criar estrutura paralela.",
    "Planos nacionais de saúde mental com metas quantificadas existem no Reino Unido (NHS Mental Health Investment Standard) e na Austrália (National Mental Health Strategy), ambos com financiamento vinculado — ausente na proposta brasileira."
    )

add("Flávio Bolsonaro (PL)", "Saúde",
    "Brasil que Prepara > Rede Nacional de Hospitais Inteligentes (EBSERH) e inteligência artificial de apoio à prevenção",
    "Fortalecer a Rede Nacional de Hospitais Inteligentes (EBSERH), modernizando hospitais universitários federais, e usar inteligência artificial para identificar pacientes com maior risco de adoecer e antecipar o cuidado preventivo.",
    "🟢",
    "A EBSERH (Empresa Brasileira de Serviços Hospitalares) já existe desde 2011 (Lei 12.550/2011); modernização de sua rede é medida administrativa sem entrave jurídico. Uso de IA preditiva em triagem de risco no SUS já é praticado em projetos-piloto (ex.: São Paulo), mas exige atenção à LGPD e a vieses algorítmicos em dados de saúde historicamente desiguais.",
    "Sistemas de saúde preditivos por IA são usados no NHS britânico (projeto DeepMind/Streams) e em Israel (Clalit Health Services), com resultados documentados de redução de internações evitáveis."
    )

add("Flávio Bolsonaro (PL)", "Educação",
    "Brasil que Prepara > Gestão escolar por resultados, financiamento vinculado a metas de aprendizagem e formação de professores por evidências",
    "Basear a gestão escolar em indicadores de resultado e proficiência, vincular repasses de financiamento a metas de aprendizagem, e oferecer formação contínua de professores baseada em evidências científicas.",
    "🟡",
    "Financiamento vinculado a desempenho é tema legitimamente contestado: defensores apontam incentivo à melhoria mensurável; críticos alertam que pode penalizar justamente as escolas mais vulneráveis (que têm piores indicadores por fatores socioeconômicos alheios à gestão), aprofundando desigualdade regional — o texto reconhece o risco ao prometer 'sem abandonar regiões com maiores dificuldades', mas não detalha o mecanismo de compensação.",
    "Financiamento por resultados em educação foi testado nos EUA (No Child Left Behind, 2002-2015) com resultados mistos e forte crítica por incentivar 'ensinar para o teste'; o Reino Unido usa Pupil Premium, que soma recursos extras (não substitutos) para escolas com alunos vulneráveis — modelo oposto ao de vinculação pura a resultado."
    )

add("Flávio Bolsonaro (PL)", "Educação",
    "Brasil que Prepara > Ensino técnico, Política Nacional de Formação de Talentos e reforma da governança do ensino superior",
    "Ampliar ensino técnico em parceria com o setor produtivo, criar a Política Nacional de Formação de Talentos, e transferir a governança do ensino superior para o Ministério da Ciência, Tecnologia e Inovações, reorientando CAPES e CNPq para priorizar impacto produtivo e inovação.",
    "🟡",
    "Transferência de competências entre ministérios é decisão de organização administrativa do Poder Executivo (art. 84, VI, CF), sem exigência de lei complementar. A reorientação de CAPES/CNPq para 'impacto produtivo' é tecnicamente contestada: pesquisadores de ciência básica alertam que priorizar aplicabilidade imediata pode reduzir investimento em pesquisa fundamental, cujos retornos são de longo prazo e não previsíveis a priori.",
    "A tensão entre financiamento de pesquisa aplicada vs. básica é debate global: a Coreia do Sul e Israel priorizam fortemente P&D aplicado com sucesso em inovação industrial, enquanto países como Alemanha (Max Planck) mantêm financiamento robusto e protegido para ciência básica sem vínculo a retorno produtivo imediato."
    )

add("Flávio Bolsonaro (PL)", "Esporte",
    "Brasil que Prepara > Programa Escola de Campeões, paradesporto e bolsas de alto rendimento",
    "Criar o Programa Escola de Campeões (parcerias público-privadas para esporte competitivo nas escolas), fomentar a inclusão de pessoas com deficiência pelo esporte com detecção de talentos paralímpicos, e aperfeiçoar bolsas esportivas de alto rendimento com patrocínio privado.",
    "🟢",
    "Parcerias público-privadas para esporte escolar e de alto rendimento não têm entrave jurídico relevante; a Lei de Incentivo ao Esporte (Lei 11.438/2006) já permite esse tipo de financiamento misto.",
    "Programas de esporte escolar competitivo com forte parceria privada têm paralelo nos EUA (sistema universitário/high school sports, NCAA) e na Austrália (Sporting Schools Program)."
    )

add("Flávio Bolsonaro (PL)", "Cultura",
    "Brasil que Prepara > Leis de incentivo cultural e preservação de patrimônio histórico",
    "Aperfeiçoar as leis de incentivo cultural (corrigindo distorções que concentram recursos em poucos artistas/regiões) e preservar patrimônio histórico deteriorado por falta de cuidado.",
    "🟢",
    "Aperfeiçoamento da Lei Rouanet (Lei 8.313/1991) é medida infralegal sem controvérsia jurídica relevante; a concentração de recursos em produtores de grandes centros já é diagnóstico técnico reconhecido por múltiplos estudos do próprio Ministério da Cultura.",
    "Modelos de descentralização de incentivo cultural existem na França (mecenato regionalizado) e no Canadá (Canada Council for the Arts, com cotas regionais)."
    )

add("Flávio Bolsonaro (PL)", "Assistência Social",
    "Brasil que Prospera > Manutenção de programas sociais com prioridade em qualificação, emprego e trilha de retorno pós seguro-desemprego",
    "Manter os programas sociais existentes, dar prioridade a beneficiários em programas de primeiro emprego e qualificação profissional, criar trilha de qualificação específica para beneficiários, e garantir retorno imediato e sem fila ao benefício social após período de seguro-desemprego mal sucedido.",
    "🟢",
    "Manutenção de programas sociais existentes e criação de trilhas de qualificação vinculadas são medidas administrativas dentro da política já vigente do Bolsa Família/CadÚnico, sem necessidade de nova lei. O retorno sem fila ao benefício após tentativa frustrada de emprego é desenho de 'porta giratória' que reduz o efeito desincentivo ao trabalho formal — tecnicamente bem formulado.",
    "Mecanismos de 'reentrada rápida' em benefícios sociais após tentativa de trabalho existem no Reino Unido (Universal Credit taper) e no Canadá (EI reentry provisions), desenhados justamente para reduzir a armadilha da pobreza."
    )

add("Flávio Bolsonaro (PL)", "Trabalho e Emprego",
    "Brasil que Prospera > Proteção a trabalhadores de aplicativo sem intermediação sindical ('trabalhador em primeiro lugar, não o sindicato')",
    "Garantir manutenção das oportunidades de renda do trabalho por aplicativos e proteção social/previdenciária a esses trabalhadores, opondo-se a que sindicatos e dirigentes sindicais sejam parte formal do processo de formulação dessas políticas, e criticando o princípio da unicidade sindical.",
    "🟡",
    "Tema legitimamente ideológico e de disputa técnica real, sem posição jurídica categórica a tomar. Argumento a favor: regulamentação flexível preserva a renda de milhões de motoristas/entregadores que hoje não teriam vínculo CLT viável economicamente para as plataformas, e reduz o poder de veto de estruturas sindicais sobre uma categoria em que a sindicalização tradicional tem baixa adesão. Argumento contrário: excluir sindicatos do processo de formulação de política pode enfraquecer a barganha coletiva justamente da categoria mais vulnerável a condições precárias (sem piso mínimo, seguro-acidente ou jornada regulada), e o TST já tem precedentes reconhecendo vínculo empregatício em casos específicos de subordinação algorítmica.",
    "A disputa sobre status de trabalhadores de app é global: a União Europeia aprovou em 2024 diretiva presumindo vínculo empregatício quando há controle algorítmico intenso (Platform Work Directive); já a Califórnia (EUA) aprovou a Prop 22 (2020), mantendo motoristas como autônomos com benefícios mínimos garantidos — modelo mais próximo da proposta brasileira, embora a Suprema Corte da Califórnia tenha validado a proposição em 2024 após intensa disputa judicial."
    )

add("Flávio Bolsonaro (PL)", "Empreendedorismo",
    "Brasil que Prospera > Minha Primeira Empresa, crédito CAIXA para pequeno negócio e internacionalização via BNDES/Apex-Brasil",
    "Criar o programa 'Minha Primeira Empresa' (desburocratização, capacitação pelo Sistema S e crédito CAIXA para novos empreendedores), apoiar pequenos negócios com crédito e orientação, e apoiar internacionalização de PMEs via BNDES e Apex-Brasil.",
    "🟢",
    "Programas de crédito orientado e internacionalização de PMEs via bancos públicos já existem e são infralegais (BNDES Exim, Apex-Brasil); a criação de um programa guarda-chuva batizado 'Minha Primeira Empresa' não exige mudança legislativa.",
    "Programas de apoio ao empreendedor iniciante com crédito orientado e capacitação combinados têm paralelo no SBA (Small Business Administration) dos EUA e no Start-Up Chile."
    )

add("Flávio Bolsonaro (PL)", "Finanças Públicas",
    "Brasil que Prospera > CAIXA como 'Banco da Prosperidade' — plataforma unificada de crédito, orientação e habitação com IA",
    "Transformar a CAIXA de operadora de benefícios em 'Banco da Prosperidade', com plataforma física e digital integrada oferecendo crédito, orientação financeira, apoio ao empreendedorismo e habitação, usando inteligência artificial para identificar oportunidades para cada cidadão conforme seu momento de vida.",
    "🟡",
    "Reposicionamento estratégico de banco público estatal já existente (CAIXA) para nova missão institucional é decisão de governança corporativa, sem entrave jurídico central. Ponto de atenção técnica: o uso de IA para 'identificar oportunidades' com base em dados financeiros e comportamentais de milhões de cidadãos exige salvaguardas robustas de LGPD e auditoria de viés algorítmico, não detalhadas no texto — risco de discriminação indireta em concessão de crédito baseada em perfil de dados.",
    "Bancos públicos com plataformas de dados unificadas para orientação financeira via IA existem no Banco Postal francês (La Banque Postale) e no DBS Bank de Singapura (parcialmente estatal), este último auditado por reguladores quanto a viés algorítmico em crédito."
    )

add("Flávio Bolsonaro (PL)", "Saneamento",
    "Brasil que Prospera / Brasil que Cresce > Universalização do Marco Legal do Saneamento, Programa Lixão Zero e meta de escola sem água até 2030",
    "Garantir a plena aplicação do Marco Legal do Saneamento (Lei 14.026/2020), acelerando concessões e parcerias para universalizar água e esgoto até 2033, com meta de acabar com lixões a céu aberto (Lixão Zero) e nenhuma escola sem água até 2030.",
    "🟢",
    "Trata-se de continuidade de política pública já em lei federal (Marco Legal do Saneamento, sancionado no governo Bolsonaro em 2020), sem exigir nova legislação — apenas execução e aceleração de concessões já autorizadas.",
    "Marcos regulatórios de universalização de saneamento com metas fixas e abertura à iniciativa privada têm paralelo no Chile (privatização setorial desde os anos 1990, com regulação forte da SISS) e na Colômbia (Plan Nacional de Agua)."
    )

add("Flávio Bolsonaro (PL)", "Infraestrutura",
    "Brasil que Cresce > Ferrogrão, trem de cargas Mato Grosso–Paraná–Santa Catarina, Trem do Nordeste e conclusão da Transnordestina",
    "Destravar a Ferrogrão (ferrovia Sinop-MT a Miritituba-PA), implantar trem de cargas ligando Mato Grosso ao oeste do Paraná e Santa Catarina, criar o Trem do Nordeste (malha de passageiros entre capitais da região) e concluir e ampliar a Transnordestina.",
    "🟡",
    "A Ferrogrão (EF-170) é o item mais sensível deste bloco: seu traçado atravessa o Parque Nacional do Jamanxim e áreas de influência de terras indígenas, e o projeto está judicializado desde 2021 por decisão do STF (ADI 6808) que suspendeu a redução de área do parque por lei ordinária, exigindo processo de compensação ambiental robusto. 'Destravar' a obra sem detalhar como equacionar essa pendência judicial é tecnicamente vago quanto à viabilidade jurídica imediata.",
    "Corredores ferroviários de exportação atravessando áreas ambientalmente sensíveis têm precedente contestado na Indonésia (ferrovias no coração de Bornéu, ligadas a desmatamento) e caso de sucesso relativo no Canadá (ferrovias de grãos nas pradarias, sem conflito ambiental comparável por ausência de floresta tropical na rota)."
    )

add("Flávio Bolsonaro (PL)", "Meio Ambiente",
    "Brasil que Cresce > Hidrovia do Tapajós",
    "Destravar, 'com responsabilidade ambiental', os projetos de infraestrutura fluvial de escoamento da produção, como a Hidrovia do Tapajós, com planejamento e diálogo prévio com comunidades locais.",
    "🟡",
    "A Hidrovia do Tapajós é historicamente um dos projetos de infraestrutura mais contestados judicialmente no Brasil: envolve licenciamento de terminais portuários (Miritituba) contíguos a terras indígenas Munduruku e áreas de proteção ambiental, com múltiplas ações movidas pelo MPF por ausência de consulta prévia adequada (Convenção 169 da OIT, promulgada pelo Decreto 5.051/2004). O texto reconhece a necessidade de diálogo prévio, mas não define mecanismo formal de consulta livre, prévia e informada exigido pela norma internacional.",
    "A obrigação de consulta prévia a povos indígenas antes de obras de infraestrutura que afetam seus territórios é padrão consolidado pela Convenção 169 da OIT e por jurisprudência da Corte Interamericana de Direitos Humanos (caso Saramaka vs. Suriname, 2007), que também vincula o Brasil."
    )

add("Flávio Bolsonaro (PL)", "Infraestrutura",
    "Brasil que Cresce > Mobilidade urbana (metrô, ônibus elétrico e financiamento por bancos públicos)",
    "Priorizar o financiamento público de linhas de metrô, transporte sobre trilhos e ônibus movidos a eletricidade e biocombustíveis, integrando moradia e infraestrutura em contratos únicos.",
    "🟢",
    "Financiamento de mobilidade urbana por bancos públicos (BNDES, Caixa) já é prática consolidada; não há inovação jurídica relevante, apenas priorização orçamentária.",
    "Eletrificação de frotas de ônibus urbanos com financiamento público tem casos de sucesso em Santiago do Chile (maior frota elétrica da América Latina fora da China) e Shenzhen, China (frota 100% elétrica desde 2017)."
    )

add("Flávio Bolsonaro (PL)", "Infraestrutura",
    "Brasil que Cresce > Segurança hídrica — obras remanescentes da Transposição do São Francisco e infraestrutura de prevenção a enchentes",
    "Concluir obras remanescentes vinculadas à Transposição do Rio São Francisco (Ramal do Apodi, Adutora do Seridó, Canais do Sertão, entre outras) e ampliar infraestrutura de prevenção a eventos climáticos extremos (barragens, reservatórios de controle de cheias, diques, drenagem).",
    "🟢",
    "Continuidade de obras públicas já em execução ou licenciadas, sem controvérsia jurídica relevante; trata-se de decisão orçamentária de priorização.",
    "Investimento em infraestrutura de controle de cheias como resposta a eventos climáticos extremos segue tendência internacional pós-enchentes recorrentes, como os Países Baixos (Room for the River) e a Alemanha pós-enchentes de 2021."
    )

add("Flávio Bolsonaro (PL)", "Energia",
    "Brasil que Cresce > Redução da CDE, armazenamento de energia com baterias e polo global de data centers sustentáveis",
    "Simplificar a conta de luz e reduzir gradualmente a Conta de Desenvolvimento Energético (CDE) e fontes incentivadas (mantida a tarifa social), implantar programa de armazenamento de energia com baterias, e transformar o país em polo global de data centers sustentáveis aproveitando a matriz elétrica renovável.",
    "🟡",
    "A redução da CDE é tecnicamente contestada: parte do encargo financia subsídios a fontes renováveis incentivadas (eólica, solar) e programas de universalização de energia em áreas remotas — reduzir esses subsídios pode baratear a conta no curto prazo, mas pressionar a competitividade de fontes limpas recém-consolidadas e afetar áreas isoladas que dependem de tarifas subsidiadas. Não há detalhamento de quais componentes específicos da CDE seriam reduzidos.",
    "Debates sobre redução de encargos setoriais em energia (feed-in tariffs, subsídios cruzados) ocorreram na Alemanha (redução gradual do EEG-Umlage a partir de 2022) e na Espanha, ambos com forte resistência do setor de renováveis."
    )

add("Flávio Bolsonaro (PL)", "Energia",
    "Brasil que Cresce > Biocombustíveis (etanol, biodiesel, HVO, SAF, biogás) e fortalecimento do RenovaBio para exportação de créditos de carbono",
    "Transformar o Brasil em potência de biocombustíveis (etanol, biodiesel, HVO, SAF e biogás), fomentar a Lei do Combustível do Futuro, oferecer linhas de financiamento para biogás, e fortalecer o RenovaBio para venda internacional de créditos de carbono.",
    "🟢",
    "Trata-se de continuidade e ampliação de política já em lei (Lei do Combustível do Futuro, Lei 14.993/2024, e RenovaBio, Lei 13.576/2017), sem controvérsia jurídica relevante.",
    "O Brasil já é referência mundial em etanol (pioneiro do Proálcool desde os anos 1970); a comercialização internacional de créditos de descarbonização de combustíveis tem paralelo no LCFS da Califórnia (Low Carbon Fuel Standard), que permite comércio de créditos entre jurisdições."
    )

add("Flávio Bolsonaro (PL)", "Agronegócio",
    "Brasil que Cresce / Brasil Mais Barato > Ampliação do Seguro Rural, armazenamento de safras, securitização de dívidas rurais e diplomacia contra sanções ao agronegócio",
    "Ampliar o Seguro Rural com ferramentas de securitização e reorganização de dívidas do setor, ampliar a capacidade de armazenamento de safras, e buscar soluções diplomáticas contra sanções dos EUA, China e Europa a produtos agrícolas nacionais.",
    "🟢",
    "Ampliação de instrumentos de seguro e armazenamento agrícola já regulados (Programa de Subvenção ao Prêmio do Seguro Rural, PSR) não exige nova legislação. A menção a 'soluções diplomáticas' contra sanções é declaração de intenção de política externa, sem conteúdo jurídico específico a avaliar.",
    "Programas de seguro agrícola subsidiado com armazenagem estratégica têm paralelo no Farm Bill dos EUA (crop insurance) e na Política Agrícola Comum da União Europeia."
    )

add("Flávio Bolsonaro (PL)", "Agronegócio",
    "Brasil Mais Barato / Brasil que Cresce > Produção nacional de fertilizantes (potássio e fosfato)",
    "Apoiar a produção nacional de fertilizantes a partir de reservas minerais brasileiras de potássio e fosfato, reduzindo a dependência de importação que hoje pressiona o preço dos alimentos.",
    "🟢",
    "Apoio à produção nacional de insumos estratégicos é política industrial legítima, sem obstáculo jurídico relevante; o Brasil de fato importa cerca de 85% do potássio que consome, dado amplamente documentado pelo próprio setor (ANDA).",
    "Estratégias de segurança de insumos agrícolas críticos têm paralelo no Plano Nacional de Fertilizantes lançado em 2022 (já existente, não é propriamente uma inovação da proposta) e nas políticas de reserva estratégica de fósforo do Marrocos, maior detentor mundial de reservas de fosfato."
    )

add("Flávio Bolsonaro (PL)", "Agronegócio",
    "Brasil que Cresce > Titulação de imóveis rurais, segurança jurídica da propriedade e qualificação de mão de obra para o campo",
    "Retomar ritmo de titulação de pequenos proprietários rurais, garantir 'segurança jurídica sólida, irreversível e sem margem para relativizações do direito de propriedade', e aproximar trabalhadores desempregados de vagas de trabalho no campo.",
    "🟡",
    "A titulação fundiária em si é medida técnica sem controvérsia. Já a promessa de segurança 'irreversível' da propriedade rural é retoricamente absoluta e tecnicamente imprecisa: a Constituição prevê desapropriação por interesse social para fins de reforma agrária (art. 184) e a própria função social da propriedade (art. 5º, XXIII e art. 186, CF) como limite ao direito de propriedade — nenhum governo pode, por decreto ou plano de governo, tornar a propriedade rural 'irreversível' frente a esses dispositivos constitucionais sem PEC.",
    "Programas de titulação fundiária em massa têm precedente de sucesso no Peru (Programa Especial de Titulación de Tierras, anos 1990) e fracasso relativo no Egito por burocracia excessiva — casos usados como referência em estudos do Banco Mundial sobre segurança de posse da terra."
    )

add("Flávio Bolsonaro (PL)", "Agronegócio",
    "Brasil que Cresce > Ampliação da irrigação (Matopiba e semiárido), combustível sustentável de aviação agrícola e Cadastro Ambiental Rural",
    "Ampliar área irrigada do país, simplificar outorgas de irrigação (hoje com prazo médio de 24 meses), desenvolver polos de irrigação no Matopiba e semiárido nordestino, implementar metas de combustível sustentável de aviação a partir de 2027, e consolidar o Cadastro Ambiental Rural (CAR) com pagamento por serviços ambientais.",
    "🟢",
    "Simplificação de outorgas de irrigação e consolidação do CAR (já previsto no Código Florestal, Lei 12.651/2012) são medidas de execução administrativa, sem necessidade de nova lei.",
    "Polos de irrigação em regiões semiáridas com apoio estatal têm paralelo em Israel (Negev) e no vale do Jordão; o combustível sustentável de aviação (SAF) já é meta regulatória na União Europeia (ReFuelEU Aviation, obrigatório a partir de 2025)."
    )

add("Flávio Bolsonaro (PL)", "Mineração",
    "Brasil que Cresce > Estratégia Nacional de Minerais Críticos — seis pilares (marco regulatório, licenciamento, capital, verticalização, governança)",
    "Criar estratégia nacional para verticalizar a produção de minerais críticos (lítio, nióbio, grafite, cobre, níquel, urânio, terras-raras) no Brasil, agregando valor internamente em vez de apenas exportar minério bruto, com seis pilares regulatórios e atração de capital e tecnologia estrangeira.",
    "🟡",
    "A ambição de 'agregar valor no Brasil' em vez de exportar matéria-prima é tecnicamente vaga quanto ao como: o processamento e refino de terras-raras é hoje dominado por poucos países (China concentra cerca de 85-90% da capacidade global de refino, segundo a IEA), e construir essa cadeia industrial do zero exige investimento de longuíssimo prazo, tecnologia proprietária de difícil transferência e resolve pouco no horizonte de um mandato de 4 anos. O texto não detalha incentivos fiscais específicos nem cronograma.",
    "Estratégias de verticalização de minerais críticos são hoje prioridade geopolítica nos EUA (Inflation Reduction Act, incentivos a cadeias domésticas) e na União Europeia (Critical Raw Materials Act, 2024); a Austrália é o caso de maior sucesso relativo em atrair processamento doméstico de lítio, mas ainda depende fortemente do refino chinês para etapas avançadas."
    )

add("Flávio Bolsonaro (PL)", "Tecnologia e Inovação",
    "Brasil que Cresce > Pesquisa e desenvolvimento, patentes de IA, legislação de liberdade de inovar, parques tecnológicos e defesa cibernética",
    "Priorizar pesquisa e desenvolvimento em IA, elevar participação brasileira em patentes de inteligência artificial, propor legislação de 'liberdade de criar e inovar' inspirada em melhores práticas internacionais, fortalecer parques tecnológicos e incubadoras, e fortalecer a defesa cibernética de infraestrutura crítica.",
    "🟢",
    "Fomento a P&D, parques tecnológicos e defesa cibernética são políticas industriais e de segurança sem controvérsia jurídica central. A expressão 'legislação de liberdade de criar e inovar' é vaga o suficiente para não permitir avaliação jurídica precisa — pode incluir desde desburocratização de patentes até flexibilização de direitos autorais para treinamento de IA, tema hoje disputado globalmente (e não detalhado no texto).",
    "Marcos regulatórios de IA com foco em inovação (em vez de precaução, como o AI Act europeu) têm paralelo na abordagem dos EUA (ordens executivas de 2025 priorizando competitividade) e no Reino Unido pós-Brexit (abordagem setorial 'pro-inovação')."
    )

add("Flávio Bolsonaro (PL)", "Meio Ambiente",
    "Brasil que Cresce > Eliminação de superposições entre Ibama, Funai e ICMBio; política de não criminalização do morador da floresta",
    "Eliminar superposições de competência entre Ibama, Funai e ICMBio para dar eficiência à fiscalização ambiental, e reorientar a política de fiscalização para não tratar ribeirinhos, extrativistas e pequenos produtores da Amazônia como criminosos, focando o rigor no crime organizado ambiental.",
    "🟡",
    "A eliminação de 'superposições' entre órgãos com mandatos distintos (Ibama fiscaliza meio ambiente em geral, Funai protege terras indígenas, ICMBio administra unidades de conservação) é tema tecnicamente sensível: parte da sobreposição existe propositalmente como sistema de checks and balances entre política ambiental e política indigenista, e reduzi-la pode enfraquecer a proteção de terras indígenas frente a interesses econômicos concorrentes. A distinção entre 'crime organizado' e 'morador da floresta' já é, em tese, praticada pela legislação ambiental vigente (Lei de Crimes Ambientais, Lei 9.605/1998, prevê princípio da insignificância e excludentes para uso tradicional).",
    "A tensão entre eficiência administrativa e proteção de múltiplos mandatos ambientais/indigenistas é debatida globalmente; a Indonésia centralizou seus órgãos florestais e de uso da terra em 2015 (fusão dos ministérios de Florestas e Meio Ambiente) com resultados controvertidos sobre efetividade de fiscalização."
    )

add("Flávio Bolsonaro (PL)", "Turismo",
    "Brasil que Cresce > Promoção do destino Brasil e valorização de vocações turísticas regionais",
    "Promover o 'destino Brasil' internacionalmente e valorizar vocações turísticas regionais, aproveitando a infraestrutura de transporte já prevista no plano (aeroportos, rodovias, Trem do Nordeste).",
    "🟢",
    "Promoção turística estatal via Embratur já é política consolidada e sem controvérsia jurídica; trata-se de intensificação de política existente.",
    "Estratégias de marca-país para turismo têm casos de sucesso amplamente estudados na Costa Rica ('Pura Vida') e na Nova Zelândia ('100% Pure New Zealand')."
    )

add("Flávio Bolsonaro (PL)", "Relações Internacionais",
    "Brasil que Cresce > Adesão à OCDE (fim gradual do IOF sobre câmbio), abertura comercial e diplomacia pragmática",
    "Retomar o cronograma de adesão à OCDE (incluindo fim gradual do IOF sobre câmbio, condição do processo), avançar em abertura comercial e acordos que ampliem mercados, e adotar diplomacia orientada pelo interesse econômico em vez de afinidade ideológica, criticando nominalmente a recepção a Nicolás Maduro e a aproximação com o Irã pelo governo Lula.",
    "🟢",
    "Adesão à OCDE é processo técnico já em curso desde 2017 (convite formal em 2022), sem exigência de mudança constitucional; o fim do IOF sobre câmbio depende de decreto do Poder Executivo (o IOF é imposto regulatório de competência do próprio Executivo, art. 153, §1º, CF), portanto juridicamente simples de implementar caso haja decisão política.",
    "Trajetórias de adesão à OCDE recentes incluem a Costa Rica (aceita em 2021, após reformas fiscais e trabalhistas) e a Colômbia (2020) — ambas levaram entre 5 e 8 anos de processo técnico, prazo comparável ao que o Brasil já acumula."
    )

add("Flávio Bolsonaro (PL)", "Defesa Nacional",
    "Brasil que Cresce > Investimento em Forças Armadas com foco em drones e inteligência artificial",
    "Concentrar investimentos das Forças Armadas em tecnologias de drones e inteligência artificial, alinhados à inserção do Brasil em blocos e grupos de nações voltados a desafios globais.",
    "🟢",
    "Modernização tecnológica das Forças Armadas é decisão de política de defesa dentro da competência do Poder Executivo (art. 84, XIX, CF, combinado com a Lei Complementar 97/1999), sem controvérsia jurídica relevante; o texto é genérico e não detalha valores de investimento.",
    "Investimento intensivo em drones militares e IA de defesa é tendência global acelerada pela guerra na Ucrânia (2022-); Israel e Turquia são hoje referências em exportação de tecnologia de drones militares."
    )

add("Flávio Bolsonaro (PL)", "Pacto Federativo",
    "Brasil que Não Volta Atrás > Revisão do pacto federativo, agilização de repasses a municípios e transparência em emendas parlamentares",
    "Revisar o pacto federativo e as regras de processo orçamentário para agilizar liberação de recursos e prestação de contas a estados e municípios, e dar mais transparência, controle e rastreabilidade a emendas parlamentares, priorizando sua alocação em políticas do Plano Plurianual.",
    "🟡",
    "Rastreabilidade de emendas parlamentares é tema de forte relevância atual: o STF, no julgamento das ADIs 7688 e correlatas (2024), já determinou regras de transparência e individualização de emendas Pix e de comissão após identificar falhas de controle que abriram espaço a desvios. A proposta de vinculá-las ao Plano Plurianual pode gerar tensão com o Congresso, que historicamente resiste a reduzir sua margem de alocação direta de emendas — tema de disputa institucional entre Executivo e Legislativo, não meramente técnico.",
    "Mecanismos de rastreabilidade orçamentária parlamentar têm paralelo no earmarking control dos EUA (que baniu 'pork barrel' individualizado entre 2011-2021, revertido parcialmente depois) e nos requisitos de transparência orçamentária do Reino Unido (Office for Budget Responsibility)."
    )

add("Flávio Bolsonaro (PL)", "Reforma do Estado",
    "Brasil que Não Volta Atrás > Profissionalização de agências reguladoras e revogaço regulatório amplo",
    "Profissionalizar agências reguladoras fortalecendo critérios técnicos para indicação de dirigentes, com avaliações periódicas, e promover amplo 'revogaço regulatório' revisando normas obsoletas em toda a gestão pública, preservada a segurança jurídica.",
    "🟢",
    "Fortalecimento de critérios técnicos para dirigentes de agências reguladoras é compatível com a Lei das Agências Reguladoras (Lei 13.848/2019), que já prevê requisitos de qualificação; trata-se de reforço de regra já existente, sem necessidade de nova lei.",
    "Revisões regulatórias amplas ('regulatory review') com metas de redução de normas obsoletas foram conduzidas no Reino Unido (Red Tape Challenge, 2011-2015) e nos EUA (ordens executivas de desregulação de 2017 e 2025), com resultados debatidos quanto ao equilíbrio entre simplificação e proteção regulatória."
    )

add("Flávio Bolsonaro (PL)", "Tecnologia e Estado Digital",
    "Brasil sem Fila > Internet como infraestrutura — pacotes de conexão e expansão a áreas rurais/fronteira",
    "Tratar a internet como infraestrutura essencial (como estrada ou energia), garantindo pacotes de conexão a quem não tem acesso e levando conectividade a escolas, áreas rurais e regiões de fronteira, dando continuidade ao Programa Wi-Fi Brasil do governo anterior.",
    "🟢",
    "Continuidade de programa federal já existente (Wi-Fi Brasil, do Ministério das Comunicações), sem controvérsia jurídica relevante; falta apenas indicação de meta numérica e fonte de recursos para a nova fase.",
    "Declarar acesso à internet como infraestrutura essencial de política pública tem paralelo na Finlândia, primeiro país a declarar banda larga um direito legal (2010), e no programa Digital India, com forte expansão de conectividade rural subsidiada."
    )

add("Flávio Bolsonaro (PL)", "Agronegócio",
    "Brasil sem Fila > Rastreabilidade completa das cadeias produtivas rurais (cadastro fundiário, ambiental e monitoramento por satélite integrados)",
    "Instituir sistema único de rastreabilidade que integre cadastros fundiários e ambientais, guias de trânsito animal, autorizações de supressão vegetal e monitoramento por satélite, para que o pequeno produtor preste a mesma informação a um só sistema em vez de vários órgãos.",
    "🟢",
    "Integração de bases de dados públicas já existentes (CAR, guias de trânsito animal, licenciamento ambiental) sob um único sistema é medida de gestão administrativa; não cria nova obrigação ao produtor, apenas consolida as já existentes — tecnicamente bem formulada, sem entrave jurídico.",
    "Sistemas nacionais de rastreabilidade de cadeias produtivas agropecuárias integradas por satélite têm paralelo na União Europeia (Regulamento de Desmatamento, EUDR, que exige rastreabilidade geolocalizada de commodities) e na Austrália (National Livestock Identification System)."
    )

add("Edmilson Costa (PCB)", "Desenvolvimento Social",
    "2. Combate à fome e política de pleno emprego > Rede de restaurantes e mercados populares; frentes de trabalho urbanas e rurais",
    "Criar rede de restaurantes e mercados populares nos municípios (começando pelas áreas mais pobres), abastecidos por compra direta do produtor via Conab, e organizar frentes de trabalho urbanas e rurais em zeladoria, saneamento e reforma de escolas/hospitais para desempregados e famílias do CadÚnico.",
    "🟢",
    "Modelo com precedente direto e já institucionalizado no Brasil (Restaurantes Populares do Programa Fome Zero desde 2003; rede de Belo Horizonte desde 1993); dentro da competência do Executivo, exige apenas dotação orçamentária, sem entrave jurídico relevante.",
    "Rede pública de restaurantes populares tem paralelo na Índia (Public Distribution System de alimentos subsidiados) e nas 'Amma Canteens' do estado de Tamil Nadu; frentes de trabalho emergenciais têm precedente no próprio Brasil (Frente de Trabalho, décadas de 1980-90, Nordeste)."
    )

add("Edmilson Costa (PCB)", "Desenvolvimento Econômico",
    "2. Combate à fome e política de pleno emprego > Controle de preços dos itens da cesta básica",
    "Instituir controle de preços sobre os itens da cesta básica como parte do combate à fome, associado à recomposição dos estoques reguladores da Conab.",
    "🟡",
    "Tabelamento de preços é legal no Brasil (não há vedação constitucional a controle de preços em situações justificadas), mas é tema tecnicamente contestado: mal calibrado, tende a gerar desabastecimento, mercado paralelo ou desestímulo à produção, sem que o texto detalhe mecanismo de compensação ao produtor.",
    "Argentina (Precios Cuidados, desde 2014) teve resultados mistos e recorrentes rodadas de renegociação; Venezuela (tabelamento rígido desde 2003) gerou desabastecimento crônico; a experiência europeia recente (bouclier tarifaire francês em energia, 2021-23) foi mais eficaz por operar via subsídio ao preço final e não por tabelamento direto ao produtor."
    )

add("Edmilson Costa (PCB)", "Cultura",
    "7. Cultura Popular > Resgate da cultura popular, fomento a artistas e novos espaços culturais nos bairros",
    "Resgatar a cultura popular e de massas, incentivando jovens artistas e criando novos espaços culturais nos bairros e territórios, rompendo com a 'mercantilização' da cultura pelos grandes grupos.",
    "🟡",
    "Proposta legal e sem controvérsia jurídica, mas genérica: não indica mecanismo de financiamento (lei de incentivo, fundo vinculado, editais) nem menciona se leis já vigentes de fomento cultural (Lei Paulo Gustavo, Lei Aldir Blanc) seriam mantidas, ampliadas ou substituídas — vaguidão técnico-orçamentária típica de seção programática de abertura.",
    "Modelos de fomento cultural territorial com foco em periferias têm paralelo nos 'Pontos de Cultura' do próprio Brasil (Ministério da Cultura, desde 2004) e no programa francês de 'Maisons de la Culture' (política de descentralização cultural de André Malraux, anos 1960)."
    )

add("Edmilson Costa (PCB)", "Pessoas com Deficiência",
    "12. Garantia plena dos direitos às pessoas com deficiência > Intérpretes de Libras, acessibilidade universal, tecnologia assistiva gratuita, Programa Nacional do Cão-Guia",
    "Garantir ledores, intérpretes de Libras e mediadores concursados em escolas e universidades, Libras como disciplina obrigatória, acessibilidade arquitetônica pelo desenho universal, tecnologia assistiva gratuita e criação do Programa Nacional do Cão-Guia.",
    "🟢",
    "Conjunto de medidas alinhado à Lei Brasileira de Inclusão (Lei 13.146/2015) e à Convenção da ONU sobre os Direitos das Pessoas com Deficiência, incorporada ao ordenamento com status de emenda constitucional (art. 5º, §3º, CF, via Decreto Legislativo 186/2008); bem formulado e dentro do arcabouço legal vigente, sem necessidade de alteração normativa estrutural.",
    "Fornecimento gratuito de tecnologia assistiva tem paralelo no 'Persönliches Budget' alemão (orçamento pessoal de cuidados) e no Access to Work do Reino Unido; programas de cão-guia com apoio público existem na Guide Dogs for the Blind Association (Reino Unido, financiamento misto público-privado)."
    )

add("Edmilson Costa (PCB)", "Comunicação",
    "15. Socialização dos meios de comunicação > Nova Lei Geral das Comunicações; monopólio estatal de telecomunicações, telefonia e internet; revisão de concessões de rádio e TV",
    "Editar nova Lei Geral das Comunicações para acabar com o oligopólio privado e a propriedade cruzada, revisar concessões de rádio e teledifusão e instituir monopólio estatal das telecomunicações, telefonia e internet, com forte regulação das Big Techs.",
    "🔴",
    "A instituição de monopólio estatal direto sobre telecomunicações e meios de comunicação social esbarra no art. 220, §5º, da CF, que veda expressamente 'monopólio ou oligopólio, direto ou indireto' dos meios de comunicação social — a vedação alcança tanto a concentração privada quanto a estatal; substituir um oligopólio privado por monopólio público exigiria Emenda Constitucional para revogar cláusula que protege o pluralismo informativo, um dos fundamentos da liberdade de expressão (art. 5º, IX, CF).",
    "Modelos de mídia estatal monopolista (Cuba, ex-URSS) contrastam com sistemas de radiodifusão pública robusta mas não-monopolista, que convivem com mídia privada plural, como a BBC (Reino Unido) e o sistema ARD/ZDF (Alemanha) — a distinção entre 'mídia pública forte' e 'monopólio estatal de comunicação' é juridicamente relevante no Brasil por causa do art. 220, §5º."
    )

add("Edmilson Costa (PCB)", "Política Fiscal",
    "16. Uma política econômica anticapitalista > Reforma tributária com Imposto sobre Grandes Fortunas, tributação de heranças e transações financeiras",
    "Realizar reforma tributária com cobrança progressiva de impostos conforme o rendimento, criando imposto especial sobre lucros e dividendos, grandes fortunas, transações financeiras e heranças.",
    "🟢",
    "O Imposto sobre Grandes Fortunas já está previsto no art. 153, VII, da CF desde 1988, pendente apenas de lei complementar regulamentadora nunca editada — a proposta é juridicamente viável dentro do ordenamento vigente e não exige emenda constitucional, apenas vontade política para aprovar a LC faltante.",
    "Espanha e Noruega mantêm impostos sobre grandes fortunas em vigor; a França extinguiu seu ISF em 2018 após relatos de fuga de capitais, substituindo-o por um imposto restrito a patrimônio imobiliário (IFI) — evidência mista sobre eficácia arrecadatória versus risco de evasão de capital."
    )

add("Edmilson Costa (PCB)", "Previdência",
    "17. Direitos Sociais e Trabalhistas, Previdência e Assistência Social > Expansão da previdência pública para universalidade; ampliação de Caps, abrigos e seguro-desemprego",
    "Expandir a previdência pública rumo à universalidade de cobertura de aposentadorias, pensões e benefícios, ampliar Caps e abrigos para pessoas em situação de rua, mulheres vítimas de violência e idosos, e reforçar o seguro-desemprego e auxílios emergenciais.",
    "🟡",
    "Proposta dentro do arcabouço constitucional da Seguridade Social (arts. 194 a 204, CF), mas sem indicação de fonte de custeio para a universalização — e em tensão não resolvida com a revogação simultânea da reforma da previdência (defendida em outro trecho do programa) sem apresentação de novo desenho atuarial que sustente o sistema ampliado.",
    "Sistemas de pensão universal não contributiva têm paralelo na Renta Dignidad da Bolívia e no Basic Pension da Nova Zelândia — ambos financiados por receita geral, não por contribuição individual, modelo estruturalmente diferente do sistema contributivo brasileiro atual."
    )

add("Edmilson Costa (PCB)", "Energia",
    "18. Petrobrás 100% estatal a serviço dos interesses populares > Retomada da BR Distribuidora e ativos privatizados; monopólio estatal upstream/downstream; fim do PPI; saída das ações de bolsas estrangeiras; anistia a petroleiros perseguidos na ditadura",
    "Retomar a BR Distribuidora e demais ativos da Petrobrás privatizados, instituir monopólio estatal sobre exploração, produção, refino e distribuição, retirar as ações da empresa de bolsas estrangeiras, extinguir a política de Preço de Paridade de Importação (PPI) e conceder anistia a petroleiros perseguidos durante a ditadura militar.",
    "🟡",
    "A retomada de ativos já privatizados é juridicamente possível por recompra ou por anulação judicial de processo de privatização eivado de vício, mas se configurar desapropriação stricto sensu exigiria indenização prévia e justa (art. 5º, XXIV, CF) — o texto não esclarece o mecanismo, o que é fonte de vaguidão jurídica; já o fim do PPI é decisão de gestão de empresa estatal, sem entrave constitucional.",
    "A nacionalização do setor de hidrocarbonetos na Bolívia (2006) ocorreu mediante indenização e reduziu litígio internacional; a estatização plena na Venezuela (PDVSA, 2007) foi feita sem indenização integral às operadoras estrangeiras e gerou litígios prolongados no CIADI — ilustra o risco jurídico internacional de reestatizações mal desenhadas quanto à compensação."
    )

add("Hertz Dias (PSTU)", "Previdência",
    "Aposentadoria > Defesa da previdência pública solidária e universal; redução da idade mínima; inclusão de informais na proteção previdenciária",
    "Revogar a reforma da Previdência, defender previdência pública solidária e universal, reduzir a idade mínima para aposentadoria, valorizar em termos reais os benefícios e incluir trabalhadores informais e precarizados na proteção previdenciária.",
    "🟡",
    "Medida legal — reforma previdenciária pode ser revertida por lei ordinária ou nova PEC, sem entrave de cláusula pétrea nesse sentido —, mas fiscalmente vaga: reduzir a idade mínima e ampliar cobertura sem indicar fonte de custeio compromete o equilíbrio atuarial do RGPS, tema tecnicamente contestado mesmo entre economistas não liberais.",
    "Redução de idade mínima sem correspondente fonte de custeio tem paralelo em reversões previdenciárias na Argentina (2008, estatização das AFJP) e na Grécia pré-crise de 2010, ambas seguidas de pressão fiscal relevante; já a inclusão de informais na proteção previdenciária tem exemplo bem-sucedido no regime de contribuinte facultativo de baixa renda já existente no Brasil desde 2011."
    )

add("Hertz Dias (PSTU)", "Meio Ambiente",
    "Meio ambiente > Planos de prevenção e adaptação a eventos climáticos extremos (enchentes, deslizamentos), reflorestamento urbano e defesa dos recursos hídricos",
    "Implementar planos de prevenção contra enchentes e deslizamentos em áreas de risco, planos de emergência e defesa civil com participação comunitária, impedir ocupação do solo por especulação imobiliária, promover reflorestamento urbano e defender rios e recursos hídricos privatizados.",
    "🟡",
    "Conjunto de medidas de adaptação climática legal e tecnicamente correto, alinhado à Política Nacional de Proteção e Defesa Civil (Lei 12.608/2012), mas apresentado de forma genérica, sem metas, cronograma ou fonte de recursos — vaguidão técnico-orçamentária típica de programa de governo.",
    "Planos municipais de adaptação climática com participação comunitária têm paralelo no programa C40 Cities (rede internacional de prefeituras) e no sistema de alerta precoce de enchentes de Cingapura (PUB Singapore), referência em gestão integrada de recursos hídricos urbanos."
    )

add("Hertz Dias (PSTU)", "Agropecuária",
    "Autonomia para quem produz alimentos e soberania alimentar > Crédito público direcionado, preços mínimos, estoques reguladores, produção nacional de maquinário e defensivos sob controle público",
    "Garantir crédito público direto com juros baixos ao pequeno produtor, preços mínimos e estoques reguladores geridos pela Conab, priorizar produção da cesta básica livre de transgênicos e agrotóxicos, e desenvolver produção nacional de maquinário agrícola e defensivos sob controle público, com pesquisa em universidades.",
    "🟢",
    "Conjunto de instrumentos de política agrícola já existentes no ordenamento brasileiro (crédito rural via Pronaf, preços mínimos e estoques reguladores via Conab desde a Lei 8.171/1991) — trata-se de ampliação e redirecionamento de mecanismos legais consolidados, sem necessidade de nova base normativa.",
    "Política de preços mínimos e estoques reguladores tem paralelo direto no Commodity Credit Corporation dos EUA e na Política Agrícola Comum (PAC) da União Europeia, ambos com décadas de uso de estoques públicos para estabilização de preços agrícolas."
    )

add("Hertz Dias (PSTU)", "Agropecuária",
    "Direitos para os trabalhadores assalariados do campo > Equiparação a direitos urbanos; combate ao trabalho análogo à escravidão com expropriação das propriedades envolvidas",
    "Garantir equiparação plena de direitos trabalhistas entre campo e cidade, combater efetivamente o trabalho análogo à escravidão com fiscalização rigorosa e expropriação das propriedades onde a prática for identificada, e acabar com terceirização e informalidade no campo.",
    "🟢",
    "A expropriação de propriedades rurais e urbanas onde se constate exploração de trabalho escravo, sem indenização ao proprietário, já está prevista no art. 243 da CF (incluído pela EC 81/2014, a 'PEC do Trabalho Escravo') — a proposta está tecnicamente bem fundamentada e não exige nova alteração constitucional, apenas efetivação da norma já vigente e da regulamentação existente (Lei 13.865/2019).",
    "O Brasil já é referência internacional em erradicação de trabalho escravo contemporâneo por meio da 'lista suja' do Ministério do Trabalho (desde 2003) e da expropriação prevista no art. 243 CF, modelo estudado pela OIT como boa prática, embora sua aplicação prática ainda seja lenta em razão de disputas judiciais sobre o conceito de 'trabalho análogo à escravidão'."
    )

add("Hertz Dias (PSTU)", "Segurança Pública",
    "Segurança pública > Câmeras corporais obrigatórias para todos os agentes de segurança pública",
    "Implantar câmeras corporais para todos os agentes de segurança pública, com gravação ininterrupta e armazenamento das imagens sob controle de órgãos civis, garantindo acesso às gravações em processos legais.",
    "🟢",
    "Medida com respaldo em política pública já testada e institucionalizada: câmeras corporais foram adotadas pela PM de São Paulo a partir de 2023 e são recomendadas por diretrizes do Conselho Nacional de Justiça sobre uso da força; não há entrave jurídico, apenas questão orçamentária e de regulamentação de acesso aos dados (LGPD).",
    "Câmeras corporais têm ampla adoção internacional, com estudos da Rand Corporation (EUA) e do College of Policing (Reino Unido) apontando redução de queixas contra policiais e de uso da força, embora o efeito sobre letalidade policial varie conforme o desenho da política de acesso e revisão das gravações."
    )

add("Hertz Dias (PSTU)", "Segurança Pública",
    "Segurança pública > Responsabilização de bancos e fintechs por fraudes eletrônicas, com restituição imediata de valores desviados",
    "Responsabilizar bancos, fintechs e plataformas digitais pela adoção de mecanismos efetivos de prevenção a fraudes, com restituição imediata de valores desviados em casos de fraude eletrônica, transferindo o risco da digitalização financeira das vítimas para as instituições.",
    "🟡",
    "Tema já em debate regulatório no Brasil: o Banco Central publicou em 2023-2024 normas sobre o Mecanismo Especial de Devolução (MED) do Pix, indo em direção similar; uma obrigação legal ampla e automática de restituição imediata, no entanto, é tecnicamente contestada pelo setor financeiro por criar risco moral e exigiria lei específica definindo critérios de responsabilização, hoje tratados caso a caso pelo Judiciário com base no Código de Defesa do Consumidor.",
    "Regras de responsabilização bancária por fraude com reembolso obrigatório têm paralelo no Reino Unido, onde a partir de outubro de 2024 passou a vigorar reembolso obrigatório de vítimas de golpes por transferência instantânea (Authorised Push Payment scam reimbursement, regulado pela PSR)."
    )

add("Hertz Dias (PSTU)", "Racismo",
    "Programa para a questão negra > Cotas raciais ampliadas, combate à intolerância religiosa e à criminalização de expressões culturais periféricas, punição a empregadores racistas com multas confiscatórias/expropriação",
    "Manter e ampliar cotas para negros nas universidades e serviços públicos, combater a intolerância às religiões de matriz africana, rejeitar a criminalização de manifestações culturais periféricas (funk, batalhas de rima), implementar efetivamente o ensino de história e cultura afro-brasileira e indígena (Lei 11.645/2008), e punir com multas confiscatórias ou expropriação empregadores que tolerem racismo no trabalho.",
    "🟡",
    "Cotas raciais e o ensino de história afro-brasileira já têm respaldo consolidado (Lei 12.990/2014, Lei 11.645/2008, e o STF validou a política de cotas na ADPF 186); porém a previsão de 'multas de caráter confiscatório ou mesmo expropriação' para empregadores racistas não tem base legal específica no ordenamento — o art. 150, IV, da CF veda o confisco como efeito de tributo (não se aplica diretamente a multas trabalhistas), mas uma sanção dessa natureza para infração trabalhista exigiria nova lei definindo critérios e seria questionável frente ao princípio da proporcionalidade das sanções (art. 5º, LIV, CF, devido processo legal substantivo).",
    "Políticas de cotas raciais em universidades têm paralelo na affirmative action dos EUA (declarada inconstitucional pela Suprema Corte em 2023 para admissões universitárias, ao contrário do entendimento do STF brasileiro) e nas cotas da África do Sul pós-apartheid (Employment Equity Act, 1998), que também prevê sanções a empregadores por descumprimento de metas de equidade racial."
    )

add("Hertz Dias (PSTU)", "Direitos das Mulheres",
    "Basta de feminicídio e violência contra as mulheres > Delegacias especializadas 24h, casas-abrigo, comissões de mulheres nos locais de trabalho/estudo, responsabilização de plataformas por disseminação de ódio misógino",
    "Garantir delegacias especializadas abertas 24 horas, casas-abrigo e rede de atendimento com recursos garantidos pelo Estado, organizar comissões de mulheres nos locais de trabalho, estudo e moradia para prevenir violência, e responsabilizar plataformas que lucram com a disseminação de ódio contra mulheres.",
    "🟢",
    "Ampliação de estrutura já prevista na Lei Maria da Penha (Lei 11.340/2006) e na Lei do Feminicídio (Lei 13.104/2015); a responsabilização de plataformas digitais por conteúdo misógino monetizado converge com o debate legislativo do PL das Fake News e com precedentes do STF sobre responsabilidade de provedores (Tema 987, julgado em 2025) — tecnicamente bem ancorada no ordenamento vigente.",
    "Delegacias especializadas 24 horas têm paralelo na Espanha (Juzgados de Violencia sobre la Mujer, tribunais especializados desde 2004) e no sistema VioGén espanhol de avaliação de risco; a responsabilização de plataformas por discurso de ódio de gênero converge com o Digital Services Act da União Europeia (2022)."
    )

add("Hertz Dias (PSTU)", "Direitos das Mulheres",
    "Chega de dupla jornada / direito ao corpo e à maternidade livre > Creches integrais gratuitas, restaurantes populares e lavanderias públicas, licença parental de um ano compartilhada",
    "Socializar o trabalho doméstico com creches e escolas públicas em tempo integral, restaurantes populares e lavanderias públicas em todos os bairros, ampliar serviços públicos de cuidado a idosos e pessoas com deficiência, e instituir licença parental de um ano compartilhada entre os responsáveis.",
    "🟡",
    "Medidas legais, sem controvérsia jurídica quanto à sua viabilidade, mas com vaguidão fiscal relevante — 'lavanderias públicas em todos os bairros' não tem precedente de política pública consolidada no Brasil, e a licença parental de um ano (bem acima dos 120 dias mínimos do art. 7º, XVIII, CF, e dos 5 dias de licença-paternidade) exigiria lei ordinária definindo quem custeia o benefício (INSS, empregador ou ambos), o que o texto não especifica.",
    "Licença parental de um ano compartilhada tem paralelo direto na Suécia (480 dias, parcialmente reservados a cada progenitor desde 1974) e na Islândia (referência mundial em equidade de uso da licença entre os pais); já 'lavanderias públicas' têm exemplo histórico nos 'lavaderos comunitarios' de Cuba e em iniciativas pontuais de bairro em cidades europeias, mas sem escala nacional consolidada em nenhum país."
    )

add("Hertz Dias (PSTU)", "Direitos das Mulheres",
    "Mulheres negras: na base da exploração e da opressão > Prioridade de acesso a emprego e renda, direitos às trabalhadoras domésticas",
    "Garantir prioridade de acesso ao emprego, renda e políticas públicas para mulheres negras, combater sua superexploração no mercado de trabalho e assegurar direitos plenos às trabalhadoras domésticas.",
    "🟡",
    "Direitos das trabalhadoras domésticas já contam com arcabouço constitucional específico (PEC das Domésticas, EC 72/2013, e LC 150/2015); já a 'prioridade de acesso ao emprego' para um grupo racial e de gênero específico, em políticas públicas gerais (não em cotas para cargos públicos ou vagas em universidades, já pacificadas pelo STF), é tema legitimamente contestado do ponto de vista da isonomia entre candidatos no setor privado, dependendo do desenho concreto da medida.",
    "Políticas de ação afirmativa interseccional (raça + gênero) têm paralelo no Employment Equity Act da África do Sul, que prevê metas específicas para mulheres negras nos planos de equidade das empresas, e nos programas de 'diversity hiring' voluntários adotados por grandes empresas nos EUA."
    )

add("Hertz Dias (PSTU)", "Direitos",
    "LGBTQIAPN+ > Ampliação do processo transexualizador no SUS, direito ao nome social sem burocracia, casas-abrigo para vítimas de violência",
    "Garantir casas-abrigo e proteção a vítimas de violência LGBTfóbica, direito ao nome social sem burocracia ou taxas, investimento em saúde especializada, incluindo terapia hormonal e cirurgia de redesignação pelo SUS com acompanhamento adequado, e políticas de prevenção de ISTs e tratamento de HIV nas periferias.",
    "🟢",
    "O processo transexualizador já é ofertado pelo SUS desde a Portaria GM/MS 2.803/2013, e o nome social sem exigência de decisão judicial foi regulamentado pelo Decreto 8.727/2016 para a administração pública federal — trata-se de ampliação e universalização de políticas já existentes no ordenamento, sem necessidade de nova base normativa.",
    "Processo transexualizador público integral tem paralelo no NHS britânico (Gender Identity Clinics, ainda que com filas de espera crescentes debatidas publicamente) e no sistema de saúde da Argentina, referência regional após a Lei de Identidad de Género (2012)."
    )

add("Hertz Dias (PSTU)", "Direitos",
    "LGBTQIAPN+ > Banheiros multigênero em órgãos públicos",
    "Instituir banheiros multigênero em órgãos públicos, garantindo o direito de pessoas trans e não binárias de usarem o banheiro no qual se sintam seguras.",
    "🟡",
    "Tema legitimamente contestado: não há vedação constitucional a banheiros multigênero, mas tampouco há obrigação legal de instituí-los — argumentos a favor citam segurança e dignidade de pessoas trans e não binárias (art. 1º, III, CF, dignidade da pessoa humana); argumentos contrários levantam preocupações sobre privacidade em espaços coletivos e resistência cultural, sem que exista consenso ou jurisprudência pacificada do STF sobre o tema específico de banheiros (distinto do uso de nome social e uso de banheiro conforme identidade de gênero, já reconhecido em decisões pontuais).",
    "Banheiros multigênero (gender-neutral restrooms) são política já adotada em universidades e prédios públicos de Canadá e de diversas cidades dos EUA, mas geraram controvérsia legislativa em estados americanos como Carolina do Norte (HB2, 2016, revogada em 2017) — tema segue sem padrão internacional consolidado."
    )

add("Hertz Dias (PSTU)", "Povos Indígenas e Quilombolas",
    "Povos indígenas > Demarcação e regulamentação imediata de todas as terras indígenas; direito a reparações",
    "Demarcar e regulamentar imediatamente todas as terras indígenas ainda pendentes, como 'medida democrática mínima', e garantir direito a reparações aos povos indígenas.",
    "🟡",
    "A demarcação de terras indígenas é direito constitucional já previsto no art. 231 da CF e o STF declarou inconstitucional a tese do Marco Temporal no julgamento do RE 1.017.365 (Tema 1.031, 2023); porém o Congresso aprovou na sequência a Lei 14.701/2023, restabelecendo por via legislativa o Marco Temporal, criando um conflito institucional ainda não resolvido entre STF e Legislativo (ADIs em tramitação) — tema de disputa institucional em aberto, não puramente jurídico-formal; 'reparações' aos povos indígenas é mencionado sem detalhamento de mecanismo ou valor, o que é vago.",
    "Conflitos entre reconhecimento constitucional de terra indígena e legislação ordinária restritiva têm paralelo no caso Mabo v. Queensland (Austrália, 1992), que reconheceu o título nativo aborígene, seguido de décadas de disputa sobre sua aplicação prática via Native Title Act (1993)."
    )

add("Hertz Dias (PSTU)", "Direitos",
    "Imigrantes > Legalização imediata e direitos civis, trabalhistas e sociais plenos para imigrantes",
    "Garantir direito imediato à nacionalidade e legalização dos documentos de haitianos, bolivianos, venezuelanos, cubanos, angolanos e demais imigrantes, com direitos civis, trabalhistas e sociais plenos.",
    "🟡",
    "A Lei de Migração (Lei 13.445/2017) já garante direitos amplos a imigrantes e prevê vias de residência e naturalização, mas 'nacionalidade imediata' de forma geral e automática (sem os requisitos de residência e demais critérios do art. 12, II, CF e da própria Lei de Migração) é tecnicamente impreciso — naturalização segue critérios legais específicos que não podem ser suprimidos por decreto ou política de governo sem alteração legislativa.",
    "Regularização migratória ampla e facilitada tem paralelo na Lei de Migração colombiana para venezuelanos (Estatuto Temporal de Protección, 2021, que regularizou quase 2 milhões de pessoas) e no programa humanitário do Brasil para haitianos (vistos humanitários desde 2012), já em vigor mas mais restrito do que 'nacionalidade imediata'."
    )

add("Hertz Dias (PSTU)", "Pessoas com Deficiência",
    "Pessoas com deficiência > Cotas ampliadas, intérprete de Libras em universidades e meios de comunicação, acessibilidade física, espaços sensoriais para autistas",
    "Ampliar cotas e oportunidades de emprego, estudo e trabalho para pessoas com deficiência, garantir intérprete de Libras nas universidades e meios de comunicação, acessibilidade física (rampas, elevadores) em serviços públicos, bancos e supermercados, espaços que abafem ruídos para autistas com sensibilidade auditiva nas escolas, e assistência médica gratuita no SUS.",
    "🟢",
    "Conjunto de medidas alinhado à Lei Brasileira de Inclusão (Lei 13.146/2015) e à Convenção da ONU sobre os Direitos das Pessoas com Deficiência (status de emenda constitucional); tecnicamente bem formulado e sem necessidade de alteração normativa estrutural — trata-se de ampliação e efetivação de obrigações legais já existentes, especialmente quanto à acessibilidade em estabelecimentos privados de atendimento ao público (já exigida pela LBI, mas com fiscalização deficiente).",
    "Espaços sensoriais para pessoas autistas em escolas têm paralelo crescente em redes escolares do Reino Unido e da Escócia ('sensory rooms'), e a exigência legal de acessibilidade em bancos e comércio tem paralelo no Americans with Disabilities Act dos EUA (1990), referência histórica na área."
    )

add("Hertz Dias (PSTU)", "Desenvolvimento Econômico",
    "Reestatização das empresas estratégicas > Limitação de 25% na distribuição de dividendos de grandes empresas privadas remanescentes, com reinvestimento obrigatório do excedente",
    "Limitar em 25% a distribuição de dividendos das grandes empresas privadas que permanecerem fora do processo de estatização, com reinvestimento obrigatório do excedente produtivo no território nacional.",
    "🟡",
    "Medida legal em tese — o direito de propriedade não é absoluto e admite regulação da atividade econômica em nome da função social (art. 170, III, CF) —, mas representa intervenção direta e incomum na governança de sociedades privadas, sem precedente equivalente no direito societário brasileiro atual (a Lei das S.A., Lei 6.404/1976, prevê dividendo mínimo obrigatório, não teto de distribuição); tecnicamente contestada por afetar diretamente a livre iniciativa (art. 170, caput, CF) e a atratividade de investimento privado.",
    "Limites regulatórios à distribuição de dividendos têm paralelo em setores regulados específicos, como bancos sob exigências de capital do Comitê de Basileia em momentos de estresse (ex.: restrições do BCE a dividendos bancários durante a pandemia de Covid-19, 2020), mas nunca como política econômica horizontal aplicada a toda a grande empresa privada de um país, o que não tem precedente internacional direto."
    )

add("Hertz Dias (PSTU)", "Mineração",
    "Reestatização das empresas estratégicas > Expropriação da produção nacional de ouro e metais preciosos estratégicos, com incorporação automática às reservas cambiais públicas",
    "Expropriar integralmente a produção nacional de ouro e metais preciosos estratégicos, incorporando-a automaticamente às reservas cambiais públicas, com o objetivo de reduzir a dependência de reservas em dólar e títulos estrangeiros.",
    "🔴",
    "Expropriação geral e automática da produção de um setor econômico privado sem indenização — fora das hipóteses expressamente previstas na CF (desapropriação por interesse social mediante indenização prévia e justa, art. 5º, XXIV; ou expropriação sem indenização restrita a glebas com cultivo ilegal de psicotrópicos ou trabalho escravo, art. 243) — viola o direito de propriedade (art. 5º, XXII, CF) e exigiria Emenda Constitucional para criar nova hipótese de expropriação sem indenização aplicável à mineração.",
    "Nacionalizações de mineração sem indenização integral, como a da produção de cobre no Chile (1971, governo Allende) e de minerais estratégicos na Bolívia (2007-2010), geraram longos litígios em tribunais arbitrais internacionais (CIADI) e retaliação comercial — ilustra o risco jurídico e econômico internacional dessa modalidade de expropriação."
    )

add("Hertz Dias (PSTU)", "Finanças Públicas",
    "Financiamento do plano > Isenção de Imposto de Renda até dez salários mínimos, com correção da tabela desde 1996",
    "Isentar do Imposto de Renda quem ganha até dez salários mínimos, corrigindo a tabela do IR pela inflação acumulada desde 1996 (ano em que deixou de ser corrigida), com alíquotas progressivas a partir desse patamar.",
    "🟢",
    "Medida de política tributária ordinária, sem obstáculo jurídico — a correção da tabela do IR é decisão infralegal/legal recorrente no Brasil (a Lei 14.663/2023 e ajustes posteriores já ampliaram a faixa de isenção); a proposta segue tendência já em curso, apenas com patamar mais amplo (10 salários mínimos) do que o atualmente vigente (cerca de 2 salários mínimos após a reforma aprovada em 2025).",
    "Correção de tabelas de IR por inflação acumulada é prática padrão em sistemas tributários como o dos EUA (ajuste anual automático por inflação desde 1985) e da Alemanha (Grundfreibetrag, ajustado periodicamente) — o Brasil é outlier internacional por ter deixado sua tabela sem correção plena por quase três décadas."
    )

add("Hertz Dias (PSTU)", "Desenvolvimento Econômico",
    "Soberania digital > Gestão democrática da infraestrutura digital por conselhos com poder de auditoria sobre algoritmos; vedação a vigilância digital invasiva no trabalho; remuneração a produtores de conteúdo usado em treinamento de IA",
    "Instituir gestão democrática da infraestrutura digital por conselhos de trabalhadores com poder de auditoria sobre algoritmos e sistemas automatizados, proibir sistemas invasivos de vigilância digital e monitoramento opaco de desempenho no trabalho, e garantir remuneração continuada a trabalhadores e produtores de conhecimento cujo conteúdo seja usado no treinamento de sistemas de inteligência artificial estatais.",
    "🟡",
    "Vedação a vigilância digital invasiva no trabalho converge com discussões já avançadas no âmbito da LGPD (Lei 13.709/2018) e de projetos de lei sobre inteligência artificial em tramitação no Congresso (PL 2338/2023); porém 'poder de auditoria sobre algoritmos' por conselhos de trabalhadores e 'remuneração continuada' a produtores de conteúdo usado em treinamento de IA são mecanismos sem desenho jurídico definido no texto — tecnicamente vago quanto a quem paga, como se audita e com que critérios se remunera.",
    "Auditoria de algoritmos por órgãos com participação de trabalhadores tem paralelo no AI Act da União Europeia (2024), que prevê avaliação de risco e transparência algorítmica; remuneração a criadores de conteúdo usado em treinamento de IA converge com acordos de licenciamento entre editoras/plataformas de conteúdo e empresas de IA nos EUA e Europa (ex.: acordos da News Corp e Associated Press com a OpenAI, 2023-2024), embora via contrato privado, não por política de Estado."
    )

# ===== Renan Santos (Missão) — Sessão E (continuação): auditoria por subtítulo completa =====

add("Renan Santos (Missão)", "Segurança Pública",
    "II. Segurança Pública > Inversão do ônus da prova no confisco de bens de membros de facções (presunção de ilicitude)",
    "Inversão do ônus da prova para confisco de bens de indivíduos associados a facções, presumindo ilicitude patrimonial até prova em contrário pelo próprio réu.",
    "🔴",
    "A inversão do ônus da prova para fins de confisco, presumindo a origem ilícita do patrimônio sem decisão condenatória prévia que a estabeleça, colide com a presunção de inocência (art. 5º, LVII, CF) e com o devido processo legal substantivo. O STF admite hipóteses excepcionais de inversão probatória em confisco civil (ex.: perdimento por enriquecimento ilícito de agente público, Lei 8.429/92), mas sempre mediante processo judicial contraditório e critérios objetivos prévios — não uma presunção geral de culpa por mera filiação a organização classificada administrativamente. Generalizar a inversão para qualquer 'membro comprovadamente associado' sem os limites já fixados pela jurisprudência sobre confisco alargado tende a esbarrar no art. 5º, LIV (devido processo legal) e no princípio da presunção de inocência, cláusula pétrea implícita ligada à dignidade da pessoa humana.",
    "Modelos de 'confisco sem condenação' (non-conviction based forfeiture) existem nos EUA (civil asset forfeiture) e na Itália (confisca allargata, usada contra a máfia desde a Lei Rognoni-La Torre de 1982), mas ambos operam sob controle judicial rigoroso e têm sido criticados por cortes de direitos humanos por excesso de discricionariedade estatal — a Itália teve decisões da Corte Europeia de Direitos Humanos (caso Gogitidze e outros vs. Geórgia trata de tema análogo) reforçando a necessidade de garantias processuais mínimas.")

add("Renan Santos (Missão)", "Segurança Pública",
    "II. Segurança Pública > Federalização compulsória de todos os casos relacionados a facções criminosas",
    "Determinação de federalização automática de todos os casos relacionados a facções criminosas classificadas, retirando-os da competência estadual.",
    "🔴",
    "A Constituição não prevê federalização em bloco por categoria de crime. O instrumento existente é o Incidente de Deslocamento de Competência (IDC, art. 109, §5º, CF, incluído pela EC 45/2004), que exige requerimento do Procurador-Geral da República e decisão caso a caso do STJ, fundamentada em grave violação a direitos humanos e risco de descumprimento de obrigações internacionais — não uma transferência geral e automática de competência por mera classificação administrativa de organização criminosa. Uma federalização compulsória e genérica exigiria nova EC e ainda assim tensionaria o pacto federativo (art. 1º c/c art. 18, CF) e a competência dos tribunais estaduais.",
    "Nenhuma federação democrática comparável (EUA, Alemanha, México) adota federalização automática e em bloco de categorias inteiras de crime; nos EUA, a jurisdição federal em crimes de crime organizado (RICO Act) depende de elementos de competência federal específicos em cada caso (uso de meios interestaduais, por exemplo), não de mera classificação da organização.")

add("Renan Santos (Missão)", "Segurança Pública",
    "II. Segurança Pública > Intervenção federal ampla e GLO com uso de força pesada em territórios 'dominados' por facções",
    "Uso recorrente de intervenção federal e Garantia da Lei e da Ordem (GLO), com autorização para uso de 'força pesada' das Forças Armadas em territórios classificados como dominados por facções.",
    "🟡",
    "A intervenção federal está sujeita aos requisitos taxativos do art. 34 e ao rito do art. 36 da CF (decreto do Presidente, ouvidos os Conselhos da República e de Defesa Nacional, com posterior apreciação do Congresso Nacional) — não pode ser banalizada como instrumento rotineiro de política de segurança. O emprego das Forças Armadas em GLO já é previsto na LC 97/1999, mas o STF (ADPF 635, caso 'ADPF das Favelas') fixou parâmetros restritivos para operações policiais em áreas urbanas dominadas pelo crime, exigindo proporcionalidade e minimização de letalidade — uma autorização ampla para 'força pesada' tensiona diretamente esses parâmetros.",
    "México (Guardia Nacional militarizada desde 2019) e El Salvador (regime de exceção desde 2022) usaram as Forças Armadas de forma ampla contra o crime organizado; no caso salvadorenho houve redução severa de garantias processuais amplamente documentada por organizações de direitos humanos, enquanto no México a militarização não reduziu de forma consistente os índices de violência, segundo estudos do México Evalúa.")

add("Renan Santos (Missão)", "Segurança Pública",
    "II. Segurança Pública > Aumento de penas para reincidência e roubo de eletrônicos",
    "Leis específicas para endurecer penas de reincidência criminal e de roubo de aparelhos eletrônicos (celulares).",
    "🟡",
    "Alteração de política criminal pontual (majorantes específicas) é matéria de lei ordinária federal (art. 22, I, CF — competência privativa da União para legislar sobre direito penal) e não encontra obstáculo constitucional direto. É tema legitimamente contestado: criminólogos divergem sobre a eficácia dissuasória do aumento de penas isolado sem investimento em investigação e recuperação de bens.",
    "Diversos países endureceram penas específicas para roubo de celulares dado o crescimento do mercado de receptação (Reino Unido debateu legislação similar em 2024 após alta expressiva de furtos de smartphones em Londres), mas estudos de criminologia comparada (ex. Reino Unido, EUA) mostram efeito limitado do aumento de pena isolado sobre a taxa de roubo quando não acompanhado de bloqueio efetivo de IMEI e rastreamento — o Brasil já possui bloqueio de IMEI via Anatel, tornando o reforço penal uma medida complementar, não substitutiva.")

add("Renan Santos (Missão)", "Gestão Pública",
    "IV. Lei de Responsabilidade Gerencial > Marco Gerencial Nacional: Tutela Gerencial, Inelegibilidade Superveniente e Cassação por Improbidade Gerencial",
    "Sistema de metas de desempenho municipal com intervenção gradual: Tutela Gerencial (dupla assinatura Prefeito/Comissário para gastos), Inelegibilidade Superveniente e Cassação por Improbidade Gerencial perante os Tribunais de Justiça para prefeitos com desempenho reiteradamente crítico.",
    "🔴",
    "O mecanismo de 'Tutela Gerencial', que exige dupla assinatura de um Comissário federal para gastos municipais, e a criação de nova hipótese de 'Cassação por Improbidade Gerencial' com base em indicadores de desempenho (e não em ato de improbidade tipificado na Lei 8.429/92) atropelam a autonomia municipal garantida pelo art. 18 e pelo art. 29 da CF, cláusulas protegidas pelo princípio federativo. Impor a um agente federal (Comissário) poder de veto sobre atos de gestão de um ente federado eleito, fora das hipóteses de intervenção do art. 35 CF, e criar nova causa de inelegibilidade e cassação por critério de desempenho administrativo (fora do rol da LC 64/90 e da Lei de Improbidade) exigiria emenda constitucional, e mesmo assim esbarraria no núcleo essencial da autonomia municipal, historicamente protegido pelo STF como um dos pilares da forma federativa de Estado (cláusula pétrea, art. 60, §4º, I, CF).",
    "Modelos de supervisão fiscal externa sobre municípios existem (o Reino Unido tem o 'Best Value' e a intervenção de comissários em municípios com desempenho crítico, como ocorreu em Birmingham em 2023), mas operam dentro de um Estado unitário, sem a blindagem federativa que a Constituição brasileira confere aos municípios como entes federativos autônomos.")

add("Renan Santos (Missão)", "Infraestrutura",
    "VI. Infraestrutura > Meta de 40 mil km de malha ferroviária e retomada de Ferrogrão, FIOL e Ferrovia Transoceânica",
    "Meta de expansão da malha ferroviária para 40 mil km, com conclusão da Ferrovia de Integração Oeste-Leste (FIOL), início imediato das obras da Ferrogrão e viabilização da Ferrovia Transoceânica.",
    "🟡",
    "A Ferrogrão é objeto da ADI 6808 no STF, que discute a redução de área do Parque Nacional do Jamanxim por lei ordinária (em vez de lei específica, como exige o art. 225, §1º, III, CF, para alteração de unidades de conservação) — 'início imediato das obras' antes do desfecho da ação é juridicamente arriscado. A Ferrovia Transoceânica (Brasil-Peru-China) enfrenta desafios de viabilidade técnica e ambiental na travessia amazônica e andina já apontados por estudos de geologia e engenharia.",
    "A expansão ferroviária de carga nos EUA e na China (mencionadas no próprio documento como referência: 250 mil km e 160 mil km, respectivamente) resultou de décadas de investimento contínuo com marcos regulatórios estáveis; a comparação evidencia o tamanho do desafio de execução no Brasil, historicamente marcado por obras paralisadas (o próprio documento cita mais de 11 mil empreendimentos federais parados).")

add("Renan Santos (Missão)", "Infraestrutura",
    "VI. Infraestrutura > Retomada de Angra 3 e exploração de fusão nuclear",
    "Retomada decisiva das obras de Angra 3 e atenção estratégica à energia de fusão nuclear.",
    "🟣",
    "Angra 3 é tecnicamente viável (fissão nuclear já dominada), mas está paralisada há mais de uma década por problemas de financiamento e gestão, tema fiscal legitimamente contestado. Já a menção à 'fusão nuclear' como prioridade de curto/médio prazo é tecnicamente impraticável no horizonte de um mandato: nenhum reator de fusão nuclear está em operação comercial em qualquer país do mundo até o momento; os projetos mais avançados (ITER, na França) seguem em fase experimental com previsão de resultados apenas para as décadas seguintes.",
    "O ITER (Reator Termonuclear Experimental Internacional), consórcio de 35 países incluindo UE, EUA, China, Rússia, Japão e Índia, é o maior projeto mundial de fusão nuclear e ainda não gerou energia comercial após décadas de desenvolvimento — evidenciando que 'atenção à fusão nuclear' como item de política energética nacional de curto prazo é mais aspiracional do que executável.")

add("Renan Santos (Missão)", "Meio Ambiente",
    "VI. Infraestrutura > Uso ostensivo da Licença Ambiental Especial (LAE) para acelerar projetos estratégicos",
    "Implementação plena da Lei Geral do Licenciamento Ambiental (Lei 15.190/2025) com uso ostensivo da Licença Ambiental Especial (LAE) para acelerar projetos de infraestrutura considerados estratégicos.",
    "🟡",
    "A Lei 15.190/2025 e a LAE são direito vigente, fruto de longo processo legislativo (PL 2159/2021) sancionado com vetos. O uso 'ostensivo' desse instrumento, criado para casos excepcionais de relevante interesse estratégico nacional, é tema de disputa legítima: associações ambientalistas e o Ministério Público Federal questionam se a ampliação do uso da LAE para acelerar licenciamentos reduz garantias de avaliação de impacto ambiental exigidas pelo art. 225, CF.",
    "A União Europeia enfrenta debate similar com o 'fast-track permitting' para projetos de energia limpa sob o Net-Zero Industry Act (2024), que também acelera licenciamento ambiental para projetos estratégicos mediante prazos máximos, sujeitos a controle judicial posterior — mecanismo com desenho mais delimitado do que uma autorização genérica de uso 'ostensivo'.")

add("Renan Santos (Missão)", "Saúde",
    "VII. Saúde > Sistema digital de saúde integrado (telemedicina, IA, mRNA, Genomas Brasil) inspirado no DoctorSV",
    "Sistema digital de saúde combinando telemedicina, diagnósticos por IA, monitoramento clínico, plataforma de mRNA para vacinas e terapias, e integração do Programa Genomas Brasil ao Prontuário Eletrônico do SUS, formando o maior banco de dados genômicos da América Latina.",
    "🟡",
    "A integração de dados genômicos individuais ao prontuário eletrônico nacional envolve dado sensível de saúde nos termos do art. 5º, II, da LGPD (Lei 13.709/2018), exigindo consentimento específico, finalidade delimitada e salvaguardas robustas contra vazamento ou uso discriminatório (ex.: por seguradoras). O documento não detalha o desenho de governança e proteção desses dados, o que é tecnicamente vago diante da sensibilidade da informação genômica.",
    "O sistema DoctorSV de El Salvador, citado como inspiração, integra prontuário digital nacional mas opera em escala muito menor (país de ~6 milhões de habitantes) e sob regime político de menor controle de privacidade de dados; a comparação mais adequada para um banco genômico nacional de saúde é o UK Biobank (Reino Unido) e o programa All of Us (EUA), ambos com anos de desenho regulatório específico e comitês de ética dedicados antes da coleta em larga escala.")

add("Renan Santos (Missão)", "Saúde",
    "VII. Saúde > Modelo Hub-and-Spoke, FNMA e isenções fiscais para atividades esportivas",
    "Adoção do modelo Hub-and-Spoke para regionalização de referências de saúde; criação do FNMA (Fundo Nacional de Modernização do Acesso) com repasses condicionados a desempenho municipal; plano de isenções fiscais para atividades esportivas.",
    "🟡",
    "O modelo Hub-and-Spoke é tecnicamente consolidado em sistemas de saúde regionalizados e compatível com a diretriz constitucional de regionalização e hierarquização do SUS (art. 198, CF). O FNMA com repasses condicionados a desempenho é juridicamente viável, mas carece de detalhamento sobre os indicadores e forma de cálculo, o que é fiscalmente vago. A isenção fiscal para atividades esportivas configura renúncia de receita ainda não dimensionada, exigindo estimativa de impacto orçamentário nos termos do art. 14 da LRF.",
    "O modelo hub-and-spoke é amplamente usado em sistemas de saúde regionalizados como o NHS britânico e o sistema de trauma dos EUA, com evidências robustas de melhora de desfechos em casos complexos quando bem implementado.")

add("Renan Santos (Missão)", "Cultura",
    "VIII. Cultura > Reforma do IPHAN (tombamentos) e do IBRAM (gestão de museus)",
    "Modernização da legislação de tombamento e melhorias na gestão do IPHAN; reforma do IBRAM com descontingenciamento de folha e parcerias com Organizações Sociais (OSs) para gestão de museus.",
    "🟢",
    "Reforma administrativa de órgãos federais e revisão de critérios de tombamento são matéria infraconstitucional, dentro da competência do Poder Executivo e do Congresso Nacional; a gestão de museus por OSs já é prática consolidada e validada pelo STF (ADI 1923, que declarou constitucional o modelo de Organizações Sociais).",
    "Sem comparação internacional específica necessária: gestão de patrimônio cultural por parcerias público-privadas é prática comum (ex.: Reino Unido, com trusts geridos por fundações privadas sem fins lucrativos para museus nacionais).")

add("Renan Santos (Missão)", "Educação",
    "IX. Educação > Código de conduta disciplinar nacional do estudante com centralização de competências na União",
    "Criação de código de conduta disciplinar nacional para estudantes, com punições objetivas e classificação de comportamentos, exigindo centralização de competências educacionais na União (hoje distribuídas entre entes federados).",
    "🟡",
    "A educação é competência comum e concorrente entre União, Estados e Municípios (art. 23, V, e art. 24, IX, CF), com a LDB (Lei 9.394/96) distribuindo atribuições entre os sistemas de ensino. Um código disciplinar nacional imposto pela União exigiria alteração da LDB e reformulação da divisão federativa de competências educacionais, o que é juridicamente possível por lei complementar/ordinária (não exige EC), mas tensiona a autonomia dos sistemas estaduais e municipais de ensino garantida pelo art. 211, CF.",
    "Códigos de conduta escolar nacionais existem em sistemas educacionais mais centralizados, como a França (règlement intérieur nacional combinado com regras locais) e Cingapura; já nos EUA, historicamente descentralizado, códigos disciplinares são definidos por distrito escolar (school district), refletindo o desenho federativo de cada país.")

add("Renan Santos (Missão)", "Educação",
    "IX. Educação > Revogação/mitigação da progressão continuada",
    "Mitigação e revogação gradual da progressão continuada nas escolas em que ainda vigora integralmente, criando outros instrumentos de retenção do aluno.",
    "🟡",
    "Tema pedagógico legitimamente contestado, sem obstáculo jurídico direto: a definição do regime de progressão escolar é competência dos sistemas de ensino (art. 24, IX, CF, e LDB). Prós: evita aprovação sem domínio de conteúdo, alinhando-se a evidências de learning loss. Contras: retenção em massa tem custo fiscal elevado e associação histórica com aumento de evasão escolar em idades mais avançadas, motivo original da adoção da progressão continuada nos anos 1990.",
    "Países como Finlândia mantêm progressão continuada com forte suporte pedagógico individualizado e bons resultados no PISA; já a retenção seletiva com critérios rígidos é usada na Alemanha e no Japão, associada a sistemas de acompanhamento mais robustos do que o brasileiro atual — a comparação sugere que o efeito da política depende mais do suporte pedagógico complementar do que da regra de progressão em si.")

add("Renan Santos (Missão)", "Desenvolvimento Econômico",
    "X. Zonas Econômicas Especiais > ZEE de Defesa (ZEED) no eixo Vale do Paraíba-Itajubá",
    "Criação da Zona Econômica Especial de Defesa (ZEED), no eixo Vale do Paraíba (SP)-Itajubá (MG), com foco em ciberdefesa, sistemas autônomos e tecnologia aeroespacial, sob governança conjunta das Forças Armadas.",
    "🟢",
    "Proposta juridicamente viável: zonas de incentivo fiscal e regulatório setorial já existem no ordenamento (ex.: Zona Franca de Manaus, art. 40 do ADCT) e a criação de um polo de defesa não encontra vedação constitucional, desde que respeitados os limites de renúncia fiscal da LRF.",
    "Modelo análogo ao 'Cluster de Défense' francês na região de Paris-Saclay e ao complexo industrial-militar de Huntsville (Alabama, EUA), ambos concentrando geograficamente P&D e manufatura de defesa em parceria entre Forças Armadas, universidades e indústria privada.")

add("Renan Santos (Missão)", "Desenvolvimento Econômico",
    "XI. Terras Raras > Parcerias em segundo/terceiro escalão (Japão, Índia, Canadá, Vietnã, Taiwan) e estrutura de financiamento (BNDES 50%, agências dos EUA 35%, fundos verdes europeus 10%, capital privado 5%)",
    "Parcerias estratégicas com Japão (ímãs permanentes), Índia (mercados do Sul Global), Canadá, Vietnã e Taiwan (semicondutores), complementando o financiamento de ~R$ 20 bilhões via BNDES, agências dos EUA, fundos europeus e capital privado.",
    "🟡",
    "Proposta legalmente viável (acordos de cooperação internacional não exigem alteração constitucional, dependem de negociação bilateral e eventual aprovação do Congresso via art. 49, I, CF, para tratados), mas fiscalmente vaga quanto à real disposição dos parceiros internacionais em aportar os percentuais projetados, que dependem de negociações ainda não iniciadas.",
    "Estrutura de financiamento multilateral semelhante foi usada no Chile para desenvolvimento da cadeia do lítio (parcerias com Codelco, China e capital privado) e na Austrália, que atraiu investimento direto dos EUA e Japão para diversificação da cadeia de terras raras fora da China via Critical Minerals Facility.")

add("Renan Santos (Missão)", "Desenvolvimento Econômico",
    "XII. Agricultura e Tecnologia > Projeto Abaporu (laboratório nacional de IA) e Zonas Econômicas de Alta Inteligência (ZEAIs)",
    "Criação do Projeto Abaporu, laboratório nacional de inteligência artificial com capital privado majoritário e governança independente, e das ZEAIs (Zonas Econômicas de Alta Inteligência), subtipo de ZEE com regime tributário, regulatório e energético próprio para a cadeia de IA.",
    "🟡",
    "Juridicamente viável nos mesmos moldes das demais ZEEs propostas (regime especial fiscal setorial), mas tecnicamente ambicioso: um laboratório nacional de IA de ponta com 'capital privado majoritário' e mandato de explorar 'vantagens competitivas únicas' é vago quanto a modelo de governança e proteção de propriedade intelectual gerada com eventual participação de capital estrangeiro.",
    "Modelo comparável ao Mila (Instituto de IA de Montreal, Canadá) e ao Allen Institute for AI (EUA), ambos combinando capital privado/filantrópico com apoio estatal; a França criou os 'clusters IA' regionais com incentivo fiscal específico como parte da Estratégia Nacional de IA de 2024.")

add("Renan Santos (Missão)", "Agropecuária",
    "XII. Agricultura e Tecnologia > Revogação da Nota Técnica 4/2025 do MDA e endurecimento penal do esbulho possessório",
    "Revogação da Nota Técnica nº 4/2025 do Ministério do Desenvolvimento Agrário e instrução às polícias para repressão a invasões, com endurecimento da legislação penal sobre esbulho possessório.",
    "🟡",
    "A revogação de ato administrativo infralegal (Nota Técnica) é integralmente possível pelo Poder Executivo seguinte, sem necessidade de lei. O endurecimento penal do esbulho possessório (art. 161, §1º, II, do Código Penal) é matéria de competência da União (art. 22, I, CF) e não encontra vedação constitucional, mas é tema ideologicamente contestado: de um lado, argumenta-se que fortalece a segurança jurídica da propriedade rural produtiva; de outro, movimentos sociais e parte da doutrina agrária sustentam que criminalizar de forma mais severa a ocupação pode dificultar a função social da propriedade (art. 186, CF) em áreas comprovadamente improdutivas.",
    "Sem comparação internacional direta relevante — a dinâmica de ocupações de terra por movimentos sociais organizados é relativamente específica ao contexto latino-americano (padrão também observado, com desenhos jurídicos distintos, na África do Sul pós-apartheid e nas Filipinas).")

add("Renan Santos (Missão)", "Agropecuária",
    "XII. Agricultura e Tecnologia > Auditoria e moratória de novos assentamentos até produtivização dos 140 milhões de hectares já destinados à reforma agrária",
    "Suspensão da criação de novos assentamentos de reforma agrária até que os já existentes (140 milhões de hectares) atinjam níveis de produtividade compatíveis com os demais imóveis rurais; reformulação dos critérios do Decreto 11.637/2023.",
    "🟡",
    "Tema ideologicamente contestado, sem vedação constitucional direta: a reforma agrária é mandamento constitucional (art. 184, CF), mas a Constituição não fixa ritmo obrigatório de novos assentamentos, cabendo ao Poder Executivo a discricionariedade sobre a política. Argumento a favor: accountability sobre baixa produtividade histórica de parte dos assentamentos (dado citado no próprio documento: renda líquida média de ~R$ 288/mês). Argumento contrário: moratória geral pode conflitar com a função social da propriedade como fundamento da política de reforma agrária e penalizar famílias que aguardam titulação por décadas, independentemente do desempenho de assentamentos anteriores.",
    "Auditorias de produtividade em reforma agrária existem em outros países latino-americanos (Colômbia, Bolívia), geralmente vinculadas a mecanismos de apoio técnico contínuo, e não apenas a moratória de novas terras — a ausência desse componente de suporte técnico no documento é uma lacuna relevante.")

add("Renan Santos (Missão)", "Política Externa",
    "XIII. Política Externa > Pacto Interamericano contra o crime organizado com tribunal internacional especializado",
    "Guerra contra o Tráfico como questão de segurança nacional de nível militar, com Pacto Interamericano contra o crime organizado liderado pelo Brasil, ancorado na Convenção de Palermo e na OEA, incluindo um tribunal internacional especializado em criminalidade transnacional.",
    "🟡",
    "A criação de um tribunal internacional especializado exige tratado multilateral aprovado por cada país signatário (no Brasil, via art. 49, I, CF) e cessão de parcela de jurisdição penal, tema sensível de soberania para todos os países envolvidos — não depende apenas da vontade brasileira. É tecnicamente vago quanto ao desenho institucional (jurisdição complementar ou concorrente com tribunais nacionais?).",
    "O modelo mais próximo é o Tribunal Penal Internacional (TPI), mas este trata de crimes contra a humanidade, guerra e genocídio, não de narcotráfico; iniciativas regionais contra crime organizado transnacional, como a Convenção de Palermo (ONU, 2000) já ratificada pelo Brasil, operam por cooperação judiciária e extradição, não por tribunal supranacional dedicado — não há precedente de tribunal internacional específico para narcotráfico em nenhuma região do mundo.")

add("Renan Santos (Missão)", "Política Externa",
    "XIII. Política Externa > Desdolarização da América do Sul com cesta de moedas liderada pelo real",
    "Redução da dependência do dólar americano na América do Sul mediante criação de cesta de moedas regional liderada pelo real, linhas de swap entre bancos centrais e cooperação monetária regional.",
    "🟡",
    "Tema econômico legitimamente contestado, sem obstáculo jurídico interno relevante (acordos de swap cambial já são praticados pelo Banco Central, ex.: swap Brasil-China de 2023). Argumento a favor: reduz exposição a choques cambiais externos e fortalece integração regional. Argumento contra: o real não tem liquidez, estabilidade histórica nem reservas suficientes para servir como âncora regional nos moldes do dólar; tentativas De dolarização parcial na região (como o projeto do 'Sur', Brasil-Argentina, 2023) não avançaram por divergências macroeconômicas entre os países.",
    "O caso mais bem-sucedido de moeda regional é o euro, que exigiu décadas de convergência fiscal e monetária entre economias muito mais próximas em tamanho e estabilidade do que as sul-americanas; tentativas menos ambiciosas, como o Sucre venezuelano (2010, entre países do ALBA), fracassaram por falta de lastro e confiança monetária.")

add("Renan Santos (Missão)", "Política Externa",
    "XIII. Política Externa > Fortalecimento da Base Industrial de Defesa (BID) e proteção de fronteiras via SISFRON",
    "Expansão da capacidade produtiva e tecnológica do setor de defesa (BID), investimento em ciberdefesa, e expansão do SISFRON (Sistema Integrado de Monitoramento de Fronteiras) para vigilância e presença estatal permanente nas fronteiras.",
    "🟢",
    "Proposta dentro do ordenamento vigente: o SISFRON já existe desde 2011 como programa do Exército Brasileiro, e o fortalecimento da BID é compatível com a Política Nacional de Defesa e políticas industriais já praticadas (ex.: incentivos da Lei do Bem para P&D de defesa).",
    "Israel e a Coreia do Sul são referências mundiais em desenvolvimento de indústria de defesa doméstica combinado a vigilância de fronteira tecnológica, com investimento estatal contínuo de longo prazo — modelo citado implicitamente pela proposta ao buscar autonomia tecnológica em defesa.")

add("Renan Santos (Missão)", "Desenvolvimento Social",
    "XIV. Desfavelização > Iniciativa Sentinela (monitoramento satelital) e reforma do Minha Casa Minha Vida",
    "Monitoramento mensal por satélite das áreas urbanas e periurbanas (Iniciativa Sentinela, adaptando tecnologia do INPE usada contra desmatamento) e reforma do Minha Casa Minha Vida, redirecionando recursos para aquisição de imóveis em áreas já estruturadas.",
    "🟢",
    "Uso de sensoriamento remoto para monitoramento urbano é tecnicamente viável e não encontra vedação legal; a reforma do MCMV para redirecionar recursos é matéria infralegal, dentro da competência do Poder Executivo para reformular o programa (Lei 14.620/2023).",
    "Monitoramento satelital de ocupações urbanas informais é usado na Índia (para mapeamento de slums) e no Quênia (Nairóbi), geralmente combinado com equipes de campo, já que imagens de satélite sozinhas têm limitações para captar dinâmicas de ocupação em áreas densamente construídas.")

print("Renan Santos - adicionados:", len([1 for _ in range(20)]))

# ===== Wilson Grassi (Democrata) — Sessão E (continuação): auditoria por subtítulo completa =====

add("Wilson Grassi (Democrata)", "Finanças Públicas",
    "Eixo 1 — Reforma Tributária > Salvaguardas do IUF: devolução na exportação, compensação em cadeias longas e cláusula de revisão automática",
    "Quatro salvaguardas escritas no texto da futura emenda do Imposto Único Federal: devolução do tributo incidente na cadeia exportadora, regime de compensação para cadeias produtivas longas, blindagem definitiva da desoneração da folha e gatilho de suspensão automática da transição em caso de frustração de arrecadação por dois exercícios.",
    "🟡",
    "As salvaguardas são juridicamente viáveis como parte do desenho de uma futura PEC (matéria de emenda constitucional, art. 60, CF), mas o documento reconhece o problema técnico central sem resolvê-lo: um tributo sobre movimentação financeira é, por natureza, cumulativo ('em cascata'), incidindo a cada etapa da cadeia produtiva — o oposto da não cumulatividade buscada pela reforma do IVA dual (IBS/CBS) aprovada na EC 132/2023, atualmente em implementação. A coexistência de dois modelos tributários com lógicas opostas (um dual não cumulativo para ICMS/ISS/PIS-Cofins, outro cumulativo e monofásico para os tributos federais) é tecnicamente inédita e fiscalmente incerta quanto aos efeitos sobre preços e verticalização de cadeias.",
    "Impostos cumulativos sobre movimentação financeira (bank transaction tax) foram tentados em países como Argentina (Impuesto a los Débitos y Créditos, desde 2001) e Colômbia (Gravamen a los Movimientos Financieros, desde 1998); ambos mantiveram o tributo por décadas como fonte de arrecadação de emergência, mas nenhum o adotou como substituto de todo o sistema tributário federal — a experiência internacional mais próxima de um imposto único amplo sobre transações (a extinta CPMF brasileira, 1997-2007) foi extinta justamente por pressão do setor produtivo quanto ao efeito cascata.")

add("Wilson Grassi (Democrata)", "Gestão Pública",
    "Eixo 2 — Trabalho > Deferimento tácito com responsabilização de servidor e dirigente por descumprimento de prazo",
    "Prazo legal de resposta da administração em pedidos de regularização, com deferimento automático por decurso de prazo; simultaneamente, apuração automática de atraso, efeito sobre avaliação funcional e gratificação de desempenho do servidor, e responsabilização do dirigente máximo do órgão por índice de descumprimento.",
    "🟢",
    "O deferimento tácito por decurso de prazo já tem base no ordenamento (art. 6º-A da Lei da Liberdade Econômica, Lei 13.874/2019, para atos de baixo risco) e a responsabilização funcional por desídia está prevista na Lei 8.112/1990 (art. 117, XV c/c art. 132). A proposta amplia a aplicação de institutos já existentes, sem exigir alteração constitucional.",
    "Mecanismos de 'silêncio positivo' com efeito de deferimento automático são comuns na União Europeia (ex.: Diretiva de Serviços 2006/123/CE) e em Portugal, onde o Código do Procedimento Administrativo prevê deferimento tácito para determinados atos, sempre combinado com trilha de auditoria e responsabilização do agente público, tal como proposto aqui.")

add("Wilson Grassi (Democrata)", "Desenvolvimento Econômico",
    "Eixo 2 — Trabalho > Revisão do degrau tributário do MEI e efetivação do tratamento favorecido em compras públicas (LC 123/2006)",
    "Revisão do enquadramento do MEI para reduzir o 'degrau tributário' que desestimula o crescimento formal; exigência de motivação específica e auditável para afastar a reserva de compras públicas ao pequeno porte já prevista nos arts. 47 a 49 da LC 123/2006, hoje frequentemente afastada por justificativa genérica.",
    "🟡",
    "A exigência de motivação específica para afastar benefício legal já existente é juridicamente sólida e reforça o princípio da motivação dos atos administrativos (art. 50, Lei 9.784/99). Já a revisão do 'degrau tributário' do MEI para Simples Nacional é tecnicamente vaga quanto ao desenho concreto — o documento identifica o problema (efeito cliff ao ultrapassar o teto de faturamento) sem apresentar a solução (transição gradual? faixas intermediárias?).",
    "O problema do 'cliff effect' em regimes simplificados de tributação de pequenas empresas é bem documentado nos EUA (limiares do Small Business Administration) e no Reino Unido (VAT threshold), ambos adotando mecanismos de transição gradual (taper relief) para evitar o desincentivo ao crescimento — mecanismo que o documento brasileiro ainda não detalha.")

add("Wilson Grassi (Democrata)", "Segurança Pública",
    "Eixo 3 — Segurança Pública > Pilar 2: asfixia financeira do crime organizado (integração UIF/Receita/PF/MP e cooperação internacional sobre criptoativos)",
    "Integração operacional permanente entre a Unidade de Inteligência Financeira (Coaf), Receita Federal, Polícia Federal e Ministério Público, com prioridade orçamentária para investigação patrimonial e cooperação internacional para rastrear ativos remetidos ao exterior e operações com criptoativos.",
    "🟢",
    "Proposta dentro do ordenamento vigente: a Lei 9.613/1998 (lavagem de dinheiro) e a Lei 12.850/2013 (organizações criminosas) já preveem os instrumentos de investigação patrimonial e cooperação entre órgãos; a proposta é de execução e integração operacional, não de nova legislação.",
    "A estratégia de 'seguir o dinheiro' (follow the money) é o eixo central do combate ao crime organizado nos EUA (via FinCEN) e na Itália (Direzione Investigativa Antimafia), amplamente considerada mais eficaz no desmonte de organizações criminosas do que a repressão apenas ao varejo do tráfico — a Itália, em particular, é referência mundial em confisco patrimonial de bens da máfia desde a Lei Rognoni-La Torre de 1982.")

add("Wilson Grassi (Democrata)", "Segurança Pública",
    "Eixo 3 — Segurança Pública > Pilar 3: fechar a porta de entrada (vigilância de fronteiras, escaneamento de portos e controle da cadeia de armas legais)",
    "Vigilância eletrônica contínua dos trechos críticos de fronteira com sensoriamento remoto e apoio das Forças Armadas; escaneamento não invasivo de contêineres nos principais portos com meta pública de percentual de carga inspecionada; controle e auditoria de estoque na cadeia de armas e munições legais.",
    "🟢",
    "Medidas de execução de competências federais já estabelecidas (fronteiras, portos e controle de armas são matéria federal, art. 21, CF); o controle da cadeia de armas legais para evitar desvio ao crime é reforço de fiscalização sobre o Sistema Nacional de Armas (Sinarm), sem inovação legislativa necessária.",
    "Escaneamento não invasivo de containers é padrão internacional promovido pela Organização Mundial de Aduanas (quadro SAFE) e usado extensivamente pelos portos de Roterdã e Cingapura; o percentual de inspeção de carga em portos brasileiros é hoje muito inferior ao de portos europeus e asiáticos de grande volume, segundo dados da própria Receita Federal.")

add("Wilson Grassi (Democrata)", "Desenvolvimento Social",
    "Eixo 4 — Saúde Única > Obrigatoriedade progressiva do Cadastro Nacional de Animais Domésticos (SinPatinhas) para quem usa recurso público",
    "Defesa da obrigatoriedade progressiva do Cadastro Nacional de Animais Domésticos (hoje voluntário, salvo para quem usa recurso federal em castração/microchipagem), começando pelo animal atendido com dinheiro público e pelo animal comercializado, para permitir responsabilização do tutor por abandono.",
    "🟢",
    "Proposta juridicamente viável por lei ordinária (o cadastro já existe pela Lei 15.046/2024; a ampliação da obrigatoriedade é alteração legislativa dentro da competência da União para legislar sobre fauna, art. 24, VI, CF), sem entrave constitucional identificado.",
    "Cadastro obrigatório de animais domésticos com responsabilização por abandono é modelo consolidado na União Europeia (regulamentação de microchipagem obrigatória em países como Alemanha, França e Portugal), onde a identificação eletrônica permite rastrear e multar tutores que abandonam animais.")

add("Wilson Grassi (Democrata)", "Direitos",
    "Eixo 5 — Proteção Animal > Apoio ao sistema nacional de proteção animal em tramitação e implementação efetiva da Lei Amar (15.355/2026)",
    "Apoio à aprovação do projeto de lei em tramitação que cria sistema nacional de proteção animal (cadastro, cadastro de infratores e fundo próprio); implementação efetiva da Lei 15.355/2026 (Política de Acolhimento e Manejo de Animais Resgatados), com treinamento de equipes de resgate e centros de triagem antes de desastres.",
    "🟢",
    "Apoio a projeto de lei em tramitação e execução de lei já vigente não apresenta obstáculo jurídico; trata-se de proposta de execução administrativa e articulação legislativa.",
    "Planos de contingência para resgate animal em desastres integrados à defesa civil são prática consolidada nos EUA desde o PETS Act (Pets Evacuation and Transportation Standards Act, 2006), aprovado após falhas de resgate de animais no furacão Katrina — precedente direto para o desenho da Lei Amar brasileira.")

add("Wilson Grassi (Democrata)", "Agropecuária",
    "Eixo 6 — Agropecuária > Programa nacional de bem-estar animal na cadeia produtiva (manejo, transporte e abate) com assistência técnica e diplomacia sanitária",
    "Programa nacional de boas práticas de manejo, transporte e abate construído com o setor produtivo e com prazo de adequação negociado; assistência técnica e crédito em condições melhores para quem adota o padrão; presença técnica permanente em foros internacionais de negociação de acesso a mercado.",
    "🟢",
    "Medida de indução por incentivo (crédito diferenciado) e cooperação técnica, sem imposição unilateral; compatível com a competência da União para legislar sobre defesa sanitária animal (art. 24, V, CF) e com compromissos internacionais já assumidos pelo Brasil na Organização Mundial de Saúde Animal (OMSA).",
    "Exigências crescentes de bem-estar animal já condicionam acesso a mercados como a União Europeia (Regulamento CE 1099/2009 sobre abate) e o Reino Unido; países exportadores como a Nova Zelândia e a Austrália investiram em certificação de bem-estar animal como vantagem competitiva de exportação, modelo que a proposta busca replicar.")

add("Wilson Grassi (Democrata)", "Saúde",
    "Eixo 7 — Saúde > Revisão da lista de medicamentos de dispensação gratuita por critério de evidência e de internação evitada",
    "Revisão da lista de medicamentos de dispensação gratuita do SUS com base em critério de evidência científica e de impacto na redução de internações, e não apenas por critério histórico ou de pressão política.",
    "🟡",
    "Juridicamente viável — a incorporação e revisão de medicamentos no SUS já segue rito próprio pela Conitec (Lei 12.401/2011), que aplica análise de custo-efetividade. O tema é legitimamente contestado: de um lado, argumenta-se que a racionalização por evidência melhora o uso do orçamento público de saúde; de outro, pacientes em tratamento crônico e associações de portadores de doenças raras frequentemente se opõem a mudanças de lista por temor de descontinuidade de tratamento, tema recorrente em judicialização da saúde no Brasil.",
    "Avaliação de tecnologias em saúde (HTA) para decidir incorporação e permanência de medicamentos em listas públicas é prática consolidada no NICE britânico e no G-BA alemão, ambos usando critérios de custo-efetividade comparáveis ao que a proposta brasileira sugere.")

add("Wilson Grassi (Democrata)", "Esporte",
    "Eixo 9 — Esporte > Padrão nacional de educação física escolar com cofinanciamento condicionado e avaliação periódica de aptidão física",
    "Padrão nacional mínimo de carga horária, espaço e material para educação física nas escolas, com cofinanciamento federal condicionado ao cumprimento verificado; avaliação periódica de aptidão física e motora dos escolares com dado agregado publicado; calendário nacional permanente de jogos escolares.",
    "🟢",
    "A educação física já é componente curricular obrigatório pela LDB (Lei 9.394/96); a indução federal por cofinanciamento condicionado é instrumento já usado em outras políticas educacionais (ex.: Novo Fundeb) e não invade a competência municipal sobre o ensino fundamental, apenas a induz financeiramente.",
    "Sistemas de triagem esportiva escolar com avaliação física periódica são usados na China e na Austrália como base de detecção de talentos para o esporte de alto rendimento, integrando dados de aptidão física desde a infância — o documento cita implicitamente esse modelo ao vincular educação física a formação de atletas.")

add("Wilson Grassi (Democrata)", "Infraestrutura",
    "Eixo 10 — Habitação > Fontes de financiamento habitacional: redirecionamento de FGTS/SBPE, automatização da análise e garantia pública parcial",
    "Direcionamento de recursos do FGTS e do Sistema Brasileiro de Poupança e Empréstimo (SBPE) para a faixa de renda hoje sem acesso a financiamento, com subsídio explícito e orçado; redução do custo de originação via automatização e cartório eletrônico; garantia pública parcial para quem tem histórico de aluguel mas não tem entrada.",
    "🟡",
    "Juridicamente viável — redirecionamento de recursos do FGTS depende de deliberação do Conselho Curador (Lei 8.036/90) e não exige lei nova; porém, é fiscalmente vago quanto ao volume de subsídio público necessário e à sustentabilidade atuarial do fundo diante da garantia pública parcial proposta, que expõe a União a risco de crédito em caso de inadimplência em massa.",
    "Garantias públicas parciais para financiamento habitacional de famílias sem histórico formal de crédito são usadas no Federal Housing Administration (FHA) dos EUA desde 1934, com resultados mistos ao longo de décadas — a crise de 2008 evidenciou os riscos fiscais de expandir garantia pública sem controle de subscrição rigoroso.")

add("Wilson Grassi (Democrata)", "Reforma Institucional",
    "Eixo 11 — Estado Digital > Proteção de dados pessoais na administração federal e revisão periódica do estoque regulatório com revogação automática",
    "Cumprimento efetivo da LGPD dentro da administração federal, com encarregado de dados designado em cada órgão e relatórios de impacto publicados; revisão periódica obrigatória do estoque de normas infralegais, com revogação automática da norma que não passar na revisão (sunset clause regulatório).",
    "🟢",
    "Cumprimento da LGPD (Lei 13.709/2018) pela própria administração pública é obrigação legal já vigente, não inovação. A cláusula de revisão periódica com revogação automática por decurso de prazo (sunset clause) é instrumento já usado no direito regulatório brasileiro (ex.: análise de impacto regulatório da Lei 13.874/2019) e não encontra vedação constitucional.",
    "Sunset clauses regulatórias são padrão em jurisdições como Austrália e Canadá, onde normas administrativas expiram automaticamente se não revalidadas periodicamente, forçando revisão ativa do estoque normativo — mecanismo apontado por organismos como a OCDE como boa prática de qualidade regulatória.")

add("Wilson Grassi (Democrata)", "Infraestrutura",
    "Eixo 12 — Infraestrutura > Cobrança da meta de universalização do saneamento (marco legal de 2020) com transparência por prestador",
    "Cobrança da meta de universalização do saneamento básico já fixada pelo marco legal do saneamento (Lei 14.026/2020), acompanhada indicador a indicador e por prestador, com transparência pública sobre quem vai descumprir o prazo antes do seu vencimento.",
    "🟢",
    "Trata-se de execução e fiscalização de meta legal já vigente (Lei 14.026/2020, que fixou 2033 como prazo para universalização), sem necessidade de nova legislação; a transparência por prestador é compatível com a regulação da ANA (Agência Nacional de Águas e Saneamento Básico) como ente regulador de referência nacional.",
    "Sem comparação internacional adicional necessária — a lógica de metas públicas monitoradas por regulador nacional é comum em países com saneamento universalizado, como o Reino Unido (Ofwat) e a Austrália.")

add("Wilson Grassi (Democrata)", "Defesa Nacional",
    "Eixo 13 — Defesa > Base Industrial de Defesa com conteúdo nacional e contratos plurianuais protegidos de contingenciamento",
    "Contratos plurianuais de projetos estratégicos de defesa (caça, submarino, fragata, blindado) protegidos de contingenciamento orçamentário; Base Industrial de Defesa com exigência de conteúdo nacional e meta de exportação; defesa cibernética tratada como infraestrutura crítica.",
    "🟢",
    "Contratação plurianual de projetos estratégicos de defesa já é praticada no Brasil (ex.: Programa de Desenvolvimento de Submarinos, Gripen) via legislação orçamentária específica; a proteção contra contingenciamento é matéria de LDO/LOA, sem entrave constitucional, embora dependa de espaço fiscal.",
    "Israel e Coreia do Sul são referências mundiais em conteúdo nacional obrigatório e política de exportação de defesa como estratégia deliberada de desenvolvimento industrial, ambos combinando proteção orçamentária de longo prazo a projetos estratégicos com forte disciplina de execução.")

add("Wilson Grassi (Democrata)", "Política Externa",
    "Eixo 13 — Defesa > Critério 'Brasil em primeiro lugar' nas negociações internacionais: reciprocidade automática e contrapartida obrigatória",
    "Critério único para toda negociação internacional (comercial, sanitária, ambiental, tecnológica ou de defesa): acordo comercial que não abre mercado para produto brasileiro não é assinado; barreira sanitária ou tarifária é respondida com reciprocidade; investimento estrangeiro em setor estratégico exige contrapartida em conteúdo nacional e transferência de tecnologia.",
    "🟡",
    "Tema legitimamente contestado no espectro econômico. Argumento a favor: fortalece poder de barganha do Brasil em negociações bilaterais, seguindo lógica de reciprocidade já prevista em acordos da OMC. Argumento contra: exigência sistemática de contrapartida em conteúdo nacional para todo investimento estrangeiro estratégico pode reduzir o volume de investimento direto estrangeiro recebido e tensionar acordos multilaterais de comércio e investimento (ex.: cláusulas de tratamento nacional em tratados bilaterais de investimento), sendo criticado por economistas liberais como protecionismo disfarçado de pragmatismo.",
    "Exigências de conteúdo local como contrapartida a investimento estrangeiro (local content requirements) são usadas por diversos países (Brasil já as praticou no setor de petróleo e gás via ANP, e na Índia com o programa 'Make in India'), mas a Organização Mundial do Comércio já condenou esse tipo de exigência em disputas específicas (ex.: caso Índia-Células Solares, 2016) por violação ao Acordo sobre Medidas de Investimento Relacionadas ao Comércio (TRIMs).")

print("Wilson Grassi - adicionados")

# ===== Augusto Cury (AVANTE) — Sessão E (conclusão): auditoria por subtítulo completa =====

add("Augusto Cury (AVANTE)", "Desenvolvimento Econômico",
    "Projeto 10 > Brasil Exportador: cinco Zonas Francas de Exportação regionais e criação da ZONE (Zona Nacional de Exportação)",
    "Criação de cinco Zonas Francas de Exportação especializadas por região (Fortaleza: energia/IA; Bahia: petroquímica; Rio de Janeiro: petróleo e gás naval; São Paulo: Indústria 4.0/semicondutores; Rio Grande do Sul: agroindústria), com regime tributário competitivo e nova governança federal (ZONE) para coordenar o programa.",
    "🟡",
    "Zonas de incentivo fiscal regional já existem no ordenamento (ex.: Zona Franca de Manaus, art. 40 do ADCT) e a criação de novas zonas por lei ordinária não encontra vedação constitucional direta, mas exige compatibilização com a reforma tributária em curso (EC 132/2023): regimes especiais estaduais de ICMS/ISS estão sendo substituídos pelo IBS/CBS não cumulativo a partir de 2026, e o desenho de 'regime tributário competitivo' para cada zona precisará se encaixar nesse novo sistema, o que o documento não detalha — lacuna fiscal relevante.",
    "Zonas econômicas especiais orientadas à exportação são o modelo por trás do sucesso de Shenzhen (China) e das zonas de livre comércio dos Emirados Árabes Unidos (Jebel Ali); a experiência chinesa mostra que o sucesso depende de infraestrutura logística de classe mundial e estabilidade regulatória de longuíssimo prazo (décadas), não apenas da criação formal da zona.")

add("Augusto Cury (AVANTE)", "Segurança Pública",
    "Projeto 18 > FATO — criação da FOCO (Força de Combate Municipal) com cerca de 5% do funcionalismo municipal",
    "Criação da FOCO, força de segurança municipal correspondendo a aproximadamente 5% da força de trabalho do serviço público de cada município, com atribuições de prevenção da violência, monitoramento urbano, proteção escolar, defesa civil e resposta rápida a crises, como apoio operacional às demais polícias.",
    "🟡",
    "A Constituição já prevê guardas municipais no art. 144, §8º, mas restringe sua atuação à 'proteção de bens, serviços e instalações' do município — não à 'prevenção da violência' em sentido amplo ou ao policiamento ostensivo geral, que são atribuições da Polícia Militar (art. 144, §5º, CF). O STF já reconheceu competências ampliadas às guardas municipais em julgamentos recentes (ex.: RE 608.588, sobre atuação em trânsito), mas uma força com atribuições tão extensas quanto as descritas (patrulhamento preventivo geral, resposta a crises, apoio a operações contra crime organizado) tensiona os limites já fixados pela jurisprudência para o papel constitucional das guardas municipais, podendo ser objeto de questionamento judicial se implementada por norma infraconstitucional sem delimitar claramente esse limite.",
    "Forças de segurança municipal com atribuições mais amplas que a guarda patrimonial tradicional existem em países como os EUA (municipal police departments, responsáveis pela maior parte do policiamento ostensivo) e o Reino Unido (police forces territoriais), mas nesses países a divisão constitucional de competências em segurança pública é distinta da brasileira, que concentra o policiamento ostensivo nas Polícias Militares estaduais.")

add("Augusto Cury (AVANTE)", "Segurança Pública",
    "Projeto 18 > FATO — reconhecimento facial, drones e análise preditiva de criminalidade em rede nacional integrada",
    "Centro Integrado de Inteligência Nacional reunindo em tempo real mandados de prisão, veículos roubados, armas ilegais, organizações criminosas e inteligência financeira; uso de reconhecimento facial, leitura automática de placas, drones de patrulhamento e análise preditiva da criminalidade.",
    "🟡",
    "O uso de reconhecimento facial em monitoramento urbano em tempo real é tecnologia sensível sob a LGPD (dado biométrico, art. 5º, II) e já é objeto de restrições e vedações em diversas cidades e estados brasileiros por decisão judicial ou norma local, diante de evidências de maior taxa de erro em reconhecimento de pessoas negras (vieses documentados em estudos como os do MIT Media Lab). O documento menciona 'conforme a legislação vigente', mas não há hoje marco legal federal específico que discipline reconhecimento facial em segurança pública, o que é tecnicamente vago quanto à viabilidade imediata da proposta.",
    "O uso de reconhecimento facial em policiamento é objeto de forte controvérsia internacional: a União Europeia, no AI Act (2024), proibiu o uso de reconhecimento facial em tempo real em espaços públicos para fins de aplicação da lei, salvo exceções estritas (busca de vítimas, prevenção de ataque terrorista iminente); já a China e alguns estados dos EUA adotam o uso extensivo, com bancos de dados oficiais reconhecendo taxas de erro mais altas para grupos minoritários, tema tratado pelo NIST (National Institute of Standards and Technology, EUA) em estudos de acurácia por grupo demográfico.")

add("Augusto Cury (AVANTE)", "Saúde",
    "Tese 6 > Programa de prevenção à ansiedade, automutilação e suicídio, com educação emocional nas escolas",
    "Programa de prevenção com foco em educação emocional, identificação precoce de fatores de risco, capacitação de profissionais da educação e da saúde e fortalecimento de redes de apoio a famílias, voltado especialmente a crianças, adolescentes e jovens.",
    "🟢",
    "Proposta de política pública preventiva de saúde mental, compatível com diretrizes já adotadas pelo Ministério da Saúde (Política Nacional de Prevenção do Suicídio, Portaria GM/MS nº 1.876/2006, atualizada por normas posteriores) e com a Lei 13.819/2019, que institui a Política Nacional de Prevenção da Automutilação e do Suicídio. Não há obstáculo jurídico; trata-se de ampliação de política já existente.",
    "Programas escolares de educação socioemocional com foco em prevenção de autolesão têm evidência internacional consolidada, como o programa finlandês 'KiVa' (antibullying, com componente de saúde emocional) e o modelo australiano 'Zero Suicide Framework', ambos frequentemente citados como referência em políticas de prevenção baseadas em capacitação de educadores e identificação precoce.")

add("Augusto Cury (AVANTE)", "Direitos",
    "Tese 12 > Transparência salarial de gênero e correção de juros mais altos cobrados de mulheres",
    "Enfrentamento da disparidade salarial de gênero (~21% menor para mulheres) por meio de políticas de transparência salarial, fiscalização rigorosa e mecanismos de correção de desigualdades no mercado de trabalho e no sistema financeiro.",
    "🟢",
    "A transparência salarial de gênero já é lei vigente no Brasil (Lei 14.611/2023, que obriga empresas com 100+ empregados a publicar relatórios semestrais de transparência salarial e critérios remuneratórios, com fiscalização do Ministério do Trabalho); a proposta amplia a aplicação de uma política já em vigor, sem necessidade de nova legislação, mas também sem indicar o que muda em relação à lei atual.",
    "A Islândia foi o primeiro país a exigir certificação obrigatória de igualdade salarial (Equal Pay Certification, desde 2018), com multas para empresas não certificadas; a União Europeia aprovou diretiva de transparência salarial em 2023 (Diretiva 2023/970), com prazo de transposição até 2026, tornando o tema uma tendência regulatória global da qual o Brasil já é parte com a Lei 14.611/2023.")

add("Augusto Cury (AVANTE)", "Direitos",
    "Tese 12 > Regulação de conteúdos nocivos sobre padrões de beleza nas redes sociais voltados a adolescentes",
    "Campanhas de conscientização, regulação de conteúdos nocivos e fortalecimento da educação emocional nas escolas para enfrentar o impacto de padrões de beleza distorcidos nas redes sociais sobre a saúde mental de adolescentes.",
    "🟡",
    "Regulação de conteúdo digital voltado à proteção de crianças e adolescentes é matéria já disciplinada pelo Marco Civil da Internet (Lei 12.965/2014), pelo ECA (art. 71, direito à informação adequada) e por projetos em tramitação sobre segurança digital de crianças (ex.: PL das Fake News/PL 2630, e o PL 2628/2022 sobre proteção de crianças e adolescentes em ambientes digitais). O tema é tecnicamente vago quanto ao mecanismo de 'regulação de conteúdo' proposto e legitimamente contestado: de um lado, protege a saúde mental de adolescentes; de outro, qualquer regulação de conteúdo online enfrenta o desafio de não configurar censura prévia, vedada pelo art. 5º, IX, CF, exigindo desenho cuidadoso (ex.: foco em design de plataforma e algoritmo, não em censura de conteúdo específico).",
    "A Austrália aprovou em 2024 lei que proíbe o acesso de menores de 16 anos a redes sociais, mecanismo mais restritivo do que o sugerido pelo documento; já a União Europeia regula o design de plataformas voltadas a menores via o Digital Services Act (2022, com aplicação plena desde 2024), com obrigações de mitigação de risco para saúde mental de adolescentes, sem proibição de conteúdo — modelo mais próximo do que a proposta brasileira sugere.")

print("Augusto Cury - adicionados")
