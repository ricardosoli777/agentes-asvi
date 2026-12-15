// "O que você recebe": coluna fixa no espaço entre a demonstração e o celular (só em telas bem largas).
(function(){
const ic = {
 pagina:'<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="16" rx="2.5"/><path d="M3 8.5h18"/><circle cx="6" cy="6.3" r=".6"/><circle cx="8.2" cy="6.3" r=".6"/><path d="M7 12.5h10M7 15.5h6"/></svg>',
 checkout:'<svg viewBox="0 0 24 24"><rect x="2.5" y="5.5" width="19" height="13" rx="2.5"/><path d="M2.5 9.5h19M6 15h4"/></svg>',
 bump:'<svg viewBox="0 0 24 24"><rect x="3.5" y="9" width="17" height="11" rx="1.8"/><path d="M2.5 9h19v-3h-19z"/><path d="M12 6v14"/><path d="M12 6c-1.5-2.8-5-3.2-5-1.1C7 6.3 9.6 6 12 6c2.4 0 5 .3 5-1.1C17 2.8 13.5 3.2 12 6"/></svg>',
 entregavel:'<svg viewBox="0 0 24 24"><path d="M12 3 3.5 7.5v9L12 21l8.5-4.5v-9z"/><path d="M3.5 7.5 12 12l8.5-4.5M12 12v9"/></svg>',
 membros:'<svg viewBox="0 0 24 24"><rect x="4.5" y="10.5" width="15" height="10" rx="2.2"/><path d="M8 10.5V8a4 4 0 0 1 8 0v2.5"/><circle cx="12" cy="15.5" r="1.4"/></svg>'
};
const itens = [['pagina','Sua página de vendas','modelada, com imagens e FAQ'],['checkout','Seu checkout','configurado, pronto pra vender'],['bump','Order bumps','título, promessa, preço e capa'],['entregavel','Seu entregável','o produto completo, já com os bumps'],['membros','Sua área de membros','com login por e-mail']];
document.head.insertAdjacentHTML('beforeend', `<style>
.rcb{position:fixed;top:118px;z-index:3;display:none;--w:min(270px,calc((100vw - 1770px) / 2 - 40px));width:var(--w);left:calc(1430px + ((100vw - 1770px) / 2 - var(--w)) / 2)}
@media(min-width:2300px){.rcb{display:block}}
.rcb .k{font:700 11px/1.3 Inter,sans-serif;letter-spacing:2px;color:var(--acc);text-transform:uppercase;margin:0 0 14px 4px;display:flex;align-items:center;gap:8px}
.rcb .k i{width:7px;height:7px;border-radius:50%;background:var(--acc);box-shadow:0 0 10px var(--acc)}
.rcb .it{display:flex;gap:14px;align-items:center;background:rgba(18,21,28,.82);backdrop-filter:blur(6px);border:1px solid var(--line);border-radius:16px;padding:14px;margin-bottom:10px;opacity:0;transform:translateX(16px);animation:rcin .5s forwards,rcglow 7.5s infinite}
.rcb .ico{width:44px;height:44px;min-width:44px;border-radius:12px;display:grid;place-items:center;background:var(--accs);border:1px solid var(--acc)}
.rcb svg{width:24px;height:24px;fill:none;stroke:var(--acc);stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round}
.rcb b{display:block;font-size:14px;color:var(--txt)}.rcb small{display:block;font-size:12px;color:var(--mut);margin-top:2px}
@keyframes rcin{to{opacity:1;transform:none}}
@keyframes rcglow{0%,12%{box-shadow:0 0 0 0 transparent}6%{box-shadow:0 0 0 1px var(--acc),0 0 24px -4px var(--acc)}100%{box-shadow:none}}
</style>`);
const d = document.createElement('aside'); d.className = 'rcb';
d.innerHTML = `<div class="k"><i></i>O que você recebe</div>` + itens.map((x, i) => `<div class="it" style="animation-delay:${.15 + i*.15}s,${1 + i*1.5}s"><span class="ico">${ic[x[0]]}</span><span><b>${x[1]}</b><small>${x[2]}</small></span></div>`).join('');
document.body.appendChild(d);
})();
