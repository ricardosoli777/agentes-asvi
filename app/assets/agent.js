(function(){
const A=window.AGENT;(function(){const B=(window.BUMPS||{})[A.id];if(B&&A.build&&!A.build.some(x=>/order bump/i.test(x)))A.build.splice(Math.max(0,A.build.length-1),0,'Criando '+B.itens.length+' order bumps: título, promessa, preço, capa e conteúdo (já dentro do entregável)')})(); const $=s=>document.querySelector(s); const sleep=ms=>new Promise(r=>setTimeout(r,ms/1.5));
const esc=s=>String(s).replace(/[&<>]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[c]));
const TH={
amazon:{d:['amazon.com'],w:['GET /gp/bestsellers/books/4736','rank:#2 reviews:49832','parse(title,author,rating)','cluster(theme)','overthinking ↑','offer.build()','ASIN','stars:4.6'],i:'📚',c:'#ff9f1c',k:'Amazon Best Sellers',h:'Minerador de <span>best-sellers</span> da Amazon',s:'Livro mais vendido vira low ticket pronto pra gringa.',bg:'bg-grid',ok:['self','autoajuda','help','overthinking','ansiedade','desenvolvimento pessoal'],ph:'ex.: autoajuda, overthinking…'},
dores:{d:['youtube.com'],w:['search("cachorro ansioso")','commentThreads.list','likes:3689','classify(desejo|dor|objecao)','persona.update()','"basta eu sair…"','sentiment:-0.82','offer.build()'],i:'💬',c:'#ff4d5e',k:'YouTube · comentários',h:'Minerador de <span>dores</span> do YouTube',s:'Comentários reais viram oferta validada.',bg:'bg-dots',ok:['cachorro','cão','cao','cães','pet','dog','adestra'],ph:'ex.: cachorro, adestramento…'},
reclama:{d:['reclameaqui.com.br'],w:['GET /segmentos/cursos-de-idiomas','sort(reclamacoes)','duolingo:1006','fluency:911','extract(mecanismo,promessa)','"cobrança após teste"','gap.found()','offer.build()'],i:'📣',c:'#2ed573',k:'Reclame Aqui',h:'Minerador de <span>ofertas mais escaladas</span> no Reclame Aqui',s:'Quem mais recebe reclamação é quem mais vende.',bg:'bg-rays',ok:['idioma','inglês','ingles','english','curso de língua','curso de lingua'],ph:'ex.: cursos de inglês…'},
etsy:{d:['etsy.com'],w:['GET /search?q=budget+planner','badge:"Mais vendido"','price:BRL 13.30','tag:ADHD','pattern.detect()','pdf.render(8)','listing.copy()','offer.build()'],i:'🧾',c:'#ff7a45',k:'Etsy · produtos digitais',h:'Minerador de <span>produtos digitais</span> da Etsy',s:'O mais vendido vira arquivo pronto pra vender.',bg:'bg-paper',ok:['budget','orçamento','orcamento','planner','planilha','finan'],ph:'ex.: planner, planilha…'},
app:{d:['apple.com','play.google.com'],w:['charts/health-fitness','top_free[25]','RISE #5','cross(appstore,play)','theme:sleep','promise.extract()','pricing:one-time','offer.build()'],i:'📱',c:'#4c8dff',k:'App Store + Google Play',h:'Minerador de <span>apps mais escalados</span>',s:'O app que mais cresce vira low ticket de pagamento único.',bg:'bg-grid',ok:['saúde','saude','bem-estar','bem estar','sono','health','fitness','sleep'],ph:'ex.: saúde, sono…'},
nutra:{d:['facebook.com','mineraroi.com.br'],w:['swipe.list(tipo=nutra,sort=ads)','gelagen:35000 ads','vsl.read()','mecanismo:"gelatina rosa"','nutra→info()','quiz.build(7)','page.render()','offer.build()'],i:'🧪',c:'#ff5fa2',k:'Biblioteca da Meta + Minera ROI',h:'Transformador de <span>nutra em infoproduto</span>',s:'O suplemento que mais escala vira quiz, página e entregável.',bg:'bg-dots',ok:['nutra','suplemento','colágeno','colageno','gelatina','pele','rejuvenescimento','beleza','skincare','antienvelhecimento'],ph:'ex.: rejuvenescimento, colágeno…'},
modela:{d:['hubgen.app'],w:['mcp.hubgen.connect()','swipe.offer(380 ads)','page.read()','creatives.watch(3)','lang[es,en,fr,de,it]','culture.adapt()','hubgen.gerar_imagem(x5)','hubgen.video(x5)'],i:'🧬',c:'#ffd21f',k:'Fábrica de Ofertas · Hubgen',h:'Modelador de <span>ofertas escaladas</span>',s:'Cole o link. Em 60 segundos, a oferta modelada.',bg:'bg-rays',ok:null,ph:''}};
const T=TH[A.id]; document.documentElement.style.setProperty('--acc',T.c); document.documentElement.style.setProperty('--accs',T.c+'22');
function fx(){const c=document.createElement('canvas');c.id='fx';document.body.appendChild(c);const x=c.getContext('2d');let W,H,cols,ys;const fs=14;function rs(){W=c.width=innerWidth*0.5;H=c.height=innerHeight;cols=Math.floor(W/170);ys=[...Array(cols)].map(()=>Math.random()*H)}rs();addEventListener('resize',rs);
const words=T.w.concat(['0x'+Math.random().toString(16).slice(2,8),'await agent.run()','status:200','{…}','✓ ok']);
(function loop(){x.fillStyle='rgba(11,13,18,0.18)';x.fillRect(0,0,W,H);x.font=fs+'px JetBrains Mono, monospace';for(let i=0;i<cols;i++){const w=words[Math.floor(Math.random()*words.length)];x.fillStyle=Math.random()<.15?'#ffffff':T.c;x.fillText(w,i*170+10,ys[i]);ys[i]+=fs*1.6;if(ys[i]>H&&Math.random()>.9)ys[i]=0}setTimeout(()=>requestAnimationFrame(loop),90)})()}
const agentes=[['amazon','📚','Amazon → Low Ticket'],['dores','💬','Dores do YouTube'],['reclama','📣','Reclame Aqui'],['etsy','🧾','Etsy Digital'],['app','📱','Apps → Low Ticket'],['nutra','🧪','Nutra → Infoproduto'],['modela','🧬','Modelador'],['pdf','📄','PDF → Área de membros']];
const LOGO_LOCAL={'hubgen.app':'../assets/hubgen-icone.png'};
document.body.innerHTML=`<div class="app"><aside class="side"><div class="brand"><div class="logo">A</div><div><b>AGENTES ASVI</b><small>OFERTAS COM IA</small></div></div>
${agentes.map(a=>`<a class="nav ${a[0]===A.id?'on':''}" href="../${a[0]}/">${a[1]} ${a[2]}</a>`).join('')}
<div class="foot"><b>Conectando…</b></div></aside>
<main class="main ${T.bg}"><header class="hero"><div class="ticon ${T.d.length>1?'duo':''} ${T.d.every(x=>LOGO_LOCAL[x])?'tr':''}">${T.d.map(x=>`<img src="${LOGO_LOCAL[x]||'https://www.google.com/s2/favicons?domain='+x+'&sz=128'}" alt="">`).join('<b class="plus">+</b>')}</div><div class="htxt"><div class="kick">AGENTE · ${esc(T.k)} <small>fonte: ${T.d.join(" + ")}</small></div><h1>${T.h}</h1><p class="sub">${T.s}</p></div><span class="pill"><i></i>Conectado</span></header>
<div id="demo" class="demo"></div>
<div class="steps">${['Nicho','Mineração','Análise','Ofertas','Produção','Entrega'].map((s,i)=>`<span class="st" id="st${i}">${i+1}. ${s}</span>`).join('')}</div>
<section id="s0" class="card">${A.refFlags?`<div class="lbl">${A.refLabel}</div><div class="flags" style="margin-bottom:22px">${A.refFlags.map((f,i)=>`<button type="button" class="flag ${i===0?'on':''}" data-v="${esc(f[2]+' · '+f[1])}" data-p="${esc(f[1])}"><img src="https://flagcdn.com/w80/${f[0]}.png" alt=""><b>${esc(f[1])}</b><small>${esc(f[2])}</small></button>`).join('')}</div><input type="hidden" id="ref" value="${esc(A.refFlags[0][2]+' · '+A.refFlags[0][1])}">`:''}<div class="lbl" id="nlbl">${A.nichoLabel}${A.refFlags?' ('+esc(A.refFlags[0][1])+')':''}</div><div class="chips" id="chips">${A.nichos.map((n,i)=>`<div class="chip ${i===0?'on':''}" data-i="${i}">${esc(n)}</div>`).join('')}</div>
${T.ok?`<div class="custom"><span>ou digite o nicho</span><div class="acw"><input class="inp" id="custom" autocomplete="off" placeholder="${esc(T.ph)}"><ul id="sug" class="sug hide"></ul></div></div>`:''}
${A.refLabel&&!A.refFlags?`<div class="lbl" style="margin-top:20px">${A.refLabel}</div><input class="inp" id="ref" value="${esc(A.refValue||'')}" placeholder="${esc(A.refPh||'')}">`:''}
<div class="row" style="margin-top:22px"><button class="btn" id="go">${A.cta||'⛏️ Minerar agora'}</button><span class="sub" style="font-size:13px">${A.ctaNote||''}</span></div></section>
<section id="s1" class="card sec hide"><div class="lbl">Agente trabalhando</div><div class="console" id="con"></div><div class="bar"><div id="pb"></div></div><div class="kpis" id="kp"></div></section>
<section id="s2" class="sec hide"><div class="lbl">${A.resultsTitle}</div><div id="res"></div><div class="src" id="src"></div></section>
<section id="s3" class="sec hide"><div class="lbl">${A.ideasTitle}</div><div id="ideas" class="${A.ideasLayout||'grid3'}"></div><div class="row" style="margin-top:18px"><button class="btn" id="mk">🚀 Montar essa oferta</button><span class="sub" style="font-size:13px" id="pk"></span></div></section>
<section id="s4" class="card sec hide build"><div class="lbl">Produzindo a oferta</div><div id="bl"></div></section>
<section id="s5" class="sec hide"><div class="lbl">Entrega · tudo pronto</div><div id="ent"></div></section>
</main></div>`;
(function(){if(!['amazon','dores','reclama','etsy','app','nutra','modela'].includes(A.id))return;
 const pv=document.createElement('div');pv.className='pv';
 pv.innerHTML=`<div class="pvk"><i></i>Página gerada pelo agente</div><div class="ph" title="Abrir a página"><iframe src="pagina/" loading="lazy" tabindex="-1"></iframe><div class="ov"></div><span class="go">Abrir página ↗</span></div><div class="pvn">exemplo real desta rodada · clique pra abrir</div>`;
 document.body.appendChild(pv);
 pv.querySelector('.ph').onclick=()=>window.open('pagina/','_blank');
 const fr=pv.querySelector('iframe');let hold=false;pv.onmouseenter=()=>hold=true;pv.onmouseleave=()=>hold=false;
 fr.onload=()=>{let w;try{w=fr.contentWindow;w.document.documentElement.style.scrollBehavior='auto'}catch(e){return}
  let y=0,dir=1,pause=1200,last=performance.now();
  const tick=t=>{const dt=t-last;last=t;const max=Math.max(0,w.document.documentElement.scrollHeight-w.innerHeight);
   if(pause>0){pause-=dt}else if(!hold){y+=dir*(dir>0?0.09:1.2)*dt;if(y>=max){y=max;dir=-1;pause=1800}if(y<=0){y=0;dir=1;pause=1500}w.scrollTo(0,y)}
   requestAnimationFrame(tick)};requestAnimationFrame(tick)}})();
document.querySelectorAll('.flag').forEach(b=>b.onclick=()=>{document.querySelectorAll('.flag').forEach(x=>x.classList.remove('on'));b.classList.add('on');$('#ref').value=b.dataset.v;const nl=$('#nlbl');if(nl)nl.textContent=A.nichoLabel+' ('+b.dataset.p+')';const dom=b.dataset.v.split('·')[0].trim();const ks=$('.hero .kick small');if(ks)ks.textContent='fonte: '+dom;const bu=$('.bw .url');if(bu)bu.textContent=dom;});
const norm=v=>v.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
let nicho=0;
const chipsWrap=$('#chips'),cu=$('#custom');
function setCustomChip(val){
 const old=$('#chip-custom');if(old)old.remove();
 document.querySelectorAll('#chips .chip[data-i]').forEach(x=>x.classList.remove('on'));
 const clean=(val||'').trim();
 if(!clean){
  if(cu)cu.style.borderColor='';
  const first=document.querySelector('#chips .chip[data-i="0"]');
  if(first)first.classList.add('on');
  nicho=0;return;
 }
 const nq=norm(clean);
 const matched=[...document.querySelectorAll('#chips .chip[data-i]')].find(x=>norm(x.textContent)===nq);
 if(matched){
  matched.classList.add('on');nicho=+matched.dataset.i;
  if(cu)cu.style.borderColor='var(--acc)';
  return;
 }
 if(chipsWrap){
  const cc=document.createElement('div');cc.className='chip on';cc.id='chip-custom';cc.textContent='✦ '+clean;
  cc.onclick=()=>{if(cu)cu.focus()};
  chipsWrap.appendChild(cc);
 }
 if(cu)cu.style.borderColor='var(--acc)';
 nicho=-1;
}
document.querySelectorAll('#chips .chip[data-i]').forEach(c=>c.onclick=()=>{
 const old=$('#chip-custom');if(old)old.remove();
 document.querySelectorAll('#chips .chip[data-i]').forEach(x=>x.classList.remove('on'));
 c.classList.add('on');nicho=+c.dataset.i;
 if(cu){cu.value='';cu.style.borderColor=''}
});
if(cu){const sg=$('#sug');
 const pick=v=>{cu.value=v;sg.classList.add('hide');setCustomChip(v)};
 cu.oninput=()=>{const q=norm(cu.value.trim());if(!q){setCustomChip('');sg.classList.add('hide');return}
  setCustomChip(cu.value.trim());
  const ws=q.split(/\s+/);const L=(window.NICHOS||[]).map(n=>[n,norm(n)]).filter(([n,k])=>ws.every(w=>k.split(/[\s()\-]+/).some(t=>t.startsWith(w))||k.includes(w)));
  L.sort((a,b)=>(b[1].startsWith(ws[0])?1:0)-(a[1].startsWith(ws[0])?1:0));
  sg.innerHTML=L.slice(0,8).map(([n])=>`<li>${esc(n)}</li>`).join('')||`<li class="none">Usar “${esc(cu.value.trim())}”</li>`;sg.classList.remove('hide');
  sg.querySelectorAll('li').forEach(li=>li.onmousedown=e=>{e.preventDefault();pick(li.classList.contains('none')?cu.value.trim():li.textContent)})};
 cu.onkeydown=e=>{if(e.key==='Enter'){const f=sg.querySelector('li:not(.none)');if(f&&!sg.classList.contains('hide')){e.preventDefault();pick(f.textContent)}else if(cu.value.trim()){e.preventDefault();sg.classList.add('hide');setCustomChip(cu.value.trim())}}};
 cu.onblur=()=>setTimeout(()=>sg.classList.add('hide'),150);}
fx();
const st=(i,c)=>{const e=$('#st'+i); e.className='st '+c};
st(0,'on');
function toast(t){const d=document.createElement('div');d.className='toast';d.textContent=t;document.body.appendChild(d);setTimeout(()=>d.remove(),2600)}
function count(el,to,suf){const n=parseFloat(String(to).replace(/\./g,'').replace(',','.'));if(isNaN(n)){el.textContent=to;return}let t0=performance.now();const f=t=>{const p=Math.min(1,(t-t0)/1400);el.textContent=Math.round(n*p).toLocaleString('pt-BR')+(suf||'');if(p<1)requestAnimationFrame(f)};requestAnimationFrame(f)}
const isLocalHost=/^(localhost|127\.0\.0\.1|\[::1\])$/i.test(location.hostname);
const API_BASE=isLocalHost?'':'http://localhost:8765';
const toApiUrl=u=>(typeof u==='string'&&u.startsWith('/')&&API_BASE)?(API_BASE+u):u;
async function checkLocalWorker(){
 try{const c=new AbortController();const t=setTimeout(()=>c.abort(),3000);const r=await fetch(API_BASE+'/api/health',{signal:c.signal,cache:'no-store'});clearTimeout(t);if(r.ok)return await r.json()}catch(e){}
 return null
}
checkLocalWorker().then(w=>{const p=$('.hero .pill');if(p&&w)p.innerHTML='<i></i>Ao vivo · Worker Local'});
let currentRun=null;
function applyLiveOffer(D){
 if(!D)return;
 if(D.entrega)A.entrega=Object.assign({},A.entrega,D.entrega);
 if(D.imgs)A.entrega.imgs=D.imgs.map(toApiUrl);
 if(D.vids)A.entrega.vids=D.vids.map(toApiUrl);
 if(D.bumps){if(Array.isArray(D.bumps.itens))D.bumps.itens=D.bumps.itens.map(b=>Object.assign({},b,{img:toApiUrl(b.img)}));window.BUMPS=window.BUMPS||{};window.BUMPS[A.id]=D.bumps}
 if('upsell' in D)A.upsell=D.upsell;
 if(D.paginaUrl){A.paginaUrl=toApiUrl(D.paginaUrl);const fr=$('.pv iframe');if(fr)fr.src=A.paginaUrl;const ph=$('.pv .ph');if(ph)ph.onclick=()=>window.open(A.paginaUrl,'_blank')}
 if(D.membrosUrl)A.membrosUrl=toApiUrl(D.membrosUrl);
 if(D.checkoutUrl)A.checkoutUrl=toApiUrl(D.checkoutUrl);
 if(D.bannerUrl)A.entrega.banner=toApiUrl(D.bannerUrl);
}
async function runStaticDemo(){
 const con=$('#con'),pb=$('#pb');
 con.innerHTML='';pb.style.width='0%';$('#kp').innerHTML='';
 st(0,'ok');st(1,'on');$('#go').disabled=true;$('#s1').classList.remove('hide');$('#s1').scrollIntoView({behavior:'smooth'});
 for(let i=0;i<A.log.length;i++){const [t,c,d]=A.log[i];const l=document.createElement('div');l.className='l '+(c||'');l.textContent=t;con.appendChild(l);con.scrollTop=1e9;pb.style.width=Math.round((i+1)/A.log.length*100)+'%';await sleep(d||420)}
 $('#kp').innerHTML=A.kpis.map((k,i)=>`<div class="kpi"><b id="k${i}">0</b><span>${k[0]}</span></div>`).join('');A.kpis.forEach((k,i)=>count($('#k'+i),k[1],k[2]));
 await sleep(900);st(1,'ok');st(2,'on');renderRes();$('#s2').classList.remove('hide');$('#s2').scrollIntoView({behavior:'smooth'});
 await sleep(A.resWait||2600);st(2,'ok');st(3,'on');renderIdeas();$('#s3').classList.remove('hide');
 $('#go').disabled=false;
}
$('#go').onclick=async()=>{
 const worker=await checkLocalWorker();
 const con=$('#con'),pb=$('#pb');
 con.innerHTML='';pb.style.width='0%';$('#kp').innerHTML='';
 ['#s2','#s3','#s4','#s5'].forEach(s=>{const e=$(s);if(e)e.classList.add('hide')});
 [2,3,4,5].forEach(i=>st(i,''));
 const mk=$('#mk');if(mk)mk.disabled=false;
 const oldFb=$('#fb-demo');if(oldFb)oldFb.remove();
 if(worker){
  const chosenNiche=nicho===-1?($('#custom')?.value.trim()||A.nichos[0]):(A.nichos[nicho]||A.nichos[0]);
  const refVal=$('#ref')?.value.trim()||'';
  st(0,'ok');st(1,'on');$('#go').disabled=true;$('#s1').classList.remove('hide');$('#s1').scrollIntoView({behavior:'smooth'});
  let printed=0;
  try{
   const startRes=await fetch(API_BASE+'/api/run',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({agent:A.id,niche:chosenNiche,country:refVal,ref:refVal})});
   const {job_id}=await startRes.json();
   let job=null;
   while(true){
    const pr=await fetch(API_BASE+'/api/run/'+job_id);
    job=await pr.json();
    const logs=job.logs||[];
    while(printed<logs.length){
     const [t,c]=logs[printed++];
     const l=document.createElement('div');l.className='l '+(c||'');l.textContent=t;con.appendChild(l);con.scrollTop=1e9;
    }
    pb.style.width=(job.status==='done'?100:Math.min(88,15+printed*8))+'%';
    if(job.status!=='running')break;
    await new Promise(r=>setTimeout(r,450));
   }
   if(job.status==='done'&&job.data){
    const D=job.data;
    currentRun={job_id:D.run_id||job_id,niche:chosenNiche,country:refVal,builtIdx:0};
    if(D.resultsTitle)A.resultsTitle=D.resultsTitle;
    if(D.results)A.results=D.results;
    if(D.fontes)A.fontes=D.fontes;
    if(D.kpis)A.kpis=D.kpis;
    if(D.ideas){A.ideas=D.ideas;if(D.ideasTitle)A.ideasTitle=D.ideasTitle;if(D.ideasLayout)A.ideasLayout=D.ideasLayout;pick=A.ideas.findIndex(x=>x.built);if(pick<0)pick=0}
    applyLiveOffer(D);
    const s2lbl=$('#s2 .lbl');if(s2lbl)s2lbl.textContent=A.resultsTitle;
    const s3lbl=$('#s3 .lbl');if(s3lbl)s3lbl.textContent=A.ideasTitle;
    $('#kp').innerHTML=A.kpis.map((k,i)=>`<div class="kpi"><b id="k${i}">0</b><span>${k[0]}</span></div>`).join('');A.kpis.forEach((k,i)=>count($('#k'+i),k[1],k[2]));
    await sleep(600);st(1,'ok');st(2,'on');renderRes();$('#s2').classList.remove('hide');$('#s2').scrollIntoView({behavior:'smooth'});
    await sleep(1400);st(2,'ok');st(3,'on');renderIdeas();$('#s3').classList.remove('hide');
    $('#go').disabled=false;
    return;
   }
   toast(job.error||'Raspagem bloqueada ou falhou.');
   const fb=document.createElement('div');fb.id='fb-demo';fb.style.marginTop='12px';
   fb.innerHTML=`<button type="button" class="btn ghost" style="padding:10px 16px;font-size:13px">▶ Usar dados de demonstração desta aba</button>`;
   fb.querySelector('button').onclick=()=>{fb.remove();runStaticDemo()};
   $('#s1').appendChild(fb);
   $('#go').disabled=false;
   return;
  }catch(err){
   const l=document.createElement('div');l.className='l y';l.textContent='✗ Erro ao falar com worker local: '+err.message;con.appendChild(l);
   $('#go').disabled=false;
   return;
  }
 }
 const chosenNiche=nicho===-1?($('#custom')?.value.trim()||A.nichos[0]):(A.nichos[nicho]||A.nichos[0]);
 if(!worker){
  toast('Worker local (porta 8765) offline. Abra "iniciar-worker.bat" no PC e clique em Tentar novamente.');
  st(1,'on');$('#s1').classList.remove('hide');$('#s1').scrollIntoView({behavior:'smooth'});
  con.innerHTML=`<div class="l y">✗ Worker local offline em http://localhost:8765 — seu nicho “${esc(chosenNiche)}” foi mantido.</div><div class="l">▶ No Windows, dê dois cliques em <b>D:\\Geral\\Apps\\agentes ASVI\\iniciar-worker.bat</b> (deixe a janela minimizada) e clique em Tentar novamente.</div>`;
  const fb=document.createElement('div');fb.id='fb-demo';fb.style.cssText='margin-top:12px;display:flex;gap:10px;flex-wrap:wrap';
  fb.innerHTML=`<button type="button" class="btn" id="retry-live" style="padding:10px 16px;font-size:13px">🔄 Tentar novamente em “${esc(chosenNiche)}”</button><button type="button" class="btn ghost" id="force-demo" style="padding:10px 16px;font-size:13px">▶ Ver demonstração estática (${esc(A.nichos[0])})</button>`;
  fb.querySelector('#retry-live').onclick=()=>{fb.remove();$('#go').click()};
  fb.querySelector('#force-demo').onclick=()=>{fb.remove();runStaticDemo()};
  $('#s1').appendChild(fb);
  return;
 }
};
function renderRes(){
 const R=A.results,el=$('#res');
 if(R.type==='list'){el.innerHTML=R.items.map((it,i)=>`<div class="item" style="animation-delay:${i*.12}s"><div class="rank">${it.rank||('#'+(i+1))}</div><div><h4>${esc(it.h)}</h4><p>${it.p||''}</p>${(it.tags||[]).map(t=>`<span class="tag ${t[0]}">${esc(t[1])}</span>`).join('')}</div></div>`).join('')}
 if(R.type==='pillars'){el.innerHTML=(R.intro?`<p class="sub" style="margin-bottom:14px">${R.intro}</p>`:'')+`<div class="grid3">${R.items.map((p,j)=>`<div class="pillar"><h3>${p.icon} ${esc(p.titulo)}</h3><p class="sub" style="font-size:13px;margin-bottom:12px">${p.insight}</p>${p.quotes.map((q,i)=>`<div class="quote" style="animation-delay:${(j*4+i)*.15}s">“${esc(q.t)}”<small>${esc(q.a)}</small>${q.read?`<b class="read">→ ${esc(q.read)}</b>`:''}</div>`).join('')}</div>`).join('')}</div>`}
 $('#src').innerHTML='Fontes desta rodada: '+A.fontes.map(f=>`<a href="${f.u}" target="_blank">${esc(f.t)}</a>`).join(' · ');
}
let pick=A.ideas.findIndex(x=>x.built);
function renderIdeas(){
 const el=$('#ideas');
 if(A.ideasLayout==='langs'){el.innerHTML=A.ideas.map((d,i)=>`<div class="lang ${d.built?'pick':''}" data-i="${i}" style="animation-delay:${i*.12}s"><div><div class="row" style="gap:10px"><span class="rank" style="min-width:36px;height:36px">${d.code}</span><b style="font-size:18px">${esc(d.titulo)}</b>${d.tag?`<span class="tag ${d.tagc||''}">${esc(d.tag)}</span>`:''}</div><p class="sub" style="font-size:13px;margin:6px 0 10px">${esc(d.paises)}</p><div class="quote" style="opacity:1;animation:none">“${esc(d.headline)}”<small>${esc(d.headlineNote||'')}</small></div><p style="font-size:13px"><b style="color:var(--y)">✦ Ajuste de cultura:</b> ${esc(d.ajuste)}</p></div><div>${d.meters.map(m=>`<div class="meter">${m[0]}<div class="t"><div style="width:${m[1]}%;background:${m[2]}"></div></div><b style="color:var(--txt)">${m[3]||m[1]+'%'}</b></div>`).join('')}<p class="src" style="margin-top:8px">${d.minera||''}</p><span class="tag">${esc(d.ticket)}</span></div></div>`).join('')}
 else el.innerHTML=A.ideas.map((d,i)=>`<div class="idea ${d.built?'pick':''}" data-i="${i}" style="animation-delay:${i*.12}s">${d.built?'<span class="badge">RECOMENDADA</span>':''}<span class="tag">${esc(d.formato||'')}</span><h4>${esc(d.titulo)}</h4><p>${d.desc}</p><div class="sc">${(d.score||[]).map(s=>`<span>${s[0]} <b>${s[1]}</b></span>`).join('')}</div></div>`).join('');
 el.querySelectorAll('[data-i]').forEach(c=>c.onclick=()=>{const i=+c.dataset.i;el.querySelectorAll('[data-i]').forEach(x=>x.classList.remove('pick'));c.classList.add('pick');pick=i;$('#pk').textContent=(currentRun||A.ideas[i].built)?'':'Nesta rodada o agente montou a recomendada. Rode de novo para montar esta.'});
}
document.addEventListener('click',async e=>{if(e.target.id!=='mk')return;
 if(!currentRun&&!A.ideas[pick].built){toast('Nesta rodada o agente montou a oferta recomendada.');pick=A.ideas.findIndex(x=>x.built);renderIdeas();return}
 const s4=$('#s4'),bl=$('#bl');
 st(3,'ok');st(4,'on');s4.classList.remove('hide');s4.scrollIntoView({behavior:'smooth'});
 if(!currentRun){
  e.target.disabled=true;
  bl.innerHTML=A.build.map((b,i)=>`<div class="bi" id="b${i}"><i></i>${esc(b)}</div>`).join('');
  for(let i=0;i<A.build.length;i++){const b=$('#b'+i);b.classList.add('run');await sleep(750);b.classList.remove('run');b.classList.add('ok');b.querySelector('i').textContent='✓'}
  st(4,'ok');st(5,'ok');renderEnt();$('#s5').classList.remove('hide');$('#s5').scrollIntoView({behavior:'smooth'});
  return;
 }
 bl.innerHTML=`<div class="bi run"><i></i>Preparando proposta de funil (Order Bumps, Upsell e Checkout) para sua aprovação…</div>`;
 try{
  const br=await fetch(API_BASE+'/api/build-offer',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({agent:A.id,job_id:currentRun.job_id,idea_index:pick,idea:A.ideas[pick],niche:currentRun.niche})});
  const bd=await br.json();
  applyLiveOffer(bd);currentRun.builtIdx=pick;currentRun.run_sub_id=bd.run_sub_id;
  let bumpsList=(bd.bumps&&bd.bumps.itens)||[];
  let ups=bd.upsell;
  let th=bd.theme||{};
  const models=bd.checkout_models||[{id:'1step',name:'Checkout 1-Step (Pix/Cartão + Bumps)'},{id:'2step',name:'Checkout 2-Step + Upsell 1-Click'}];
  $('#s4 .lbl').textContent='4. Revise e aprove o funil antes de gerar os criativos';
  bl.innerHTML=`
   <div style="background:#0d1017;border:1px solid var(--line);border-radius:14px;padding:16px;margin-bottom:14px">
    <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center">
     <span class="tag g">OFERTA SELECIONADA</span>
     <span class="tag" id="pv-theme-badge" style="display:inline-flex;align-items:center;gap:6px"><i style="width:10px;height:10px;border-radius:50%;background:${esc(th.cor||'#22c55e')};display:inline-block"></i>${esc(th.label||'Visual Personalizado')}</span>
    </div>
    <h3 id="pv-offer-nome" style="margin:8px 0 4px;font-size:19px">${esc(bd.entrega.nome)}</h3>
    <p id="pv-offer-resumo" class="sub" style="font-size:13px;margin:0 0 10px">${esc(bd.entrega.resumo)}</p>
    <div style="display:flex;gap:10px;flex-wrap:wrap">
     <a id="pv-pag-btn" class="btn ghost" href="${toApiUrl(bd.paginaUrl)}" target="_blank" style="padding:8px 14px;font-size:12px">👁️ Prévia da Página de Vendas</a>
     <a id="pv-chk-btn" class="btn ghost" href="${toApiUrl(bd.checkoutUrl)}" target="_blank" style="padding:8px 14px;font-size:12px">🛒 Prévia do Checkout</a>
     <a id="pv-mem-btn" class="btn ghost" href="${toApiUrl(bd.membrosUrl)}" target="_blank" style="padding:8px 14px;font-size:12px">🔐 Área de Membros</a>
    </div>
   </div>
   <div style="margin-bottom:14px">
    <div style="font:700 12px Poppins,sans-serif;color:var(--mut);text-transform:uppercase;letter-spacing:1.2px;margin-bottom:8px">Order Bumps sugeridos (marque os que aprova)</div>
    ${bumpsList.map((b,idx)=>`<label style="display:flex;gap:10px;align-items:flex-start;background:#12151c;border:1px solid var(--line);border-radius:12px;padding:11px 13px;margin-bottom:8px;cursor:pointer">
     <input type="checkbox" class="ap-bump" data-i="${idx}" checked style="margin-top:4px;accent-color:#22c55e;width:16px;height:16px">
     <div><b>${esc(b.t)} <span class="tag g" style="margin-left:6px">${esc(b.por)}</span></b><div style="font-size:12px;color:var(--mut);margin-top:2px">${esc(b.p)}</div></div>
    </label>`).join('')}
   </div>
   ${ups?`<div style="margin-bottom:14px">
    <div style="font:700 12px Poppins,sans-serif;color:var(--mut);text-transform:uppercase;letter-spacing:1.2px;margin-bottom:8px">Upsell sugerido</div>
    <label style="display:flex;gap:10px;align-items:flex-start;background:#12151c;border:1px solid var(--line);border-radius:12px;padding:11px 13px;cursor:pointer">
     <input type="checkbox" id="ap-upsell" checked style="margin-top:4px;accent-color:#22c55e;width:16px;height:16px">
     <div><b>${esc(ups.titulo)} <span class="tag y" style="margin-left:6px">${esc(ups.por)}</span></b><div style="font-size:12px;color:var(--mut);margin-top:2px">${esc(ups.sub||'')}</div></div>
    </label>
   </div>`:''}
   <div style="margin-bottom:16px">
    <div style="font:700 12px Poppins,sans-serif;color:var(--mut);text-transform:uppercase;letter-spacing:1.2px;margin-bottom:8px">Modelo de Checkout</div>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px">
     ${models.map((m,i)=>`<label style="display:flex;gap:8px;align-items:center;background:#12151c;border:1px solid var(--line);border-radius:12px;padding:10px 12px;cursor:pointer;font-size:13px">
      <input type="radio" name="chk-model" value="${m.id}" ${i===0?'checked':''} style="accent-color:#22c55e"><span>${esc(m.name)}</span>
     </label>`).join('')}
    </div>
   </div>
   <div style="background:#0d1017;border:1px solid var(--line);border-radius:14px;padding:15px;margin-bottom:16px">
    <div style="font:700 12px Poppins,sans-serif;color:var(--mut);text-transform:uppercase;letter-spacing:1.2px;margin-bottom:6px">💬 Conversar com o Agente (editar Página de Vendas e Checkout)</div>
    <p class="sub" style="font-size:12px;margin:0 0 10px">Peça ajustes de cor, modo escuro/claro, headline, preço, garantia ou CTA antes de gerar os criativos.</p>
    <div id="refine-log" style="max-height:170px;overflow:auto;display:flex;flex-direction:column;gap:8px;margin-bottom:10px"></div>
    <div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:10px">
     <button type="button" class="chip ref-q" data-q="Ativa tema escuro no checkout e na página" style="font-size:11px;padding:5px 10px">🌙 Tema escuro</button>
     <button type="button" class="chip ref-q" data-q="Muda a cor principal para azul #2563eb" style="font-size:11px;padding:5px 10px">🎨 Cor azul</button>
     <button type="button" class="chip ref-q" data-q="Muda o preço para R$ 29,90" style="font-size:11px;padding:5px 10px">💲 Preço R$ 29,90</button>
     <button type="button" class="chip ref-q" data-q="Deixa a headline mais direta e muda garantia para 30 dias" style="font-size:11px;padding:5px 10px">🛡️ Garantia 30 dias</button>
    </div>
    <div style="display:flex;gap:8px">
     <input id="refine-inp" class="inp" type="text" placeholder="Ex.: Deixa o checkout escuro, cor roxa #7c3aed e preço R$ 27,00" style="flex:1;padding:10px 12px;font-size:13px">
     <button type="button" class="btn ghost" id="refine-send" style="padding:10px 16px;font-size:13px;white-space:nowrap">✨ Aplicar ajuste</button>
    </div>
   </div>
   <button type="button" class="btn" id="approve-gen">✅ Aprovar funil e gerar criativos</button>
  `;
  const rLog=$('#refine-log'),rInp=$('#refine-inp'),rBtn=$('#refine-send');
  const sendRefine=async text=>{
   const msg=(text||'').trim();if(!msg)return;
   rBtn.disabled=true;rBtn.textContent='⏳ Aplicando…';
   const uDiv=document.createElement('div');
   uDiv.style.cssText='align-self:flex-end;background:#1a2233;border:1px solid #2b3854;border-radius:10px;padding:8px 11px;font-size:12.5px;max-width:88%';
   uDiv.textContent=msg;rLog.appendChild(uDiv);rLog.scrollTop=1e9;
   try{
    const rr=await fetch(API_BASE+'/api/refine-offer',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({agent:A.id,run_sub_id:currentRun.run_sub_id,message:msg})});
    const rd=await rr.json();
    if(!rd.ok)throw new Error(rd.error||'Falha ao aplicar ajuste');
    applyLiveOffer(rd);
    if(rd.bumps&&Array.isArray(rd.bumps.itens))bumpsList=rd.bumps.itens;
    if('upsell' in rd)ups=rd.upsell;
    if(rd.theme)th=rd.theme;
    const pagBtn=$('#pv-pag-btn'),chkBtn=$('#pv-chk-btn'),memBtn=$('#pv-mem-btn'),tb=$('#pv-theme-badge');
    if(pagBtn&&rd.paginaUrl)pagBtn.href=toApiUrl(rd.paginaUrl);
    if(chkBtn&&rd.checkoutUrl)chkBtn.href=toApiUrl(rd.checkoutUrl);
    if(memBtn&&rd.membrosUrl)memBtn.href=toApiUrl(rd.membrosUrl);
    if(rd.entrega){const on=$('#pv-offer-nome'),or=$('#pv-offer-resumo');if(on)on.textContent=rd.entrega.nome;if(or)or.textContent=rd.entrega.resumo}
    if(tb&&th)tb.innerHTML=`<i style="width:10px;height:10px;border-radius:50%;background:${esc(th.cor||'#22c55e')};display:inline-block"></i>${esc(th.label||'Visual Personalizado')}`;
    if(rd.checkout_model){const rdo=bl.querySelector(`input[name="chk-model"][value="${rd.checkout_model}"]`);if(rdo)rdo.checked=true}
    const aDiv=document.createElement('div');
    aDiv.style.cssText='align-self:flex-start;background:#101b16;border:1px solid #22c55e55;border-radius:10px;padding:8px 11px;font-size:12.5px;max-width:92%;color:#d1fae5';
    aDiv.innerHTML=`<div>${esc(rd.reply||'✓ Ajustado!')}</div>${(rd.changes&&rd.changes.length)?`<small style="display:block;margin-top:4px;color:#86efac">• ${rd.changes.map(esc).join(' · ')}</small>`:''}`;
    rLog.appendChild(aDiv);rLog.scrollTop=1e9;rInp.value='';
   }catch(err){
    const eDiv=document.createElement('div');eDiv.style.cssText='font-size:12px;color:#fca5a5';eDiv.textContent='✗ '+err.message;rLog.appendChild(eDiv);
   }finally{rBtn.disabled=false;rBtn.textContent='✨ Aplicar ajuste'}
  };
  rBtn.onclick=()=>sendRefine(rInp.value);
  rInp.onkeydown=ev=>{if(ev.key==='Enter'){ev.preventDefault();sendRefine(rInp.value)}};
  bl.querySelectorAll('.ref-q').forEach(b=>b.onclick=()=>{rInp.value=b.dataset.q;sendRefine(b.dataset.q)});
  $('#approve-gen').onclick=async()=>{
   const btn=$('#approve-gen');btn.disabled=true;btn.textContent='⏳ Gerando 5 criativos em imagem + 5 vídeos 9:16…';
   const approvedBumps=bumpsList.filter((_,idx)=>bl.querySelector(`.ap-bump[data-i="${idx}"]`)?.checked);
   const useUpsell=bl.querySelector('#ap-upsell')?.checked?ups:null;
   const chkModel=bl.querySelector('input[name="chk-model"]:checked')?.value||'1step';
   try{
    const gr=await fetch(API_BASE+'/api/generate-creatives',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({agent:A.id,run_sub_id:currentRun.run_sub_id,approved_bumps:approvedBumps,approved_upsell:useUpsell,checkout_model:chkModel})});
    const gd=await gr.json();
    applyLiveOffer(gd);
    st(4,'ok');st(5,'ok');renderEnt();$('#s5').classList.remove('hide');$('#s5').scrollIntoView({behavior:'smooth'});
   }catch(err){toast('Erro ao gerar criativos: '+err.message);btn.disabled=false;btn.textContent='✅ Aprovar funil e gerar criativos'}
  };
 }catch(err){bl.innerHTML=`<div class="l y">✗ Erro ao montar proposta: ${esc(err.message)}</div>`}
});
function renderEnt(){const E=A.entrega;const pagHref=A.paginaUrl||'pagina/';const memHref=A.membrosUrl||'membros/';const chkHref=A.checkoutUrl;
 $('#ent').innerHTML=`<div class="card" style="margin-bottom:16px"><span class="tag g">OFERTA PRONTA</span><h2 style="font-size:26px;margin:8px 0 4px">${esc(E.nome)}</h2><p class="sub">${E.resumo}</p></div>
 <div class="deliv${(E.quizNota||chkHref)?' d3':''}">${E.quizNota?`<a class="dv" href="quiz/" target="_blank"><span class="tag g">QUIZ INTERATIVO</span><h4>Abrir o quiz →</h4><p>${E.quizNota}</p></a>`:''}<a class="dv" href="${pagHref}" target="_blank"><span class="tag">PÁGINA DE VENDAS</span><h4>Abrir página modelada →</h4><p>${E.paginaNota}</p></a>${chkHref?`<a class="dv" href="${chkHref}" target="_blank"><span class="tag y">MODELO DE CHECKOUT</span><h4>Abrir checkout com bumps →</h4><p>Pix/Cartão + Order Bumps interativos + Upsell 1-Click.</p></a>`:''}<a class="dv" href="${memHref}" target="_blank"><span class="tag b">ENTREGÁVEL COM LOGIN</span><h4>Abrir área de membros →</h4><p>${E.membrosNota}</p></a></div>
 ${(()=>{const B=(window.BUMPS||{})[A.id];return B&&B.itens&&B.itens.length?`<div class="lbl sec">Order bumps sugeridos pelo agente</div><div class="obg">${B.itens.map(b=>`<div class="ob"><img src="${b.img}" alt=""><div><span class="tag g">ORDER BUMP · ${esc(b.por)}</span><h4>${esc(b.t)}</h4><p>${esc(b.p)}</p><small>Capa: ${esc(b.capa)} · já incluso na área de membros</small></div></div>`).join('')}</div>`:''})()}
 ${A.upsell?`<div class="lbl sec">Upsell sugerido (próximo passo do funil)</div><div class="card" style="margin-bottom:16px"><span class="tag y">${esc(A.upsell.formato||'UPSELL')}</span><h4 style="font-size:19px;margin:8px 0 4px">${esc(A.upsell.titulo)}</h4><p class="sub" style="margin-bottom:10px">${esc(A.upsell.sub||'')}</p><div style="display:flex;flex-wrap:wrap;gap:8px">${(A.upsell.beneficios||[]).map(x=>`<span class="tag">✓ ${esc(x)}</span>`).join('')}</div></div>`:''}
 <div class="lbl sec">Banner do checkout</div><div class="banner"><img src="${E.banner}" alt=""></div>
 <div class="lbl sec">5 criativos em vídeo</div><div class="grid5">${E.vids.map(v=>`<div class="media v"><video src="${v}" autoplay muted loop playsinline></video></div>`).join('')}</div>
 <div class="lbl sec">5 criativos em imagem</div><div class="grid5">${E.imgs.map(v=>`<div class="media"><img src="${v}" alt=""></div>`).join('')}</div>`}
const s=document.createElement('script');s.src='../assets/settings.js?v=6';document.body.appendChild(s);
})();
