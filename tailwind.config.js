/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Off-white: substitui o branco puro (#FFFFFF) como fundo padrão do
        // site — reduz o brilho/cansaço visual do branco puro mantendo
        // contraste AA com texto e cores de marca (validado com ΔE/WCAG,
        // ver historico/prompts/prompt_frontend_v2_claude_code.md item 1).
        // DEFAULT = fundo de página; card = fundo de cards/seções internas
        // (levemente mais recuado, por cima da borda+sombra já existente);
        // elevated = branco puro, reservado só pra elementos que precisam
        // destacar por cima do resto (modais, tooltips) — não usado hoje.
        background: {
          DEFAULT: '#F8F7F4',
          card: '#F1EFE9',
          elevated: '#FFFFFF',
        },
        // Cinza de texto secundário: substitui slate-400/slate-300 em texto
        // com conteúdo real (não decorativo) — slate-400 caía pra ~2.4:1 de
        // contraste mesmo sobre branco puro (abaixo do piso AA de 4.5:1);
        // #5B6472 garante >5:1 nos três tons de fundo acima.
        muted: '#5B6472',
        // Paleta inspirada na identidade visual de referência (cores institucionais
        // baseadas na bandeira do Brasil). Ramps gerados a partir dos hex exatos do
        // manual (ancorados no passo indicado), para uso na "casca" do site
        // (fundo, navegação, botões, tipografia) — nunca para diferenciar candidatos.
        primary: {
          // azul — hex de referência: #32388c (ancorado em 700)
          50: '#f7f7fa',
          100: '#ebebf4',
          200: '#d2d3e6',
          300: '#b1b3d3',
          400: '#888cbc',
          500: '#6368a8',
          600: '#474c98',
          700: '#32388c',
          800: '#2a2f76',
          900: '#22265f',
          950: '#191c46',
        },
        secondary: {
          // verde — hex de referência: #009340 (ancorado em 600)
          50: '#f5fbf7',
          100: '#e6f4ec',
          200: '#c2e5d1',
          300: '#94d2af',
          400: '#5cba85',
          500: '#29a45f',
          600: '#009340',
          700: '#007b36',
          800: '#00642c',
          900: '#004c21',
          950: '#003517',
        },
        accent: {
          // amarelo — hex de referência: #fdc901 (ancorado em 400). Usar sempre
          // com texto escuro (primary-900/slate-900) — nunca texto branco.
          50: '#fffcf0',
          100: '#fff7db',
          200: '#feeeae',
          300: '#fedc5c',
          400: '#fdc901',
          500: '#e4b501',
          600: '#c09901',
          700: '#987901',
          800: '#725a00',
          900: '#514000',
          950: '#332800',
        },
      },
      keyframes: {
        // Usado pelo <CandidateMarquee /> na home — o track duplica a lista
        // de candidatos uma vez e translada -50% (metade da própria
        // largura), então o loop fecha sem "salto" visível no ponto em que
        // reinicia. Puro CSS (transform), sem lib de animação.
        marquee: {
          '0%': { transform: 'translateX(0)' },
          '100%': { transform: 'translateX(-50%)' },
        },
      },
      animation: {
        marquee: 'marquee 40s linear infinite',
      },
      fontFamily: {
        // Fonte do manual (LFT Etica) é comercial/paga e não está disponível para
        // uso web gratuito. Substituta esteticamente mais próxima: Plus Jakarta
        // Sans (Google Fonts) — geométrica, humanista, com a mesma amplitude de
        // pesos (regular/bold/extrabold) e itálico usados na hierarquia original.
        sans: [
          'Plus Jakarta Sans',
          'ui-sans-serif',
          'system-ui',
          'sans-serif',
        ],
      },
    },
  },
  plugins: [],
}
