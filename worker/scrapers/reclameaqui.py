"""Reclame Aqui segment & complaints scraper (Playwright).
Stops and reports on Cloudflare / CAPTCHA / bot check. Never bypasses it."""
import json, re, sys, time, argparse, os, urllib.parse
from datetime import date
from playwright.sync_api import sync_playwright

SEGMENT_URLS = {
    "Cursos de Idiomas": "https://www.reclameaqui.com.br/segmentos/educacao/cursos-de-idiomas/",
    "Suplementos Alimentares": "https://www.reclameaqui.com.br/segmentos/saude/suplementos-alimentares/",
    "Educação a Distância": "https://www.reclameaqui.com.br/segmentos/educacao/educacao-a-distancia/",
    "Cursos Profissionalizantes": "https://www.reclameaqui.com.br/segmentos/educacao/cursos-profissionalizantes/",
    "Cosméticos (e-commerce)": "https://www.reclameaqui.com.br/segmentos/moda-e-beleza/cosmeticos/",
}

class Blocked(Exception):
    pass

def is_blocked(page):
    title = (page.title() or "").lower()
    try:
        body = page.inner_text("body").lower()
    except Exception:
        body = ""
    return any(s in title or s in body for s in [
        "just a moment", "um momento", "attention required", "cloudflare", "verify you are human",
        "checking your browser", "access denied", "não sou um robô", "pardon our interruption",
        "verificação de segurança", "proteção contra bots", "não é um bot", "ray id:"
    ])

def scrape(segment="Cursos de Idiomas", top=5, headless=True, out=None, assisted=False, wait_seconds=90, log_cb=None):
    def _log(msg, cls=""):
        if log_cb:
            log_cb(msg, cls)

    if assisted:
        headless = False
        _log("🪟 Abrindo janela visível do Reclame Aqui (modo assistido)…")

    url = SEGMENT_URLS.get(segment)
    if not url:
        q = urllib.parse.quote_plus(segment)
        url = f"https://www.reclameaqui.com.br/busca/?q={q}"
    result = {"fonte": url, "segmento": segment, "coletado_em": date.today().isoformat(), "items": []}

    with sync_playwright() as p:
        b = p.chromium.launch(headless=headless)
        ctx = b.new_context(
            locale="pt-BR",
            viewport={"width": 1440, "height": 900},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        )
        page = ctx.new_page()
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        time.sleep(2.5)
        if is_blocked(page):
            if assisted:
                _log("⚠ Cloudflare detectado na janela do Chromium — marque a caixa 'Confirmar que é humano' na janela aberta (aguardando até 90s)…", "y")
                deadline = time.time() + wait_seconds
                while time.time() < deadline:
                    time.sleep(2)
                    try:
                        if not is_blocked(page):
                            break
                    except Exception:
                        raise Blocked("Janela do Reclame Aqui foi fechada antes da conclusão da verificação Cloudflare.")
                try:
                    still_blocked = is_blocked(page)
                except Exception:
                    raise Blocked("Janela do Reclame Aqui foi fechada antes da conclusão da verificação Cloudflare.")
                if still_blocked:
                    raw_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raw")
                    os.makedirs(raw_dir, exist_ok=True)
                    page.screenshot(path=os.path.join(raw_dir, "reclameaqui_blocked.png"))
                    b.close()
                    raise Blocked(f"Tempo esgotado ({wait_seconds}s) aguardando a verificação Cloudflare na janela do Reclame Aqui.")
                _log("✓ Verificação humana concluída! Coletando empresas e reclamações…", "ok")
                time.sleep(2.5)
            else:
                raw_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raw")
                os.makedirs(raw_dir, exist_ok=True)
                page.screenshot(path=os.path.join(raw_dir, "reclameaqui_blocked.png"))
                b.close()
                raise Blocked("Reclame Aqui exibiu verificação Cloudflare; parando (sem burlar).")

        for _ in range(3):
            page.mouse.wheel(0, 1200)
            time.sleep(0.8)

        if is_blocked(page):
            raw_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "raw")
            os.makedirs(raw_dir, exist_ok=True)
            page.screenshot(path=os.path.join(raw_dir, "reclameaqui_blocked.png"))
            b.close()
            raise Blocked("Reclame Aqui exibiu verificação Cloudflare; parando (sem burlar).")

        # Try extracting company cards from segment ranking or search results
        cards = page.query_selector_all("a[href*='/empresa/'], div[data-testid*='company'], li[class*='rank']")
        seen = set()
        for c in cards:
            href = c.get_attribute("href")
            if not href:
                a = c.query_selector("a[href*='/empresa/']")
                href = a.get_attribute("href") if a else ""
            if not href or "/empresa/" not in href:
                continue
            slug = href.split("/empresa/")[1].strip("/").split("/")[0]
            if not slug or slug in seen:
                continue
            seen.add(slug)
            text = c.inner_text().strip()
            lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
            name = lines[0] if lines else slug.replace("-", " ").title()
            score_m = re.search(r"(\d+[.,]\d+)\s*/\s*10", text)
            rec_m = re.search(r"([\d.]+)\s*reclama", text, re.I)
            result["items"].append({
                "rank": f"{len(result['items']) + 1}º",
                "name": name,
                "slug": slug,
                "score": score_m.group(1) if score_m else None,
                "complaints": int(rec_m.group(1).replace(".", "")) if rec_m else None,
                "snippet": " · ".join(lines[:4]),
                "url": f"https://www.reclameaqui.com.br/empresa/{slug}/",
            })
            if len(result["items"]) >= top:
                break

        # Visit top 2 companies to collect recent complaint titles if not blocked
        for it in result["items"][:2]:
            try:
                page.goto(it["url"] + "lista-reclamacoes/", wait_until="domcontentloaded", timeout=45000)
                time.sleep(2.5)
                if is_blocked(page):
                    break
                titles = []
                for h in page.query_selector_all("a[href*='/empresa/'] h4, h4[data-testid*='title'], a[id*='complains'] h4")[:4]:
                    t = h.inner_text().strip()
                    if t:
                        titles.append(t)
                it["recent_complaints"] = titles
            except Exception:
                it["recent_complaints"] = []

        b.close()

    if not result["items"]:
        raise Blocked("Reclame Aqui não retornou empresas para este segmento (bloqueio Cloudflare ou página vazia).")

    if out:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        json.dump(result, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return result

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--segment", default="Cursos de Idiomas")
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--out", default="raw/reclameaqui.json")
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args()
    try:
        r = scrape(a.segment, a.top, not a.show, a.out)
        print("ITEMS:", len(r["items"]))
        print(json.dumps(r, ensure_ascii=False, indent=2)[:2500])
    except Blocked as e:
        print("BLOCKED:", e)
        sys.exit(2)
