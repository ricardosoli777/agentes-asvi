# Agentes ASVI — Rebuild Spec (waves and loops)

Project root: `D:\Geral\Apps\agentes ASVI`
- `original-site/` — untouched byte-for-byte copy of https://agentes-asvi.vercel.app (321 files: 203 webp, 36 mp4, audio, pdf, html/css/js/data).
- `app/` — the working copy that becomes the new app.
- `docs/` — reports (`01-mapa-geral.md`, `02-analise-profunda.md`), crawler scripts, this spec.

## 0. Decisions already taken by the owner
| Topic | Decision |
|---|---|
| Stack | **Identical to the original**: vanilla HTML/CSS/JS, no framework, no Supabase, deployed on **Vercel** |
| AI provider | **OpenAI** (text, image, TTS; video to be confirmed, see open items) |
| Scraping | **Playwright only** (no official APIs, no paid tools) |
| Delivery | Phase 1: identical clone with original data. Phase 2: real scraping, one tool at a time |
| Language | Same as original: UI pt-BR; offers in pt/en/es |
| Fidelity rule | "Equal means equal": same routes, copy, layout, tokens, outputs, creative types. Anything missing found later → re-audit loop (section 6) |

## 1. What the original really is (evidence)
- Static client-side simulator. No XHR/API calls. All "mining" is scripted from `/data/<agent>.js`, `/data/px-<agent>.js` + shared engine in `/assets`.
- Data stamp "Rodada registrada em 16/11/2026 · dados coletados ao vivo" and logs like "conectando ao navegador…", "Hubgen MCP", "Claude local desktop agent" indicate the data was **collected offline by an AI agent with a browser** (very likely a Claude/MCP browser session, not a Playwright script we can inspect) and the images/videos were generated with **Hubgen (hubgen.app MCP)**; voice was MiniMax TTS; lesson animation HyperFrames.
- We cannot know the exact scraping method: the code that scraped is not in the site. We only see its output (data files). The rebuild therefore defines its own Playwright scrapers that must reproduce the **same output schema**.

## 2. Target architecture
```
Vercel (static frontend, identical to original)
  /            hub
  /<agent>/    simulator UI  ──reads──▶ /data/<agent>.json (or .js, same schema)
  /<agent>/pagina/, /membros/   generated per run
  /api/*       Vercel serverless (thin): list runs, read/write run JSON, trigger jobs
Worker (your PC or the VPS you already have; NOT on Vercel)
  Playwright scrapers  ─▶ normalized JSON ─▶ OpenAI generation ─▶ files in /runs/<id>/
  publisher: copies run output into app/ and `vercel deploy`
```
Why the worker is outside Vercel: Playwright/Chromium exceeds serverless size/time limits. Frontend stays on Vercel as requested.

Run output (per tool, per run) = exactly the original contract:
`AGENT` (simulator data) + `PAGE` + `PX` (sales page) + `MEMB` (members area) + `MEDIA` (5 images, 5 videos, banner, bump covers, sales-page images) + optional `QUIZ`.
Schemas: see `docs/02-analise-profunda.md` section 5.2.

## 3. Waves

### Wave 0 — Foundation (no code risk)
1. Verify `app/` opens locally (`npx serve app` or `python -m http.server`) and every route in the crawl log returns 200.
2. Create git repo, `.gitignore` (keep `midia/` and `audio/` tracked or use LFS/Vercel Blob if >100 MB per deploy; total now ≈163 MB).
3. Vercel project + preview deploy of untouched `app/`.
**Exit gate:** preview URL visually identical to original (screenshot diff on all 10 routes + 7 pagina + 8 membros + quiz + aula).

### Wave 1 — Identical clone (Phase 1)
1. Rename/brand only if owner asks; default keeps everything as is.
2. Fix known original defects only if owner approves (list in section 7).
3. Automated diff: fetch every URL in `crawl_log.json` from original and clone, compare SHA-256.
**Exit gate:** 100% of files hash-identical or intentionally changed (listed).

### Wave 2 — Data contract and run store
1. Extract the schemas to TypeScript/JSON Schema files in `app/schema/` (AgentData, PageData, PxData, MembData, QuizData, MediaMap).
2. Convert each `/data/<agent>.js` into `runs/<agent>/<date>/*.json` + a tiny loader that still sets `window.AGENT/PAGE/PX/MEMB` so the original engine runs unchanged.
3. Validator script (`ajv`) run on every file.
**Exit gate:** all 7 agents render from JSON with no visual diff.

### Wave 3 — Scrapers (Phase 2), one tool per sub-wave
Each scraper outputs the AGENT.results/fontes/log/kpis shape. Common: Playwright, stealth-free, polite delays, cache raw HTML/screenshots in `runs/<id>/raw/`, retry with backoff, stop and report on CAPTCHA/login walls (never bypass).
| Sub-wave | Source | Must extract (as in original) |
|---|---|---|
| 3a Amazon | amazon.<tld>/gp/bestsellers/books/<node> for 7 countries, niche→category node map | rank, title, author, rating, review count, cover, promise (from description/summary), dominant theme |
| 3b YouTube pains | YouTube search (BR), top videos by niche, comments | videos, comment counts, quotes classified as Desejos / Dores / Objeções, author, like counts |
| 3c Reclame Aqui | reclameaqui.com.br segment rankings | top companies by complaints, complaint themes, gap |
| 3d Nutra | Meta Ad Library (public web) | active ad counts per offer, offer names, mechanism; (Minera ROI needs an account — out of scope unless owner adds it) |
| 3e Etsy | etsy.com search/bestsellers by category | shop, listing, price, reviews, thumbnails |
| 3f Apps | apps.apple.com charts + play.google.com top charts | rank, app name, promise, icon |
| 3g Modeler | target sales-page URL + Meta Ad Library per language | funnel steps, creatives, competition per language (ES/EN/FR/DE/IT) |
| 3h Heat score | public search-volume proxy (YouTube suggest, Google Trends via Playwright) | 1–10 log-scaled demand score per chip + tooltip fields (country, monthly searches, est. purchases, competition, trend) |
**Exit gate per sub-wave:** run twice; output validates; rank/ordering stable; screenshots of source stored.

### Wave 4 — Generation with OpenAI
For each scraped run, produce (all templates reproduce original copy structure and tone):
1. 5 offer ideas + recommended one + score (Demanda/Concorrência) + price (US$ / R$).
2. `PAGE` (sales copy) and `PX` (16 sections: bar, hero, numbers, mirror, benefits, categories, steps, calculator/timeline, pra quem, bonuses, plans, FAQ, last call, legal, objections, reviews tagged "EXEMPLO").
3. `MEMB` days/steps/tips (7–30 days), i18n per language.
4. Quiz (Nutra style) when applicable.
5. 2 order bumps (title, promise, 3 bullets, price, cover).
6. Creatives: 5 images (portrait 928×1152), 1 checkout banner (1376×768), 2 bump covers (1024²), sales page images: hero 1128×1400, 4 "por dentro" 896×1200, 3 vida 928×1152, 4 bonus 1400², 4 objeções 1400².
7. 5 vertical video ads per agent (and reuse as lesson videos). Provider: see open items.
8. Audio: TTS for lesson narration (OpenAI TTS) and optional ambient audio.
**Exit gate:** prompt library stored in `docs/prompts/`; every generated asset passes size/aspect checks.

### Wave 5 — Page/members generators
Templates equal to `page.js`, `members.js`, `quiz.js`. Generator writes `/<agent>/pagina/`, `/membros/`, `/quiz/` and `MEDIA` map. Keep storage keys and behaviors (demo login, progress, medals, certificate).

### Wave 6 — Special tools
- **PDF → Members area**: input PDF upload (real), parse pages (pdf.js/pdfminer), OpenAI → chapters, 21 summary screens, charts, quiz (6 q), video suggestions (YouTube search via Playwright), Aula 1 animation + TTS, certificate. Output same as `/pdf/membros/`.
- **20 Ângulos**: from one scaled offer, generate 20 angle cards (number, headline, hook, audience tag).
- **Modelador**: adapt offer to target language with Assertividade/Escala/Concorrência meters.

### Wave 7 — Orchestration UI
Make the existing "Minerar" buttons trigger real runs (`POST /api/run`), stream the log through polling (`GET /api/run/:id`), keep the original animation as fallback/loading state.

### Wave 8 — QA, hardening, release
Visual regression, accessibility basics, mobile ≥ 375px, performance budget, error states (empty/failed scrape), legal/disclaimer pages, production deploy.

## 4. Loops
### Loop A — Per-tool loop (repeat until gate passes)
`scrape → validate schema → generate → render locally → screenshot diff vs original layout → fix → rerun`
Stop when: schema valid, no console errors, layout diff within tolerance, all media 200.

### Loop B — Completeness re-audit loop (owner requirement: "if you forgot something, map again")
1. Re-run the crawler (`docs/crawl.py`) against the original and compare with `crawl_log.json`: new/changed files or hashes → new task.
2. Re-open each route with the browser agent; compare DOM text/structure against the clone; list differences.
3. Any difference is logged in `docs/gaps.md` with route, evidence, owner decision, then fixed and re-verified.
4. Repeat after every wave and before release.

### Loop C — Content quality loop
Generated copy → checklist (claims policy: no medical claims, "EXEMPLO" tags on sample reviews, guarantee consistency, price anchors) → regenerate failing items (max 3 tries) → human review for first runs.

### Loop D — Scraper health loop
Nightly smoke run per source; selector break → alert + saved screenshot; fixtures kept in `tests/fixtures/`.

## 5. Needed from the owner (open items)
1. **OpenAI API key** and which models you have access to (text, `gpt-image`, TTS, and whether **video** (Sora) is enabled). If video is not available, alternatives: Gemini Omni/Veo (you have Gemini plugins) or ffmpeg slideshow from images.
2. **Vercel**: account/team, project name, domain. Note the deploy size limit; media may need Vercel Blob.
3. **Worker location** for Playwright: your Windows PC, or the VPS (you have `ssh.vps.231.txt` and a Portainer backup in `D:\Geral\Apps`; I will not open them unless you say so).
4. Proxy/IP policy for scraping (Amazon, YouTube and Reclame Aqui limit automation; some pages show CAPTCHAs, in which case the run stops and reports).
5. Which agents to rebuild first (suggested order: Amazon → Dores → Reclama → Etsy → App → Nutra → Modela → PDF → 20 Ângulos).
6. Brand: keep "Agentes Asvi" name/logo or rename.
7. Minera ROI / vidIQ: the original quotes them; without accounts we substitute public proxies (stated in 3d/3h).
8. Confirm the friend is OK with a 1:1 copy of copy/images (you stated authorization; copy and images in generated runs will be new, not reused, unless you tell me otherwise).

## 6. Known defects/discrepancies in the original (to decide: copy or fix)
- Hub status pill says "6 agentes conectados" but 9 cards exist.
- Sidebar omits `/angulos/` on tool pages.
- `MEMB.audios` (dores, app) and `MEMB.extras` (etsy planner) defined but never rendered.
- Nutra quiz answers are not scored; result is always the same.
- No real checkout (toast only), sample reviews are placeholders.
- Missing routes: `/pdf/pagina/`, `/angulos/membros|pagina`.

## 7. Definition of done
- Every route/state in `02-analise-profunda.md` reproduced and hash/screenshot-verified.
- Each of the 8 tools can run a real scrape + generation end to end and publish a deployable bundle with the same file layout as the original.
- `docs/gaps.md` empty after the last Loop B run.
