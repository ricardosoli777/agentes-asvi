// Configurações dinâmicas de APIs, Voz (Gemini 3.8 Flash TTS / MiniMax), Motor de Vídeo (Fábrica de Criativos)
// e detecção automática de CLIs locais (Antigravity, Claude Code, Codex, Gemini CLI).
(function () {
  const IS_LOCAL = /^(localhost|127\.0\.0\.1|\[::1\])$/i.test(location.hostname);
  const API_BASE = IS_LOCAL ? '' : 'http://localhost:8765';
  const AGENT_NAMES = {
    agy: 'Antigravity (local)',
    antigravity: 'Antigravity (local)',
    claude: 'Claude Code',
    codex: 'Codex CLI',
    gemini: 'Gemini CLI',
    openai: 'OpenAI API',
    local: 'Worker Local',
  };
  const TTS_NAMES = {
    gemini: 'Gemini 3.8 Flash TTS (AI Studio)',
    minimax: 'MiniMax',
    openai: 'OpenAI TTS',
  };
  const IMG_NAMES = {
    'flow-nano-banana-3': 'Flow · Nano Banana 3',
    'openai-gpt-image': 'OpenAI · GPT 2.6 / gpt-image-1',
  };
  const VID_NAMES = {
    'flow-omni-1.2-flash': 'Flow · Omni 1.2 Flash (9:16 · 360p)',
    'fabrica-auto': 'Fábrica de Criativos',
    hyperframes: 'HyperFrames',
    remotion: 'Remotion',
  };

  const css = `
  .cfg-btn{margin-top:10px;width:100%;display:flex;align-items:center;justify-content:center;gap:6px;padding:9px 12px;border-radius:10px;border:1px solid #2b3240;background:#141822;color:#eef1f6;font:600 12px Poppins,sans-serif;cursor:pointer;transition:.15s}
  .cfg-btn:hover{border-color:var(--acc,#ffd21f);color:var(--acc,#ffd21f)}
  .cfg-bd{position:fixed;inset:0;z-index:9999;background:rgba(5,7,11,.78);backdrop-filter:blur(5px);display:flex;align-items:center;justify-content:center;padding:18px}
  .cfg-bd.hide{display:none}
  .cfg-m{width:100%;max-width:600px;max-height:90vh;overflow:auto;background:#12151c;border:1px solid #242a36;border-radius:18px;padding:24px;color:#eef1f6;font-family:Poppins,system-ui,sans-serif;box-shadow:0 24px 70px rgba(0,0,0,.65)}
  .cfg-m h3{margin:0 0 4px;font-size:20px;font-weight:800}
  .cfg-m .sub{margin:0 0 16px;font-size:13px;color:#8b93a5}
  .cfg-grid{display:grid;grid-template-columns:1fr 1fr;gap:12px}
  .cfg-f{margin-bottom:12px}.cfg-f.full{grid-column:1/-1}
  .cfg-f label{display:flex;justify-content:space-between;align-items:center;font-size:12px;font-weight:600;color:#cfd5e2;margin-bottom:5px}
  .cfg-f label small{font-weight:600;color:#3ddc84}
  .cfg-f label small.off{color:#8b93a5}
  .cfg-f input,.cfg-f select{width:100%;padding:10px 12px;border-radius:10px;border:1px solid #242a36;background:#0b0d12;color:#eef1f6;font:400 13px 'JetBrains Mono',monospace}
  .cfg-f input:focus,.cfg-f select:focus{outline:none;border-color:var(--acc,#ffd21f)}
  .cfg-clis{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:14px}
  .cfg-tag{font:600 11px 'JetBrains Mono',monospace;padding:4px 9px;border-radius:99px;border:1px solid #242a36;background:#0b0d12;color:#8b93a5}
  .cfg-tag.on{border-color:#22c55e66;background:#22c55e18;color:#4ade80}
  .cfg-act{display:flex;gap:10px;justify-content:flex-end;margin-top:16px}
  .cfg-msg{margin-top:10px;font-size:12px;color:#4ade80;min-height:18px}
  .cfg-msg.err{color:#ff5d5d}
  @media(max-width:640px){.cfg-grid{grid-template-columns:1fr}}
  `;
  document.head.insertAdjacentHTML('beforeend', `<style>${css}</style>`);

  let modal;
  function ensureModal() {
    if (modal) return modal;
    modal = document.createElement('div');
    modal.className = 'cfg-bd hide';
    modal.innerHTML = `
      <div class="cfg-m">
        <h3>⚙️ APIs, Voz & Motores</h3>
        <p class="sub">Configure suas chaves e escolha o agente, voz (Gemini 3.8 Flash TTS / MiniMax) e motor de vídeo.</p>
        <div class="cfg-clis" id="cfg-clis"></div>
        <div class="cfg-grid">
          <div class="cfg-f">
            <label>Agente / CLI principal</label>
            <select id="cfg-agent">
              <option value="auto">Automático (detectar na máquina)</option>
              <option value="agy">Antigravity (agy)</option>
              <option value="claude">Claude Code</option>
              <option value="codex">Codex CLI (OpenAI)</option>
              <option value="gemini">Gemini CLI</option>
              <option value="openai">OpenAI API direta</option>
            </select>
          </div>
          <div class="cfg-f">
            <label>Voz (Narração / TTS)</label>
            <select id="cfg-tts">
              <option value="gemini">Gemini 3.8 Flash TTS (AI Studio)</option>
              <option value="minimax">MiniMax TTS</option>
              <option value="openai">OpenAI TTS</option>
            </select>
          </div>
          <div class="cfg-f">
            <label>Motor de Vídeo</label>
            <select id="cfg-vid">
              <option value="flow-omni-1.2-flash">Flow · Omni 1.2 Flash (8-10x 4-5s · 360p · 9:16)</option>
              <option value="fabrica-auto">Fábrica de Criativos (Auto)</option>
              <option value="hyperframes">HyperFrames</option>
              <option value="remotion">Remotion</option>
            </select>
          </div>
          <div class="cfg-f">
            <label>Motor de Imagem</label>
            <select id="cfg-img">
              <option value="flow-nano-banana-3">Flow Gemini · Nano Banana 3 (primário)</option>
              <option value="openai-gpt-image">OpenAI API · GPT 2.6 (fallback)</option>
            </select>
          </div>
          <div class="cfg-f">
            <label>Modelo Imagem OpenAI (fallback)</label>
            <input id="cfg-oai-img" type="text" placeholder="gpt-2.6">
          </div>
          <div class="cfg-f">
            <label>Pasta Fábrica de Criativos</label>
            <input id="cfg-fab" type="text" placeholder="D:\\Geral\\Fabrica-de-Criativos">
          </div>
          <div class="cfg-f full">
            <label>OPENAI_API_KEY (Copy + fallback Imagens GPT 2.6) <small id="st-openai"></small></label>
            <input id="cfg-openai" type="password" placeholder="sk-..." autocomplete="off">
          </div>
          <div class="cfg-f full">
            <label>GEMINI_API_KEY (Gemini 3.8 Flash TTS · Google AI Studio) <small id="st-gemini"></small></label>
            <input id="cfg-gemini" type="password" placeholder="AIza... ou AQ...." autocomplete="off">
          </div>
          <div class="cfg-f">
            <label>MINIMAX_API_KEY (Voz fallback) <small id="st-minimax"></small></label>
            <input id="cfg-minimax" type="password" placeholder="eyJ..." autocomplete="off">
          </div>
          <div class="cfg-f">
            <label>MINIMAX_GROUP_ID (opcional) <small id="st-mmgrp"></small></label>
            <input id="cfg-mmgrp" type="text" placeholder="GroupId">
          </div>
          <div class="cfg-f full">
            <label>ETSY_API_KEY (Etsy Open API v3 · busca oficial sem bloqueio) <small id="st-etsy"></small></label>
            <input id="cfg-etsy" type="password" placeholder="Keystring (ou keystring:shared_secret)" autocomplete="off">
          </div>
        </div>
        <div class="cfg-msg" id="cfg-msg"></div>
        <div class="cfg-act">
          <button type="button" class="btn ghost" id="cfg-close" style="padding:10px 16px;font-size:13px">Fechar</button>
          <button type="button" class="btn" id="cfg-save" style="padding:10px 18px;font-size:13px">💾 Salvar no .env</button>
        </div>
      </div>`;
    document.body.appendChild(modal);
    modal.onclick = (e) => { if (e.target === modal) modal.classList.add('hide'); };
    modal.querySelector('#cfg-close').onclick = () => modal.classList.add('hide');
    modal.querySelector('#cfg-save').onclick = saveConfig;
    return modal;
  }

  function setStatus(id, sec) {
    const el = document.getElementById(id);
    if (!el) return;
    if (sec && sec.set) {
      el.textContent = '✓ ativa (' + sec.mask + ')';
      el.className = '';
    } else {
      el.textContent = 'não configurada';
      el.className = 'off';
    }
  }

  async function openConfig() {
    ensureModal().classList.remove('hide');
    const msg = document.getElementById('cfg-msg');
    msg.textContent = 'Carregando configuração do worker local…';
    msg.className = 'cfg-msg';
    try {
      const r = await fetch(API_BASE + '/api/config', { cache: 'no-store' });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      const c = await r.json();
      const clisEl = document.getElementById('cfg-clis');
      const tags = Object.values(c.detected_clis || {}).map(x =>
        `<span class="cfg-tag ${x.installed ? 'on' : ''}">${x.installed ? '✓' : '·'} ${x.label}</span>`
      );
      if (c.fabrica) {
        tags.push(`<span class="cfg-tag ${c.fabrica.ok ? 'on' : ''}">${c.fabrica.ok ? '✓' : '·'} Fábrica de Criativos</span>`);
      }
      clisEl.innerHTML = tags.join('');
      document.getElementById('cfg-agent').value = c.settings.ACTIVE_AGENT || 'auto';
      document.getElementById('cfg-img').value = c.settings.IMAGE_ENGINE || 'flow-nano-banana-3';
      document.getElementById('cfg-oai-img').value = c.settings.OPENAI_IMAGE_MODEL || 'gpt-2.6';
      document.getElementById('cfg-tts').value = c.settings.TTS_PROVIDER || 'gemini';
      document.getElementById('cfg-vid').value = c.settings.VIDEO_ENGINE || 'flow-omni-1.2-flash';
      document.getElementById('cfg-fab').value = c.settings.FABRICA_DIR || '';
      setStatus('st-openai', c.secrets.OPENAI_API_KEY);
      setStatus('st-gemini', c.secrets.GEMINI_API_KEY);
      setStatus('st-minimax', c.secrets.MINIMAX_API_KEY);
      setStatus('st-mmgrp', c.secrets.MINIMAX_GROUP_ID);
      setStatus('st-etsy', c.secrets.ETSY_API_KEY);
      msg.textContent = '';
    } catch (e) {
      document.getElementById('cfg-clis').innerHTML = '<span class="cfg-tag">Modo estático (Vercel) — abra via python worker/server.py para salvar chaves</span>';
      msg.textContent = 'Aviso: worker local offline. Inicie "python worker/server.py" no PC para gerenciar chaves no .env.';
      msg.className = 'cfg-msg err';
    }
  }

  async function saveConfig() {
    const msg = document.getElementById('cfg-msg');
    msg.textContent = 'Salvando…';
    msg.className = 'cfg-msg';
    const payload = {
      ACTIVE_AGENT: document.getElementById('cfg-agent').value,
      IMAGE_ENGINE: document.getElementById('cfg-img').value,
      OPENAI_IMAGE_MODEL: document.getElementById('cfg-oai-img').value,
      TTS_PROVIDER: document.getElementById('cfg-tts').value,
      VIDEO_ENGINE: document.getElementById('cfg-vid').value,
      FABRICA_DIR: document.getElementById('cfg-fab').value,
      OPENAI_API_KEY: document.getElementById('cfg-openai').value,
      GEMINI_API_KEY: document.getElementById('cfg-gemini').value,
      MINIMAX_API_KEY: document.getElementById('cfg-minimax').value,
      MINIMAX_GROUP_ID: document.getElementById('cfg-mmgrp').value,
      ETSY_API_KEY: document.getElementById('cfg-etsy').value,
    };
    try {
      const r = await fetch(API_BASE + '/api/config', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });
      if (!r.ok) throw new Error('HTTP ' + r.status);
      const data = await r.json();
      ['cfg-openai', 'cfg-gemini', 'cfg-minimax', 'cfg-etsy'].forEach(id => { document.getElementById(id).value = ''; });
      msg.textContent = '✓ Salvo em .env! Motor ativo: ' + (AGENT_NAMES[data.config.active_agent] || data.config.active_agent);
      await refreshFoot();
      await openConfig();
    } catch (e) {
      msg.textContent = 'Não foi possível salvar: o worker local (porta 8765) não está respondendo.';
      msg.className = 'cfg-msg err';
    }
  }

  async function refreshFoot() {
    const foot = document.querySelector('.side .foot');
    if (!foot) return;
    let html = `<b>Painel Web · Modo Demonstração</b><br>Conecte o worker local (<code>python worker/server.py</code>) para raspagem ao vivo, voz e vídeo.`;
    try {
      const c = new AbortController();
      const t = setTimeout(() => c.abort(), 3000);
      const r = await fetch(API_BASE + '/api/health', { signal: c.signal, cache: 'no-store' });
      clearTimeout(t);
      if (r.ok) {
        const h = await r.json();
        const ag = AGENT_NAMES[h.active_agent] || h.active_agent || 'Worker Local';
        const clis = Object.values(h.detected_clis || {}).filter(x => x.installed && x.label !== 'FFmpeg').map(x => x.label);
        const img = IMG_NAMES[h.image_engine] || 'Flow · Nano Banana 3';
        const voz = TTS_NAMES[h.tts_provider] || 'Gemini 3.8 Flash TTS (AI Studio)';
        const vid = VID_NAMES[h.video_engine] || (h.fabrica && h.fabrica.ok ? 'Fábrica de Criativos' : 'FFmpeg local');
        html = `<b>Rodando na sua máquina</b><br>Motor: <b>${ag}</b>${clis.length ? `<br>CLIs: <small>${clis.join(' · ')}</small>` : ''}<br>Imagens: <b>${img}</b><br>Voz: <b>${voz}</b><br>Vídeo: <b>${vid}</b>`;
      }
    } catch (e) {}
    foot.innerHTML = html + `<button type="button" class="cfg-btn" id="open-cfg">⚙️ Configurar APIs & Motores</button>`;
    const btn = document.getElementById('open-cfg');
    if (btn) btn.onclick = openConfig;
  }

  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', refreshFoot);
  } else {
    refreshFoot();
  }
  window.openAsviSettings = openConfig;
})();
