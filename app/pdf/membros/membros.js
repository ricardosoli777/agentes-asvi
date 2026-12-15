(function(){
const C = window.CURSO; const $ = s => document.querySelector(s);
const K = 'pdfmembros_v1';
let S = { email: '', pts: 0, feitos: {}, resp: {}, cap: 0, slide: 0, aba: 'aulas' };
try { Object.assign(S, JSON.parse(localStorage.getItem(K) || '{}')); } catch (e) {}
try { S.email = sessionStorage.getItem(K + '_u') || ''; } catch (e) { S.email = ''; }
const salvar = () => { try { const { email, ...r } = S; localStorage.setItem(K, JSON.stringify(r)); sessionStorage.setItem(K + '_u', S.email || ''); } catch (e) {} };

function login(){
  document.body.innerHTML = `<div class="login"><div class="lhero"><img src="media/pg-1.jpg" alt=""><div><span>ÁREA DE MEMBROS</span><h2>${C.nome}</h2><p>${C.capitulos.length} capítulos animados · aula em vídeo · gincana com pontos · PDF · certificado</p></div></div><form class="lbox" id="f">
    <div class="logo">🐶</div><h1>Entrar na área de membros</h1><p>Use o e-mail da compra</p>
    <input type="email" id="em" placeholder="seu@email.com" required autocomplete="email">
    <button class="btn w">Entrar →</button><small>Demonstração: qualquer e-mail entra.</small></form></div>`;
  $('#f').onsubmit = e => { e.preventDefault(); S.email = $('#em').value.trim(); salvar(); app(); };
}

function totalSlides(){ return C.capitulos.reduce((a, c) => a + c.slides.length + 1, 0); }
function pct(){ const n = Object.keys(S.feitos).length; return Math.round(n / totalSlides() * 100); }

function app(){
  document.body.innerHTML = `<header class="top"><div class="lg">🐶</div><div><b>${C.nome}</b><small>${S.email}</small></div>
    <div class="pts">⭐ <b id="pts">${S.pts}</b> <span>pontos</span></div><button class="out" id="out">sair</button></header>
    <nav class="tabs">${[['aulas','📚 Aulas'],['videos','▶️ Vídeos recomendados'],['pdf','📄 Material em PDF'],['cert','🏅 Certificado']].map(t=>`<button class="tab ${S.aba===t[0]?'on':''}" data-a="${t[0]}">${t[1]}</button>`).join('')}</nav>
    <main class="wrap" id="main"></main>`;
  $('#out').onclick = () => { S.email = ''; salvar(); login(); };
  document.querySelectorAll('.tab').forEach(b => b.onclick = () => { S.aba = b.dataset.a; salvar(); app(); });
  ({ aulas, videos, pdf, cert })[S.aba]();
}

function progBar(){ return `<div class="prog"><b>Seu progresso</b><div class="bar"><i id="pb" style="width:0"></i></div><b id="pp">${pct()}%</b></div>`; }
function animaBar(){ requestAnimationFrame(() => setTimeout(() => { const b = $('#pb'); if (b) b.style.width = pct() + '%'; }, 60)); }

function aulas(){
  $('#main').innerHTML = progBar() + `<div class="grid"><aside class="mods">${C.capitulos.map((c, i) => {
    const done = c.slides.every((_, j) => S.feitos[c.id + j]);
    return `<button class="mod ${i===S.cap?'on':''} ${done?'done':''}" data-i="${i}"><span class="ic">${done?'✅':c.icone}</span><span><b>${i+1}. ${c.titulo}</b><small>${c.dias} · ${c.slides.length} telas</small></span></button>`; }).join('')}</aside>
    <section class="stage" id="stage"></section></div>`;
  document.querySelectorAll('.mod').forEach(b => b.onclick = () => { S.cap = +b.dataset.i; S.slide = 0; salvar(); aulas(); });
  animaBar(); slide();
}

function slide(){
  const c = C.capitulos[S.cap]; const n = c.slides.length; const i = S.slide;
  const sl = i < n ? c.slides[i] : { t: 'medalha' };
  $('#stage').innerHTML = `<div class="shead"><span>${c.icone}</span><b>${c.titulo}</b><small>${c.dias}</small></div>
    <div class="dots">${Array.from({length: n + 1}, (_, k) => `<i class="${k<=i?'on':''}"></i>`).join('')}</div>
    <div class="slide ${sl.t==='regra'?'regra':''} ${sl.t==='medalha'?'medal':''}" id="sl">${render(sl, c)}</div>
    <div class="nav"><button class="btn ghost" id="prev" ${i===0?'disabled style="opacity:.4"':''}>← Voltar</button><span class="cnt">${Math.min(i+1,n+1)} de ${n+1}</span>
    <button class="btn" id="next">${i>=n ? (S.cap < C.capitulos.length-1 ? 'Próximo capítulo →' : 'Ver certificado →') : 'Avançar →'}</button></div>`;
  $('#prev').onclick = () => { if (S.slide > 0) { S.slide--; salvar(); slide(); } };
  $('#next').onclick = () => {
    if (sl.t === 'quiz' && S.resp[c.id + i] === undefined) { $('#sl').animate([{transform:'translateX(0)'},{transform:'translateX(-8px)'},{transform:'translateX(8px)'},{transform:'translateX(0)'}],{duration:300}); return; }
    S.feitos[c.id + i] = 1;
    if (i < n) { S.slide++; } else if (S.cap < C.capitulos.length - 1) { S.cap++; S.slide = 0; } else { S.aba = 'cert'; salvar(); return app(); }
    salvar(); aulas();
  };
  depois(sl, c, i);
}

function render(s, c){
  if (s.t === 'video') return `<span class="vtag">🎬 Aula em vídeo · 38 s</span><video id="vid" controls playsinline preload="metadata" poster="${C.video1.poster}"><source src="${C.video1.narrado}" type="video/mp4"><source src="${C.video1.mudo}" type="video/mp4"></video>`;
  if (s.t === 'big') return `<div class="kk">${s.k}</div><h2>${s.h}</h2><p class="s">${s.p||''}</p>`;
  if (s.t === 'chart') return `<div class="kk">${s.k}</div><h2>${s.h}</h2><div class="bars">${s.barras.map(b=>`<div><span data-h="${b[1]}" style="background:${b[2]}"></span>${b[0]}</div>`).join('')}</div><div class="note">${s.nota}</div>`;
  if (s.t === 'cards') return `<div class="kk">${s.k}</div><h2>${s.h}</h2><div class="cards">${s.itens.map((it,k)=>`<div style="animation-delay:${.15+k*.18}s"><em>${it[0]}</em>${it[1]}</div>`).join('')}</div>`;
  if (s.t === 'linha') return `<div class="kk">${s.k}</div><h2>${s.h}</h2><div class="linha">${s.itens.map((it,k)=>`<div style="animation-delay:${.15+k*.25}s"><b>${it[0]}</b>${it[1]}</div>`).join('')}</div>`;
  if (s.t === 'regra') return `<div><span class="gold">REGRA DE OURO</span></div><div class="stamp">${s.h}</div>`;
  if (s.t === 'contador') return `<div class="kk">${s.k}</div><h2>${s.h}</h2><div class="counter"><span id="cn">0</span><small>${s.sufixo}</small></div><p class="s">${s.p}</p>`;
  if (s.t === 'escada') return `<div class="kk">${s.k}</div><h2>${s.h}</h2><div class="escada">${s.degraus.map(d=>`<div><span data-h="${d[1]}">${d[1]} ${s.unid}</span>${d[0]}</div>`).join('')}</div>`;
  if (s.t === 'quiz') { const r = S.resp[c.id + S.slide];
    return `<div class="qz"><span class="qtag">🎯 Gincana · vale 10 pontos</span><h2>${s.q}</h2><div class="ops">${s.ops.map((o,k)=>`<button class="op ${r!==undefined?(k===s.ok?'ok':(k===r?'no':'')):''}" data-k="${k}">${o}</button>`).join('')}</div><div class="exp ${r!==undefined?'on':''}">${r===s.ok?'✅ Certo! ':'💡 '}${s.exp}</div></div>`; }
  if (s.t === 'medalha') { const qs = c.slides.map((x,k)=>[x,k]).filter(([x])=>x.t==='quiz'); const ac = qs.filter(([x,k])=>S.resp[c.id+k]===x.ok).length;
    return `<div class="m">🏅</div><div class="kk">Capítulo concluído</div><h2>${c.titulo}</h2><p class="s">Você acertou ${ac} de ${qs.length} na gincana. Medalha liberada!</p>`; }
  return '';
}

function depois(s, c, i){
  if (s.t === 'chart' || s.t === 'escada') setTimeout(() => document.querySelectorAll('[data-h]').forEach(e => { const max = s.t === 'escada' ? Math.max(...s.degraus.map(d=>d[1])) : 100; e.style.height = Math.max(18, e.dataset.h / max * 100) + '%'; }), 120);
  if (s.t === 'contador') { let v = 0; const t = setInterval(() => { v++; const el = $('#cn'); if (!el) return clearInterval(t); el.textContent = v; if (v >= s.n) clearInterval(t); }, 90); }
  if (s.t === 'quiz') document.querySelectorAll('.op').forEach(b => b.onclick = () => {
    if (S.resp[c.id + i] !== undefined) return; const k = +b.dataset.k; S.resp[c.id + i] = k; if (k === s.ok) S.pts += 10; salvar(); slide(); const p = $('#pts'); if (p) p.textContent = S.pts; });
  if (s.t === 'video') { const v = $('#vid'); v.addEventListener('ended', () => { S.feitos[c.id + i] = 1; salvar(); }); }
}

function videos(){
  const todos = C.capitulos.flatMap(c => c.videos.map(v => [...v, c.titulo]));
  $('#main').innerHTML = `<div class="box" style="margin-bottom:16px"><h3>Vídeos recomendados</h3><p>O agente buscou no YouTube vídeos sobre cada assunto do material pra você aprofundar.</p></div>
  <div class="vgrid">${todos.map(v => `<button class="vcard" data-id="${v[0]}"><div class="th" style="background-image:url(https://i.ytimg.com/vi/${v[0]}/hqdefault.jpg)"></div><div class="i"><span class="cap">${v[3]}</span><b>${v[1]}</b><small>${v[2]}</small></div></button>`).join('')}</div>`;
  document.querySelectorAll('.vcard').forEach(b => b.onclick = () => {
    const m = document.createElement('div'); m.className = 'modal';
    m.innerHTML = `<div class="in"><iframe src="https://www.youtube-nocookie.com/embed/${b.dataset.id}?autoplay=1" allow="autoplay; encrypted-media; fullscreen" allowfullscreen></iframe><button class="btn x">Fechar</button></div>`;
    m.onclick = e => { if (e.target === m || e.target.classList.contains('x')) m.remove(); };
    document.body.appendChild(m);
  });
}

function pdf(){
  $('#main').innerHTML = `<div class="pdfv"><div class="box"><h3>📄 O material original</h3><p>O PDF que virou esta área de membros. Baixe pra imprimir e anotar o treino.</p>
    <a class="btn" href="${C.pdf}" download>Baixar o PDF</a> <a class="btn ghost" href="${C.pdf}" target="_blank">Abrir no navegador</a></div>
    <div class="box"><h3>As ${C.paginas.length} páginas</h3><p>Toque pra ampliar.</p><div class="pages">${C.paginas.map(p=>`<img src="${p}" alt="">`).join('')}</div></div></div>`;
  document.querySelectorAll('.pages img').forEach(im => im.onclick = () => {
    const m = document.createElement('div'); m.className = 'modal';
    m.innerHTML = `<div class="in" style="max-width:520px"><img src="${im.src}" style="width:100%;border-radius:12px;background:#fff"><button class="btn x">Fechar</button></div>`;
    m.onclick = e => { if (e.target === m || e.target.classList.contains('x')) m.remove(); }; document.body.appendChild(m);
  });
}

function cert(){
  const ok = pct() >= 100;
  $('#main').innerHTML = `<div class="cert"><div style="font-size:60px">🏅</div><div class="kk">Certificado de conclusão</div><h2>${C.nome}</h2>
    ${ok ? `<p>Concluído por <b>${S.email}</b> com <b>${S.pts} pontos</b> na gincana.</p>` : `<p class="lock">🔒 Termine as aulas pra liberar o seu certificado (${pct()}% concluído).</p><br><button class="btn" id="vol">Continuar as aulas →</button>`}</div>`;
  const v = $('#vol'); if (v) v.onclick = () => { S.aba = 'aulas'; salvar(); app(); };
}

S.email ? app() : login();
})();
