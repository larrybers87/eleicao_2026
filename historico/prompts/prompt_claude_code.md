# Prompt para Claude Code — Site de compatibilidade com candidatos (2026)

Cole o texto abaixo no Claude Code (terminal, VS Code ou desktop) como instrução inicial do projeto. O arquivo `teses.json` (anexo/no mesmo diretório) precisa estar acessível ao Claude Code antes de começar.

---

## Contexto

Quero um site de "bússola eleitoral" para as eleições presidenciais brasileiras de 2026, no estilo do Wahl-O-Mat (Alemanha) e do smartvote (Suíça): o usuário responde a um questionário sobre propostas de governo, e ao final vê quais candidatos mais se aproximam da sua posição, com detalhamento por tema.

Os dados (teses, posições dos candidatos, pesos) já estão prontos no arquivo `teses.json`, gerado a partir de uma análise comparativa extensa de seis planos de governo. Não invente posições de candidatos — use exclusivamente o que está em `teses.json`.

## Stack e hospedagem

- React + Vite + TypeScript.
- Tailwind CSS para estilo.
- `recharts` para o gráfico radar por eixo temático.
- Nenhuma dependência paga, nenhuma API externa, nenhum backend — tudo client-side, dados embutidos no bundle a partir de `teses.json`.
- Deploy gratuito: configure o projeto para deploy via **Vercel (free tier)** ou **GitHub Pages** (o que for mais simples de automatizar). Inclua instruções claras de deploy no README, incluindo comandos exatos.

## Estrutura do questionário

- Formato misto, já definido em `teses.json` pelo campo `tipo` de cada pergunta:
  - `"tese"`: o usuário responde **concorda / neutro / discorda**, e pode marcar um checkbox **"essa tese é importante para mim"** (dobra o peso dela no cálculo).
  - `"multipla_escolha"`: o usuário escolhe **uma** entre as opções listadas em `opcoes`.
- Apresente uma pergunta por vez, com barra de progresso (ex: "7 de 17"), permitindo voltar para revisar respostas anteriores.
- Agrupe visualmente por eixo temático não é necessário durante o questionário — mas mantenha a ordem do array `perguntas` do JSON.
- Ao final, botão "Ver resultado".

## Algoritmo de compatibilidade

Implemente **exatamente** como descrito no campo `metodologia_pesos` do `teses.json`:

**Para perguntas do tipo `tese`:**
- Valor do usuário: concorda = 1, neutro = 0, discorda = −1.
- Valor de cada candidato: mesmo mapeamento, a partir de `posicoes[candidato].stance`.
- Similaridade: `sim = 2 - abs(valor_usuario - valor_candidato)` (varia de 0 a 2).
- Contribuição ao candidato: `sim * peso_tese * (2 se "importante para mim" marcado, senão 1)`, onde `peso_tese = posicoes[candidato].peso`.
- Se o usuário pular a pergunta, ela não contribui para nenhum candidato (nem no numerador nem no denominador).

**Para perguntas do tipo `multipla_escolha`:**
- Ao escolher uma opção, cada candidato listado em `opcoes[].candidatos_alinhados` daquela opção recebe os pontos indicados como contribuição. Candidatos não listados na opção escolhida recebem 0 nessa pergunta.

**Normalização:**
- Para cada candidato, some as contribuições em todas as perguntas respondidas.
- Divida pelo máximo teórico possível considerando apenas as perguntas respondidas (para teses: `2 * peso_tese * multiplicador_importante`; para múltipla escolha: o maior peso entre `candidatos_alinhados` da pergunta, ou o peso da opção escolhida se você preferir simplificar — deixe explícito no código qual critério usou).
- Resultado: percentual de 0 a 100% de compatibilidade por candidato.

**Radar por eixo:**
- Repita o mesmo cálculo de percentual, mas filtrando apenas as perguntas de cada eixo (`eixo` no JSON), para montar os dados do gráfico radar (um eixo do radar = um `eixo` do JSON, uma série por candidato).

## Tela de resultado

1. **Ranking geral**: lista ordenada dos 6 candidatos por % de compatibilidade, com barra visual e nome do partido/espectro (`candidatos[].espectro` no JSON).
2. **Radar por eixo temático**: gráfico radar (recharts) comparando os candidatos ao longo dos eixos, com toggle para mostrar/ocultar candidatos individualmente (fica poluído com 6 ao mesmo tempo).
3. **Propostas que mais pesaram**: para o candidato no topo do ranking (e permita clicar nos outros também), liste as 3-5 perguntas de maior contribuição (`|contribuição|`) para aquele candidato, mostrando o texto da pergunta/opção e o campo `proposta_ref` ou `proposta` correspondente do JSON — para o usuário entender *por que* aquele candidato apareceu no topo, com base em propostas reais.
4. Botão para refazer o questionário.

## Requisitos gerais

- Mobile-first, responsivo.
- Sem coleta de dados do usuário, sem analytics, sem cookies — tudo roda no navegador, nada é enviado a servidor algum.
- README explicando: como rodar localmente (`npm install && npm run dev`), como fazer deploy gratuito, e como adicionar novas perguntas/candidatos no futuro (a estrutura do `teses.json` deve continuar sendo a única fonte de dados — não hardcode textos de perguntas em componentes).
- Adicione um aviso no rodapé: "Ferramenta de caráter informativo e não-partidário, baseada em análise independente de planos de governo públicos. Não substitui a leitura dos documentos originais."

## Entregar

1. Projeto completo funcionando localmente.
2. Deploy publicado (link) ou instruções passo a passo prontas para eu rodar o deploy.
3. Confirmação de que a lógica de cálculo bate com a especificação acima (pode incluir um teste simples/console.log de sanity check com respostas fictícias).
