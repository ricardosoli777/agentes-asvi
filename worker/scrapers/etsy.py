"""Etsy digital products scraper (Official Etsy Open API v3 + Playwright fallback).
Stops and reports on DataDome / CAPTCHA / bot check. Never bypasses it."""
import json, re, sys, time, argparse, os, urllib.parse, urllib.request, urllib.error
from datetime import date
from playwright.sync_api import sync_playwright

_WORKER_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if _WORKER_DIR not in sys.path:
    sys.path.insert(0, _WORKER_DIR)

NICHE_QUERIES = {
    "Budget planner (planilha de orçamento)": "budget planner printable",
    "Digital planner (GoodNotes)": "digital planner goodnotes",
    "Convites editáveis": "editable invitation template",
    "Wall art imprimível": "printable wall art",
    "Planner de casamento": "wedding planner printable",
}

class Blocked(Exception):
    pass

def is_blocked(page):
    url = page.url.lower()
    title = (page.title() or "").lower()
    texts = []
    for f in page.frames:
        try:
            texts.append(f.inner_text("body").lower())
        except Exception:
            pass
    body = "\n".join(texts)
    if title.strip() == "etsy.com" and len(body.strip()) < 600:
        return True
    return any(s in url or s in title or s in body for s in [
        "captcha", "datadome", "geo.captcha-delivery.com", "verify you are human",
        "access to this page has been denied", "access is temporarily restricted",
        "unusual activity", "please enable js", "robot or human"
    ])

def _format_api_price(price_obj):
    if not isinstance(price_obj, dict):
        return None
    amount = price_obj.get("amount")
    divisor = price_obj.get("divisor") or 100
    currency = (price_obj.get("currency_code") or "USD").upper()
    if amount is None:
        return None
    val = amount / divisor
    if currency == "USD":
        return f"${val:.2f}"
    if currency == "BRL":
        return f"R$ {val:.2f}".replace(".", ",")
    return f"{currency} {val:.2f}"

def _is_digital_listing(it):
    if (it.get("listing_type") or "").lower() == "download":
        return True
    title = (it.get("title") or "").lower()
    tags = " ".join(str(t).lower() for t in (it.get("tags") or []))
    return any(w in title or w in tags for w in ("digital", "printable", "template", "planner", "pdf", "svg", "canva", "goodnotes"))

def _scrape_via_api(api_key, niche, query, top, log_cb=None):
    limit = min(max(top * 2, 10), 25)
    api_url = (
        "https://openapi.etsy.com/v3/application/listings/active"
        f"?keywords={urllib.parse.quote_plus(query)}&limit={limit}&sort_on=score&sort_order=desc"
    )
    req = urllib.request.Request(
        api_url,
        headers={
            "x-api-key": api_key,
            "Accept": "application/json",
            "User-Agent": "AgentesASVI/1.0",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            data = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        raise Blocked(f"Etsy API retornou HTTP {e.code} — verifique sua ETSY_API_KEY em ⚙️ Configurar APIs & Motores.")
    except Exception as e:
        raise Blocked(f"Falha ao consultar Etsy Open API v3: {e}")

    raw_results = data.get("results", []) or []
    digital_first = [it for it in raw_results if _is_digital_listing(it)]
    others = [it for it in raw_results if not _is_digital_listing(it)]
    ordered = (digital_first + others)[:top]

    items = []
    for it in ordered:
        lid = it.get("listing_id")
        shop_id = it.get("shop_id")
        items.append({
            "id": str(lid or ""),
            "title": (it.get("title") or "").strip(),
            "shop": f"Shop #{shop_id}" if shop_id else "Etsy Shop",
            "price": _format_api_price(it.get("price")),
            "bestseller": bool((it.get("num_favorers") or 0) >= 100 or (it.get("views") or 0) >= 1000),
            "popular_now": bool((it.get("num_favorers") or 0) >= 20),
            "thumbnail": None,
            "url": it.get("url") or (f"https://www.etsy.com/listing/{lid}" if lid else None),
        })

    if log_cb:
        log_cb(f"✓ Etsy Open API v3 retornou {len(items)} anúncios ativos", "ok")

    return {
        "fonte": f"https://www.etsy.com/search?q={urllib.parse.quote_plus(query)}",
        "niche": niche,
        "query": query,
        "coletado_em": date.today().isoformat(),
        "source_mode": "etsy_api_v3",
        "items": items,
    }

def scrape(niche="Budget planner (planilha de orçamento)", top=5, headless=True, out=None, assisted=False, wait_seconds=90, log_cb=None):
    def _log(msg, cls=""):
        if log_cb:
            log_cb(msg, cls)

    query = NICHE_QUERIES.get(niche, niche)
    try:
        import llm
        llm._load_env()
    except Exception:
        pass
    api_key = os.environ.get("ETSY_API_KEY", "").strip()
    if api_key:
        _log("> consultando Etsy Open API v3 (chave oficial)…")
        result = _scrape_via_api(api_key, niche, query, top, log_cb=log_cb)
        if out:
            os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
            json.dump(result, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        return result

    if assisted:
        headless = False
        _log("🪟 Abrindo janela visível do Etsy (modo assistido — sem precisar de loja/API)…")

    url = f"https://www.etsy.com/search?q={urllib.parse.quote_plus(query)}&order=most_relevant"
    result = {"fonte": url, "niche": niche, "query": query, "coletado_em": date.today().isoformat(), "items": []}

    with sync_playwright() as p:
        b = p.chromium.launch(headless=headless)
        ctx = b.new_context(
            locale="en-US",
            viewport={"width": 1440, "height": 900},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        )
        page = ctx.new_page()
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        time.sleep(2.5)
        if is_blocked(page):
            if assisted:
                _log("⚠ Verificação humana do Etsy detectada na janela do Chromium — complete a verificação na janela aberta (aguardando até 90s)…", "y")
                deadline = time.time() + wait_seconds
                while time.time() < deadline:
                    time.sleep(2)
                    try:
                        if not is_blocked(page):
                            break
                    except Exception:
                        raise Blocked("Janela do Etsy foi fechada antes da conclusão da verificação.")
                try:
                    still_blocked = is_blocked(page)
                except Exception:
                    raise Blocked("Janela do Etsy foi fechada antes da conclusão da verificação.")
                if still_blocked:
                    raw_dir = os.path.join(_WORKER_DIR, "raw")
                    os.makedirs(raw_dir, exist_ok=True)
                    page.screenshot(path=os.path.join(raw_dir, "etsy_blocked.png"))
                    b.close()
                    raise Blocked(f"Tempo esgotado ({wait_seconds}s) aguardando a verificação na janela do Etsy.")
                _log("✓ Verificação concluída! Coletando produtos digitais do Etsy…", "ok")
                time.sleep(2.5)
            else:
                raw_dir = os.path.join(_WORKER_DIR, "raw")
                os.makedirs(raw_dir, exist_ok=True)
                page.screenshot(path=os.path.join(raw_dir, "etsy_blocked.png"))
                b.close()
                raise Blocked("Etsy exibiu verificação DataDome. Configure sua ETSY_API_KEY oficial em ⚙️ Configurar APIs & Motores para liberar a busca direta sem bloqueio.")

        for _ in range(3):
            page.mouse.wheel(0, 1400)
            time.sleep(0.7)

        cards = page.query_selector_all("div.v2-listing-card, li.wt-list-unstyled div[data-listing-id]")
        seen = set()
        for c in cards:
            lid = c.get_attribute("data-listing-id")
            if lid and lid in seen:
                continue
            if lid:
                seen.add(lid)
            a = c.query_selector("a.listing-link")
            href = a.get_attribute("href") if a else None
            title_el = c.query_selector("h3")
            title = title_el.inner_text().strip() if title_el else ""
            if not title:
                continue
            price_el = c.query_selector("span.currency-value")
            sym_el = c.query_selector("span.currency-symbol")
            price = ((sym_el.inner_text().strip() if sym_el else "") + (price_el.inner_text().strip() if price_el else "")) or None
            shop_el = c.query_selector("p.wt-text-caption span, span.wt-text-caption")
            shop = shop_el.inner_text().strip() if shop_el else ""
            img_el = c.query_selector("img")
            img = img_el.get_attribute("src") if img_el else None
            text = c.inner_text()
            bestseller = "bestseller" in text.lower() or "mais vendido" in text.lower()
            popular = "popular now" in text.lower() or "populares agora" in text.lower()
            result["items"].append({
                "id": lid,
                "title": title,
                "shop": shop,
                "price": price,
                "bestseller": bestseller,
                "popular_now": popular,
                "thumbnail": img,
                "url": href.split("?")[0] if href else None,
            })
            if len(result["items"]) >= top:
                break
        b.close()

    if not result["items"]:
        raise Blocked("Etsy não retornou anúncios para esta busca (verificação pendente ou página vazia).")

    if out:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        json.dump(result, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return result

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--niche", default="Budget planner (planilha de orçamento)")
    ap.add_argument("--top", type=int, default=5)
    ap.add_argument("--out", default="raw/etsy.json")
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args()
    try:
        r = scrape(a.niche, a.top, not a.show, a.out)
        print("ITEMS:", len(r["items"]))
        print(json.dumps(r, ensure_ascii=False, indent=2)[:2500])
    except Blocked as e:
        print("BLOCKED:", e)
        sys.exit(2)
