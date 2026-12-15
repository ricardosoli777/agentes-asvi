"""PDF → Members Area generator.
Extracts PDF pages via PyMuPDF (fitz), renders pg-1.jpg..pg-N.jpg (331x468),
builds window.CURSO (conteudo.js) using OpenAI when OPENAI_API_KEY is available (or deterministic fallback),
and outputs a complete runnable members area reusing app/pdf/membros/ unchanged."""
import argparse, json, os, re, shutil, sys
import fitz  # PyMuPDF

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import llm

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ORIG_MEMBROS = os.path.join(ROOT, "app", "pdf", "membros")

def slugify(s):
    s = re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
    return s or "curso"

def render_pages(pdf_path, media_dir):
    doc = fitz.open(pdf_path)
    pages_text = []
    paginas = []
    for i, page in enumerate(doc, 1):
        txt = page.get_text("text").strip()
        pages_text.append({"page": i, "text": txt})
        # Render thumbnail scaled to 331x468
        rect = page.rect
        sx = 331.0 / max(rect.width, 1)
        sy = 468.0 / max(rect.height, 1)
        pix = page.get_pixmap(matrix=fitz.Matrix(sx, sy), alpha=False)
        fname = f"pg-{i}.jpg"
        pix.save(os.path.join(media_dir, fname))
        paginas.append(f"media/{fname}")
    doc.close()
    return pages_text, paginas

def fallback_curso(nome, sub, pdf_filename, paginas, pages_text):
    icons = ["📘", "🚀", "⏱️", "🧩", "🏆"]
    # Group content pages (skip cover page 1 if >= 4 pages)
    content = pages_text[1:] if len(pages_text) >= 4 else pages_text
    # Up to 5 chapters
    chunk_size = max(1, (len(content) + 4) // 5)
    caps = []
    for idx in range(0, len(content), chunk_size):
        if len(caps) >= 5:
            break
        grp = content[idx:idx + chunk_size]
        p_num = grp[0]["page"]
        lines = [ln.strip() for p in grp for ln in p["text"].splitlines() if len(ln.strip()) > 6]
        title = lines[0][:42] if lines else f"Capítulo {len(caps) + 1}"
        key_pt = lines[1][:120] if len(lines) > 1 else f"Princípio essencial da página {p_num}."
        steps = [[f"Passo {j+1}", ln[:95]] for j, ln in enumerate(lines[2:5])] or [["Passo 1", "Leia o resumo da página e aplique hoje."]]
        slides = []
        if len(caps) == 0:
            slides.append({"t": "video"})
        slides += [
            {"t": "big", "k": "Ideia central", "h": f"<mark>{title}</mark>", "p": key_pt},
            {"t": "chart", "k": "Impacto prático", "h": "Aplicação diária vs. teoria", "barras": [["Só leitura", 28, "#c9d9cf"], ["Aplicando", 92, "#2f9e6b"]], "nota": "Ilustração do princípio do capítulo."},
            {"t": "linha", "k": "Passo a passo", "h": "O que fazer", "itens": steps},
            {"t": "regra", "h": lines[2][:70] if len(lines) > 2 else "Consistência vence intensidade."},
            {"t": "quiz", "q": f"Qual é o foco principal de “{title}”?", "ops": ["Pular direto para o fim", key_pt[:65], "Não praticar nada"], "ok": 1, "exp": key_pt},
        ]
        if len(caps) == 0:
            slides.append({"t": "quiz", "q": "Como aproveitar melhor este capítulo?", "ops": ["Aplicar um passo por vez", "Deixar para depois", "Ignorar o exercício"], "ok": 0, "exp": "A prática guiada fixa o aprendizado."})
        caps.append({
            "id": f"c{len(caps) + 1}",
            "icone": icons[len(caps) % len(icons)],
            "titulo": title,
            "dias": f"Página {p_num}",
            "pagina": p_num,
            "videos": [],
            "slides": slides,
        })

    return {
        "nome": nome,
        "sub": sub,
        "pdf": f"media/{pdf_filename}",
        "paginas": paginas,
        "video1": {"narrado": "/midia/nyahi5FM4t_PrWaZcXE2LfwjmtTjVybw.mp4", "mudo": "media/aula1-fundo.mp4", "poster": "media/aula1-capa.jpg"},
        "capitulos": caps,
    }

def build_pdf_members(pdf_path, slug=None, out_root=None):
    if not os.path.exists(pdf_path):
        raise FileNotFoundError(pdf_path)
    base_name = os.path.splitext(os.path.basename(pdf_path))[0]
    slug = slug or slugify(base_name)
    out_dir = os.path.join(out_root or os.path.join(ROOT, "worker", "out", "pdf"), slug)
    media_dir = os.path.join(out_dir, "media")
    os.makedirs(media_dir, exist_ok=True)

    # Copy original UI shell unchanged
    for fname in ("index.html", "membros.css", "membros.js"):
        shutil.copy2(os.path.join(ORIG_MEMBROS, fname), os.path.join(out_dir, fname))
    # Copy fallback video/poster assets if present
    for fname in ("aula1-capa.jpg", "aula1-fundo.mp4"):
        src = os.path.join(ORIG_MEMBROS, "media", fname)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(media_dir, fname))

    pdf_filename = os.path.basename(pdf_path)
    shutil.copy2(pdf_path, os.path.join(media_dir, pdf_filename))
    pages_text, paginas = render_pages(pdf_path, media_dir)

    first_lines = [ln.strip() for ln in pages_text[0]["text"].splitlines() if len(ln.strip()) > 3] if pages_text else []
    nome = first_lines[0][:50] if first_lines else base_name.replace("-", " ").title()
    sub = first_lines[1][:90] if len(first_lines) > 1 else f"Guia interativo gerado a partir de {len(paginas)} páginas"

    mode = "offline_fallback"
    curso = None
    if llm.has_key():
        try:
            res = llm.generate_json(
                "Você transforma PDFs em áreas de membros interativas em PT-BR no formato exato de window.CURSO.",
                "Transforme estas páginas extraídas do PDF em JSON com chaves {nome, sub, capitulos}. "
                "Cada capitulo tem {id, icone, titulo, dias, pagina, videos:[], slides:[...]}. "
                "Use slides variados: video (só no c1), big, chart, cards, linha, regra, contador, escada, e exatamente 6 slides quiz ao todo.\n"
                + json.dumps(pages_text, ensure_ascii=False)[:10000],
                "{nome, sub, capitulos}",
            )
            if isinstance(res, dict) and res.get("capitulos"):
                curso = {
                    "nome": res.get("nome", nome),
                    "sub": res.get("sub", sub),
                    "pdf": f"media/{pdf_filename}",
                    "paginas": paginas,
                    "video1": {"narrado": "/midia/nyahi5FM4t_PrWaZcXE2LfwjmtTjVybw.mp4", "mudo": "media/aula1-fundo.mp4", "poster": "media/aula1-capa.jpg"},
                    "capitulos": res["capitulos"],
                }
                mode = "openai"
        except Exception:
            pass

    if not curso:
        curso = fallback_curso(nome, sub, pdf_filename, paginas, pages_text)

    conteudo_path = os.path.join(out_dir, "conteudo.js")
    with open(conteudo_path, "w", encoding="utf-8") as f:
        f.write(f"// Conteúdo gerado automaticamente ({mode}) a partir de {pdf_filename} ({len(paginas)} páginas).\n")
        f.write("window.CURSO = " + json.dumps(curso, ensure_ascii=False, indent=2) + ";\n")

    return {
        "mode": mode,
        "slug": slug,
        "pages": len(paginas),
        "chapters": len(curso["capitulos"]),
        "out_dir": out_dir,
        "conteudo_js": conteudo_path,
    }

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("pdf", nargs="?", default=os.path.join(ORIG_MEMBROS, "media", "protocolo-sozinho-e-tranquilo.pdf"))
    ap.add_argument("--slug", default=None)
    a = ap.parse_args()
    r = build_pdf_members(a.pdf, a.slug)
    print(json.dumps(r, ensure_ascii=False, indent=2))
