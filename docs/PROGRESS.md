# Progress log

## 2026-12-15 — Waves 0–8 (Build Completo)
- **Wave 0 & 1 (Clone idêntico 1:1):** `app/` com 321 arquivos (203 `.webp`, 36 `.mp4`, 7 `.mp3`, 1 `.pdf`, HTML/CSS/JS/data). Único arquivo modificado intencionalmente em `app/` é `app/assets/agent.js` (hook progressivo `/api/run`, mantendo 100% do visual e fallback estático na Vercel).
- **Wave 2 (Contrato de dados):** `contract/extract_samples.js` gerou `contract/samples/<agent>.json` para todos os 7 agentes + `nichos.json` + `bump_texts.json`.
- **Wave 3 (Scrapers Playwright + Builders):**
  - `amazon.py` + `amazon_agent.py`: Testado ao vivo (`amazon.com`, nó `4736`): 12 itens únicos, 12/12 avaliações e notas. Mapa de 7 países e 5 nichos com fallback de busca.
  - `youtube.py` + `dores_agent.py`: Testado ao vivo (`"cachorro ansioso sozinho"`): 4 vídeos, 3.341 comentários reportados, 84 extraídos e classificados em 3 pilares (`Desejos`, `Dores`, `Objeções`).
  - `reclameaqui.py` + `reclama_agent.py`: Implementado com ranking por segmento + reclamações recentes. Detecta Cloudflare Turnstile e para com screenshot (`BLOCKED`), sem burlar.
  - `etsy.py` + `etsy_agent.py`: Implementado busca Etsy. Detecta DataDome CAPTCHA ("Access is temporarily restricted") e para com screenshot (`BLOCKED`), sem burlar.
  - `appstores.py` + `app_agent.py`: Testado ao vivo (`Saúde e bem-estar`): 15 apps da App Store + 15 do Google Play, 3 em comum no topo.
  - `meta_adlibrary.py` + `nutra_agent.py` + `modela_agent.py`: Testado ao vivo na Biblioteca de Anúncios da Meta (`gelatina rosa colageno` BR: 15 anúncios / 3 anunciantes; Modelador across ES/EN/FR/DE/IT: 2.030 resultados somados).
  - `heat.py` + `heat_table.py`: Gerado `worker/raw/heat_table.json` usando autocomplete público + visualizações no YouTube com a escala logarítmica 1–10 do `heat.js`.
- **Wave 4, 5 & 6 (Camada OpenAI + Geradores):**
  - `worker/llm.py`: `generate_json()`, `generate_image()`, `generate_tts()` lendo `OPENAI_API_KEY` do ambiente ou `.env`, com fallback determinístico offline para testes.
  - `worker/generators/offer_bundle.py`: Gera bundle completo (`AGENT`, `PAGE`, `MEMB`, `BUMPS`, `QUIZ`).
  - `worker/generators/pdf_members.py`: Testado com `protocolo-sozinho-e-tranquilo.pdf` (8 páginas renderizadas + `conteudo.js` gerado em `worker/out/pdf/`).
  - `worker/generators/angulos.py`: Testado gerando 20 cards em HTML idêntico em `worker/out/angulos/index.html`.
- **Wave 7 & 8 (Orquestrador + Higiene):**
  - `worker/server.py` na porta `8765` servindo `app/`, `/out/` e APIs `/api/health`, `/api/run`, `/api/run/<id>`, `/api/pdf/upload`, `/api/angulos/generate`.
  - Adicionados `requirements.txt`, `.env.example`, `.gitignore`, `vercel.json`, `README.md`.

## 2026-12-15 (Parte 2) — Fábrica de Criativos + Gemini 3.8 TTS + Painel de Configuração + Vercel
- `worker/tts.py`: Voz primária **Gemini 3.8 Flash TTS** (`gemini-3.8-flash-tts` via `v1beta/interactions`), fallback **MiniMax TTS** (`speech-02-hd`) e **OpenAI TTS**.
- `worker/generators/video_bridge.py`: Integração com `D:\Geral\Fabrica-de-Criativos` (`bin/motor-video.py` + `kit/` Remotion + `acervo/` + `ffmpeg` 9:16).
- `worker/config_store.py` + `/api/config`, `/api/video/plan`, `/api/tts/test`: Detecção automática de CLIs locais (`agy`, `claude`, `codex`, `gemini`, `ffmpeg`) e gravação segura no `.env`.
- `app/assets/settings.js` + `agent.js` + `pdf.js`: Rodapé dinâmico na barra lateral e modal **⚙️ Configurar APIs & Motores** dentro do app.
- `.vercelignore` + `vercel.json`: Configurados para deploy estático limpo de `app/` (evitando `[PYTHON_ENTRYPOINT_NOT_FOUND]` em `worker/server.py`).

## Pendente (depende apenas de credenciais do dono)
- Preencher `OPENAI_API_KEY` no `.env` para geração ao vivo de copies, imagens e áudio.
- `vercel login` e `vercel --prod` (token atual da CLI estava inválido/expirado).
