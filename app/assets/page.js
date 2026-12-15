// Página de vendas v2 · segue claude/GUIA-PAGINAS-DE-VENDAS-LOW-TICKET.md (17/11/2026)
(function(){
const P = window.PAGE, X = window.PX || {}, I = X.img || {};
const c = P.cor || '#2f9e6b', bt = P.btnTxt || '#fff';
const esc = s => String(s).replace(/[&<>]/g, x => ({'&':'&amp;','<':'&lt;','>':'&gt;'}[x]));
const L = X.t || {};
const t = (k, d) => L[k] || d;
document.title = P.nome; document.documentElement.lang = P.lang || 'pt-BR';
document.head.insertAdjacentHTML('beforeend', `<style>
:root{--c:${c};--bt:${bt};--bg:${P.bg||'#fff'};--dk:${X.escuro||'#14141a'}}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{font-family:Poppins,system-ui,sans-serif;color:#1b1b1f;background:${X.fundoDesk||'#ececec'};-webkit-font-smoothing:antialiased}
.pg{max-width:480px;margin:0 auto;background:var(--bg);box-shadow:0 0 60px rgba(0,0,0,.12);overflow:hidden}
.bar{position:sticky;top:0;z-index:30;background:var(--c);color:var(--bt);text-align:center;font-weight:700;font-size:13px;padding:9px 12px;letter-spacing:.2px}
section{padding:42px 20px;position:relative}
.alt{background:#fff}.tint{background:color-mix(in srgb,var(--c) 8%,#fff)}.dark{background:var(--dk);color:#fff}
.eb{display:inline-block;font-size:11px;font-weight:800;letter-spacing:2.2px;text-transform:uppercase;color:var(--c);margin-bottom:8px}
.dark .eb{color:color-mix(in srgb,var(--c) 70%,#fff)}
h2{font-size:27px;line-height:1.15;font-weight:900;letter-spacing:-.4px;margin-bottom:12px}
h2 mark,h1 span{background:none;color:var(--c)}.dark h2 mark{color:color-mix(in srgb,var(--c) 70%,#fff)}
.ct{text-align:center}.lead{font-size:15px;color:#555;line-height:1.55}.dark .lead{color:#c9c9d1}
.selo{display:inline-flex;gap:6px;align-items:center;background:color-mix(in srgb,var(--c) 14%,#fff);color:var(--c);font-size:11px;font-weight:800;letter-spacing:1px;padding:7px 12px;border-radius:99px;text-transform:uppercase}
.hero{text-align:center;padding-top:26px}.hero h1{font-size:30px;line-height:1.12;font-weight:900;letter-spacing:-.6px;margin:14px 0 10px}
.hero p{font-size:15px;color:#555;line-height:1.5;margin-bottom:16px}
.hero .im{position:relative;margin:6px -6px 14px}.hero .im img{width:100%;border-radius:20px;box-shadow:0 24px 50px rgba(0,0,0,.18);animation:float 5s ease-in-out infinite}
.preco{margin:6px 0 14px}.preco s{color:#e04848;font-weight:600;font-size:16px}.preco small{display:block;font-size:12px;font-weight:700;letter-spacing:1.5px;color:#777;margin-top:2px}
.preco b{display:block;font-size:46px;font-weight:900;color:${X.corPreco||'#16a34a'};line-height:1.05;letter-spacing:-1px}
.checks{display:flex;flex-direction:column;gap:8px;text-align:left;margin:14px 0 18px}
.checks div{background:#fff;border:1px solid #eee;border-radius:12px;padding:11px 13px;font-size:14px;font-weight:500;display:flex;gap:10px}
.checks div::before{content:'✓';color:#16a34a;font-weight:900}
.cta{display:flex;align-items:center;justify-content:center;gap:8px;width:100%;background:var(--c);color:var(--bt);font-weight:800;font-size:17px;padding:18px 20px;border-radius:99px;text-decoration:none;border:0;cursor:pointer;font-family:inherit;text-transform:uppercase;letter-spacing:.3px;box-shadow:0 12px 28px color-mix(in srgb,var(--c) 45%,transparent);animation:pulse 2.2s infinite}
.seg{font-size:12px;color:#777;margin-top:10px;text-align:center}.dark .seg{color:#aaa}
.wrapcta{margin-top:22px}
.nums{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:6px}
.nums div{background:#fff;border:1px solid #eee;border-radius:14px;padding:14px 6px;text-align:center}.nums b{display:block;font-size:24px;font-weight:900;color:var(--c)}.nums span{font-size:11px;color:#666;line-height:1.2;display:block}
.esp{display:flex;flex-direction:column;gap:9px;margin-top:14px}
.esp div{display:flex;gap:10px;background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:12px;padding:12px 14px;font-size:14px;line-height:1.4}
.esp div::before{content:'✗';color:#ff6b6b;font-weight:900}
.verdade{margin-top:14px;border-left:4px solid var(--c);background:rgba(255,255,255,.07);padding:14px 16px;border-radius:0 12px 12px 0;font-size:14px;line-height:1.5}
.ben{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}
.ben div{background:#fff;border:1px solid #eee;border-radius:16px;padding:16px 12px;text-align:center;font-size:13px;font-weight:600;line-height:1.3}
.ben em{display:grid;place-items:center;width:46px;height:46px;margin:0 auto 8px;border-radius:14px;background:color-mix(in srgb,var(--c) 12%,#fff);font-style:normal;font-size:22px}
.mq{overflow:hidden;margin:16px -20px;mask-image:linear-gradient(90deg,transparent,#000 10%,#000 90%,transparent)}
.mq .tr{display:flex;gap:8px;width:max-content;animation:mq 26s linear infinite}
.mq span{white-space:nowrap;background:#fff;border:1px solid #e6e6e6;border-radius:99px;padding:8px 14px;font-size:13px;font-weight:600}
.car{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;margin:16px -20px 0;padding:4px 20px 14px;scrollbar-width:none}
.car::-webkit-scrollbar{display:none}
.car figure{flex:0 0 72%;scroll-snap-align:center;position:relative}
.car img{width:100%;border-radius:14px;box-shadow:0 10px 26px rgba(0,0,0,.14);display:block;cursor:zoom-in}
.car figcaption{position:absolute;bottom:10px;left:10px;background:rgba(0,0,0,.65);color:#fff;font-size:11px;padding:4px 9px;border-radius:99px}
.hint{text-align:center;font-size:11px;font-weight:700;letter-spacing:1.5px;color:#999}
.mods details{background:#fff;border:1px solid #eee;border-radius:14px;margin-top:9px;overflow:hidden}
.mods summary{list-style:none;cursor:pointer;padding:14px 16px;font-weight:700;font-size:14px;display:flex;justify-content:space-between;gap:10px}
.mods summary::after{content:'+';color:var(--c);font-size:20px;line-height:1}.mods details[open] summary::after{content:'–'}
.mods p{padding:0 16px 14px;color:#555;font-size:14px}
.passos{display:flex;flex-direction:column;gap:12px;margin-top:16px}
.passos div{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid #eee;border-radius:16px;padding:14px}
.passos b{width:38px;height:38px;min-width:38px;border-radius:50%;background:var(--c);color:var(--bt);display:grid;place-items:center;font-weight:900}
.passos span{font-size:14px;line-height:1.4}.passos strong{display:block;font-size:15px}
.calc{background:#fff;border-radius:20px;padding:20px;margin-top:16px;border:1px solid #eee;color:#1b1b1f}
.calc label{display:flex;justify-content:space-between;font-size:13px;font-weight:600;margin-top:12px}.calc label b{color:var(--c)}
.calc input[type=range]{width:100%;accent-color:var(--c);margin-top:6px}
.calc .r{margin-top:16px;border-top:1px dashed #ddd;padding-top:14px;display:grid;gap:8px}
.calc .r div{display:flex;justify-content:space-between;font-size:14px}.calc .r .big{font-size:18px;font-weight:900;color:var(--c)}
.calc small{display:block;margin-top:10px;color:#888;font-size:11px}
.tl{margin-top:16px;position:relative;padding-left:22px}.tl::before{content:'';position:absolute;left:7px;top:6px;bottom:6px;width:2px;background:color-mix(in srgb,var(--c) 40%,#fff)}
.tl div{position:relative;margin-bottom:12px;background:#fff;border:1px solid #eee;border-radius:14px;padding:12px 14px}
.tl div::before{content:'';position:absolute;left:-21px;top:16px;width:12px;height:12px;border-radius:50%;background:var(--c);box-shadow:0 0 0 4px color-mix(in srgb,var(--c) 20%,#fff)}
.tl b{display:block;font-size:12px;letter-spacing:1px;color:var(--c);text-transform:uppercase}.tl strong{display:block;font-size:15px}.tl span{font-size:13px;color:#666}
.tl .on{border-color:var(--c);box-shadow:0 8px 20px color-mix(in srgb,var(--c) 18%,transparent)}
.life{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}.life img{width:100%;border-radius:14px;aspect-ratio:4/5;object-fit:cover}
.life img:first-child{grid-column:1/-1;aspect-ratio:16/10}
.pq{display:flex;flex-direction:column;gap:9px;margin-top:14px}.pq div{display:flex;gap:10px;font-size:14px;background:#fff;border-radius:12px;padding:12px 14px;border:1px solid #eee}.pq div::before{content:'✔';color:var(--c);font-weight:900}
.bon{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:18px}
.bon article{display:flex;flex-direction:column;gap:9px;background:#fff;border:1px solid #eee;border-radius:18px;padding:10px 10px 12px;position:relative;box-shadow:0 10px 26px rgba(0,0,0,.07)}
.bon .tag{position:absolute;top:-9px;left:12px;background:var(--c);color:var(--bt);font-size:10px;font-weight:800;padding:3px 9px;border-radius:99px;letter-spacing:1px}
.bon img{width:100%;aspect-ratio:1;height:auto;border-radius:13px;object-fit:cover;display:block;cursor:zoom-in}
.bon h4{font-size:14px;line-height:1.25;margin-bottom:4px}.bon p{font-size:12px;color:#666;line-height:1.35}
.bon .pr{margin-top:6px;font-size:12px}.bon .pr s{color:#e04848;margin-right:6px}.bon .pr b{background:#dcfce7;color:#15803d;padding:2px 8px;border-radius:99px;font-size:11px}
.tot{margin-top:14px;text-align:center;font-weight:700;font-size:14px;background:#fff7d6;border-radius:12px;padding:12px}
.plano{background:#fff;border:1px solid #e6e6e6;border-radius:22px;padding:22px 18px;margin-top:16px;position:relative;color:#1b1b1f}
.plano.top{border:3px solid var(--c);box-shadow:0 20px 50px color-mix(in srgb,var(--c) 25%,transparent)}
.plano .rib{position:absolute;top:-13px;left:50%;transform:translateX(-50%);background:var(--c);color:var(--bt);font-size:11px;font-weight:800;padding:5px 14px;border-radius:99px;white-space:nowrap;letter-spacing:.5px}
.plano h3{font-size:20px;font-weight:900;text-align:center}.plano .sub{text-align:center;font-size:13px;color:#666;margin-bottom:12px}
.plano ul{list-style:none;display:flex;flex-direction:column;gap:7px;margin-bottom:14px}.plano li{font-size:14px;display:flex;gap:8px}.plano li.no{color:#aaa;text-decoration:line-through}
.plano li::before{content:'✓';color:#16a34a;font-weight:900}.plano li.no::before{content:'✗';color:#ccc}.plano li.gift::before{content:'🎁'}
.plano .pp{text-align:center;margin:8px 0 14px}.plano .pp s{color:#e04848;font-size:15px}.plano .pp b{display:block;font-size:42px;font-weight:900;color:${X.corPreco||'#16a34a'};letter-spacing:-1px}.plano .pp small{font-size:11px;color:#888;letter-spacing:1px}
.plano .mini{display:flex;justify-content:center;gap:12px;font-size:11px;color:#777;margin-top:10px;flex-wrap:wrap}
.plano .cta.sec{background:#fff;color:var(--c);border:2px solid var(--c);box-shadow:none;animation:none}
.gar{text-align:center}.gar .sel{width:120px;height:120px;margin:0 auto 12px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3b0,#f2c230);display:grid;place-items:center;font-size:44px;font-weight:900;color:#5c4400;box-shadow:0 0 0 8px #fff4d1,0 14px 30px rgba(242,194,48,.4);line-height:1}
.gar .sel small{display:block;font-size:11px;letter-spacing:1px}
.gar .no3{font-size:11px;font-weight:800;letter-spacing:1.5px;color:var(--c);margin-top:12px}
.faq details{background:#fff;border:1px solid #eee;border-radius:14px;margin-top:9px}
.faq summary{list-style:none;cursor:pointer;padding:15px 16px;font-weight:600;font-size:14px;display:flex;justify-content:space-between;gap:10px}
.faq summary::after{content:'+';color:var(--c);font-size:20px;line-height:1}.faq details[open] summary::after{content:'–'}
.faq p{padding:0 16px 15px;color:#555;font-size:14px;line-height:1.5}
.bump{display:flex;gap:12px;background:#fff;border:2px dashed var(--c);border-radius:16px;padding:12px;margin-top:12px}
.bump img{width:92px;height:92px;border-radius:12px;object-fit:cover;flex:none;background:#eee}
.bump h4{font-size:15px;line-height:1.25}.bump p{font-size:13px;color:#555;margin:4px 0 0;padding:0}
.bump ul{margin:6px 0 0 16px;padding:0;font-size:12px;color:#666}.bump .pr{margin-top:6px;font-size:13px}.bump .pr s{color:#e04848;margin-right:6px}.bump .pr b{color:#16a34a;font-size:16px}
.bump .bb{display:flex;gap:8px;margin-top:8px;flex-wrap:wrap}.bump .bb button{border:0;border-radius:99px;padding:8px 12px;font:700 12px Poppins,sans-serif;cursor:pointer}
.bump .bb .ad{background:var(--c);color:var(--bt)}.bump .bb .cp{background:#f1f1f1;color:#333}
.faq .bq summary{color:var(--c)}
footer{background:#111;color:#999;text-align:center;font-size:11px;line-height:1.6;padding:26px 20px}
.zoom{position:fixed;inset:0;background:rgba(0,0,0,.85);display:grid;place-items:center;z-index:60;padding:18px}.zoom img{max-width:100%;max-height:90vh;border-radius:12px}
.toast{position:fixed;left:50%;bottom:22px;transform:translateX(-50%);background:#111;color:#fff;padding:12px 18px;border-radius:12px;font-size:13px;z-index:70;max-width:90%;text-align:center}
.rv{opacity:0;transform:translateY(24px);transition:opacity .6s,transform .6s cubic-bezier(.2,.8,.2,1)}.rv.in{opacity:1;transform:none}
.inc{margin:-2px 0 14px;background:#fff;border:1px solid #eee;border-radius:16px;padding:12px}
.inc>b{display:block;font-size:11px;letter-spacing:1.8px;text-transform:uppercase;color:var(--c);margin-bottom:8px}
.inc>div{display:grid;grid-template-columns:1fr 1fr;gap:6px}
.inc span{display:flex;gap:7px;align-items:center;text-align:left;font-size:12.5px;font-weight:600;line-height:1.25;background:color-mix(in srgb,var(--c) 8%,#fff);border-radius:10px;padding:8px}
.inc i{font-style:normal;font-size:17px}
.objs{display:flex;flex-direction:column;gap:12px;margin-top:16px}
.ob{display:grid;grid-template-columns:82px 1fr;gap:12px;align-items:start;background:#fff;border:1px solid #eee;border-radius:18px;padding:12px;box-shadow:0 8px 22px rgba(0,0,0,.05)}
.ob img{width:82px;height:82px;border-radius:14px;object-fit:cover;background:color-mix(in srgb,var(--c) 10%,#fff)}
.ob .q{display:inline-block;background:#f1f1f4;border-radius:14px 14px 14px 4px;padding:9px 12px;font-weight:800;font-size:14px;line-height:1.3}
.ob .a{margin-top:8px;background:color-mix(in srgb,var(--c) 13%,#fff);border-radius:14px 14px 4px 14px;padding:10px 12px;font-size:13.5px;line-height:1.45;min-height:38px}
.ob .tx{display:none}.ob.ok .tx{display:inline;animation:fi .4s}.ob.ok .dt{display:none}
.ob .tx::before{content:'✓ ';color:var(--c);font-weight:900}
.dt i{display:inline-block;width:6px;height:6px;margin:8px 4px 0 0;border-radius:50%;background:var(--c);opacity:.45;animation:dot 1s infinite}.dt i:nth-child(2){animation-delay:.15s}.dt i:nth-child(3){animation-delay:.3s}
.deps{display:flex;flex-direction:column;gap:12px;margin-top:16px}
.dp{background:#fff;border:2px dashed color-mix(in srgb,var(--c) 45%,#ddd);border-radius:18px;padding:16px}
.dp .ex{display:inline-block;font-size:10px;font-weight:800;letter-spacing:1px;color:#9a3412;background:#fff7ed;border:1px dashed #fb923c;padding:3px 8px;border-radius:6px;margin-bottom:8px}
.dp .st{color:#f5b301;letter-spacing:2px;font-size:14px}
.dp p{font-size:14px;line-height:1.5;margin:6px 0 12px;color:#333}
.dp .who{display:flex;gap:10px;align-items:center}
.dp .who em{width:34px;height:34px;min-width:34px;border-radius:50%;display:grid;place-items:center;background:color-mix(in srgb,var(--c) 15%,#fff);color:var(--c);font-style:normal;font-weight:800}
.dp .who b{display:block;font-size:13px}.dp .who small{font-size:11.5px;color:var(--c);font-weight:600}
.ouvir{margin-top:8px;border:0;background:var(--c);color:var(--bt);font:700 12px Poppins,sans-serif;padding:7px 12px;border-radius:99px;cursor:pointer}
@keyframes dot{50%{opacity:1;transform:translateY(-3px)}}
@keyframes fi{from{opacity:0}to{opacity:1}}
@keyframes float{50%{transform:translateY(-8px)}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.03)}}
@keyframes mq{to{transform:translateX(-50%)}}
</style>`);

const ctas = X.ctas || [P.cta]; let ci = 0;
const btn = (txt) => `<div class="wrapcta"><a class="cta" href="#planos">${esc(txt || ctas[(ci++) % ctas.length])}</a><div class="seg">${t('seg','🔒 Compra segura · Acesso imediato · Garantia')}</div></div>`;
const S = [];
// 1-2 topo + hero
S.push(`<div class="bar">${X.barra || P.topo}</div>`);
S.push(`<section class="hero"><span class="selo">${X.selo || ''}</span><h1>${P.headline}</h1><p>${P.sub}</p>
<div class="im"><img src="${I.hero || P.banner}" alt=""></div>
${X.inclui ? `<div class="inc"><b>${t('incTit','O que vem no pacote')}</b><div>${X.inclui.map(x=>`<span><i>${x[0]}</i>${x[1]}</span>`).join('')}</div></div>` : ''}
<div class="preco"><s>${t('de','De')} ${P.de}</s><small>${t('por','POR APENAS')}</small><b>${X.porBasico || P.por}</b></div>
<div class="checks">${(X.checks||[]).map(x=>`<div>${x}</div>`).join('')}</div>${btn(ctas[0])}</section>`);
// 3 números
if (X.numeros) S.push(`<section style="padding-top:0"><div class="nums rv">${X.numeros.map(n=>`<div><b data-n="${n[0]}">${n[0]}</b><span>${n[1]}</span></div>`).join('')}</div></section>`);
// 4 espelho
if (X.espelho) S.push(`<section class="dark"><div class="rv"><span class="eb">${X.espelho.eb}</span><h2>${X.espelho.h}</h2><div class="esp">${(X.espelho.itens||P.dores).map(d=>`<div>${d}</div>`).join('')}</div><div class="verdade">${X.espelho.verdade}</div></div></section>`);
// 5 benefícios
if (X.beneficios) S.push(`<section class="tint ct"><div class="rv"><span class="eb">${t('ebBen','Benefícios')}</span><h2>${X.benTitulo || ''}</h2><div class="ben">${X.beneficios.map(b=>`<div><em>${b[0]}</em>${b[1]}</div>`).join('')}</div>${btn()}</div></section>`);
// 6 o que recebe
S.push(`<section class="alt"><div class="rv"><span class="eb">${t('ebRec','Por dentro')}</span><h2>${X.recTitulo || P.galTitulo}</h2><p class="lead">${X.recTexto || ''}</p>
${X.categorias ? `<div class="mq"><div class="tr">${[...X.categorias,...X.categorias].map(x=>`<span>${x}</span>`).join('')}</div></div>` : ''}
<div class="car">${(I.paginas || P.imgs || []).map(src=>`<figure><img src="${src}" alt=""><figcaption>${t('ampliar','Toque pra ampliar')}</figcaption></figure>`).join('')}</div><div class="hint">${t('arraste','← ARRASTE PRA VER MAIS →')}</div>
<div class="mods" style="margin-top:18px">${P.modulos.map(m=>`<details><summary>${esc(m[0])}</summary><p>${esc(m[1])}</p></details>`).join('')}</div>${btn()}</div></section>`);
// 7 passos
if (X.passos) S.push(`<section class="tint"><div class="rv ct"><span class="eb">${t('ebPassos','Como funciona')}</span><h2>${X.passosTitulo}</h2></div><div class="passos rv">${X.passos.map((p,i)=>`<div><b>${i+1}</b><span><strong>${p[0]}</strong>${p[1]}</span></div>`).join('')}</div></section>`);
// 8 interativo
if (X.calc) { const k = X.calc; S.push(`<section class="dark"><div class="rv"><span class="eb">${k.eb}</span><h2>${k.h}</h2><p class="lead">${k.sub}</p><div class="calc">${k.campos.map((f,i)=>`<label>${f.l}<b id="cv${i}"></b></label><input type="range" id="cf${i}" min="${f.min}" max="${f.max}" step="${f.step}" value="${f.v}">`).join('')}<div class="r" id="cr"></div><small>${k.nota}</small></div>${btn()}</div></section>`); }
if (X.linha) S.push(`<section class="tint"><div class="rv"><span class="eb">${X.linha.eb}</span><h2>${X.linha.h}</h2><p class="lead">${X.linha.sub||''}</p><div class="tl">${X.linha.itens.map((it,i)=>`<div class="${i===0?'on':''}"><b>${it[0]}</b><strong>${it[1]}</strong><span>${it[2]||''}</span></div>`).join('')}</div></div></section>`);
// 9 cenas + pra quem
S.push(`<section class="alt"><div class="rv"><span class="eb">${t('ebPq','Pra quem é')}</span><h2>${X.pqTitulo || ''}</h2>${I.vida ? `<div class="life">${I.vida.map(s=>`<img src="${s}" alt="">`).join('')}</div>` : ''}<div class="pq">${(X.praQuem||[]).map(x=>`<div>${x}</div>`).join('')}</div>${btn()}</div></section>`);
// 9b depoimentos-modelo (página de estudo: selo EXEMPLO visível, sem nome de pessoa)
if (X.depo) S.push(`<section class="alt"><div class="rv ct"><span class="eb">${t('ebDep','Depoimentos')}</span><h2>${X.depoTitulo || ''}</h2><p class="lead">${t('depNota','Modelo da seção: troque pelos depoimentos reais dos seus compradores.')}</p></div><div class="deps">${X.depo.map(d=>`<article class="dp rv"><span class="ex">${t('depSelo','EXEMPLO · troque por depoimento real')}</span><div class="st">★★★★★</div><p>“${d[1]}”</p><div class="who"><em>${d[0].trim()[0]}</em><span><b>${d[0]}</b><small>${d[2]||''}</small></span></div></article>`).join('')}</div></section>`);
// 9c objeções
if (X.objecoes) S.push(`<section class="tint"><div class="rv ct"><span class="eb">${t('ebObj','Ainda com dúvida?')}</span><h2>${X.objTitulo || ''}</h2></div><div class="objs">${X.objecoes.map((o,i)=>`<article class="ob rv"><img src="${(I.objecoes||[])[i]||''}" alt=""><div><div class="q">“${o[0]}”</div><div class="a"><span class="dt"><i></i><i></i><i></i></span><span class="tx">${o[1]}</span></div></div></article>`).join('')}</div>${btn()}</section>`);
// 10 bônus
if (X.bonus) { S.push(`<section class="tint"><div class="rv ct"><span class="eb">${t('ebBon','Presentes')}</span><h2>${X.bonTitulo}</h2><p class="lead">${t('bonSub','Garantindo hoje no plano completo, você leva tudo isso sem pagar nada a mais.')}</p></div>
<div class="bon rv">${X.bonus.map((b,i)=>`<article><span class="tag">${t('bonus','BÔNUS')} ${i+1}</span><img src="${(I.bonus||[])[i]||''}" alt=""><div><h4>${b[0]}</h4><p>${b[1]}</p><div class="pr"><s>${b[2]}</s><b>${t('gratis','✓ GRÁTIS HOJE')}</b></div>${b[3]?`<button class="ouvir" data-src="${b[3]}">${t('ouvir','▶ Ouça uma amostra')}</button>`:''}</div></article>`).join('')}</div>
<div class="tot rv">${X.bonTotal}</div></section>`); }
// 11 planos
const pl = X.planos;
S.push(`<section id="planos" class="dark"><div class="ct rv"><span class="eb">${t('ebPl','Escolha seu plano')}</span><h2>${t('plTit','Comece hoje')}</h2></div>
<div class="plano top rv"><span class="rib">${t('mais','⭐ MAIS ESCOLHIDO')}</span><h3>${pl.premium.nome}</h3><div class="sub">${pl.premium.sub}</div><ul>${pl.premium.itens.map(x=>`<li class="${x.startsWith('🎁')?'gift':''}">${x.replace('🎁','').trim()}</li>`).join('')}</ul>
<div class="pp"><s>${t('de','De')} ${pl.premium.de}</s><b>${pl.premium.por}</b><small>${t('unico','PAGAMENTO ÚNICO')}</small></div><button class="cta buy">${pl.premium.cta}</button><div class="mini">${t('mini','<span>🔒 Compra segura</span><span>⚡ Acesso imediato</span><span>♾️ Vitalício</span>')}</div></div>
<div class="plano rv"><h3>${pl.basico.nome}</h3><div class="sub">${pl.basico.sub}</div><ul>${pl.basico.itens.map(x=>`<li class="${x.startsWith('✗')?'no':''}">${x.replace('✗','').trim()}</li>`).join('')}</ul>
<div class="pp"><s>${t('de','De')} ${pl.basico.de}</s><b>${pl.basico.por}</b><small>${t('unico','PAGAMENTO ÚNICO')}</small></div><button class="cta sec buy">${pl.basico.cta}</button></div></section>`);
// 12 garantia
S.push(`<section class="alt gar"><div class="rv"><div class="sel">${X.garDias || '7'}<small>${t('dias','DIAS')}</small></div><h2>${P.garTitulo}</h2><p class="lead">${P.garTexto}</p><div class="no3">${t('no3','SEM PERGUNTAS · SEM ENROLAÇÃO · SEM BUROCRACIA')}</div>${btn()}</div></section>`);
// 13 faq
const BB=(window.BUMPS||{})[X.id], BT=BB?(window.BUMP_T||{})[BB.lang]:null;
const bumpHtml=BB&&BT?`<details class="bq"><summary>${BT.q}</summary><p>${BT.sub}</p><div style="padding:0 12px 14px">${BB.itens.map((b,i)=>`<div class="bump"><img src="${b.img}" alt=""><div><h4>${b.t}</h4><p>${b.p}</p><ul>${b.oque.map(o=>`<li>${o}</li>`).join('')}</ul><div class="pr"><s>${b.de}</s><b>${b.por}</b></div><div class="bb"><button class="ad buy">${BT.add}</button><button class="cp" data-i="${i}">${BT.copy}</button></div></div></div>`).join('')}</div></details>`:'';
S.push(`<section class="tint faq"><div class="rv"><span class="eb">${t('ebFaq','Dúvidas')}</span><h2>${P.faqTitulo}</h2>${bumpHtml}${(X.faq||P.faq).map(f=>`<details><summary>${esc(f[0])}</summary><p>${esc(f[1])}</p></details>`).join('')}</div></section>`);
// 14 última chamada
if (X.ultima) S.push(`<section class="dark ct"><div class="rv"><span class="eb">${t('ebUlt','Última chamada')}</span><h2>${X.ultima[0]}</h2><p class="lead">${X.ultima[1]}</p>${btn(ctas[ctas.length-1])}</div></section>`);
S.push(`<footer>${X.legal ? X.legal + '<br><br>' : ''}${P.rodape}</footer>`);
document.body.innerHTML = `<div class="pg">${S.join('')}</div>`;

// interações
const io = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('in'); if (e.target.classList.contains('ob')) setTimeout(() => e.target.classList.add('ok'), 1100); io.unobserve(e.target); } }), { threshold: .25 });
document.querySelectorAll('.rv').forEach(e => io.observe(e));
document.querySelectorAll('.car img,.life img,.bon img,.hero .im img').forEach(im => im.onclick = () => { const z = document.createElement('div'); z.className = 'zoom'; z.innerHTML = `<img src="${im.src}">`; z.onclick = () => z.remove(); document.body.appendChild(z); });
let au = null, ab = null; document.querySelectorAll('.ouvir').forEach(b => b.onclick = () => { if (ab === b && au && !au.paused) { au.pause(); b.textContent = t('ouvir','▶ Ouça uma amostra'); return; } if (au) au.pause(); if (ab) ab.textContent = t('ouvir','▶ Ouça uma amostra'); au = new Audio(b.dataset.src); au.loop = true; au.play(); ab = b; b.textContent = t('pausar','❚❚ Pausar'); });
if(BB&&BT)document.querySelectorAll('.bump .cp').forEach(b=>b.onclick=()=>{const x=BB.itens[+b.dataset.i];window.copiarBump(b,'ORDER BUMP: '+x.t+'\nPromessa: '+x.p+'\nPreço: '+x.por+' (de '+x.de+')\nCapa: '+x.capa+'\nO que vem: '+x.oque.join('; '),BT.copied)});
document.querySelectorAll('.buy').forEach(b => b.onclick = () => { const o = document.querySelector('.toast'); if (o) o.remove(); const d = document.createElement('div'); d.className = 'toast'; d.textContent = P.demoCheckout; document.body.appendChild(d); setTimeout(() => d.remove(), 3500); });
if (X.calc) { const k = X.calc; const up = () => { const v = k.campos.map((f,i) => { const x = +document.getElementById('cf'+i).value; document.getElementById('cv'+i).textContent = (f.pre||'') + x.toLocaleString(P.lang||'pt-BR') + (f.suf||''); return x; }); document.getElementById('cr').innerHTML = k.calcular(v).map((r,i,a)=>`<div class="${i===a.length-1?'big':''}"><span>${r[0]}</span><b>${r[1]}</b></div>`).join(''); };
  k.campos.forEach((_,i) => document.getElementById('cf'+i).addEventListener('input', up)); up(); }
if (X.linha) { const its = document.querySelectorAll('.tl div'); let n = 0; setInterval(() => { its.forEach(e => e.classList.remove('on')); its[n % its.length].classList.add('on'); n++; }, 1600); }
})();
