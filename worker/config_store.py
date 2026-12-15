"""Config & Secrets Manager for Agentes ASVI.
Safely reads/writes D:\\Geral\\Apps\\agentes ASVI\\.env, detects local agent CLIs
(claude, codex, gemini, agy, ffmpeg), and NEVER exposes raw keys via get_public_config()."""
import os, shutil
import llm
from generators import video_bridge

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ENV_PATH = os.path.join(ROOT, ".env")

SECRET_KEYS = ("OPENAI_API_KEY", "GEMINI_API_KEY", "MINIMAX_API_KEY", "MINIMAX_GROUP_ID", "ETSY_API_KEY")
SETTING_KEYS = ("ACTIVE_AGENT", "IMAGE_ENGINE", "OPENAI_IMAGE_MODEL", "TTS_PROVIDER", "VIDEO_ENGINE", "FABRICA_DIR")

DEFAULTS = {
    "ACTIVE_AGENT": "auto",
    "IMAGE_ENGINE": "flow-nano-banana-3",
    "OPENAI_IMAGE_MODEL": "gpt-2.6",
    "TTS_PROVIDER": "gemini",
    "VIDEO_ENGINE": "flow-omni-1.2-flash",
    "FABRICA_DIR": video_bridge.DEFAULT_FABRICA,
}

MEDIA_POLICY = {
    "image_primary": "Flow Gemini · Nano Banana 3",
    "image_fallback": "OpenAI Images · gpt-2.6 (fallback gpt-image-1)",
    "video_primary": "Flow Gemini · Omni 1.2 Flash",
    "video_format": "9:16 · 360p · 8-10 clips x 4-5s (40s)",
    "voice_primary": "Google AI Studio · Gemini 3.8 Flash TTS",
}

def _mask(val):
    if not val:
        return ""
    if len(val) <= 8:
        return "***"
    return val[:4] + "…" + val[-4:]

def detect_clis():
    out = {}
    for cli, label in (
        ("agy", "Antigravity"),
        ("claude", "Claude Code"),
        ("codex", "Codex CLI"),
        ("gemini", "Gemini CLI"),
        ("ffmpeg", "FFmpeg"),
    ):
        p = shutil.which(cli)
        out[cli] = {"installed": bool(p), "label": label, "path": p}
    return out

def resolve_active_agent(clis):
    llm._load_env()
    pref = (os.environ.get("ACTIVE_AGENT") or "auto").strip().lower()
    if pref and pref != "auto":
        return pref
    for cli in ("agy", "claude", "codex", "gemini"):
        if clis.get(cli, {}).get("installed"):
            return cli
    if llm.has_key():
        return "openai"
    return "local"

def read_env_dict():
    data = {}
    if os.path.exists(ENV_PATH):
        for ln in open(ENV_PATH, encoding="utf-8"):
            s = ln.strip()
            if not s or s.startswith("#") or "=" not in s:
                continue
            k, v = s.split("=", 1)
            data[k.strip()] = v.strip().strip('"').strip("'")
    return data

def save_config(payload):
    existing = read_env_dict()
    for k in SECRET_KEYS + SETTING_KEYS:
        if k in payload and payload[k] is not None:
            val = str(payload[k]).strip()
            if val:  # ignore blank password inputs so saved keys aren't wiped
                existing[k] = val
                os.environ[k] = val
    lines = ["# Agentes ASVI — Configuração local (NÃO enviar ao Git)"]
    for k, v in existing.items():
        lines.append(f"{k}={v}")
    open(ENV_PATH, "w", encoding="utf-8").write("\n".join(lines) + "\n")
    return get_public_config()

def get_public_config():
    llm._load_env()
    clis = detect_clis()
    secrets = {}
    for k in SECRET_KEYS:
        val = os.environ.get(k, "").strip()
        is_set = bool(val and not val.startswith("sk-..."))
        secrets[k] = {"set": is_set, "mask": _mask(val) if is_set else ""}
    settings = {}
    for k in SETTING_KEYS:
        settings[k] = os.environ.get(k, "").strip() or DEFAULTS[k]
    return {
        "secrets": secrets,
        "settings": settings,
        "active_agent": resolve_active_agent(clis),
        "detected_clis": clis,
        "fabrica": video_bridge.detect_fabrica(),
        "media_policy": MEDIA_POLICY,
    }
