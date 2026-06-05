# Haoyu Wang — Portfolio

A designer portfolio built with **Astro**. Static, fast, easy to read and extend.

---

## Why Astro

- `.astro` files look **almost identical to plain HTML** — you'll be able to read every line.
- It outputs **static HTML/CSS/JS** so the site loads instantly and can be hosted anywhere.
- You can add interactive components (React/Vue/Svelte) later as "islands" only on the parts that need them, without rewriting everything.

If you've never touched a build tool before, Astro is the smallest jump from plain HTML.

---

## Tech Stack

| Tool | What it does |
|------|------|
| [Astro](https://astro.build) | Static site framework. `.astro` = HTML + a little optional JS at the top. |
| [Three.js](https://threejs.org) | WebGL — the pastel flower shader background. |
| [GSAP](https://greensock.com/gsap/) | Animation library for entrance / hover transitions. |

---

## Folder Structure

```
portfolio-astro/
├── README.md
├── package.json              ← dependencies + scripts
├── astro.config.mjs          ← Astro config (minimal)
├── tsconfig.json             ← TypeScript config (optional, can ignore)
├── .gitignore
├── public/                   ← static files served as-is (favicon, images, fonts)
└── src/
    ├── pages/
    │   └── index.astro       ← THE HOME PAGE — assembles the components below
    ├── components/
    │   ├── FlowerBackground.astro   ← Three.js shader (pastel flower bg)
    │   ├── Hero.astro               ← name, typewriter, Explore button
    │   └── Works.astro              ← Selected Works section
    └── styles/
        └── global.css        ← font import, body reset, shared styles
```

**Rule of thumb:** new section = new file in `src/components/`, then import it in `src/pages/index.astro`.

---

## Getting Started

```bash
# one-time, from inside this folder
npm install

# develop locally — opens at http://localhost:4321
npm run dev

# production build — output goes to ./dist/
npm run build

# preview the production build locally
npm run preview
```

You'll need [Node.js](https://nodejs.org) (v18 or newer) installed.

---

## How to Make Common Changes

### Add a new section (e.g. About, Experience, Contact)

1. Create `src/components/About.astro` — copy `Works.astro` as a template.
2. Open `src/pages/index.astro` and:
   ```astro
   ---
   import About from '../components/About.astro';
   ---
   <!-- somewhere in the body -->
   <About />
   ```

### Add a new page (e.g. /projects, /blog)

Create `src/pages/projects.astro`. It's automatically available at `https://yoursite.com/projects` — Astro uses **file-based routing**.

### Add a project card to the Works section

Open `src/components/Works.astro`, find the `.works-grid`, duplicate one `<article class="work-card">` block, change the tag / title / description.

### Change the colors of the flower

Open `src/components/FlowerBackground.astro` and look for the **Pastel palette** comment in the shader code. The `vec3(r, g, b)` values are RGB in the 0-1 range.

### Change the typewriter text

Open `src/components/Hero.astro` and find the `phrase` variable in the `<script>` block.

---

## Deployment

Easiest path: **Vercel** or **Cloudflare Pages**.

1. Push this folder to a GitHub repo.
2. Go to [vercel.com](https://vercel.com) → New Project → import the repo.
3. Vercel auto-detects Astro. Click Deploy. Done.

Every `git push` automatically rebuilds and deploys.

---

## `.astro` File Anatomy (the only syntax you need to know)

```astro
---
// 1. Frontmatter — JavaScript that runs at BUILD time (not in the browser).
//    Import components, fetch data, define variables.
import SomeComponent from './SomeComponent.astro';
const title = "Hello";
---

<!-- 2. Template — looks like HTML. {variables} are interpolated. -->
<h1>{title}</h1>
<SomeComponent />

<style>
  /* 3. Styles — automatically scoped to this component. */
  h1 { color: red; }
</style>

<script>
  // 4. Browser-side JS — runs in the browser, bundled by Astro.
  //    You can `import` from npm packages here.
  console.log("hello from the browser");
</script>
```

That's it. If you can read HTML + CSS + a tiny bit of JS, you can read every file in this project.
