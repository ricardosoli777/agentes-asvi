# Agentes ASVI — Project Instructions & Media Pipeline Policy

## Architecture & Operational Rules

- **Frontend (`app/`):** Vanilla HTML, CSS, and JavaScript (no React, Next.js, or Supabase). Preserve the original visual design system across all 9 tools (`/`, `/amazon/`, `/dores/`, `/reclama/`, `/nutra/`, `/angulos/`, `/etsy/`, `/app/`, `/pdf/`, `/modela/`).
- **Local Worker (`worker/server.py`):** Dual-stack IPv4+IPv6 HTTP server on `http://localhost:8765` with CORS and Chrome Private Network Access (`Access-Control-Allow-Private-Network: true`) so both local and Vercel (`https://agentes-asvi-one.vercel.app/`) UIs connect seamlessly.
- **Anti-Bot & Assisted Mode:** Never bypass CAPTCHAs, Cloudflare Turnstile, or DataDome.
  - **Reclame Aqui (`reclameaqui.py`)** and **Etsy Digital (`etsy.py`)** run in **Assisted Mode** (`headless=False`, `assisted=True`, waiting up to 90s for human verification if prompted). Etsy also supports official Etsy Open API v3 when `ETSY_API_KEY` is configured.
- **Funnel Cohesion & Approval Gate:** All generated pages, checkout models (`checkout/index.html`), members areas, 2 order bumps, 1 upsell, banner, and ad creatives must match the scraped niche/offer. Step 4 presents an Approval Gate before generating creatives in Step 5.

## Antigravity Media Pipeline Policy (Mandatory)

When connected to **Antigravity**, follow this exact priority order and format for images, short videos, and voiceovers:

1. **Images — Primary: Google Flow Gemini (`Nano Banana 3`)**
   - Always generate images first through **Google Flow Gemini** (`flow` MCP -> `flow_generate` with `type: "image"` and `model: "Nano Banana 3"`, default on Flow).
   - Default aspect ratios: `9:16` for vertical ad creatives / Stories, `4:5` or `1:1` for cards/bumps, `16:9` for banners (`download_quality: "upscaled"` when 2K output is desired).

2. **Images — Fallback: OpenAI Images API (`GPT 2.6`)**
   - Only fall back to OpenAI image generation (`worker/llm.py` -> `generate_image`) when Flow / Nano Banana 3 is unavailable or OpenAI fallback is explicitly selected in settings.
   - Use `OPENAI_IMAGE_MODEL` (default `gpt-2.6`; automatically falls back to `gpt-image-1` if the endpoint rejects the alias).

3. **Short Videos — Google Flow Gemini (`Omni 1.2 Flash`)**
   - **Aspect Ratio:** ALWAYS `9:16` (`aspect_ratio: "9:16"`).
   - **Resolution:** ALWAYS `360p` (`resolution: "360p"`).
   - **Model:** `Omni 1.2 Flash` (`model: "Omni 1.2 Flash"`).
   - **Multi-Frame / Clip Structure (40s Ad Target):** Generate **8 to 10 clips of 4s or 5s each** (`duration: 4` or `5`), chaining consecutive clips via `chain_previous: true` or `first_frame` when visual continuity is needed, then assemble into the final ~40s 9:16 video (`flow_assemble` or FFmpeg + `D:\Geral\Fabrica-de-Criativos`).
   - Keep `on_screen_text: false` by default so Omni does not burn garbled captions; add overlays/typography during assembly or compositing.

4. **Voice & Narration — Google AI Studio (`Gemini 3.8 Flash TTS`)**
   - Always access **Google AI Studio** voice generation (`gemini-3.8-flash-tts`) via `POST https://generativelanguage.googleapis.com/v1beta/interactions` using `GEMINI_API_KEY` from `.env`.
   - Use AI Studio voices (`speech_config`) and expressive direction via `speech_metadata` in `worker/tts.py`.
   - Fallbacks only if `GEMINI_API_KEY` is missing or fails: `MiniMax TTS` (`speech-02-hd`) -> `OpenAI TTS` (`tts-1`).

5. **Per-Run Media Blueprint (`flow_media_plan.json`)**
   - Every creative generation run (`worker/generators/creatives.py`) emits `worker/out/<agent>/<run_id>/flow_media_plan.json` with ready-to-execute `Nano Banana 3` image scenes, `8 x 5s` (`40s`, `360p`, `9:16`) `Omni 1.2 Flash` video clip prompts, and the `Gemini 3.8 Flash TTS` AI Studio narration payload.
