(function(){const Q=window.QUIZ;const c=Q.cor;const esc=s=>String(s).replace(/[&<>]/g,x=>({'&':'&amp;','<':'&lt;','>':'&gt;'}[x]));
document.title=Q.titulo;
document.head.insertAdjacentHTML('beforeend',`<style>
*{box-sizing:border-box}body{margin:0;background:${Q.bg};font-family:Poppins,system-ui,sans-serif;color:#1b1b1f;min-height:100vh}
.qw{max-width:560px;margin:0 auto;padding:22px 18px 40px}
.qh{display:flex;align-items:center;gap:10px;font-weight:800;font-size:15px}.qh i{font-style:normal;font-size:22px}
.bar{height:8px;background:#0000000f;border-radius:9px;margin:16px 0 26px;overflow:hidden}.bar b{display:block;height:100%;width:0;background:${c};border-radius:9px;transition:width .35s}
.step{animation:in .35s both}@keyframes in{from{opacity:0;transform:translateY(14px)}to{opacity:1;transform:none}}
h1{font-size:30px;line-height:1.15;margin:8px 0 10px;font-weight:900}h2{font-size:23px;line-height:1.25;margin:0 0 18px;font-weight:800}
p{color:#555;line-height:1.5;margin:0 0 22px}
.op{display:block;width:100%;text-align:left;background:#fff;border:2px solid #0000000d;border-radius:14px;padding:16px 18px;margin:0 0 10px;font:600 16px Poppins,sans-serif;cursor:pointer;transition:.15s;box-shadow:0 4px 14px #0000000a}
.op:hover{border-color:${c}}.op.on{border-color:${c};background:${c}18;transform:scale(.99)}
.btn{display:block;width:100%;background:${c};color:#fff;border:0;border-radius:14px;padding:18px;font:800 18px Poppins,sans-serif;cursor:pointer;text-decoration:none;text-align:center;box-shadow:0 10px 28px ${c}55}
.hero{width:100%;border-radius:18px;margin:6px 0 18px;aspect-ratio:16/9;object-fit:cover;background:#fff}
.cnt{font-size:13px;font-weight:700;color:${c};margin-bottom:6px}
.an{text-align:center;padding:40px 0}.ring{width:84px;height:84px;border-radius:50%;border:8px solid #0000000d;border-top-color:${c};margin:0 auto 22px;animation:sp 1s linear infinite}@keyframes sp{to{transform:rotate(360deg)}}
.al{font-weight:700;min-height:26px}
.res{background:#fff;border-radius:20px;padding:24px;box-shadow:0 14px 40px #00000012}.tag{display:inline-block;background:${c};color:#fff;font-weight:800;font-size:12px;border-radius:99px;padding:5px 12px;margin-bottom:10px}
.res ul{padding:0;margin:0 0 20px;list-style:none}.res li{padding:9px 0;border-bottom:1px solid #00000010;font-weight:600}.res li:before{content:'✓ ';color:${c};font-weight:900}
.ft{font-size:12px;color:#888;text-align:center;margin-top:26px}
</style>`);
const M=(window.MEDIA||{})[(window.MEMB||{}).id]||{};
document.body.innerHTML=`<div class="qw"><div class="qh"><i>🍮</i>${esc(Q.nome)}</div><div class="bar"><b id="pb"></b></div><div id="st"></div><div class="ft">${esc(Q.rodape)}</div></div>`;
const st=document.getElementById('st'),pb=document.getElementById('pb');const N=Q.perguntas.length;
function intro(){st.innerHTML=`<div class="step">${M.banner?`<img class="hero" src="${M.banner}">`:''}<h1>${esc(Q.titulo)}</h1><p>${esc(Q.sub)}</p><button class="btn" id="go">${esc(Q.comecar)}</button></div>`;document.getElementById('go').onclick=()=>ask(0)}
function ask(i){pb.style.width=Math.round(i/N*100)+'%';const [q,ops]=Q.perguntas[i];st.innerHTML=`<div class="step"><div class="cnt">Pergunta ${i+1} de ${N}</div><h2>${esc(q)}</h2>${ops.map(o=>`<button class="op">${esc(o)}</button>`).join('')}</div>`;
 st.querySelectorAll('.op').forEach(b=>b.onclick=()=>{b.classList.add('on');setTimeout(()=>i+1<N?ask(i+1):analyze(),320)})}
function analyze(){pb.style.width='100%';st.innerHTML=`<div class="step an"><div class="ring"></div><div class="al" id="al"></div></div>`;const al=document.getElementById('al');let k=0;const t=setInterval(()=>{if(k<Q.analise.length){al.textContent=Q.analise[k++]}else{clearInterval(t);result()}},900);al.textContent=Q.analise[k++]}
function result(){const R=Q.resultado;st.innerHTML=`<div class="step res"><span class="tag">SEU RESULTADO</span><h2>${esc(R.t)}</h2><p>${esc(R.p)}</p><ul>${R.itens.map(x=>`<li>${esc(x)}</li>`).join('')}</ul><a class="btn" href="${R.link}">${esc(R.cta)}</a></div>`}
intro();})();
