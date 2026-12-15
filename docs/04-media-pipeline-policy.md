# Media Pipeline Policy — Antigravity + Flow Gemini + Google AI Studio

This document specifies the exact media generation pipeline configured for **Agentes ASVI** when connected to **Antigravity**.

## 1. Priority & Engines Summary

| Media Type | Primary Engine | Fallback Engine | Required Format / Settings |
| :--- | :--- | :--- | :--- |
| **Images** | **Flow Gemini · Nano Banana 3** (`flow_generate`) | **OpenAI Images API (`gpt-2.6` -> `gpt-image-1`)** | Always try Nano Banana 3 first. Vertical ads in `9:16`. |
| **Short Videos** | **Flow Gemini · Omni 1.2 Flash** (`flow_generate`) | Local **Fábrica de Criativos / FFmpeg** | Always **`9:16`**, **`360p`**, **8 to 10 clips of 4s or 5s** (~40s total). |
| **Voice / TTS** | **Google AI Studio · Gemini 3.8 Flash TTS** (`GEMINI_API_KEY`) | **MiniMax TTS (`speech-02-hd`)** -> **OpenAI TTS (`tts-1`)** | Uses `POST https://generativelanguage.googleapis.com/v1beta/interactions`. |

## 2. Flow Gemini — Image Generation (`Nano Banana 3`)

Each ad creative starts by calling `flow_generate` with `type: "image"` and `model: "Nano Banana 3"`:

```json
{
  "project": "AgentesASVI_Offer",
  "scenes": [
    {
      "type": "image",
      "model": "Nano Banana 3",
      "aspect_ratio": "9:16",
      "prompt": "Vertical 9:16 editorial visual for '<Offer Name>' highlighting '<Pain Point>', clean lighting, sharp focal subject, no overlaid text."
    }
  ]
}
```

If Flow is offline or OpenAI image generation is explicitly selected in **Configurar APIs & Motores**, `worker/llm.py` invokes OpenAI Images using `OPENAI_IMAGE_MODEL` (configured as `gpt-2.6`, with automatic fallback to `gpt-image-1`).

## 3. Flow Gemini — 40s Short Video (`Omni 1.2 Flash` · `360p` · `9:16`)

To build a 40-second vertical ad without losing motion quality or burning unwanted captions:

- **Aspect Ratio:** `9:16`
- **Resolution:** `360p`
- **Model:** `Omni 1.2 Flash`
- **Clip Count & Duration:** **8 clips × 5s** (`40s`) or **10 clips × 4s** (`40s`), chaining continuity via `chain_previous: true` where desired and keeping `on_screen_text: false`.
- **Assembly:** Combine the finished clips and the Google AI Studio narration track using `flow_assemble` or `worker/generators/video_bridge.py` (FFmpeg / Fábrica de Criativos).

## 4. Google AI Studio — Voiceover (`Gemini 3.8 Flash TTS`)

Narration uses the user's Google AI Studio `GEMINI_API_KEY` stored in `.env`:

- Endpoint: `POST https://generativelanguage.googleapis.com/v1beta/interactions`
- Header: `x-goog-api-key: <GEMINI_API_KEY>`
- Model: `gemini-3.8-flash-tts`
- Configuration: `speech_metadata` style instructions + AI Studio voice (`Kore`, etc.) implemented in `worker/tts.py`.

## 5. Per-Offer Blueprint (`flow_media_plan.json`)

Whenever `/api/generate-creatives` runs, `worker/generators/creatives.py` writes `worker/out/<agent>/<run_id>/flow_media_plan.json` containing the complete scene list (5 Nano Banana 3 image prompts, 8 × 5s `360p` `9:16` Omni 1.2 Flash clips, and the Gemini 3.8 Flash TTS narration script) tailored to that exact offer.
