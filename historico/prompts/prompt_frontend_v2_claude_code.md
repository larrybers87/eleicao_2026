# Prompt para ClaudeCode — Bússola Eleitoral 2026 (ajustes v2)

Contexto: projeto React + Vite + TypeScript + Tailwind CSS + Recharts, fonte Plus Jakarta Sans, cores de marca `#32388C` (azul), `#009340` (verde), `#FDC901` (amarelo). Três pedidos independentes, pode implementar em qualquer ordem, mas testar cada um isoladamente antes de passar pro próximo.

---

## 1. Paleta — tirar o branco puro

**Problema:** fundo em `#FFFFFF` (ou `white` do Tailwind) está cansativo visualmente, brilho excessivo.

**Pedido:** trocar todo fundo branco puro por um off-white mais confortável, mantendo contraste suficiente para acessibilidade (WCAG AA) com o texto e com as cores de marca.

**Implementação:**
- Localizar todas as ocorrências de `bg-white`, `#FFFFFF`, `#fff`, `white` usadas como *fundo* (não mexer em texto branco sobre fundo escuro, nem em ícones).
- Definir no `tailwind.config.js` (ou arquivo de tokens equivalente) uma cor customizada, por exemplo:
  ```js
  colors: {
    background: {
      DEFAULT: '#FAF8F3',   // off-white quente, base
      card: '#F4F1E9',      // levemente mais escuro, para cards/seções
      elevated: '#FFFFFF',  // branco puro reservado só para elementos que precisam destacar (ex: modais, tooltips)
    }
  }
  ```
  Ajustar os valores exatos testando contraste real na tela — o objetivo é "off-white, não bege forte". Se `#FAF8F3` ficar amarelado demais dado o `#FDC901` da marca, testar variantes mais neutras tipo `#F7F7F4` ou `#F9F8F6`.
- Substituir `bg-white` por `bg-background` (ou `bg-background-card` em cards/seções internas) em todos os componentes, exceto onde branco puro for intencional (ex: hover states pontuais).
- Conferir contraste de texto sobre o novo fundo (principalmente texto cinza claro que dependia do contraste com branco puro — pode precisar escurecer um pouco).
- Rodar visualmente em todas as páginas existentes (home, questionário, resultado) pra garantir que não sobrou nenhum branco puro isolado destoando do resto.

---

## 2. Home — animação dos candidatos

**Problema:** página inicial tem espaço em branco (agora off-white) sobrando, sem elemento visual.

**Pedido:** algum tipo de animação com os candidatos (fotos e/ou logos de partido) passando na tela, pra preencher esse espaço e dar mais vida à home.

**Sugestão de implementação (avaliar o que for mais fácil dado os assets disponíveis):**
- **Opção A — carrossel/marquee infinito:** faixa horizontal com as fotos (circulares, tipo avatar) dos 12 candidatos deslizando continuamente (CSS `@keyframes` com `translateX`, loop infinito, pausa no hover). Abaixo ou ao lado de cada foto, nome + sigla do partido.
- **Opção B — grid animado:** grade de fotos dos candidatos com fade-in escalonado (stagger) ao carregar a página, sem necessariamente ter movimento contínuo.
- **Opção C — logos de partido:** se não houver fotos oficiais de todos os 12 candidatos em boa qualidade, usar os logos/siglas dos partidos num carrossel similar ao A.

**Requisitos técnicos:**
- Componente isolado (`<CandidateMarquee />` ou nome equivalente) para poder ligar/desligar facilmente.
- Performance: usar CSS puro (transform/opacity) em vez de JS de animação pesado, pra não pesar o carregamento da home.
- Responsivo: em mobile, reduzir velocidade ou tamanho dos itens, ou trocar pra scroll manual em vez de automático (usuários acham `marquee` infinito frustrante no celular se for rápido demais).
- Acessibilidade: `prefers-reduced-motion` — se o usuário tiver essa preferência do sistema ativada, desativar a animação (ou fazer fade estático em vez de movimento contínuo).
- Placeholder: se a foto do candidato não estiver disponível, usar iniciais num círculo colorido (com a cor de marca) em vez de imagem quebrada.

**Fonte das imagens:** confirmar comigo se já temos as fotos dos 12 candidatos salvas em algum diretório de assets, ou se isso ainda precisa ser resolvido antes do ClaudeCode implementar — não pressupor que os arquivos existem.

---

## 3. Nova aba — Perfil dos Candidatos

**Pedido:** uma aba separada do questionário, com um resumo das propostas de cada candidato, organizado pela mesma classificação de cor (🟢🟡🔴🟣) usada na análise (`analise_planos_governo.md` / planilha `analise_planos_governo.xlsx`).

**Estrutura sugerida:**
- Nova rota, ex: `/candidatos` ou `/perfis`, com link no menu principal (fora do fluxo do questionário).
- Por candidato: página ou seção própria com:
  - Nome, partido, foto (reaproveitar asset do item 2).
  - Resumo curto (2-4 frases) da linha geral do plano de governo.
  - Lista de propostas-chave agrupadas por eixo temático, cada uma com:
    - Texto da proposta (resumido, não o trecho jurídico bruto do PDF).
    - Selo de cor (🟢🟡🔴🟣) reaproveitando o mesmo componente visual usado nos resultados do questionário, se já existir um badge/chip de cor no design system do projeto — não recriar do zero.
    - Tooltip ou texto expansível com o comentário/análise que já temos na planilha.
- Filtro/busca: permitir filtrar por eixo temático e por cor (ex: "mostrar só propostas 🔴 vermelhas de todos os candidatos" — útil pra quem quer ver rapidamente pontos controversos).
- Fonte de dados: gerar um JSON estruturado a partir da planilha `analise_planos_governo.xlsx` (mesmo processo que já usamos pra gerar `teses.json` — não reinventar o pipeline de extração). Esse JSON deve ficar junto dos outros dados do projeto (`src/data/` ou equivalente).

**Importante — separar do escopo do questionário:**
- Essa aba é só consulta, não influencia o cálculo de compatibilidade nem o `teses.json`. Não misturar a lógica de scoring com essa exibição.
- Deixar claro na UI (ex: nota de rodapé) que essa é uma curadoria/análise, com metodologia e critérios de cor explicados (reaproveitar o texto que já usamos nas notas metodológicas do projeto).

---

## Ordem sugerida de implementação
1. Paleta off-white (mudança mais simples e que afeta o app inteiro — fazer primeiro pra já ver tudo com a cor nova).
2. Nova aba de perfis (depende do JSON gerado a partir da planilha — maior trabalho de dados).
3. Animação da home (mais cosmético, pode ser feito por último, e depende de decidir a fonte das imagens).

## Arquivos que provavelmente precisam de anexo/contexto ao abrir a sessão no ClaudeCode
- `analise_planos_governo.xlsx` (fonte pra nova aba)
- `analise_planos_governo.md` (narrativa complementar)
- Repositório atual do front-end (já em progresso via ClaudeCode)
- Este arquivo (`prompt_frontend_v2_claude_code.md`)
