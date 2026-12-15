![Agentes ASVI](docs/banner-agentes-asvi.svg)

# Agentes ASVI

Clone idêntico 1:1 da estrutura, design system e fluxos de **Agentes Asvi**, evoluído com raspadores reais via **Playwright**, aprovação de funil (Order Bumps + Upsell + Checkout), voz **Gemini 3.8 Flash TTS** / **MiniMax** e motor de vídeo **Fábrica de Criativos**.

## Estrutura do Projeto

- `app/` — Frontend estático idêntico ao original (HTML/CSS/JS puro, sem frameworks).
  - `/`, `/amazon/`, `/dores/`, `/reclama/`, `/nutra/`, `/angulos/`, `/etsy/`, `/app/`, `/pdf/`, `/modela/`
  - Entregáveis por agente: `/<agente>/pagina/`, `/<agente>/membros/`, `/nutra/quiz/`, `/pdf/aula/`
  - `app/assets/agent.js` detecta automaticamente se o worker local (`/api/health`) está ativo. No modo local, os botões **Minerar** executam os scrapers reais em Playwright; na Vercel (estático), mantêm o comportamento demonstrativo original.
- `worker/` — Orquestrador e automações em Python + Playwright:
  - `server.py` — Servidor local na porta `8765` (serve `app/` + API `/api/health`, `/api/run`, `/api/pdf/upload`, `/api/angulos/generate`).
  - `scrapers/` — `amazon.py`, `youtube.py`, `reclameaqui.py`, `etsy.py`, `appstores.py`, `meta_adlibrary.py`, `heat.py`.
  - `builders/` — Conversores que normalizam os dados raspados exatamente para o contrato `AGENT` (`amazon_agent.py`, `dores_agent.py`, `reclama_agent.py`, `etsy_agent.py`, `app_agent.py`, `nutra_agent.py`, `modela_agent.py`, `heat_table.py`).
  - `generators/` — `offer_bundle.py`, `pdf_members.py`, `angulos.py`.
  - `llm.py` — Integração OpenAI (`generate_json`, `generate_image`, `generate_tts`) com fallback determinístico offline quando `OPENAI_API_KEY` não está configurada.
- `contract/` — Contratos JSON extraídos de todos os 7 agentes (`contract/samples/*.json`).
- `docs/` — Mapeamento completo, spec com waves/loops (`03-SPEC-waves-loops.md`), política de mídia Flow/AI Studio (`04-media-pipeline-policy.md`) e registro de progresso (`PROGRESS.md`).
- `AGENTS.md` — Instruções permanentes do projeto para geração de mídia via Antigravity (`Flow Gemini · Nano Banana 3` como padrão para imagens, `Omni 1.2 Flash` em `9:16 · 360p` com 8–10 clipes de 4–5s para vídeos de 40s, `Gemini 3.8 Flash TTS` no Google AI Studio e fallback OpenAI `gpt-2.6`).

## Como Rodar Localmente (com Raspagem Real)

1. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   python -m playwright install chromium
   ```
2. (Opcional) Copie `.env.example` para `.env` e preencha `OPENAI_API_KEY`.
3. Inicie o servidor local:
   ```bash
   python worker/server.py
   ```
4. Abra `http://localhost:8765/`.

## Rodando Scrapers Individuais

```bash
python worker/scrapers/amazon.py --country us --node 4736 --top 12
python worker/scrapers/youtube.py --query "cachorro ansioso sozinho" --videos 4 --comments 25
python worker/scrapers/appstores.py --niche "Saúde e bem-estar" --top 15
python worker/scrapers/meta_adlibrary.py --query "gelatina rosa colageno" --country BR
python worker/generators/pdf_members.py app/pdf/membros/media/protocolo-sozinho-e-tranquilo.pdf
python worker/generators/angulos.py --offer "The 7-Day Overthinking Reset"
```

> **Nota sobre bloqueios anti-bot:** Os scrapers detectam CAPTCHAs / Cloudflare / DataDome (como Etsy e Reclame Aqui) e param imediatamente salvando screenshot em `worker/raw/`, sem tentar burlar verificações.

## Deploy na Vercel

O frontend estático em `app/` está configurado via `vercel.json` (`outputDirectory: "app"`).
```bash
vercel login
vercel --prod
```
