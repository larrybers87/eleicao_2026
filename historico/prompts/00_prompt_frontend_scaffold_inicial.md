# Prompt para o Claude Code (VSCode) — Bússola Eleitoral 2026, front-end

Cole isto no chat do Claude Code dentro do repositório, com `teses.json`
copiado para a raiz (ou `src/data/`) do projeto.

---

Estou iniciando o front-end de um site de compasso eleitoral ("bússola
eleitoral 2026") para as eleições presidenciais brasileiras de 2026,
inspirado no Wahl-O-Mat (Alemanha) e no smartvote (Suíça). Os dados já
estão prontos e validados (35 perguntas, 12 candidatos, Monte Carlo de
fairness auditado) em `teses.json`, anexado/copiado neste repositório.

## Stack

React + Vite + TypeScript + Tailwind CSS + Recharts. Deploy alvo:
Vercel ou GitHub Pages.

## Identidade visual

- Azul primário: `#32388C`
- Verde secundário: `#009340`
- Amarelo de destaque: `#FDC901`
- Fonte: Plus Jakarta Sans (Google Fonts)

## Schema de `teses.json`

```
{
  "metodologia_pesos": { ... descreve o algoritmo, ver abaixo ... },
  "candidatos": [
    { "id": "up", "nome": "Samara Martins / Leonardo Péricles", "partido": "UP", "espectro": "extrema-esquerda" },
    ...
  ],
  "eixos": [ ...lista de eixos temáticos... ],
  "perguntas": [
    // tipo "tese": usuário responde concorda/neutro/discorda
    {
      "id": "q4", "eixo": "Reforma Institucional", "tipo": "tese",
      "texto": "As competências e prerrogativas do STF deveriam ser reduzidas...",
      "posicoes": {
        "zema": { "stance": "concorda", "peso": 3, "proposta": "texto da posição do candidato, para exibir depois" },
        "dc":   { "stance": "sem_posicao", "peso": 1, "proposta": "..." },
        // um registro por candidato, sempre
      }
    },
    // tipo "multipla_escolha": usuário escolhe 1 opção entre 3-5
    {
      "id": "q1", "eixo": "Finanças Públicas e Tributação", "tipo": "multipla_escolha",
      "texto": "Qual caminho o país deveria seguir com a dívida e as contas públicas?",
      "opcoes": [
        {
          "id": "a", "texto": "Manter o Arcabouço Fiscal...",
          "proposta_ref": "Lula: manter Novo Arcabouço Fiscal...",
          "candidatos_alinhados": { "lula": 3 }
        },
        // 3-5 opções, cada uma com 0+ candidatos alinhados (peso 1-3)
      ]
    }
  ]
}
```

## Algoritmo de compatibilidade (já validado, não alterar a lógica)

**Perguntas tipo `tese`:**
- Escala usuário: concorda=1, neutro=0, discorda=-1.
- Escala candidato: concorda / neutro / discorda / `sem_posicao`.
- `sem_posicao` **não entra no cálculo desse candidato** para essa
  pergunta (nem numerador nem denominador) — diferente de `neutro`, que
  participa normalmente com valor 0. Isso evita inflar artificialmente
  candidatos sem proposta no tema.
- Similaridade: `sim = 2 - abs(valor_usuario - valor_candidato)` → varia
  de 0 (opostos) a 2 (iguais).
- Se o usuário marcar "importante para mim" nessa tese, multiplica por 2.
- Contribuição ao candidato: `sim * peso_tese * multiplicador_importancia`.
- Denominador (máximo teórico) desse candidato nessa pergunta:
  `2 * peso_tese * multiplicador_importancia`.

**Perguntas tipo `multipla_escolha`:**
- Usuário escolhe 1 opção.
- Cada candidato listado em `candidatos_alinhados` da opção escolhida
  ganha o peso daquela opção como pontos (numerador).
- Denominador: **peso máximo do próprio candidato entre as opções da
  pergunta** (não o peso máximo global da pergunta — isso foi um bug já
  corrigido e auditado; penalizava candidatos corretamente presentes mas
  com alinhamento mais fraco).
- Candidato ausente de todas as opções de uma pergunta: não participa
  dessa pergunta (nem numerador nem denominador).

**Normalização final:** soma da pontuação do candidato em todas as
perguntas respondidas ÷ soma dos denominadores (máximo teórico) dessas
mesmas perguntas = % de compatibilidade 0–100.

**Radar por eixo:** repetir o mesmo cálculo filtrando só as perguntas do
eixo, para montar o gráfico radar comparando candidatos por tema.

**Propostas influentes (para o detalhamento do resultado):** ordenar as
perguntas respondidas por `|contribuição|` para o candidato no topo do
ranking e listar as 3–5 de maior peso, mostrando o texto da
tese/opção e o campo `proposta_ref`/`proposta` que a originou.

## UX / fluxo

1. **Questionário**: uma pergunta por vez (não formulário longo), com
   opção de pular. Para teses, oferecer os 3 estados + checkbox
   "importante para mim". Para múltipla escolha, botões/cards das opções.
2. **Resultado**: dois rankings lado a lado ou alternáveis — (a) sem
   peso de importância, (b) com peso de importância aplicado — mesmo
   algoritmo, só variando o multiplicador.
3. **Gráfico radar** por eixo temático comparando o(s) candidato(s) no
   topo do ranking (ou todos, com toggle) usando Recharts.
4. **Detalhamento por candidato**: ao clicar num candidato no ranking,
   mostrar as propostas que mais pesaram a favor/contra, com o texto da
   proposta original.
5. Fidelidade ao dado: nunca inventar posição de candidato fora do que
   está em `teses.json` — `sem_posicao` deve aparecer como "sem posição
   declarada sobre este tema" na UI, não ser omitido silenciosamente.

## Auditoria de fairness já feita

Monte Carlo (40.000 simulações, resposta aleatória) já validou que o
algoritmo não tem viés estrutural entre candidatos — dois bugs de
denominador foram encontrados e corrigidos em sessões anteriores (ver
`monte_carlo_report.md`, anexo, se precisar do histórico). Não é
necessário revalidar isso no front-end, só implementar a fórmula acima
fielmente.

## Arquivos deste repositório/anexos relevantes

- `teses.json` — fonte de dados definitiva (usar direto, não reprocessar)
- `monte_carlo_report.md` — contexto da auditoria de fairness (referência, não precisa estar no bundle do site)
- `build_data.py` / `analise_planos_governo.md` — dados brutos e narrativa
  do projeto de análise (não são consumidos pelo front-end, só contexto)

Comece pelo scaffolding do projeto (Vite + React + TS + Tailwind), depois
o parser/tipos TypeScript para `teses.json`, depois o motor de cálculo
(cobrir com testes unitários simples os dois tipos de pergunta), e só
depois a UI.
