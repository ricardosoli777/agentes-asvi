"""Matched Visual Assets & Creatives Generator (Step 2).
Generates 100% niche- and offer-matched visuals inside worker/out/<agent>/<run_id>/media/:
- hero.svg (1128x1400), pg-1..4.svg (896x1200), bonus-1..4.svg (1400x1400), obj-1..4.svg (1400x1400), vida-1..3.svg (928x1152)
- bump-1.svg, bump-2.svg (1024x1024)
- 5 vertical ad image creatives: ad-img-1..5.svg (928x1152)
- 5 vertical 9:16 video creatives: ad-vid-1..5.mp4 (720x1280, 3s loopable via PyMuPDF + FFmpeg)
When OPENAI_API_KEY is present, optionally upgrades ad images via gpt-image-1."""
import html as _html
import json, os, shutil, subprocess, sys, textwrap
import fitz  # PyMuPDF

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import llm

def _wrap(txt, width=24, max_lines=3):
    lines = textwrap.wrap(str(txt or "").strip(), width=width)
    return lines[:max_lines] or [""]

def _svg_card(w, h, badge, title, subtitle, footer, cor="#f26b1d", bg1="#0b0d12", bg2="#171c26", light=False, cor2=None, motif="editorial", font_display="Poppins"):
    fg = "#11161f" if light else "#eef1f6"
    mut = "#536073" if light else "#9aa4b5"
    b_fg = "#fff" if light else "#0b0d12"
    c2 = cor2 or cor
    ff = f"{_html.escape(font_display)}, Poppins, Arial, sans-serif"
    fill_bg = f'<rect width="{w}" height="{h}" fill="#ffffff"/>' if light else (
        f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="{bg1}"/><stop offset="100%" stop-color="{bg2}"/></linearGradient>'
        f'<radialGradient id="r" cx="82%" cy="18%" r="60%"><stop offset="0%" stop-color="{cor}" stop-opacity="0.32"/><stop offset="100%" stop-color="{c2}" stop-opacity="0"/></radialGradient></defs>'
        f'<rect width="{w}" height="{h}" fill="url(#g)"/><rect width="{w}" height="{h}" fill="url(#r)"/>'
    )
    pad = int(w * 0.08)
    motif_svg = ""
    if motif == "grid":
        step = max(48, w // 14)
        grid_lines = "".join(
            f'<line x1="{x}" y1="0" x2="{x}" y2="{h}" stroke="{cor}" stroke-opacity="0.09" stroke-width="1"/>'
            for x in range(step, w, step)
        ) + "".join(
            f'<line x1="0" y1="{y}" x2="{w}" y2="{y}" stroke="{cor}" stroke-opacity="0.09" stroke-width="1"/>'
            for y in range(step, h, step)
        )
        dx = w - pad - 54
        dy = pad // 2 + 24
        dots = f'<circle cx="{dx}" cy="{dy}" r="6" fill="#ef4444" fill-opacity="0.8"/><circle cx="{dx+20}" cy="{dy}" r="6" fill="#f59e0b" fill-opacity="0.8"/><circle cx="{dx+40}" cy="{dy}" r="6" fill="#22c55e" fill-opacity="0.8"/>'
        motif_svg = grid_lines + dots
    elif motif == "executive":
        motif_svg = f'<rect x="{pad//2+10}" y="{pad//2+10}" width="{w-pad-20}" height="{h-pad-20}" rx="28" fill="none" stroke="{c2}" stroke-opacity="0.32" stroke-width="1.5"/>'
    elif motif == "organic":
        motif_svg = f'<circle cx="{int(w*0.86)}" cy="{int(h*0.16)}" r="{int(w*0.18)}" fill="{c2}" fill-opacity="0.11"/><circle cx="{int(w*0.14)}" cy="{int(h*0.86)}" r="{int(w*0.22)}" fill="{cor}" fill-opacity="0.09"/>'

    fs_title = int(w * 0.068)
    fs_sub = int(w * 0.036)
    fs_badge = max(18, int(w * 0.024))
    t_lines = _wrap(title, width=18, max_lines=3)
    s_lines = _wrap(subtitle, width=32, max_lines=4)
    y_t = int(h * 0.30)
    t_svg = "".join(f'<text x="{pad}" y="{y_t + i * int(fs_title * 1.18)}" fill="{fg}" font-family="{ff}" font-size="{fs_title}" font-weight="800">{_html.escape(ln)}</text>' for i, ln in enumerate(t_lines))
    y_s = y_t + len(t_lines) * int(fs_title * 1.18) + int(h * 0.04)
    s_svg = "".join(f'<text x="{pad}" y="{y_s + i * int(fs_sub * 1.35)}" fill="{mut}" font-family="Poppins,Arial,sans-serif" font-size="{fs_sub}" font-weight="500">{_html.escape(ln)}</text>' for i, ln in enumerate(s_lines))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  {fill_bg}
  {motif_svg}
  <rect x="{pad//2}" y="{pad//2}" width="{w - pad}" height="{h - pad}" rx="34" fill="none" stroke="{cor}" stroke-opacity="0.45" stroke-width="3"/>
  <rect x="{pad}" y="{int(h*0.10)}" width="{min(w - 2*pad, max(240, len(badge)*int(fs_badge*0.72) + 60))}" height="{int(fs_badge*2.1)}" rx="{int(fs_badge*1.05)}" fill="{cor}"/>
  <text x="{pad + 28}" y="{int(h*0.10) + int(fs_badge*1.4)}" fill="{b_fg}" font-family="Poppins,Arial,sans-serif" font-size="{fs_badge}" font-weight="800" letter-spacing="1.2">{_html.escape(badge.upper())}</text>
  {t_svg}
  {s_svg}
  <rect x="{pad}" y="{int(h*0.78)}" width="{w - 2*pad}" height="{int(h*0.11)}" rx="20" fill="{cor}" fill-opacity="0.16" stroke="{cor}" stroke-opacity="0.5"/>
  <text x="{w//2}" y="{int(h*0.78) + int(h*0.068)}" text-anchor="middle" fill="{cor if not light else fg}" font-family="Poppins,Arial,sans-serif" font-size="{max(22, int(w*0.036))}" font-weight="800">{_html.escape(footer)}</text>
</svg>'''

def _svg_to_png(svg_path, png_path, w, h):
    doc = fitz.open(svg_path)
    page = doc[0]
    rect = page.rect
    pix = page.get_pixmap(matrix=fitz.Matrix(w / max(rect.width, 1), h / max(rect.height, 1)), alpha=False)
    pix.save(png_path)
    doc.close()

def _render_mp4(png_path, mp4_path, duration=3):
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        return False
    # Fast 720x1280 vertical clip with gentle zoompan + fade
    vf = (
        "scale=800:1422,zoompan=z='min(zoom+0.0018,1.12)':d=72:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=720x1280:fps=24,"
        "fade=t=in:st=0:d=0.35"
    )
    cmd = [
        ffmpeg, "-y", "-loop", "1", "-t", str(duration), "-i", png_path,
        "-vf", vf, "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-movflags", "+faststart", mp4_path,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    return proc.returncode == 0 and os.path.exists(mp4_path)

def generate_page_visuals(bundle, out_dir, url_prefix):
    """Generates fast SVG visuals for sales page + bumps (runs in <0.1s during /api/build-offer)."""
    media_dir = os.path.join(out_dir, "media")
    os.makedirs(media_dir, exist_ok=True)
    page = bundle["PAGE"]
    px = bundle["PX"]
    theme = bundle.get("THEME") or {}
    bumps = bundle["BUMPS"].get("itens", [])
    cor = theme.get("cor") or page.get("cor", "#f26b1d")
    cor2 = theme.get("cor2") or cor
    bg1 = theme.get("escuro") or "#0b0d12"
    motif = theme.get("motif", "editorial")
    fdisp = theme.get("font_display", "Poppins")
    is_dark = bool(theme.get("page_dark"))
    nome = page.get("nome", "Oferta")
    niche = (bundle.get("niche") or nome).split("(")[0].strip()
    por = page.get("por", "")

    def write_svg(fname, svg):
        p = os.path.join(media_dir, fname)
        open(p, "w", encoding="utf-8").write(svg)
        return f"{url_prefix}/media/{fname}"

    def _txt(x, fallback=""):
        if isinstance(x, dict):
            vals = [str(v).strip() for v in x.values() if v]
            return vals[0] if vals else fallback
        if isinstance(x, (list, tuple)):
            return str(x[0]).strip() if x else fallback
        return str(x or fallback).strip()

    def _pair(x, d1="", d2=""):
        if isinstance(x, (list, tuple)):
            return (_txt(x[0], d1) if len(x) > 0 else d1, _txt(x[1], d2) if len(x) > 1 else d2)
        if isinstance(x, dict):
            a = next((str(x[k]).strip() for k in ("titulo", "t", "title", "pergunta", "q", "nome") if x.get(k)), "")
            b = next((str(x[k]).strip() for k in ("desc", "descricao", "p", "resposta", "a", "texto") if x.get(k)), "")
            vals = [str(v).strip() for v in x.values() if v]
            return (a or (vals[0] if vals else d1), b or (vals[1] if len(vals) > 1 else d2))
        return (_txt(x, d1), d2)

    def _trio(x, d1="", d2="", d3="R$ 27,00"):
        if isinstance(x, (list, tuple)):
            return (
                _txt(x[0], d1) if len(x) > 0 else d1,
                _txt(x[1], d2) if len(x) > 1 else d2,
                _txt(x[2], d3) if len(x) > 2 else d3,
            )
        if isinstance(x, dict):
            a = next((str(x[k]).strip() for k in ("titulo", "t", "title", "nome") if x.get(k)), "")
            b = next((str(x[k]).strip() for k in ("desc", "descricao", "p", "texto") if x.get(k)), "")
            c = next((str(x[k]).strip() for k in ("de_preco", "de", "preco", "valor") if x.get(k)), "")
            vals = [str(v).strip() for v in x.values() if v]
            return (
                a or (vals[0] if vals else d1),
                b or (vals[1] if len(vals) > 1 else d2),
                c or (vals[2] if len(vals) > 2 else d3),
            )
        return (_txt(x, d1), d2, d3)

    hero_url = write_svg("hero.svg", _svg_card(1128, 1400, niche, nome, page.get("sub", ""), f"Acesso imediato · {por}", cor=cor, bg1=bg1, cor2=cor2, motif=motif, font_display=fdisp))
    paginas = []
    for i, m in enumerate(page.get("modulos", [])[:4], 1):
        mt, md = _pair(m, f"Módulo {i}", "Passo prático")
        paginas.append(write_svg(f"pg-{i}.svg", _svg_card(896, 1200, f"Módulo {i}", mt, md, nome, cor=cor, bg1=bg1, light=(not is_dark), cor2=cor2, motif=motif, font_display=fdisp)))
    while len(paginas) < 4:
        i = len(paginas) + 1
        paginas.append(write_svg(f"pg-{i}.svg", _svg_card(896, 1200, f"Dia {i}", nome, "Passo a passo diário", por, cor=cor, bg1=bg1, light=(not is_dark), cor2=cor2, motif=motif, font_display=fdisp)))

    vida = []
    for i, item in enumerate(px.get("praQuem", [])[:3], 1):
        vida.append(write_svg(f"vida-{i}.svg", _svg_card(928, 1152, f"Para quem é #{i}", _txt(item, nome), nome, f"10 min/dia · {por}", cor=cor, bg1=bg1, cor2=cor2, motif=motif, font_display=fdisp)))
    while len(vida) < 3:
        i = len(vida) + 1
        vida.append(write_svg(f"vida-{i}.svg", _svg_card(928, 1152, niche, nome, "Rotina prática diária", por, cor=cor, bg1=bg1, cor2=cor2, motif=motif, font_display=fdisp)))

    bonus_urls = []
    for i, b in enumerate(px.get("bonus", [])[:4], 1):
        bt, bd, bp = _trio(b, f"Bônus #{i}", "Material complementar", "R$ 27,00")
        bonus_urls.append(write_svg(f"bonus-{i}.svg", _svg_card(1400, 1400, f"Bônus #{i} Grátis", bt, bd, f"De {bp} → GRÁTIS", cor=cor, bg1=bg1, cor2=cor2, motif=motif, font_display=fdisp)))
    while len(bonus_urls) < 4:
        i = len(bonus_urls) + 1
        bonus_urls.append(write_svg(f"bonus-{i}.svg", _svg_card(1400, 1400, f"Bônus #{i}", nome, "Material complementar", "GRÁTIS HOJE", cor=cor, bg1=bg1, cor2=cor2, motif=motif, font_display=fdisp)))

    obj_urls = []
    for i, o in enumerate(px.get("objecoes", [])[:4], 1):
        oq, oa = _pair(o, "Dúvida comum", "Acesso imediato com garantia.")
        obj_urls.append(write_svg(f"obj-{i}.svg", _svg_card(1400, 1400, "Dúvida comum", oq, oa, nome, cor=cor, bg1=bg1, light=(not is_dark), cor2=cor2, motif=motif, font_display=fdisp)))
    while len(obj_urls) < 4:
        i = len(obj_urls) + 1
        obj_urls.append(write_svg(f"obj-{i}.svg", _svg_card(1400, 1400, "Garantia", nome, "7 dias de garantia total", por, cor=cor, bg1=bg1, light=(not is_dark), cor2=cor2, motif=motif, font_display=fdisp)))

    bump_urls = []
    for i, b in enumerate(bumps[:2], 1):
        if isinstance(b, dict):
            bu = write_svg(f"bump-{i}.svg", _svg_card(1024, 1024, f"Order Bump #{i}", b.get("t", f"Bônus #{i}"), b.get("p", ""), f"Só hoje: {b.get('por', '')}", cor=cor, bg1=bg1, cor2=cor2, motif=motif, font_display=fdisp))
            b["img"] = bu
            bump_urls.append(bu)

    mp_patch = {
        "hero": hero_url,
        "paginas": paginas,
        "vida": vida,
        "bonus": bonus_urls,
        "objecoes": obj_urls,
    }
    return mp_patch, bump_urls

def write_flow_media_plan(bundle, out_dir):
    """Writes flow_media_plan.json following the Antigravity Media Pipeline Policy:
    - Primary images: Flow Gemini (Nano Banana 3) | Fallback: OpenAI gpt-2.6
    - Short 40s video: Flow Gemini (Omni 1.2 Flash), 9:16, 360p, 8 clips x 5s (or 10 x 4s)
    - Voiceover: Google AI Studio Gemini 3.8 Flash TTS"""
    page = bundle.get("PAGE", {})
    nome = page.get("nome", "Oferta")
    niche = (bundle.get("niche") or nome).split("(")[0].strip()
    por = page.get("por", "")
    dores = page.get("dores") or [f"Travado em {niche}?"]
    sub = (page.get("sub") or f"Passo a passo prático de 7 dias em {niche}")[:120]

    flow_images = [
        {
            "type": "image",
            "model": "Nano Banana 3",
            "aspect_ratio": "9:16",
            "prompt": f"Vertical 9:16 high-contrast editorial cover visual for digital product '{nome}' in niche '{niche}', expressing the transformation from '{dores[0]}', studio lighting, clean composition, no text.",
        },
        {
            "type": "image",
            "model": "Nano Banana 3",
            "aspect_ratio": "9:16",
            "prompt": f"Minimalist lifestyle scene in 9:16 representing the daily 10-minute routine of '{nome}' ({niche}), warm tactile atmosphere, shallow depth of field, no text overlays.",
        },
        {
            "type": "image",
            "model": "Nano Banana 3",
            "aspect_ratio": "9:16",
            "prompt": f"Clean smartphone and digital workbook flatlay in 9:16 showcasing a practical 7-day checklist method for '{niche}', crisp modern design, no illegible text.",
        },
        {
            "type": "image",
            "model": "Nano Banana 3",
            "aspect_ratio": "9:16",
            "prompt": f"Before-and-after mood contrast in 9:16 for '{niche}': stressed clutter shifting toward calm clarity and confidence, cinematic soft lighting, no text.",
        },
        {
            "type": "image",
            "model": "Nano Banana 3",
            "aspect_ratio": "9:16",
            "prompt": f"Bold vertical 9:16 product bundle visualization for '{nome}' with digital guides and bonus checklists on an architectural stone desk, no text.",
        },
    ]

    clip_beats = [
        f"Close-up vertical shot evoking the frustration of '{dores[0]}' in '{niche}', moody natural window light, slow push-in camera, no text.",
        f"Subject pauses, takes a deep breath, and opens a digital checklist on a smartphone, warm morning sunlight shifting in, subtle handheld motion, no text.",
        f"Clean overhead tracking shot across a minimalist desk as structured 7-day plan cards organize neatly into place, crisp focus, no text.",
        f"Person calmly practicing the 10-minute daily ritual of '{nome}' in a peaceful home setting, soft dolly left, no text.",
        f"Detail shot of steady daily progress marks on a clean tracker, warm accent glow, shallow depth of field, no text.",
        f"Confident relaxed portrait in natural daylight showing visible relief and focus in '{niche}', slow orbit camera move, no text.",
        f"Dynamic vertical montage reveal of digital guides, templates, and bonus resources floating cleanly over a dark studio surface, no text.",
        f"Hero product frame of '{nome}' bathed in golden rim light holding steady for final CTA overlay, no burned-in text.",
    ]
    flow_video_40s = []
    for idx, prompt in enumerate(clip_beats, 1):
        sc = {
            "scene": idx,
            "type": "video",
            "model": "Omni 1.2 Flash",
            "aspect_ratio": "9:16",
            "resolution": "360p",
            "duration": 5,
            "on_screen_text": False,
            "prompt": prompt,
        }
        if idx > 1:
            sc["chain_previous"] = True
        flow_video_40s.append(sc)

    plan = {
        "policy": {
            "image_primary": "Flow Gemini · Nano Banana 3",
            "image_fallback": f"OpenAI Images · {os.environ.get('OPENAI_IMAGE_MODEL', 'gpt-2.6')}",
            "video_primary": "Flow Gemini · Omni 1.2 Flash",
            "video_aspect_ratio": "9:16",
            "video_resolution": "360p",
            "video_target_seconds": 40,
            "video_clips_spec": "8 to 10 frames/clips of 4s or 5s each (default 8 x 5s = 40s)",
            "voice_primary": "Google AI Studio · gemini-3.8-flash-tts",
        },
        "flow_images": flow_images,
        "flow_video_40s": flow_video_40s,
        "voice_ai_studio": {
            "provider": "Google AI Studio",
            "model": "gemini-3.8-flash-tts",
            "voice": "Kore",
            "style": "natural, clear and persuasive Brazilian Portuguese",
            "script": (
                f"Você ainda trava com {dores[0].rstrip('.?')}? "
                f"Conheça {nome}: {sub}. "
                f"Com apenas 10 minutos por dia durante 7 dias, você aplica um método direto ao ponto e já recebe checklists e bônus imediatos. "
                f"Toque abaixo e garanta o seu acesso hoje por {por or 'valor promocional'}."
            ),
        },
    }
    plan_path = os.path.join(out_dir, "flow_media_plan.json")
    open(plan_path, "w", encoding="utf-8").write(json.dumps(plan, ensure_ascii=False, indent=2))
    return plan_path

def generate_creatives(bundle, out_dir, url_prefix):
    """Generates 5 matched vertical image creatives + 5 matched 9:16 MP4 video creatives
    and writes flow_media_plan.json (Nano Banana 3 + Omni 1.2 Flash 360p 9:16 + AI Studio TTS)."""
    write_flow_media_plan(bundle, out_dir)
    media_dir = os.path.join(out_dir, "media")
    os.makedirs(media_dir, exist_ok=True)
    page = bundle["PAGE"]
    theme = bundle.get("THEME") or {}
    cor = theme.get("cor") or page.get("cor", "#f26b1d")
    cor2 = theme.get("cor2") or cor
    bg1 = theme.get("escuro") or "#0b0d12"
    motif = theme.get("motif", "editorial")
    fdisp = theme.get("font_display", "Poppins")
    nome = page.get("nome", "Oferta")
    niche = (bundle.get("niche") or nome).split("(")[0].strip()
    por = page.get("por", "")
    dores = page.get("dores") or [f"Travado em {niche}?"]

    angles = [
        ("Ângulo 1 · Dor Direta", dores[0], f"Resolva em 7 dias com {nome}", f"Comece hoje · {por}"),
        ("Ângulo 2 · Mecanismo", f"O método prático de {niche}", page.get("sub", "")[:90], f"10 min por dia · {por}"),
        ("Ângulo 3 · Sem Enrolação", "Pare de tentar dicas soltas", f"Passo a passo diário: {nome}", f"Pagamento único · {por}"),
        ("Ângulo 4 · Objeção", "Sem tempo para cursos longos?", "Missões práticas de 10 minutos direto no celular.", f"Acesso imediato · {por}"),
        ("Ângulo 5 · Oferta Direta", nome, f"7 aulas + checklists + bônus inclusos", f"Garantia total · {por}"),
    ]

    imgs, vids = [], []
    for idx, (badge, title, sub, foot) in enumerate(angles, 1):
        svg_name = f"ad-img-{idx}.svg"
        png_name = f"ad-img-{idx}.png"
        mp4_name = f"ad-vid-{idx}.mp4"
        svg_path = os.path.join(media_dir, svg_name)
        png_path = os.path.join(media_dir, png_name)
        mp4_path = os.path.join(media_dir, mp4_name)

        open(svg_path, "w", encoding="utf-8").write(_svg_card(928, 1152, badge, title, sub, foot, cor=cor, bg1=bg1, cor2=cor2, motif=motif, font_display=fdisp))
        _svg_to_png(svg_path, png_path, 720, 1280)

        # Optional live OpenAI upgrade on first 2 image creatives if key is configured
        if llm.has_key() and idx <= 2:
            try:
                ai_png = os.path.join(media_dir, f"ad-ai-{idx}.png")
                llm.generate_image(
                    f"Clean high-converting vertical social media ad background for digital product '{nome}' in niche '{niche}', modern editorial minimal aesthetic, bold contrast, no garbled text.",
                    size="1024x1536",
                    out_path=ai_png,
                )
                imgs.append(f"{url_prefix}/media/ad-ai-{idx}.png")
            except Exception:
                imgs.append(f"{url_prefix}/media/{svg_name}")
        else:
            imgs.append(f"{url_prefix}/media/{svg_name}")

        if _render_mp4(png_path, mp4_path, duration=3):
            vids.append(f"{url_prefix}/media/{mp4_name}")

    return imgs, vids
