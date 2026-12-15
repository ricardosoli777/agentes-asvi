(function(){
const C = window.CURSO; const $ = s => document.querySelector(s); const sleep = ms => new Promise(r => setTimeout(r, ms));
const agentes = [['amazon','📚','Amazon → Low Ticket'],['dores','💬','Dores do YouTube'],['reclama','📣','Reclame Aqui'],['etsy','🧾','Etsy Digital'],['app','📱','Apps → Low Ticket'],['nutra','🧪','Nutra → Infoproduto'],['modela','🧬','Modelador'],['pdf','📄','PDF → Área de membros']];
const nTelas = C.capitulos.reduce((a, c) => a + c.slides.length, 0);
const nQuiz = C.capitulos.reduce((a, c) => a + c.slides.filter(s => s.t === 'quiz').length, 0);
const nVid = C.capitulos.reduce((a, c) => a + c.videos.length, 0);
const ARQ = 'protocolo-sozinho-e-tranquilo.pdf';

document.body.innerHTML = `<div class="app"><aside class="side"><div class="brand"><div class="logo">A</div><div><b>AGENTES ASVI</b><small>OFERTAS COM IA</small></div></div>
${agentes.map(a => `<a class="nav ${a[0]==='pdf'?'on':''}" href="../${a[0]}/">${a[1]} ${a[2]}</a>`).join('')}
<div class="foot"><b>Rodando no seu computador</b><br>O agente roda no Claude da sua máquina e você acompanha tudo por este painel.<br><br>Voz: <b>MiniMax</b> · Animação: <b>HyperFrames</b></div></aside>
<main class="main bg-grid"><header class="hero"><div class="ticon" style="font-size:40px">📄</div><div class="htxt"><div class="kick">AGENTE · PDF → ÁREA DE MEMBROS <small>voz MiniMax + animação HyperFrames</small></div>
<h1>Transformador de <span>PDF em área de membros</span></h1><p class="sub">Qualquer PDF vira um curso com login, aulas curtas animadas, gráficos, gincana com pontos, vídeos do YouTube e certificado.</p></div><span class="pill"><i></i>Conectado</span></header>
<section class="card" style="margin-bottom:18px"><div class="lbl">▶ Veja como funciona · animação HyperFrames (20 s)</div>
<div class="demo2"><video src="media/como-funciona.mp4" poster="media/como-funciona.jpg" controls playsinline muted loop autoplay></video>
<div class="links"><b>O resultado, pronto pra abrir:</b>
<a class="btn" href="membros/" target="_blank">🔐 Área de membros →</a>
<a class="btn ghost" href="aula/" target="_blank">🎬 Aula 1 animada e narrada →</a>
<a class="btn ghost" href="membros/${C.pdf}" target="_blank">📄 PDF original →</a>
<a class="btn ghost" href="media/como-funciona.mp4" download>⬇️ Baixar a animação</a></div></div></section>
<div class="steps">${['Upload','Leitura','Capítulos','Animações','Gincana','Entrega'].map((s,i)=>`<span class="st" id="st${i}">${i+1}. ${s}</span>`).join('')}</div>
<section class="card" id="s0"><div class="lbl">1. Envie o PDF</div>
<div class="up" id="up"><div class="pdfic">${[16,26,36,46,56].map(t=>`<i style="top:${t}px"></i>`).join('')}</div><h3>Arraste o seu PDF aqui</h3><p>E-book, apostila, guia, manual. O agente lê página por página.</p>
<button class="btn" id="go">📤 Fazer upload do PDF</button><input type="file" id="fi" accept="application/pdf" hidden>
<div><span class="file">📎 Exemplo: <b>${ARQ}</b> <small>· ${C.paginas.length} páginas</small></span></div><div class="upbar" id="ub" style="display:none"><i></i></div></div></section>
<div id="flow"></div></main></div>`;

const st = (i, k) => { const e = $('#st' + i); if (e) e.className = 'st ' + k; };
st(0, 'on');
const up = $('#up');
['dragover','dragenter'].forEach(ev => up.addEventListener(ev, e => { e.preventDefault(); up.classList.add('drag'); }));
['dragleave','drop'].forEach(ev => up.addEventListener(ev, e => { e.preventDefault(); up.classList.remove('drag'); if (ev === 'drop') rodar(); }));
$('#go').onclick = () => rodar();

let rodando = false;
async function rodar(){
  if (rodando) return; rodando = true; $('#go').disabled = true; $('#go').textContent = 'Enviando…';
  const ub = $('#ub'); ub.style.display = 'block';
  for (let p = 0; p <= 100; p += 4) { ub.firstChild.style.width = p + '%'; await sleep(22); }
  $('#go').textContent = '✓ PDF recebido'; st(0, 'ok'); st(1, 'on');
  const flow = $('#flow');
  flow.innerHTML = `<section class="card sec" style="margin-top:18px;padding:0;overflow:hidden"><div class="bw" style="border:0;box-shadow:none;border-radius:0">
    <div class="bbar"><i></i><i></i><i></i><span class="url" style="flex:1;margin-left:8px;font-size:12px;color:var(--mut);font-family:'JetBrains Mono',monospace">claude · lendo ${ARQ}<span class="caret"></span></span><span class="live">● agente trabalhando</span></div>
    <div class="palco"><div class="esq" id="esq"><div class="fase" id="fase"><i></i>Lendo o PDF</div><div class="cont"><span>página <b id="pgn">0</b> de ${C.paginas.length}</span><span id="ext">0 blocos extraídos</span></div></div><div class="dir" id="code"></div></div></div></section>`;
  flow.firstElementChild.scrollIntoView({ behavior: 'smooth', block: 'start' });
  const esq = $('#esq'), code = $('#code');
  const linha = (h) => { const d = document.createElement('div'); d.className = 'cl'; d.innerHTML = h; code.appendChild(d); while (code.children.length > 22) code.firstChild.remove(); };
  const titulos = ['Capa · Protocolo Sozinho e Tranquilo', 'Antes de começar · os 14 dias', ...C.capitulos.map(c => 'Capítulo · ' + c.titulo), 'Fechamento'];
  let blocos = 0;
  // Fase A: páginas entram, laser escaneia, texto vira código
  for (let i = 0; i < C.paginas.length; i++) {
    const f = document.createElement('div'); f.className = 'folha';
    f.innerHTML = `<img src="membros/${C.paginas[i]}" alt=""><div class="scan"></div>`;
    f.style.transform = `translate(${-260}px, ${30 + i*2}px) rotate(-12deg)`; f.style.opacity = '0';
    esq.appendChild(f); await sleep(30);
    f.style.opacity = '1'; f.style.transform = `translate(0,0) rotate(${(i%2?2:-2)}deg)`;
    $('#pgn').textContent = i + 1;
    linha(`<span class="c">// página ${i+1}: ${titulos[i] || ''}</span>`);
    await sleep(700);
    // pixels saindo da folha pro código
    for (let k = 0; k < 10; k++) { const p = document.createElement('div'); p.className = 'pix'; p.style.left = (45 + Math.random()*10) + '%'; p.style.top = (30 + Math.random()*40) + '%'; esq.appendChild(p);
      requestAnimationFrame(() => { p.style.transform = `translate(${180 + Math.random()*80}px, ${-60 + Math.random()*120}px) scale(.4)`; p.style.opacity = '0'; }); setTimeout(() => p.remove(), 1000); }
    const cap = i >= 2 && i <= 6 ? C.capitulos[i-2] : null;
    if (cap) {
      linha(`<span class="k">const</span> <span class="f">${cap.id}</span> = <span class="f">capitulo</span>(<span class="s">"${cap.titulo}"</span>, <span class="s">"${cap.dias}"</span>)`);
      cap.slides.slice(0, 3).forEach(s => linha(`  .<span class="f">${s.t === 'quiz' ? 'gincana' : s.t === 'video' ? 'video' : 'tela'}</span>(<span class="s">"${(s.h || s.q || 'aula em vídeo').replace(/<[^>]+>/g,'').slice(0,34)}…"</span>)`));
      blocos += cap.slides.length;
    } else { linha(`<span class="k">extrair</span>(<span class="t">texto</span>, <span class="t">títulos</span>, <span class="t">listas</span>) <span class="c">✓</span>`); blocos += 1; }
    $('#ext').textContent = blocos + ' blocos extraídos';
    f.querySelector('.scan').remove();
    if (i > 0) { const prev = esq.querySelectorAll('.folha')[i-1]; prev.style.transform = `translate(${-6*(C.paginas.length-i)}px, ${-4*(C.paginas.length-i)}px) rotate(-4deg) scale(.96)`; prev.style.opacity = '.55'; }
    await sleep(380);
  }
  st(1, 'ok'); st(2, 'on'); $('#fase').innerHTML = '<i></i>Transformando em código';
  const extra = [
    `<span class="k">import</span> { <span class="f">auth</span> } <span class="k">from</span> <span class="s">"./login-por-email"</span>`,
    `<span class="f">auth</span>.<span class="f">login</span>({ <span class="t">email</span>: <span class="k">true</span>, <span class="t">senha</span>: <span class="k">false</span> })`,
    `<span class="f">grafico</span>(<span class="s">"barras"</span>, ${C.capitulos[0].id}) <span class="c">// animado</span>`,
    `<span class="f">grafico</span>(<span class="s">"escada"</span>, [2, 5, 15], <span class="s">"min"</span>)`,
    `<span class="f">voz</span>.<span class="f">minimax</span>(<span class="s">"Portuguese_ConfidentWoman"</span>)`,
    `<span class="f">hyperframes</span>.<span class="f">render</span>(<span class="s">"aula1.html"</span>) <span class="c">// 1920x1080</span>`,
    `<span class="f">youtube</span>.<span class="f">buscar</span>(<span class="s">"ansiedade de separação cachorro"</span>)`,
    `<span class="f">certificado</span>({ <span class="t">pontos</span>: <span class="k">true</span> })`,
    `<span class="f">deploy</span>(<span class="s">"/membros"</span>) <span class="c">✓ status 200</span>`];
  for (const l of extra) { linha(l); await sleep(380); }
  esq.querySelectorAll('.folha').forEach((f, i) => { f.style.transform = `translate(${(i-3.5)*36}px, 0) rotate(${(i-3.5)*4}deg) scale(.7)`; f.style.opacity = '1'; });
  await sleep(700);
  // Fase C: checklist da produção
  st(2, 'ok'); st(3, 'on');
  const itens = [
    ['📚', `${C.capitulos.length} capítulos curtos`, 'um por fase do PDF'],
    ['✨', `${nTelas} telas de resumo animado`, 'cards, linha do tempo, contador'],
    ['📊', '2 gráficos animados', 'barras e escada de progressão'],
    ['🎬', 'Aula 1 em vídeo', 'HyperFrames + voz MiniMax'],
    ['🎯', `${nQuiz} perguntas de gincana`, 'com pontos e explicação'],
    ['▶️', `${nVid} vídeos do YouTube indicados`, 'buscados por assunto'],
    ['🔐', 'Login por e-mail', 'área de membros com progresso'],
    ['🏅', 'Medalhas e certificado', 'liberado ao concluir']];
  const sec = document.createElement('section'); sec.className = 'card sec'; sec.style.marginTop = '18px';
  sec.innerHTML = `<div class="lbl">3. Produzindo a área de membros</div><div class="blist">${itens.map((it,k)=>`<div class="bitem" id="bi${k}"><i></i><span>${it[0]} <b>${it[1]}</b><small>${it[2]}</small></span></div>`).join('')}</div>`;
  flow.appendChild(sec); sec.scrollIntoView({ behavior: 'smooth', block: 'center' });
  for (let k = 0; k < itens.length; k++) {
    const b = $('#bi' + k); b.className = 'bitem run'; if (k === 3) st(3, 'ok'), st(4, 'on');
    await sleep(k === 3 ? 1500 : 800); b.className = 'bitem ok'; b.querySelector('i').textContent = '✓';
  }
  st(4, 'ok'); st(5, 'on');
  // Fase D: resultado
  const r = document.createElement('section'); r.className = 'card sec'; r.style.marginTop = '18px';
  r.innerHTML = `<div class="lbl">4. Pronto: a área de membros que saiu do PDF</div><div class="res">
    <div class="mock"><div class="bbar"><i></i><i></i><i></i><span class="u">agentes-asvi.vercel.app/pdf/membros/</span></div><div class="vp"><iframe src="membros/" title="Área de membros"></iframe></div></div>
    <div class="feat">${[['🔐','Login por e-mail','qualquer e-mail entra na demonstração'],['➡️','Botão de avançar','uma tela curta por vez'],['🎬','Aula animada com voz','HyperFrames + MiniMax'],['🎯','Gincana com pontos','medalha a cada capítulo'],['▶️','Vídeos do YouTube','indicados por assunto'],['📄','O PDF original','pra baixar e imprimir']].map((f,k)=>`<div style="animation-delay:${k*.12}s"><em>${f[0]}</em><span><b>${f[1]}</b><small>${f[2]}</small></span></div>`).join('')}
    <a class="btn" href="membros/" target="_blank" style="justify-content:center">Abrir área de membros →</a><a class="btn ghost" href="membros/${C.pdf}" target="_blank" style="justify-content:center">Ver o PDF original</a></div></div>`;
  flow.appendChild(r); await sleep(200); r.scrollIntoView({ behavior: 'smooth', block: 'start' });
  st(5, 'ok'); $('#fase').innerHTML = '<i></i>Concluído';
}
})();
