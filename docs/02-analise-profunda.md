# Agentes Asvi — Deep Pass (members areas, sales pages, quiz, code, media)

Complements [agentes_asvi_map.md](file:///C:/Users/comer/.gemini/antigravity/brain/840941b4-3bd1-4714-880c-bff37fed4cd9/agentes_asvi_map.md).
404s: `/pdf/pagina/`, `/angulos/membros/`, `/angulos/pagina/`, `/data/angulos.js`, `/data/px-pdf.js`, `/pdf/aula/aula1.html`.

## 1. `/pdf/membros/` (the richest members area)
- Files: `index.html`, `membros.css`, `membros.js`, `conteudo.js` (`window.CURSO`).
- SPA, state-driven (`S.aba`), no URL hash. Storage: `localStorage['pdfmembros_v1']` = `{pts, feitos{capId+slideIdx:1}, resp{capId+slideIdx:optIdx}, cap, slide, aba}`; `sessionStorage['pdfmembros_v1_u']` = email (cleared by logout).
- **Login**: left hero (≥1100px: `pg-1.jpg`, tag "ÁREA DE MEMBROS", title, subtitle "5 capítulos animados · aula em vídeo · gincana com pontos · PDF · certificado"); right card: 🐶, "Entrar na área de membros", "Use o e-mail da compra", email input, "Entrar →", "Demonstração: qualquer e-mail entra."
- **Header**: badge, course name, email, pill "⭐ N pontos", "sair". **Tabs**: 📚 Aulas · ▶️ Vídeos recomendados · 📄 Material em PDF · 🏅 Certificado.
- **Progress**: 26 screens (21 content + 5 medals); `pct = round(done/26*100)`. Sidebar modules show "(Dias X · N telas)", icon → ✅ when done.
- **Quiz**: must answer to advance (300ms shake otherwise); correct +10 (max 60), ✅ "Certo! exp" / 💡 exp; wrong marks chosen `.no` and correct `.ok`.
- **Medal screen**: 🏅 "CAPÍTULO CONCLUÍDO", "Você acertou X de Y na gincana. Medalha liberada!"; button "Próximo capítulo →" / "Ver certificado →".
- **Certificate**: locked <100% ("🔒 Termine as aulas pra liberar o seu certificado (N% concluído)"); unlocked: "Concluído por <email> com <pts> pontos na gincana."
- **Slide types**: `video`, `big` (with `<mark>`), `chart` (2 bars), `cards`, `linha`, `regra` (stamp), `quiz`, `contador`, `escada`, `medalha`.

### Content (verbatim summary)
Course: "Protocolo Sozinho e Tranquilo — 14 dias pro seu cachorro ficar sozinho sem destruir a casa".
1. **🏠 O cantinho seguro (Dias 1–3, 8 slides)**: video aula (38s); big "Antes de treinar a saída, ele precisa de um lugar seguro"; chart Casa inteira 30 vs Cantinho 92 (#c9d9cf / #2f9e6b); cards Caminha/Água/Roupa com seu cheiro/Nada que ele possa destruir; linha Dia1 (10 min calmo), Dia2 (comida + petiscos 5x), Dia3 (porta fechada 2 min); regra "O cantinho nunca é castigo."; 2 quizzes (espaço pequeno; abrir quando ele estiver quieto).
2. **🚪 Saída sem drama (Dias 4–6, 4)**: big despedida longa; linha ritual (sair em silêncio, brinquedo recheado, ignorar 2 min); contador "pegar a chave sem sair" 10x/dia; quiz chegada calma.
3. **⏱️ Ausências curtas (Dias 7–9, 3)**: escada Dia7 2min / Dia8 5min / Dia9 15min; big "volte com ele quieto"; quiz (recuar um degrau).
4. **🧩 Cérebro cansado (Dias 10–12, 3)**: big "Cheirar cansa mais que correr"; cards 4 brincadeiras (ração escondida, tapete de farejar, garrafa pet, passeio cheirando); quiz farejar.
5. **🏆 O dia inteiro (Dias 13–14, 3)**: linha manhã ideal (passeio, farejar, 2 recheados, ritual); big alerta veterinário; quiz ordem da manhã.
- **Vídeos (7, modal youtube-nocookie)**: u4Od5Rew69g, aS4rWvirVpE, c2F4DOF4wxQ, SS3lsmnt5GQ, 42-3jTa8yPw, K4Wx3Lki-9w, iF12Z7JnxBg.
- **PDF (8 pp, 12 KB)**: capa verde "GUIA PRÁTICO · 14 DIAS"; p2 "Antes de começar" + os 14 dias; p3–7 um capítulo cada (passos + dica + "Anotações do treino"); p8 "Você chegou ao fim!". Cópia local: `browser_sandbox/downloads/protocolo-sozinho-e-tranquilo.pdf`.
- **Tokens**: `--g #2f9e6b, --g2 #1f6b4a, --gl #dcefe4, --bg #f4f8f5, --ink #13261c, --mut #5f7268, --y #ffd84d, --card #fff`; Poppins; radii 26/22/20/18/16/14/12; breakpoints 860 / 1100 / 1700; keyframes pop, sin, up, rt, stamp.

### `/pdf/aula/` (38s)
Dark page, `<video>` 16:9 max 1000px, CTA "Abrir a área de membros →". Scenes: 0–3 título; 3–10 casa/"cantinho seguro"; 10–14 casa inteira vs espaço pequeno (✗ sofá/chinelo/fios); 14–20 caminha/água/roupa; 20–27 Dia 2 comida + 5 petiscos; 27–34 Dia 3 porta + timer 2 min; 34–38 "Aula 1 concluída" 1/5, "Próxima aula: o ritual de saída →".

## 2. Other 7 members areas (shared `/assets/members.js` + `membros-premium.css`)
- Theme from `MEMB.cor` (`--g`, `--g2` = 62% black mix, `--gl` = 18% white, `--g3` = 55% white). Only 2 tabs (Aulas, Certificado); no points/quiz/videos/PDF tabs. Storage `memb_<id>_v1` / `memb_<id>_v1_u`; i18n pt/en/es.
- Slides per day: video (cycles MEDIA vids) → big (day title) → linha (steps) → optional regra (tip) → medalha.
- `MEMB.audios` (dores, app: MP3 playlists + sleep timer) and `MEMB.extras` (etsy planner) are defined but **not rendered** by members.js; `/etsy/membros/planner.html` (8 printable A4 pages) only reachable directly.

| Agent | Title | Lang | Color | Units |
|---|---|---|---|---|
| amazon | 🧠 The 7-Day Overthinking Reset | en | #f26b1d | 7 DAY |
| dores | 🐶 Protocolo Sozinho e Tranquilo | pt | #2f9e6b | 14 DIA |
| reclama | 🇺🇸 Inglês do Zero em 30 Dias | pt | #1f6feb | 30 DIA |
| nutra | 🍮 O Ritual da Gelatina Rosa | pt | #ff5fa2 | 21 DIA |
| etsy | 🧾 Calm Money Planner | en | #5b8c6e | 8 PAGE |
| app | 🌙 The 14-Night Sleep Reset | en | #c9a227 | 14 NIGHT |
| modela | 🧘‍♀️ Reto Pilates en la Pared | es | #e2557b | 21 DÍA |

Day-by-day text lives in `/data/<agent>.js` → `MEMB.dias` (`{t, s[], tip?}`).

## 3. Sales pages (`/<agent>/pagina/`, engine `page.js` + `px-lang.js` + `bumps.js` + `media-paginas.js`)
Mobile-first column (`.pg`, 480px) on tinted desktop bg. Section order: sticky bar → hero (badge, h1, sub, image, "o que inclui" 2×3 grid, price, checks, CTA) → 3 key numbers → dark mirror/pain section (✗ list + "verdade") → benefits cards → inside (pill marquee, swipe carousel of 4 page images with zoom, module `<details>`) → 3 steps → interactive module (calculator on amazon/reclama/etsy/app; animated timeline on dores/nutra/modela) → life scenes + "pra quem é" → sample reviews (badged "EXEMPLO") → 4 objection cards with typing animation → 4 free bonuses (audio sample on dores/app) + total → pricing (Premium "MAIS ESCOLHIDO" + Basic with ✗ exclusions) → guarantee seal → FAQ with order-bump accordion (add / copy-idea) → last call + legal footer. Any buy button = demo toast (3.5s), no real checkout.

| Agent | Basic / Complete | Guarantee |
|---|---|---|
| amazon (en) | US$9 / US$17 (was 27/47) | 30d |
| dores | R$19,90 / R$37 (de 47/97) | 7d |
| reclama | R$27 / R$47 (de 97/197) | 7d |
| nutra | R$17,90 / R$27 (de 47/97) | 7d |
| etsy (en) | US$7 / US$12 (was 19/29) | 14d |
| app (en) | US$12 / US$19 (was 29/49) | 30d |
| modela (es) | US$7 / US$12 (antes 19/37) | 7d |

Headlines: amazon "Your brain won't shut off? Reset it in 7 days."; dores "Seu cachorro destrói tudo quando você sai? Em 14 dias ele aprende a ficar sozinho."; reclama "Inglês do zero em 30 dias. Paga uma vez, sem mensalidade."; nutra "A gelatina rosa coreana que virou mania, em 21 receitas…"; etsy "A budget planner built for ADHD brains."; app "Become a morning person in 14 nights."; modela "Abdomen más firme en 21 días, solo con una pared."
Order bumps (2 each): see `bumps.js` (e.g. Kit Anti-Latido R$14,90; Passeio sem Puxar R$12,90; Power Nap Audio Set US$6; Jet Lag & Shift Work Plan US$7; Abdomen en 10 Minutos US$5; Plan de Comidas de 21 Días US$7 …).

## 4. `/nutra/quiz/` (`quiz.js`, `window.QUIZ`)
Intro (banner, "Descubra o seu Ritual da Gelatina Rosa", CTA "Começar o quiz →") → 7 questions (click advances after 320ms, answers NOT scored):
1 faixa de idade (25–34/35–44/45–54/55+); 2 incômodo no espelho (pele sem viço/linhas finas/flacidez/manchas); 3 tipo de pele (seca/oleosa/mista/sensível); 4 colágeno (todo dia/já tomei e parei/nunca); 5 tempo por dia (5/10–15/30+ min); 6 gosta de receitas (amo/se for rápido/o mais simples); 7 o que quer sentir em 21 dias (pele firme/disposição/autoestima/rotina que mantenho).
→ Analyzing (3 messages, 900ms each) → result "Seu perfil: Ritual Rosa Essencial" + 4 bullets + CTA "Ver o meu plano completo →" (`../pagina/`). Always the same result.

## 5. Code architecture
- `style.css` (24 KB, dashboard shell), `agent.js` (18 KB: renders sidebar/hero/steps/flags/chips/autocomplete/terminal log/KPI counters/results/ideas/build/deliverables + Matrix canvas `#fx` in accent color), `demo.js` (16 KB: looping fake-browser demo, speed `SP=1.5`), `heat.js` (6 KB: 1–10 log-scaled demand score from vidIQ monthly searches / Meta ad count + hover tooltips), `nichos.js` (~270 niche strings for autocomplete), `bumps.js` (`BUMPS`, `BUMP_T`, `copiarBump`), `recebe.js` (≥2300px "O que você recebe" widget), `media.js` (`MEDIA[agent]` imgs[5], banner, vids[5]), `media-paginas.js` (`MP[agent]` hero, paginas[4], vida[3], bonus[4], objecoes[4]), `pdf/pdf.js|css`.
- Component states: `.chip:hover` border #3a4252, `.chip.on` accent border + tinted bg; `.btn:hover` brightness 1.08; `.inp:focus` accent border; `.idea:hover` translateY(-2px), `.idea.pick` accent glow; `.dv:hover` accent border; `.nav.on` #fff/#111; keyframes pulse/in/spin/rip/pvp; breakpoints 900 / 1780 (phone live-preview) / 2300.

### Data schemas (TypeScript)
```ts
interface AgentData { id; nome; data; titulo; sub; nichoLabel; nichos: string[]; refLabel?; refValue?; refPh?; refFlags?: [code,country,domain][];
  cta; ctaNote; log: [line, cls:''|'m'|'y'|'ok', delayMs][]; kpis: [label, value, suffix?][]; resultsTitle; resWait?;
  results: {type:'list', items:{rank,h,p,tags:[cls,text][]}[]} | {type:'pillars', intro?, items:{icon,titulo,insight,quotes:{t,a,read?}[]}[]};
  fontes:{t,u}[]; ideasTitle; ideasLayout:'grid3'|'langs'; ideas: (offerIdea | langIdea)[]; build: string[];
  entrega:{nome,resumo,quizNota?,paginaNota,membrosNota,imgs[],vids[],banner} }
interface PageData { lang; nome; cor; btnTxt; bg; topo; headline; sub; banner; cta; dorTitulo; dores[]; modTitulo; modulos:[t,d][]; galTitulo; imgs[]; ofTitulo; de; por; ofNota; demoCheckout; garTitulo; garTexto; faqTitulo; faq:[q,a][]; rodape }
interface PxData { id; t; escuro; fundoDesk; porBasico; garDias; corPreco?; barra; selo; checks[]; ctas[]; numeros:[v,l][]; espelho:{eb,h,itens[],verdade}; benTitulo; beneficios:[emoji,label][]; recTitulo; recTexto; categorias[]; passosTitulo; passos:[t,d][]; calc?; linha?; pqTitulo; praQuem[]; bonTitulo; bonus:[t,d,oldPrice,audio?][]; bonTotal; planos:{premium,basico}; faq; ultima; legal; inclui; objTitulo; objecoes; depoTitulo; depo }
interface MembData { id; nome; icon; cor; btnTxt; t:{area,loginSub,email,entrar,loginNota,sair,prog,unid,concluir,feito}; extras?; dias:{t,s[],tip?}[]; audios? }
```
(offerIdea = `{titulo, formato, desc, score:[k,v][], built?}`; langIdea adds `code, paises, headline, ajuste, meters, ticket…`.)

## 6. Media inventory
- `/midia/*.webp`: 154 files, all 200. Creatives 928×1152 (30) + nutra 768×1376 (5); checkout banners 1376×768 (7); bump covers 1024×1024 (14); sales-page hero 1128×1400 (7), "por dentro" 896×1200 (28), vida 928×1152 (21), bonus 1400×1400 (28), objeções 1400×1400 (28). IDs in `media.js`, `bumps.js`, `media-paginas.js`.
- `/midia/*.mp4`: 36 (35 vertical ad creatives, 5/agent, reused as lesson videos; 1 narrated 38s `nyahi5FM4t_PrWaZcXE2LfwjmtTjVybw.mp4`).
- PDF area: `pg-1..8.jpg` 331×468, `aula1-capa.jpg` 1280×720, `aula1-fundo.mp4`, `/pdf/media/como-funciona.mp4` (20s) + `.jpg`.
- Audio: `/audio/dores/{notas-calmas,chuva-leve,ruido-marrom}.mp3`, `/audio/app/{ocean-waves,soft-rain,brown-noise,night-fan}.mp3`.
- `/assets/hubgen-icone.png`.

## 7. Known gaps (honest list)
- Day-by-day lesson text of the 7 other members areas, full `bumps.js`/`px-*.js` copy, and the 28 "Amazon list/pillars" contents are in `/data/*.js` but were summarized, not copied verbatim into this file.
- Raw source files were read in the browser, not saved locally; next step is to download them (`curl` on `/assets/*`, `/data/*`, `/pdf/*`, `/midia/*`) for an exact clone.
- Real demand data (vidIQ, Meta ads, Minera) is hard-coded; no live scrapers exist in the original.
