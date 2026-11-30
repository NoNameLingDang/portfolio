// After `astro build`: when the site is served from a sub-path (GitHub Pages
// project site, e.g. https://whylingdang.github.io/portfolio/), add that
// sub-path to every root-relative link in the built HTML and CSS
// (href="/...", src="/...", url(/...)). Does nothing when BASE_PATH is unset,
// so local `npm run dev` / `npm run build` keep working at the root.
import { readdirSync, readFileSync, writeFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const base = (process.env.BASE_PATH || '').replace(/\/+$/, '');
if (!base) process.exit(0);

const esc = base.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
const notYet = `(?!/|${esc.slice(1)}(?:/|"|'|\\)|$))`; // skip "//" and already-prefixed paths
const attr = new RegExp(`((?:href|src|poster|action)=["'])/${notYet}`, 'g');
const url = new RegExp(`(url\\(\\s*["']?)/${notYet}`, 'g');

let files = 0;
(function walk(dir) {
  for (const name of readdirSync(dir)) {
    const p = join(dir, name);
    if (statSync(p).isDirectory()) { walk(p); continue; }
    if (!/\.(html|css)$/.test(name)) continue;
    const s = readFileSync(p, 'utf8');
    const out = s.replace(attr, `$1${base}/`).replace(url, `$1${base}/`);
    if (out !== s) { writeFileSync(p, out); files++; }
  }
})('dist');
console.log(`prefix-base: added ${base} to links in ${files} files`);
