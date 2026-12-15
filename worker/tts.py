"""Multi-provider Voice / TTS Engine for Agentes ASVI.
Primary: Gemini 3.8 Flash TTS (AI Studio / Gemini API v1beta Interactions).
Fallbacks: MiniMax TTS (speech-02-hd) -> OpenAI TTS (tts-1).
Pure Python stdlib (no heavy SDK dependency)."""
import base64, json, os, urllib.request, urllib.error

import llm

def _get_env(name, default=""):
    llm._load_env()
    return os.environ.get(name, default).strip()

def synthesize_gemini(text, out_path, voice="Kore", style="natural, clear and engaging Brazilian Portuguese"):
    api_key = _get_env("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY not set")
    payload = {
        "model": "gemini-3.8-flash-tts",
        "input": [{
            "type": "user_input",
            "content": [{
                "type": "text",
                "text": text,
                "annotations": [{"type": "speech_metadata", "style": style}],
            }],
        }],
        "response_format": {"type": "audio"},
        "generation_config": {"speech_config": [{"voice": voice or "Kore"}]},
    }
    req = urllib.request.Request(
        "https://generativelanguage.googleapis.com/v1beta/interactions",
        data=json.dumps(payload).encode("utf-8"),
        headers={"x-goog-api-key": api_key, "Content-Type": "application/json"},
        method="POST",
    )
    try:
        raw = urllib.request.urlopen(req, timeout=120).read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Gemini TTS HTTP {e.code}: {e.read().decode('utf-8', 'ignore')[:400]}")

    data = json.loads(raw.decode("utf-8"))
    audio_b64 = None
    for step in data.get("steps", []):
        if step.get("type") == "model_output":
            for c in step.get("content", []):
                if c.get("type") == "audio" and c.get("data"):
                    audio_b64 = c["data"]
    if not audio_b64:
        raise RuntimeError("Gemini TTS returned no audio block")

    audio_bytes = base64.b64decode(audio_b64)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    open(out_path, "wb").write(audio_bytes)
    return {"provider": "gemini-3.8-flash-tts", "path": out_path, "bytes": len(audio_bytes)}

def synthesize_minimax(text, out_path, voice="Portuguese_ConfidentWoman"):
    api_key = _get_env("MINIMAX_API_KEY")
    if not api_key:
        raise RuntimeError("MINIMAX_API_KEY not set")
    group_id = _get_env("MINIMAX_GROUP_ID")
    url = "https://api.minimax.chat/v1/t2a_v2" + (f"?GroupId={group_id}" if group_id else "")
    payload = {
        "model": "speech-02-hd",
        "text": text,
        "stream": False,
        "voice_setting": {"voice_id": voice or "Portuguese_ConfidentWoman", "speed": 1.0, "vol": 1.0, "pitch": 0},
        "audio_setting": {"sample_rate": 32000, "bitrate": 128000, "format": "mp3"},
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
        method="POST",
    )
    try:
        raw = urllib.request.urlopen(req, timeout=120).read()
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"MiniMax TTS HTTP {e.code}: {e.read().decode('utf-8', 'ignore')[:400]}")
    data = json.loads(raw.decode("utf-8"))
    hex_audio = (data.get("data") or {}).get("audio")
    if not hex_audio:
        raise RuntimeError(f"MiniMax TTS error: {json.dumps(data)[:300]}")
    audio_bytes = bytes.fromhex(hex_audio)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    open(out_path, "wb").write(audio_bytes)
    return {"provider": "minimax", "path": out_path, "bytes": len(audio_bytes)}

def synthesize_openai(text, out_path, voice="alloy"):
    llm.generate_tts(text, out_path=out_path, voice=voice or "alloy")
    return {"provider": "openai-tts", "path": out_path, "bytes": os.path.getsize(out_path)}

def synthesize(text, out_path, provider="auto", voice=None, style="natural, clear and engaging Brazilian Portuguese"):
    pref = provider if provider != "auto" else (_get_env("TTS_PROVIDER") or "auto")
    order = []
    if pref in ("gemini", "minimax", "openai"):
        order.append(pref)
    for p in ("gemini", "minimax", "openai"):
        if p not in order:
            order.append(p)

    errors = []
    for p in order:
        if p == "gemini" and _get_env("GEMINI_API_KEY"):
            try:
                p_out = os.path.splitext(out_path)[0] + ".wav"
                return synthesize_gemini(text, p_out, voice=voice or "Kore", style=style)
            except Exception as e:
                errors.append(f"gemini: {e}")
        elif p == "minimax" and _get_env("MINIMAX_API_KEY"):
            try:
                p_out = os.path.splitext(out_path)[0] + ".mp3"
                return synthesize_minimax(text, p_out, voice=voice or "Portuguese_ConfidentWoman")
            except Exception as e:
                errors.append(f"minimax: {e}")
        elif p == "openai" and llm.has_key():
            try:
                p_out = os.path.splitext(out_path)[0] + ".mp3"
                return synthesize_openai(text, p_out, voice=voice or "alloy")
            except Exception as e:
                errors.append(f"openai: {e}")

    raise RuntimeError("Nenhuma chave de TTS configurada ou todas falharam. " + " | ".join(errors))
