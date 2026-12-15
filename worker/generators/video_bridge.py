"""Bridge to Fábrica de Criativos (D:\\Geral\\Fabrica-de-Criativos).
Detects the video studio folder, routes engine selection via bin/motor-video.py,
and assembles vertical 9:16 (1080x1920) videos with ffmpeg + optional TTS narration."""
import json, os, shutil, subprocess, sys

DEFAULT_FABRICA = r"D:\Geral\Fabrica-de-Criativos"

def get_fabrica_dir():
    return os.environ.get("FABRICA_DIR", DEFAULT_FABRICA).strip() or DEFAULT_FABRICA

def detect_fabrica():
    fdir = get_fabrica_dir()
    motor_py = os.path.join(fdir, "bin", "motor-video.py")
    kit_dir = os.path.join(fdir, "kit")
    acervo_dir = os.path.join(fdir, "acervo")
    ffmpeg_bin = shutil.which("ffmpeg")
    return {
        "ok": os.path.isdir(fdir) and os.path.isfile(motor_py),
        "dir": fdir,
        "motor_video": os.path.isfile(motor_py),
        "remotion_kit": os.path.isdir(kit_dir),
        "acervo": os.path.isdir(acervo_dir),
        "ffmpeg": bool(ffmpeg_bin),
        "ffmpeg_path": ffmpeg_bin,
    }

def route_engine(description, duration=15, pessoa=False, variacoes=5, formatos=1, engine_override=None):
    info = detect_fabrica()
    motor_py = os.path.join(info["dir"], "bin", "motor-video.py")
    if not os.path.isfile(motor_py):
        return {
            "ok": False,
            "motor": "FFMPEG",
            "motivo": "Fábrica de Criativos não encontrada em " + info["dir"],
            "fabrica": info,
        }
    cmd = [
        sys.executable, motor_py, "--json",
        "--duracao", str(duration),
        "--pessoa", "sim" if pessoa else "nao",
        "--variacoes", str(variacoes),
        "--formatos", str(formatos),
    ]
    if engine_override and engine_override != "fabrica-auto":
        cmd += ["--motor", engine_override]
    cmd.append(description or "anúncio 15s motion de oferta, sem rosto")
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=20, encoding="utf-8", errors="replace")
        out_txt = (proc.stdout or "").strip()
        # motor-video.py may output JSON directly or after a line; parse last JSON block
        start = out_txt.find("{")
        data = json.loads(out_txt[start:]) if start >= 0 else {"raw": out_txt}
        data["ok"] = True
        data["fabrica"] = info
        return data
    except Exception as e:
        return {"ok": False, "error": str(e), "fabrica": info}

def render_creative_video(image_paths, audio_path=None, out_mp4="creative.mp4", duration=10):
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("ffmpeg not found in PATH")
    imgs = [p for p in (image_paths or []) if os.path.exists(p)]
    if not imgs:
        raise RuntimeError("No valid input images for video assembly")

    os.makedirs(os.path.dirname(out_mp4) or ".", exist_ok=True)
    per_img = max(2.0, float(duration) / len(imgs))
    inputs = []
    for p in imgs:
        inputs += ["-loop", "1", "-t", f"{per_img:.2f}", "-i", p]

    # Scale/crop each image to 1080x1920 vertical 9:16 with gentle zoom and concatenate
    filters = []
    for idx in range(len(imgs)):
        filters.append(
            f"[{idx}:v]scale=1080:1920:force_original_aspect_ratio=increase,"
            f"crop=1080:1920,setsar=1,fps=30[v{idx}]"
        )
    concat_in = "".join(f"[v{i}]" for i in range(len(imgs)))
    filters.append(f"{concat_in}concat=n={len(imgs)}:v=1:a=0[vout]")

    cmd = [ffmpeg, "-y"] + inputs
    if audio_path and os.path.exists(audio_path):
        cmd += ["-i", audio_path, "-filter_complex", ";".join(filters), "-map", "[vout]", "-map", f"{len(imgs)}:a", "-shortest"]
    else:
        cmd += ["-filter_complex", ";".join(filters), "-map", "[vout]"]

    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_mp4]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
    if proc.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {proc.stderr[-400:]}")
    return {
        "out_mp4": out_mp4,
        "bytes": os.path.getsize(out_mp4),
        "fabrica_hint": f"Para render completo de estúdio use HyperFrames/Remotion em {get_fabrica_dir()}\\kit",
    }

if __name__ == "__main__":
    print(json.dumps(route_engine("anúncio 15s motion com tipografia e oferta sem rosto"), ensure_ascii=False, indent=2))
