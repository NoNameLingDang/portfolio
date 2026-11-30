// Astro configuration — kept minimal on purpose.
// Docs: https://docs.astro.build/en/reference/configuration-reference/
import { defineConfig } from 'astro/config';

export default defineConfig({
  // Published on GitHub Pages: https://whylingdang.github.io/portfolio/
  // The GitHub workflow sets BASE_PATH=/portfolio; locally it stays at the root.
  site: 'https://whylingdang.github.io',
  base: process.env.BASE_PATH || '/',
});
