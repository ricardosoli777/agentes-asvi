# Agentes Asvi — Structure Map & Clone Blueprint

> [!IMPORTANT]
> The whole app is a **static client-side simulator** (Vercel, vanilla HTML/CSS/JS). No backend, no API calls: every "mining" run is a scripted animation driven by static data files (`/data/*.js`). Real data (top lists, quotes, offers) is pre-collected and hard-coded.

## 1. Routes

| Tool | Route | Accent | Background | Sidebar |
|---|---|---|---|---|
| Hub (dashboard) | `/` | #ffd21f | solid #0b0d12 | no (9-card grid, 1180px) |
| Amazon → Low Ticket | `/amazon/` | #ff9f1c | bg-grid | no |
| YouTube Pains (comments) | `/dores/` | #ff4d5e | – | no |
| Reclame Aqui | `/reclama/` | #2ed573 | bg-rays | no |
| Nutra → Infoproduct | `/nutra/` | #ff5fa2 | bg-dots | yes |
| 20 Angles | `/angulos/` | #ffd21f | solid | no (standalone animation) |
| Etsy Digital | `/etsy/` | #ff7a45 | bg-paper | yes |
| Apps → Low Ticket | `/app/` | #4c8dff | bg-grid | yes |
| PDF → Members Area | `/pdf/` | #22d3ee | bg-grid | yes |
| Modeler (Hubgen) | `/modela/` | #ffd21f | – | yes |

Per-agent generated deliverables: `/<agent>/pagina/` (sales page), `/<agent>/membros/` (members area, email-only demo login), plus `/nutra/quiz/`, `/pdf/aula/`.
Not existing (404): `/dashboard`, `/youtube`, `/ads`, `/membros`. (The "Ads digital" tab is Etsy Digital; "Members area" lives inside each agent.)

## 2. Common agent flow (6 steps)
`1. Niche → 2. Mining (terminal log + 4 KPIs) → 3. Top-5 sources → 4. Offer ideas (1 recommended) → 5. Build checklist → 6. Delivery`

- **Step 0**: niche chips with heat score (1–10, tooltip), custom input (+autocomplete), optional reference, one CTA (`#go`, green #22c55e).
- **Delivery**: sales page, members area, 2 order bumps, checkout banner, 5 video creatives (.mp4) + 5 image creatives (.webp).
- Hero has an animated fake-browser (`.bw`) showing the source site.

## 3. Per-tool specifics
- **Amazon**: 7 country flags (US/BR/UK/ES/MX/FR/DE), niches (Self-Help, Parenting, Finance, Diets, Relationships); top-5 bestsellers → theme "overthinking" → "7-Day Overthinking Reset" US$9.
- **Dores**: niches (dog behavior, weight loss, finance, motherhood, exams); 4 videos / 2,446 comments → pillars Desejos / Dores / Objeções → "Protocolo Sozinho e Tranquilo" R$37.
- **Reclama**: segments (languages, supplements, EAD…); top-5 companies by complaints → gap (recurring billing) → "Inglês do Zero em 30 Dias" R$47 one-time.
- **Nutra**: Minera ROI swipe (411 offers) → Gelagen → non-medical recipe infoproduct + 7-question quiz.
- **20 Angles**: one scaled offer (Pilates na Parede) → 20 cards (angle number, headline, hook, audience tag) revealed by timer, counter 01/20→20/20. No inputs.
- **Etsy**: categories (budget planner, GoodNotes, invites, wall art) → 8-page printable planner, English funnel.
- **App**: App Store + Google Play top charts → "14-Night Sleep Reset" US$12.
- **PDF → Members**: drag-drop upload (demo uses a sample 8-page PDF); scan-laser animation over pages + streaming pseudocode; 8-item checklist (chapters, animated summaries, charts, MiniMax voice + HyperFrames lesson, quiz, YouTube videos, login, medals/certificate); iframe preview of members area.
- **Modeler**: 4 preset scaled offers + sales-page URL; Hubgen MCP; analyses original funnel, adapts to 5 languages (ES/EN/FR/DE/IT) with Assertividade/Escala/Concorrência bars → "Reto Pilates en la Pared".

## 4. Design system
- **Dark-first**. `--bg #0b0d12`, `--bg2 #12151c`, `--card rgba(22,26,35,.92)` (blur 3px), `--line #242a36`, `--txt #eef1f6`, `--mut #8b93a5`, green `#3ddc84`/`#22c55e` (CTA, text #06210f), red `#ff5d5d`, blue `#5aa3ff`, yellow `#ffd21f/#ffb800`; sidebar `#0e1016`, console `#07080b`.
- Each page sets `--acc` (+ `--accs` tinted alpha) for chips, borders, glows.
- **Fonts**: Poppins 400–900, JetBrains Mono 400/600. h1 40px/800/-0.5px; labels 12px uppercase tracking 1.5–2.5px; console 13px/1.75; KPI 26px; body 14px; btn 16px/800.
- **Layout**: `.app` grid `250px 1fr`; sticky sidebar padding 22/16; `.main` padding 34/46/80, max 1180.
- **Radii**: card 18 (pad 24), pillar/idea/browser/console 16, btn/kpi/item/flag 14, chip/input/media 12, pills 99+.
- **Shadows**: browser `0 20px 60px rgba(0,0,0,.45)`; btn `0 8px 28px rgba(34,197,94,.28)`; picked idea glow with `--accs`.
- **Icons**: emojis + favicons/flagcdn + a few inline SVG.
- **Animations**: pulse, in (fade+slide), spin, rip (click ripple), scan (laser), streaming log lines, progress bar.
- **Backgrounds**: grid 34px, dots 22px, rays (radial), paper lines 28px; fixed FX layer opacity .32.
- **Responsive**: ≤900px sidebar hidden, grids → 2/1 cols; ≥1780px fixed 340px mobile live-preview iframe of the generated sales page; ≥2300px extra status widget.

## 5. Tech & architecture to clone
- Vanilla HTML/CSS/JS, no build. Shared engine: `assets/{style.css, agent.js, demo.js, heat.js, nichos.js, bumps.js, recebe.js, media.js}`; per-agent data `data/<agent>.js`; `/pdf/` has own `pdf.js/pdf.css/membros/conteudo.js`.
- Media: `/midia/*.mp4|.webp`, covers hot-linked from Amazon CDN, favicons from Google.
- Mentioned integrations (narrative only): Claude desktop agent, Hubgen MCP, Minera ROI/Swipe, Meta Ad Library, MiniMax TTS, HyperFrames.

## 6. Clone plan
1. Build shared `agent.js` engine reading a `DATA` object (niches, log lines, KPIs, top-5, ideas, checklist, deliverables).
2. Create the CSS tokens above + 4 background patterns.
3. Make 9 data files + hub page + `/pdf/` special page + `/angulos/` timed grid.
4. Generate `pagina/` and `membros/` templates (email-only login, lessons, quiz, medals).
5. For a **real** (non-simulated) version: replace data files with live scrapers/LLM calls (Amazon, YouTube API, Reclame Aqui, Meta Ad Library) behind a backend.

Screenshots from the run are in `browser_evidence/b1882d3b-e9a8-4a16-9e0d-067fb18ecad9/`.
