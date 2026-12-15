// Nota dos nichos (1 a 10, o mais procurado = 10) + ficha ao passar o mouse.
// Coleta única em 17/11/2026: buscas mensais no YouTube por país (vidIQ keyword research)
// e, no Modelador, anúncios ativos de cada oferta (Minera Swipe). Não atualiza sozinho.
(function(){
const COLETA = '17/11/2026';
// [termo pesquisado, país, buscas/mês, volume 0-100, concorrência 0-100, nota geral 0-100, tendência %]
const H = {
  amazon: [['self help books','EUA',26534,66,45,62,-75.5],['parenting books','EUA',11928,61,22,68,null],['personal finance','EUA',1467950,92,56,73,null],['weight loss diet','EUA',66725,72,47,64,null],['relationship advice','EUA',242872,80,56,66,null],['digital products','EUA',90500,74,48,67,22.4],['software engineering','EUA',165000,79,58,64,18.2],['saas business','EUA',110000,75,51,66,31.5]],
  dores: [['cachorro','Brasil',78959,73,52,63,40.8],['como emagrecer','Brasil',27632,66,53,59,-72.4],['finanças pessoais','Brasil',172654,78,44,69,56],['maternidade','Brasil',45334,70,74,52,-49.2],['concurso público','Brasil',13932,62,59,54,null]],
  reclama: [['curso de inglês','Brasil',6199,57,55,52,null],['suplementos','Brasil',13976,62,70,49,-35.7],['ead','Brasil',4620,55,36,59,null],['curso técnico','Brasil',7094,57,41,58,97.9],['skincare','Brasil',184692,79,71,59,34.1]],
  nutra: [['colágeno','Brasil',6970,57,71,46,null],['como emagrecer','Brasil',27632,66,53,59,-72.4],['sinusite','Brasil',8058,58,65,49,null],['insônia','Brasil',3771,53,61,48,null],['queda de cabelo','Brasil',29530,67,56,58,-66.7]],
  etsy: [['budget planner','EUA',16753,63,29,66,36.4],['digital planner','EUA',38314,68,28,70,-53.3],['wedding invitation','EUA',64905,72,33,70,84.6],['wall art','EUA',25868,66,61,55,-79.8],['wedding planner','EUA',34938,68,42,64,null]],
  app: [['fitness app','EUA',15386,63,42,61,null],['productivity apps','EUA',23210,65,52,58,null],['language learning app','EUA',4876,55,56,51,null],['budget app','EUA',4124,54,21,64,null],['habit tracker','EUA',129957,76,31,73,null]]
};
const A = window.AGENT; if (!A) return;
const fmt = (n, u) => { if (n >= 1e6) { const v = (n/1e6).toFixed(1).replace('.',',').replace(',0',''); return v + (n < 2e6 ? ' milhão de ' : ' milhões de ') + u; } return Math.round(n).toLocaleString('pt-BR') + ' ' + u; };
const conc = c => c < 40 ? ['Baixa','#22c55e'] : c < 60 ? ['Média','#f59e0b'] : ['Alta','#ef4444'];
function fichas(){
  if (A.id === 'modela') return A.nichos.map(n => { const ads = +((n.match(/(\d+)\s*anúncios/)||[])[1]||0);
    return { m: ads, linhas: [['Anúncios ativos', ads.toLocaleString('pt-BR') + ' anúncios'], ['Concorrência', 'Alta · oferta já validada']], fonte: 'Anúncios ativos contados na Biblioteca de Anúncios em ' + COLETA + '.' }; });
  const d = H[A.id]; if (!d) return null;
  return d.map(([kw, pais, b, vol, c, ov, tr]) => { const [cl, cc] = conc(c);
    return { m: b, linhas: [
      ['País', pais],
      ['Público buscando por mês', fmt(b, 'pessoas')],
      ['Compras estimadas por mês', '~' + fmt(Math.round(b * 0.01), 'compras')],
      ['Concorrência', `<b style="color:${cc}">${cl}</b> (${c}/100)`],
      ...(tr != null ? [['Tendência', `<b style="color:${tr>0?'#22c55e':'#ef4444'}">${tr>0?'+':''}${String(tr).replace('.',',')}%</b>`]] : [])],
      fonte: `Buscas no YouTube por "${kw}" (vidIQ), coletadas em ${COLETA}. Compras = estimativa de 1 em cada 100 que buscam.` }; });
}
const F = fichas(); if (!F) return;
document.head.insertAdjacentHTML('beforeend', `<style>
.chip.heat{position:relative;overflow:visible;display:inline-flex;align-items:center;gap:10px}
.nota{display:inline-grid;place-items:center;min-width:38px;height:26px;padding:0 7px;border-radius:8px;font:800 13px Poppins,sans-serif;letter-spacing:.2px}
.nota.n1{background:#22c55e;color:#04210f;box-shadow:0 0 16px -2px #22c55e99}
.nota.n2{background:#22c55e33;color:#4ade80;border:1px solid #22c55e88}
.nota.n3{background:#22c55e1c;color:#86efac;border:1px solid #22c55e44;font-weight:700}
.nota.n4{background:#ffffff0d;color:#9aa4b5;border:1px solid #2b3240;font-weight:600}
.htip{position:absolute;z-index:50;left:0;top:calc(100% + 10px);width:330px;background:#0d1017;border:1px solid #2b3240;border-radius:14px;padding:14px 16px;box-shadow:0 20px 50px rgba(0,0,0,.6);font-size:13px;color:#eef1f6;text-align:left;opacity:0;transform:translateY(-6px);pointer-events:none;transition:.18s;white-space:normal}
.chip.heat:hover .htip{opacity:1;transform:none}
.htip.rt{left:auto;right:0}
.htip h5{font-size:14px;margin:0 0 8px;display:flex;align-items:center;gap:6px}
.htip .r{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:5px 0;border-bottom:1px dashed #232936}.htip .r span{color:#8b93a5}
.htip .r b{white-space:nowrap;text-align:right}
.htip small{display:block;margin-top:8px;color:#6b7385;font-size:11px;line-height:1.4}
.heatnote{font-size:12px;color:#8b93a5;margin:-4px 0 12px}
</style>`);
const chips = document.querySelectorAll('#chips .chip');
const max = Math.max(...F.map(f => f.m));
F.forEach(f => { f.nota = f.m === max ? 10 : Math.max(1, Math.round(10 * (10 + 2.5 * Math.log10(Math.max(f.m, 1) / max))) / 10); });
const ord = [...F].sort((a, b) => b.nota - a.nota); F.forEach(f => f.rk = ord.indexOf(f));
const cls = f => 'n' + Math.min(4, f.rk + 1);
const fmtN = n => n >= 10 ? '10' : n.toFixed(1).replace('.', ',');
chips.forEach((c, i) => { const f = F[i]; if (!f) return;
  c.classList.add('heat');
  c.insertAdjacentHTML('beforeend', `<span class="nota ${cls(f)}">${fmtN(f.nota)}</span>
  <div class="htip"><h5>Nota ${fmtN(f.nota)} / 10${f.nota >= 10 ? ' · o mais procurado' : ''}</h5>${f.linhas.map(l => `<div class="r"><span>${l[0]}</span><b>${l[1]}</b></div>`).join('')}<small>${f.fonte || ''}</small></div>`);
});
const box = document.getElementById('chips');
if (box) chips.forEach(c => { if (c.offsetLeft + 330 > box.clientWidth) { const t = c.querySelector('.htip'); if (t) t.classList.add('rt'); } });
if (box) box.insertAdjacentHTML('beforebegin', `<div class="heatnote">Nota de 1 a 10: o 10 é o nicho mais procurado. Passe o mouse pra ver a ficha.</div>`);
})();
