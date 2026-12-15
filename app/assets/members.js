/* Área de membros PREMIUM compartilhada — formato validado (vídeo IA animado + HyperFrames + progresso + certificado).
   Monta um "curso" a partir do window.MEMB de cada agente e dos vídeos do MEDIA. Tematiza na cor do agente. */
(function(){
  const A = window.MEMB;
  const doc = document;
  if(!A){ doc.body.innerHTML='<p style="padding:24px;font-family:system-ui">Sem dados da área de membros.</p>'; return; }
  const MED = (window.MEDIA||{})[A.id] || {vids:[],imgs:[],banner:''};
  const vids = (MED.vids||[]).filter(Boolean);
  const imgs = (MED.imgs||[]).filter(Boolean);
  const poster = MED.banner || imgs[0] || '';
  const lang = ((window.PAGE&&window.PAGE.lang)||'pt').slice(0,2);
  const cor = A.cor || '#2f9e6b';

  /* ---- tema ---- */
  function hx(c){c=c.replace('#','');if(c.length===3)c=c.split('').map(x=>x+x).join('');return [parseInt(c.slice(0,2),16),parseInt(c.slice(2,4),16),parseInt(c.slice(4,6),16)];}
  function toHx(r){return '#'+r.map(v=>Math.max(0,Math.min(255,Math.round(v))).toString(16).padStart(2,'0')).join('');}
  function mix(c,p,w){const a=hx(c);return toHx(a.map(v=>v*p+w*(1-p)));}
  const root=doc.documentElement.style;
  root.setProperty('--g',cor);
  root.setProperty('--g2',mix(cor,.62,0));      // escuro
  root.setProperty('--gl',mix(cor,.18,255));     // claro
  root.setProperty('--g3',mix(cor,.55,255));     // médio

  /* premium css */
  const lk=doc.createElement('link');lk.rel='stylesheet';lk.href=(location.pathname.indexOf('/out/')===0?'/assets/':'../../assets/')+'membros-premium.css';doc.head.appendChild(lk);

  /* ---- i18n ---- */
  const I={
    pt:{aulas:'📚 Aulas',cert:'🏅 Certificado',entrar:'Entrar na área de membros',useEmail:(A.t&&A.t.loginSub)||'Use o e-mail da compra',demo:(A.t&&A.t.loginNota)||'Demonstração: qualquer e-mail entra.',prog:(A.t&&A.t.prog)||'Seu progresso',sair:(A.t&&A.t.sair)||'sair',voltar:'← Voltar',avancar:'Avançar →',prox:'Próximo capítulo →',verCert:'Ver certificado →',de:'de',passo:'Passo a passo',regra:'REGRA DE OURO',aulaVideo:'🎬 Aula em vídeo · IA',capConcl:'Aula concluída',medalMsg:'Mandou bem! Siga pra próxima.',area:(A.t&&A.t.area||'Área de membros').toUpperCase(),sub:'capítulos animados · aula em vídeo · progresso · certificado',certTit:'Certificado de conclusão',certBy:'Concluído por',certLock:'Termine as aulas pra liberar o seu certificado',cont:'Continuar as aulas →',unid:(A.t&&A.t.unid)||'Dia'},
    en:{aulas:'📚 Lessons',cert:'🏅 Certificate',entrar:'Log in to the members area',useEmail:(A.t&&A.t.loginSub)||'Use the email from your purchase',demo:(A.t&&A.t.loginNota)||'Demo: any email works.',prog:(A.t&&A.t.prog)||'Your progress',sair:(A.t&&A.t.sair)||'log out',voltar:'← Back',avancar:'Next →',prox:'Next chapter →',verCert:'See certificate →',de:'of',passo:'Step by step',regra:'GOLDEN RULE',aulaVideo:'🎬 Video lesson · AI',capConcl:'Lesson complete',medalMsg:'Nice work! On to the next one.',area:(A.t&&A.t.area||'Members area').toUpperCase(),sub:'animated chapters · video lesson · progress · certificate',certTit:'Certificate of completion',certBy:'Completed by',certLock:'Finish the lessons to unlock your certificate',cont:'Continue the lessons →',unid:(A.t&&A.t.unid)||'Day'},
    es:{aulas:'📚 Clases',cert:'🏅 Certificado',entrar:'Entra al área de miembros',useEmail:(A.t&&A.t.loginSub)||'Usa el correo de la compra',demo:(A.t&&A.t.loginNota)||'Demostración: cualquier correo entra.',prog:(A.t&&A.t.prog)||'Tu progreso',sair:(A.t&&A.t.sair)||'salir',voltar:'← Volver',avancar:'Avanzar →',prox:'Próximo capítulo →',verCert:'Ver certificado →',de:'de',passo:'Paso a paso',regra:'REGLA DE ORO',aulaVideo:'🎬 Clase en vídeo · IA',capConcl:'Clase completada',medalMsg:'¡Bien hecho! Sigue con la próxima.',area:(A.t&&A.t.area||'Área de miembros').toUpperCase(),sub:'capítulos animados · clase en vídeo · progreso · certificado',certTit:'Certificado de finalización',certBy:'Completado por',certLock:'Termina las clases para desbloquear tu certificado',cont:'Continuar las clases →',unid:(A.t&&A.t.unid)||'Día'}
  };
  const L = I[lang]||I.pt;

  const esc = s => String(s==null?'':s).replace(/[&<>"]/g,m=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[m]));

  /* ---- monta o curso a partir dos dias ---- */
  const dias = A.dias||[];
  const caps = dias.map((d,di)=>{
    const sl=[];
    const v = vids.length ? vids[di%vids.length] : '';
    if(v) sl.push({t:'video', vid:v, poster});
    sl.push({t:'big', k:L.unid+' '+(di+1), h:esc(d.t)});
    if(d.s&&d.s.length) sl.push({t:'linha', k:L.passo, itens:d.s.map((s,si)=>[String(si+1),esc(s)])});
    if(d.tip) sl.push({t:'regra', h:esc(d.tip)});
    return {id:'c'+di, icone:A.icon||'📘', titulo:d.t, dias:L.unid+' '+(di+1), slides:sl};
  });

  const C = {key:'memb_'+A.id+'_v1', nome:A.nome, icon:A.icon||'🎓', hero:imgs[0]||poster||'', capitulos:caps};

  /* ================= engine (baseada no formato validado do PDF) ================= */
  const $ = s => doc.querySelector(s);
  const K = C.key;
  let S = { email:'', feitos:{}, cap:0, slide:0, aba:'aulas' };
  try{ Object.assign(S, JSON.parse(localStorage.getItem(K)||'{}')); }catch(e){}
  try{ S.email = sessionStorage.getItem(K+'_u')||''; }catch(e){ S.email=''; }
  const salvar = () => { try{ const {email,...r}=S; localStorage.setItem(K,JSON.stringify(r)); sessionStorage.setItem(K+'_u',S.email||''); }catch(e){} };

  function login(){
    const hero = C.hero ? `<img src="${C.hero}" alt="">` : `<div style="width:100%;max-width:520px;aspect-ratio:4/3;border-radius:22px;background:linear-gradient(135deg,var(--g),var(--g2))"></div>`;
    doc.body.innerHTML = `<div class="login"><div class="lhero">${hero}<div><span>${esc(L.area)}</span><h2>${esc(C.nome)}</h2><p>${C.capitulos.length} ${esc(L.sub)}</p></div></div>
      <form class="lbox" id="f"><div class="logo">${C.icon}</div><h1>${esc(L.entrar)}</h1><p>${esc(L.useEmail)}</p>
      <input type="email" id="em" placeholder="${(A.t&&A.t.email)||'seu@email.com'}" required autocomplete="email">
      <button class="btn w">${(A.t&&A.t.entrar)||'Entrar'} →</button><small>${esc(L.demo)}</small></form></div>`;
    $('#f').onsubmit = e => { e.preventDefault(); S.email=$('#em').value.trim(); salvar(); app(); };
  }

  function totalSlides(){ return C.capitulos.reduce((a,c)=>a+c.slides.length+1,0); }
  function pct(){ return Math.round(Object.keys(S.feitos).length/totalSlides()*100); }

  function app(){
    doc.body.innerHTML = `<header class="top"><div class="lg">${C.icon}</div><div><b>${esc(C.nome)}</b><small>${esc(S.email)}</small></div>
      <button class="out" id="out">${esc(L.sair)}</button></header>
      <nav class="tabs">${[['aulas',L.aulas],['cert',L.cert]].map(t=>`<button class="tab ${S.aba===t[0]?'on':''}" data-a="${t[0]}">${t[1]}</button>`).join('')}</nav>
      <main class="wrap" id="main"></main>`;
    $('#out').onclick = () => { S.email=''; salvar(); login(); };
    doc.querySelectorAll('.tab').forEach(b=>b.onclick=()=>{ S.aba=b.dataset.a; salvar(); app(); });
    ({aulas,cert})[S.aba] ? ({aulas,cert})[S.aba]() : aulas();
  }

  function progBar(){ return `<div class="prog"><b>${esc(L.prog)}</b><div class="bar"><i id="pb" style="width:0"></i></div><b id="pp">${pct()}%</b></div>`; }
  function animaBar(){ requestAnimationFrame(()=>setTimeout(()=>{ const b=$('#pb'); if(b) b.style.width=pct()+'%'; },60)); }

  function aulas(){
    $('#main').innerHTML = progBar() + `<div class="grid"><aside class="mods">${C.capitulos.map((c,i)=>{
      const done = c.slides.every((_,j)=>S.feitos[c.id+j]);
      return `<button class="mod ${i===S.cap?'on':''} ${done?'done':''}" data-i="${i}"><span class="ic">${done?'✅':c.icone}</span><span><b>${i+1}. ${esc(c.titulo)}</b><small>${esc(c.dias)} · ${c.slides.length} ${lang==='en'?'screens':lang==='es'?'pantallas':'telas'}</small></span></button>`; }).join('')}</aside>
      <section class="stage" id="stage"></section></div>`;
    doc.querySelectorAll('.mod').forEach(b=>b.onclick=()=>{ S.cap=+b.dataset.i; S.slide=0; salvar(); aulas(); });
    animaBar(); slide();
  }

  function slide(){
    const c = C.capitulos[S.cap]; const n = c.slides.length; const i = S.slide;
    const sl = i<n ? c.slides[i] : {t:'medalha'};
    $('#stage').innerHTML = `<div class="shead"><span>${c.icone}</span><b>${esc(c.titulo)}</b><small>${esc(c.dias)}</small></div>
      <div class="dots">${Array.from({length:n+1},(_,k)=>`<i class="${k<=i?'on':''}"></i>`).join('')}</div>
      <div class="slide ${sl.t==='regra'?'regra':''} ${sl.t==='medalha'?'medal':''}" id="sl">${render(sl,c)}</div>
      <div class="nav"><button class="btn ghost" id="prev" ${i===0?'disabled style="opacity:.4"':''}>${esc(L.voltar)}</button><span class="cnt">${Math.min(i+1,n+1)} ${esc(L.de)} ${n+1}</span>
      <button class="btn" id="next">${i>=n ? (S.cap<C.capitulos.length-1?L.prox:L.verCert) : L.avancar}</button></div>`;
    $('#prev').onclick = () => { if(S.slide>0){ S.slide--; salvar(); slide(); } };
    $('#next').onclick = () => {
      S.feitos[c.id+i]=1;
      if(i<n){ S.slide++; } else if(S.cap<C.capitulos.length-1){ S.cap++; S.slide=0; } else { S.aba='cert'; salvar(); return app(); }
      salvar(); aulas();
    };
    depois(sl,c,i);
  }

  function render(s,c){
    if(s.t==='video') return `<span class="vtag">${esc(L.aulaVideo)}</span><video controls playsinline preload="metadata" ${s.poster?`poster="${s.poster}"`:''}><source src="${s.vid}" type="video/mp4"></video>`;
    if(s.t==='big') return `${s.k?`<div class="kk">${esc(s.k)}</div>`:''}${s.h?`<h2>${s.h}</h2>`:''}${s.p?`<p class="s">${esc(s.p)}</p>`:''}`;
    if(s.t==='linha') return `${s.k?`<div class="kk">${esc(s.k)}</div>`:''}${s.h?`<h2>${s.h}</h2>`:''}<div class="linha">${s.itens.map((it,k)=>`<div style="animation-delay:${.15+k*.22}s"><b>${esc(it[0])}</b>${it[1]}</div>`).join('')}</div>`;
    if(s.t==='regra') return `<div><span class="gold">${esc(L.regra)}</span></div><div style="font-size:clamp(19px,2.6vw,27px);font-weight:800;line-height:1.3;max-width:640px;margin:6px auto 0">${s.h}</div>`;
    if(s.t==='medalha') return `<div class="m">🏅</div><div class="kk">${esc(L.capConcl)}</div><h2>${esc(c.titulo)}</h2><p class="s">${esc(L.medalMsg)}</p>`;
    return '';
  }

  function depois(s,c,i){ if(s.t==='video'){ const v=$('#sl video'); if(v) v.addEventListener('ended',()=>{ S.feitos[c.id+i]=1; salvar(); }); } }

  function cert(){
    const ok = pct()>=100;
    $('#main').innerHTML = `<div class="cert"><div style="font-size:60px">🏅</div><div class="kk">${esc(L.certTit)}</div><h2>${esc(C.nome)}</h2>
      ${ok ? `<p>${esc(L.certBy)} <b>${esc(S.email)}</b>.</p>` : `<p class="lock">🔒 ${esc(L.certLock)} (${pct()}%).</p><br><button class="btn" id="vol">${esc(L.cont)}</button>`}</div>`;
    const v=$('#vol'); if(v) v.onclick=()=>{ S.aba='aulas'; salvar(); app(); };
  }

  S.email ? app() : login();
})();
