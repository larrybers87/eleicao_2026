# Prompt para Claude Code — redesign com base na Identidade Visual

Cole na pasta do projeto `eleicao_2026`, com a pasta `Identidade Visual/` (contendo o Manual e as imagens de referência) copiada para dentro da raiz do projeto.

---

## O que eu quero

O layout atual está muito básico. Quero que o site siga a identidade visual em `Identidade Visual/Manual` (e as imagens de referência na mesma pasta), em vez do estilo genérico que está aí hoje.

## Etapa 1 — Extrair o sistema visual do manual

Leia o(s) arquivo(s) de manual e liste, antes de mexer em qualquer código:

- Paleta de cores (com os códigos hex/RGB exatos que aparecerem no manual — não aproxime de cabeça).
- Tipografia: família(s) de fonte, pesos usados para título/corpo/destaque.
- Regras de logo/selo/emblema, se houver: onde pode e onde não pode ser usado.
- Padrões de grid, espaçamento, cantos arredondados, sombras, ícones, se estiverem especificados.
- Qualquer padrão de UI mostrado nas imagens de referência (botões, cards, barras de progresso, etc.) que dê pra replicar.

Se as fontes exigirem licença/arquivo próprio (não forem do Google Fonts), verifique se estão disponíveis para uso web gratuito; se não estiverem, escolha a fonte web gratuita mais próxima esteticamente e documente a substituição.

**Atenção**: se o manual for de uma fonte institucional/oficial (ex: órgão eleitoral, governo), não use o brasão/selo oficial nem qualquer elemento que sugira que este site é comunicação oficial daquele órgão — este é um projeto pessoal e não-partidário, e usar a marca oficial de verdade seria enganoso. Nesse caso, inspire-se só em cor, tipografia e linguagem visual, sem reproduzir o emblema/logo institucional. Se não tiver certeza da natureza do manual, me pergunte antes de aplicar elementos de marca (logo, selo).

## Etapa 2 — Aplicar ao design system do projeto

- Atualize `tailwind.config.js` com a paleta extraída (defina como cores nomeadas, ex: `primary`, `secondary`, conforme o manual, não só hex soltos nos componentes).
- Configure a tipografia extraída como fonte padrão do projeto.
- Aplique aos componentes existentes: `WelcomeScreen`, `QuizScreen`, `ResultsScreen` — cores de botão, cards, barra de progresso, backgrounds.

## Etapa 3 — Atenção especial às cores por candidato

O radar/heatmap e qualquer lugar que diferencie os 6 candidatos por cor **não deve usar as cores institucionais da identidade visual para isso** — essas cores de candidato precisam continuar distinguíveis entre si (inclusive para daltonismo) e neutras entre os candidatos, sem que nenhuma pareça "a cor boa" da paleta e outra "a cor ruim". Mantenha uma paleta categórica separada (ex: paleta qualitativa do d3/recharts) para os candidatos, e reserve as cores da identidade visual para a "casca" do site (fundo, botões, navegação, tipografia).

## Etapa 4 — Checagem de contraste e acessibilidade

Depois de aplicar a nova paleta, confirme que os contrastes de texto continuam passando em WCAG AA (texto normal ≥ 4.5:1, texto grande ≥ 3:1). Se a paleta do manual não passar em algum lugar (ex: texto claro sobre uma cor de destaque muito clara), ajuste a tonalidade (mais escura/mais clara da mesma cor) em vez de trocar de cor, para manter a identidade.

## Ao final

- Rode `npm run build` e `npm run test` pra garantir que nada quebrou.
- Me mostre um resumo do sistema visual extraído (paleta + tipografia) antes/depois de aplicar, pra eu conferir se ficou fiel ao manual.
