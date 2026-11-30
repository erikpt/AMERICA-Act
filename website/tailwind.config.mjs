import typography from '@tailwindcss/typography';

// Palette is defined once here and mirrored as CSS variables in BaseLayout.astro.
// Flag red, navy and gold on a white ground. Contrast (WCAG AA = 4.5:1 for body text), computed by hand
// from the hex values: navy on white about 14, accent on white about 6.7, muted on white about 6.3,
// ink on white about 17. Gold on white is only about 2.4, so gold is a fill, star or rule on white, never text.
// On navy, gold text is about 5.8 and white about 14.
const palette = {
  paper: '#FFFFFF',
  surface: '#F3F5FA',
  ink: '#0F1A2E',
  muted: '#55607A',
  rule: '#D9DEE7',
  navy: '#002868',
  accent: { DEFAULT: '#B31942', dark: '#8A1233' },
  gold: { DEFAULT: '#C9A227', soft: '#E3C45A' },
  steel: '#3B6BA5',
  mist: '#C9D3E3',
  slate: '#55607A',
  brick: '#8A1233',
};

/** @type {import('tailwindcss').Config} */
export default {
  content: ['./src/**/*.{astro,html,js,jsx,md,mdx,svelte,ts,tsx,vue}'],
  theme: {
    extend: {
      colors: {
        ...palette,
        // Blue-gray scale replaces Tailwind's default gray so every existing gray-* class shifts with the palette.
        gray: {
          50: '#F3F5FA',
          100: '#E8ECF4',
          200: '#D9DEE7',
          300: '#C3CAD8',
          400: '#8791A6',
          500: '#55607A',
          600: '#46506A',
          700: '#2F3A52',
          800: '#1B2740',
          900: '#0F1A2E',
        },
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
        serif: ['"Source Serif 4"', 'Georgia', 'Cambria', 'serif'],
      },
      typography: ({ theme }) => ({
        DEFAULT: {
          css: {
            '--tw-prose-body': palette.ink,
            '--tw-prose-headings': palette.ink,
            '--tw-prose-links': palette.accent.DEFAULT,
            '--tw-prose-bold': palette.ink,
            '--tw-prose-bullets': palette.accent.DEFAULT,
            '--tw-prose-counters': palette.muted,
            '--tw-prose-hr': palette.rule,
            '--tw-prose-quotes': palette.ink,
            '--tw-prose-quote-borders': palette.accent.DEFAULT,
            '--tw-prose-th-borders': palette.rule,
            '--tw-prose-td-borders': palette.rule,
            maxWidth: 'none',
            lineHeight: '1.7',
            h1: { fontFamily: theme('fontFamily.serif').join(', '), fontWeight: '700' },
            h2: {
              fontFamily: theme('fontFamily.serif').join(', '),
              fontWeight: '700',
              borderBottom: `1px solid ${palette.rule}`,
              paddingBottom: '0.4em',
              marginTop: '2.2em',
            },
            h3: { fontFamily: theme('fontFamily.serif').join(', '), fontWeight: '600' },
            h4: { fontWeight: '600' },
            a: { color: palette.accent.DEFAULT, textDecorationThickness: '1px', textUnderlineOffset: '3px' },
            'a:hover': { color: palette.accent.dark },
          },
        },
      }),
    },
  },
  plugins: [typography],
};
