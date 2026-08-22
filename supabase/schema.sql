-- Bússola Eleitoral 2026 — coleta anônima opt-in
-- Ver historico/prompts/prompt_coleta_dados_optin_claude_code.md
--
-- Como aplicar: cole este arquivo inteiro no SQL Editor do painel do Supabase
-- (Project > SQL Editor > New query) e rode. É idempotente (IF NOT EXISTS /
-- CREATE OR REPLACE), então pode rodar de novo sem problema.

create table if not exists respostas_anonimas (
  id           bigserial primary key,
  -- UNIQUE permite ao endpoint fazer upsert com ignoreDuplicates: um retry ou
  -- duplo clique reenviando o mesmo session_uuid não cria linha duplicada.
  session_uuid uuid not null unique,
  timestamp    timestamptz not null,
  -- Array de perguntas respondidas (tese ou múltipla escolha) — ver
  -- src/lib/optIn.ts para o shape exato de cada item.
  respostas    jsonb not null,
  -- Array [{ candidato_id, compatibilidade_pct }] — o ranking calculado
  -- client-side, igual ao mostrado na tela pro usuário.
  resultado    jsonb not null,
  created_at   timestamptz not null default now()
);

comment on table respostas_anonimas is
  'Respostas anônimas opt-in da Bússola Eleitoral 2026. Sem PII: sem nome, '
  'email, IP ou identificador de dispositivo — ver payload em src/lib/optIn.ts.';

-- RLS habilitado e SEM nenhuma policy criada = ninguém consegue ler nem
-- escrever nesta tabela usando a chave anon/public do Supabase. O único
-- acesso é via service_role key (SUPABASE_SERVICE_ROLE_KEY), usada apenas
-- dentro da function serverless api/submit-response.ts — a service_role
-- ignora RLS por definição, então a ausência de policies aqui é proposital,
-- não um bug.
alter table respostas_anonimas enable row level security;

-- ---------------------------------------------------------------------------
-- Views de apoio para estatísticas agregadas futuras (sem painel/UI ainda —
-- só deixando a consulta pronta para quando alguém for construir o dashboard).
-- ---------------------------------------------------------------------------

-- Contagem de respostas por pergunta/opção escolhida.
create or replace view v_estatisticas_respostas as
select
  r ->> 'tese_id'            as tese_id,
  r ->> 'tipo'                as tipo,
  r ->> 'opcao_selecionada'   as opcao_selecionada,
  count(*)                    as total
from respostas_anonimas, jsonb_array_elements(respostas) as r
group by 1, 2, 3
order by 1, 4 desc;

-- Compatibilidade média e volume de respostas por candidato.
create or replace view v_estatisticas_resultado as
select
  res ->> 'candidato_id'                        as candidato_id,
  avg((res ->> 'compatibilidade_pct')::numeric) as compatibilidade_media,
  count(*)                                       as total_respostas
from respostas_anonimas, jsonb_array_elements(resultado) as res
group by 1
order by 2 desc;
