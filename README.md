# Bússola Eleitoral 2026

Ferramenta de compatibilidade eleitoral para as eleições presidenciais brasileiras de 2026, inspirada no Wahl-O-Mat alemão e no smartvote suíço.

🔗 Acesse: https://eleicao-2026-beta.vercel.app/

## Sobre o projeto

Você responde a um conjunto de teses sobre propostas de governo e o site calcula sua
compatibilidade com os 12 candidatos presidenciais de 2026, com base nas posições que cada um
assumiu em seu plano de governo público.

- **Autor**: [Larry Bertoncello](https://github.com/larrybers87) — projeto pessoal e
  independente, feito por iniciativa própria.
- **Caráter não-partidário**: sem financiamento, vínculo ou aprovação de qualquer partido,
  campanha ou candidato. As posições de cada candidato vêm da leitura direta dos planos de
  governo (PDFs originais em `dados/fontes/`), não de discurso, entrevista ou histórico político
  — ver "Algoritmo de compatibilidade" mais abaixo para o cálculo exato de compatibilidade.
- **Erros acontecem**: a curadoria dos dados é manual (ver `dados/`) e passou por uma auditoria
  de viés (`fairness-audit-report.md`), mas erros de leitura são possíveis. Encontrou um? [Abra
  uma issue](https://github.com/larrybers87/eleicao_2026/issues) ou veja a seção
  "Como adicionar novas perguntas ou candidatos" abaixo se quiser propor a correção você mesmo.
- **Privacidade**: o site roda 100% no navegador — nenhuma resposta é enviada a servidor nenhum,
  a menos que você opte explicitamente por contribuir de forma anônima com uma pesquisa na tela
  de resultado. Ver seção "Coleta anônima opt-in" abaixo e a página `/#privacidade` do site.

## Estrutura do repositório

```
src/            App React (o produto em si) — ver seções abaixo
public/fotos/   Fotos de candidatos/vices (parcial, ver nota em "Como adicionar um candidato")
scripts/        fairness-audit.ts (auditoria Monte Carlo) e sync-data.ts (ver abaixo)
dados/          Pipeline de curadoria dos dados: teses.json e candidatos_perfis.json (fontes
                canônicas), scripts Python que os geraram a partir dos planos de governo,
                análise narrativa e relatório de auditoria. Não é consumido pelo app
                diretamente — é o "código-fonte" dos dados (ver seção abaixo).
dados/fontes/   PDFs originais dos planos de governo dos 12 candidatos (input do pipeline)
identidade-visual/  Manual de marca (referência externa) usado só pra extrair as 3 cores e a
                     fonte do projeto — já encontram-se em `tailwind.config.js`, comentadas.
historico/      Prompts e documentos de sessões anteriores, mantidos como registro — não
                refletem necessariamente o estado atual do projeto.
```

### `dados/*.json`: fontes canônicas, cópias sincronizadas

`dados/teses.json` (questionário) e `dados/candidatos_perfis.json` (aba de consulta "Perfil
dos Candidatos", gerado por `dados/build_perfis.py` a partir de `dados/build_data.py`) são as
fontes canônicas. O Vite precisa de uma cópia de cada um dentro de `src/data/` pra poder
importar como módulo — **as cópias devem ficar idênticas ao original**. Nunca edite os
arquivos em `src/data/` diretamente; edite os de `dados/` e rode:

```bash
npm run sync-data          # copia dados/*.json -> src/data/*.json
npm run sync-data:check    # só verifica se estão sincronizados (exit 1 se não)
```

`candidatos_perfis.json` é só consulta (aba "Perfil dos Candidatos") — não tem relação com
`teses.json` nem com o cálculo de compatibilidade do questionário (ver "Algoritmo de
compatibilidade" abaixo). Pra regenerá-lo depois de editar `dados/build_data.py`:
`python dados/build_perfis.py && npm run sync-data`.

## Rodando localmente

```bash
npm install
npm run dev
```

Acesse `http://localhost:5173`.

## Coleta anônima opt-in (opcional)

Na tela de resultado existe um card separado — checkbox desmarcado por padrão, envio só ao
clicar em "Enviar" — para quem quiser contribuir anonimamente com estatísticas futuras. Sem essa
ação explícita, o app continua 100% client-side (nada é enviado). Ver
`historico/prompts/prompt_coleta_dados_optin_claude_code.md` para o requisito original e
`src/components/PrivacyScreen.tsx` (rota `#privacidade`) para o texto de privacidade completo.

Peças envolvidas:

```
src/lib/optIn.ts              Monta o payload e faz o único fetch do app (POST /api/submit-response)
src/components/OptInSurvey.tsx Card de opt-in na tela de resultado
api/submit-response.ts        Vercel Function: valida (zod) e grava no Supabase
supabase/schema.sql           Migration da tabela `respostas_anonimas` + views de estatística
```

### Setup necessário (fora do código) para essa feature funcionar em produção

1. **Criar um projeto no Supabase** (free tier): https://supabase.com/dashboard → New project.
2. **Rodar a migration**: abra SQL Editor no painel do projeto, cole o conteúdo de
   `supabase/schema.sql` e execute. Isso cria a tabela `respostas_anonimas` (RLS habilitado, sem
   nenhuma policy — só a `service_role` key consegue gravar) e duas views de apoio para
   estatísticas futuras.
3. **Pegar as credenciais**: Project Settings → API → `Project URL` e `service_role` key (a
   secreta, **não** a `anon public`).
4. **Configurar as env vars no Vercel**: Project Settings → Environment Variables →
   `SUPABASE_URL` e `SUPABASE_SERVICE_ROLE_KEY` (ver `.env.example`). Sem elas, o endpoint
   responde 500 e o card de opt-in mostra erro ao tentar enviar — o resto do site continua
   funcionando normalmente.
5. **Redeploy** depois de configurar as env vars (o Vercel não aplica variáveis novas em um
   deploy já existente).
6. **(Recomendado) IP nos logs de acesso do próprio Vercel**: o endpoint nunca grava, loga nem
   repassa o IP a lugar nenhum — ele só é usado em memória, de forma efêmera, para um rate limit
   básico (5 req/min por IP). O único IP que pode continuar aparecendo é no log de acesso
   HTTP interno da própria infraestrutura do Vercel (fora do controle do código da aplicação);
   se isso for uma exigência dura, vale checar as opções de retenção/redação de log da conta
   Vercel usada.
7. **Testar localmente** (opcional): `npm i -g vercel`, copie `.env.example` para `.env` e
   preencha, depois rode `vercel dev` (o `npm run dev` do Vite sozinho não executa a pasta
   `api/`).

Nenhum painel/dashboard de estatísticas foi implementado ainda — só a coleta e as duas views SQL
(`v_estatisticas_respostas`, `v_estatisticas_resultado`) já pensadas para consulta manual.

## Deploy gratuito

### Vercel (recomendado)

1. Instale a CLI: `npm i -g vercel`
2. Na raiz do projeto: `vercel`
3. Siga o assistente (framework detectado automaticamente como Vite)
4. Para deploys futuros: `vercel --prod`

### GitHub Pages

1. Adicione ao `vite.config.ts`:
   ```ts
   base: '/nome-do-repositorio/',
   ```
2. Instale o plugin: `npm install --save-dev gh-pages`
3. Adicione ao `package.json`:
   ```json
   "scripts": {
     "deploy": "npm run build && gh-pages -d dist"
   }
   ```
4. Execute: `npm run deploy`

## Como adicionar novas perguntas ou candidatos

`dados/teses.json` é a **única fonte de dados** (ver "Estrutura do repositório" acima — edite
esse arquivo, depois rode `npm run sync-data`). Nenhum texto de pergunta ou posição de
candidato está hardcoded nos componentes.

### Adicionar uma pergunta do tipo `tese`

```json
{
  "id": "q18",
  "eixo": "Nome do Eixo",
  "tipo": "tese",
  "texto": "Texto da pergunta",
  "posicoes": {
    "id_candidato": {
      "stance": "concorda | neutro | discorda",
      "peso": 1,
      "proposta": "Texto da proposta original do candidato"
    }
  }
}
```

- `peso` varia de 1 (pouco diferenciador) a 3 (muito central para diferenciar candidatos).

### Adicionar uma pergunta do tipo `multipla_escolha`

```json
{
  "id": "q18",
  "eixo": "Nome do Eixo",
  "tipo": "multipla_escolha",
  "texto": "Texto da pergunta",
  "opcoes": [
    {
      "id": "a",
      "texto": "Texto da opção",
      "proposta_ref": "Referência à proposta original",
      "candidatos_alinhados": { "id_candidato": 3 }
    }
  ]
}
```

### Adicionar um candidato

1. Adicione ao array `candidatos` em `dados/teses.json` (depois `npm run sync-data`):
   ```json
   { "id": "novo", "nome": "Nome", "partido": "Partido", "espectro": "espectro político" }
   ```
2. Adicione `"novo": { "stance": "...", "peso": 1, "proposta": "..." }` em `posicoes` de cada pergunta do tipo `tese`.
3. Em perguntas do tipo `multipla_escolha`, adicione `"novo": peso` em `candidatos_alinhados` das opções relevantes.
4. Em `src/lib/candidateColors.ts`: adicione uma cor em `CANDIDATE_COLORS` (baseada na cor real
   do partido — validar contraste/distinguibilidade contra as já existentes, ΔE76 ≥ 15). Se o
   `espectro` for um valor novo, adicione também um chip em `ESPECTRO_COLOR` (em
   `src/components/ResultsScreen.tsx`).
5. Foto: coloque o arquivo em `public/fotos/` e referencie em `foto`/`vice`/`fotoVice` no
   registro do candidato em `dados/teses.json` (caminho relativo, ex. `"fotos/nome_numero.jpg"`).
   Sem foto, o avatar cai automaticamente nas iniciais coloridas (`CandidateAvatar`,
   `src/components/CandidateAvatar.tsx`) — não é obrigatório ter foto.
6. Perfil de propostas (aba "Perfil dos Candidatos"): adicione o mapeamento
   `nome completo → id` em `CANDIDATO_ID` de `dados/build_perfis.py` e rode o script (ver seção
   acima) — sem isso, as propostas do candidato em `dados/build_data.py` não aparecem na aba.

## Algoritmo de compatibilidade

### Perguntas do tipo `tese`

- Valores: `concorda = 1`, `neutro = 0`, `discorda = -1`
- Similaridade: `sim = 2 − |valor_usuário − valor_candidato|` (varia de 0 a 2)
- Contribuição: `sim × peso × (2 se "importante para mim", senão 1)`
- Máximo teórico: `2 × peso × multiplicador`

### Perguntas do tipo `multipla_escolha`

- O candidato recebe o peso indicado em `candidatos_alinhados` da opção escolhida.
- Máximo teórico: **o próprio peso máximo do candidato** entre as opções da pergunta em que
  ele aparece (não o peso máximo global da pergunta — usar o global penalizava candidatos
  corretamente listados mas com alinhamento mais fraco frente a outros com peso maior na
  mesma pergunta).

### Normalização

- % de compatibilidade = `(soma das contribuições) / (soma dos máximos teóricos) × 100`
- Perguntas puladas não entram nem no numerador nem no denominador.
- O radar por eixo repete o mesmo cálculo filtrando apenas as perguntas de cada eixo.

## Tecnologias

- React 18 + Vite + TypeScript
- Tailwind CSS
- Recharts (gráfico radar)
- Dados: `teses.json` (100% client-side, sem backend)
