# Prompt para ClaudeCode — Coleta de Dados Anonimizada e Opt-in

## Contexto
Site: Bússola Eleitoral 2026 (React + Vite + TS + Tailwind, deploy Vercel).
Hoje o site é 100% client-side: nenhum dado do usuário sai do navegador. Isso deve
continuar sendo o comportamento padrão. A mudança abaixo adiciona uma opção
**explicitamente opt-in** para quem quiser contribuir com uma pesquisa futura.

## Requisito inegociável
Sem consentimento explícito, **nada é enviado, nada é salvo, nada é logado**.
Isso inclui: sem analytics de terceiros disparando na tela de resultado, sem cookies
de identificação, sem envio "silencioso" de telemetria. O opt-in tem que ser a
única porta de saída de dados do app.

## Fluxo desejado
1. Usuário responde as 35 teses normalmente (fluxo atual, sem mudança).
2. Usuário chega na tela de **resultado** (compatibilidade por candidato).
3. Abaixo do resultado, exibir um card/seção separada, com checkbox **desmarcado
   por padrão**, com texto no estilo:
   > "Quer ajudar a melhorar essa pesquisa? Você pode enviar suas respostas e seu
   > resultado, de forma anônima, para eu usar futuramente em estatísticas
   > agregadas sobre o perfil dos participantes. Nenhum dado pessoal é coletado —
   > nem nome, nem e-mail, nem IP, nem identificador de dispositivo."
4. Se marcar e clicar em "Enviar" (ação explícita, não é submit automático ao
   marcar o checkbox), disparar o envio. Se não marcar, nada acontece — a pessoa
   pode fechar a aba e nenhum request nunca foi feito.
5. Após o envio, feedback simples ("Obrigado, enviado.") sem re-perguntar.

## Payload enviado (quando e só quando houver opt-in)
```json
{
  "session_uuid": "gerado client-side com crypto.randomUUID(), só existe nessa sessão, não persiste em localStorage/cookie entre visitas",
  "timestamp": "ISO 8601",
  "respostas": [
    { "tese_id": "q1", "opcao_selecionada": "concordo_totalmente", "importante_pra_mim": true },
    ...
  ],
  "resultado": [
    { "candidato_id": "cury", "compatibilidade_pct": 78.4 },
    ...
  ]
}
```
Não incluir: IP (o backend não deve logar IP do request em lugar nenhum, nem em
log de acesso do provedor se for configurável), user-agent, geolocalização,
qualquer campo de texto livre que a pessoa possa preencher com dado pessoal.

`session_uuid` serve só pra permitir dedupe de duplo clique/duplo submit na mesma
sessão — não é usado pra reidentificar ninguém e não deve ser reaproveitado entre
visitas (gerar um novo a cada carregamento da página).

## Backend necessário
Hoje não existe backend. Precisa de:

1. **Banco**: Supabase (Postgres free tier) — fácil de provisionar, tem client JS,
   integra direto com Vercel. Alternativa mais simples ainda: Vercel Postgres.
   Não usar Google Sheets/Airtable pra isso — não escala e complica a extração
   estatística depois.
2. **Endpoint serverless**: `/api/submit-response` (Vercel Function, TypeScript).
   - Validar shape do payload (schema com zod ou similar) — rejeitar qualquer
     campo fora do esperado, pra evitar que alguém injete dado extra.
   - Rate limit básico por IP a nível de infraestrutura (não persistir o IP,
     só usar pra throttling efêmero, ex: Vercel's built-in ou um contador em
     memória de curta duração).
   - Inserir na tabela `respostas_anonimas` (colunas: id serial, session_uuid,
     timestamp, respostas jsonb, resultado jsonb).
3. Não implementar ainda painel/dashboard de estatísticas agregadas — só deixar a
   coleta funcionando e os dados salvos de um jeito fácil de consultar depois
   (ex: uma view SQL simples já pensada, mas sem UI pra isso agora).

## Texto de privacidade
Atualizar a seção "Sobre"/"Privacidade" do site (ou criar uma, se não existir)
declarando: (1) que o uso normal do site não envia nenhum dado; (2) que existe uma
opção opcional de contribuição anônima na tela de resultado; (3) o que exatamente
é enviado nessa opção; (4) que a finalidade é estatística agregada futura, sem uso
comercial ou político-partidário.

## Entregáveis esperados do ClaudeCode
- Componente de opt-in na tela de resultado
- Cliente de envio (fetch para `/api/submit-response`)
- Endpoint serverless com validação de schema
- Migration/schema SQL da tabela no Supabase
- Texto de privacidade atualizado
- Nenhuma alteração no fluxo de quem não marcar o checkbox
