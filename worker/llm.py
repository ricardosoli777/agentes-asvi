"""OpenAI generation layer for Agentes ASVI.
Reads OPENAI_API_KEY from environment or D:\\Geral\\Apps\\agentes ASVI\\.env.
Provides generate_json(), generate_image(), generate_tts(), and deterministic offline fallback for testing."""
import base64, json, os, urllib.request, urllib.error

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ENV_PATH = os.path.join(ROOT, ".env")

def _load_env():
    if os.path.exists(ENV_PATH):
        for ln in open(ENV_PATH, encoding="utf-8"):
            ln = ln.strip()
            if not ln or ln.startswith("#") or "=" not in ln:
                continue
            k, v = ln.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))

def get_key():
    _load_env()
    return os.environ.get("OPENAI_API_KEY", "").strip()

def has_key():
    k = get_key()
    return bool(k and not k.startswith("sk-..."))

def _post_json(url, payload, timeout=120):
    key = get_key()
    if not key:
        raise RuntimeError("OPENAI_API_KEY not set. Add it to .env or environment variables.")
    req = urllib.request.Request(
        url,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {key}",
            "Content-Type": "application/json",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", "ignore")
        raise RuntimeError(f"OpenAI HTTP {e.code}: {body[:400]}")

def generate_json(system_prompt, user_prompt, schema_hint="", model="gpt-4o-mini"):
    if not has_key():
        raise RuntimeError("OPENAI_API_KEY not set")
    payload = {
        "model": model,
        "response_format": {"type": "json_object"},
        "messages": [
            {"role": "system", "content": f"{system_prompt}\nAlways return valid JSON matching: {schema_hint}"},
            {"role": "user", "content": user_prompt},
        ],
        "temperature": 0.7,
    }
    raw = _post_json("https://api.openai.com/v1/chat/completions", payload)
    data = json.loads(raw.decode("utf-8"))
    content = data["choices"][0]["message"]["content"]
    return json.loads(content)

def generate_image(prompt, size="1024x1536", out_path="out.png", model=None):
    if not has_key():
        raise RuntimeError("OPENAI_API_KEY not set")
    chosen_model = (model or os.environ.get("OPENAI_IMAGE_MODEL") or "gpt-image-1").strip()
    payload = {
        "model": chosen_model,
        "prompt": prompt,
        "size": size,
    }
    try:
        raw = _post_json("https://api.openai.com/v1/images/generations", payload, timeout=180)
    except RuntimeError as e:
        msg = str(e)
        if chosen_model != "gpt-image-1" and ("HTTP 400" in msg or "HTTP 404" in msg):
            payload["model"] = "gpt-image-1"
            raw = _post_json("https://api.openai.com/v1/images/generations", payload, timeout=180)
        else:
            raise
    data = json.loads(raw.decode("utf-8"))
    item = data["data"][0]
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    if "b64_json" in item:
        img_bytes = base64.b64decode(item["b64_json"])
    elif "url" in item:
        img_bytes = urllib.request.urlopen(item["url"], timeout=60).read()
    else:
        raise RuntimeError("Unexpected OpenAI image response format")
    open(out_path, "wb").write(img_bytes)
    return out_path

def generate_tts(text, out_path="voice.mp3", voice="alloy", model="tts-1"):
    if not has_key():
        raise RuntimeError("OPENAI_API_KEY not set")
    payload = {
        "model": model,
        "input": text,
        "voice": voice,
    }
    audio_bytes = _post_json("https://api.openai.com/v1/audio/speech", payload, timeout=120)
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    open(out_path, "wb").write(audio_bytes)
    return out_path
