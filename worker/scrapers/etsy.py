"""Etsy digital products scraper (Playwright).
Stops and reports on DataDome / CAPTCHA / bot check. Never bypasses it."""
import json, re, sys, time, argparse, os, urllib.parse
from datetime import date
from playwright.sync_api import sync_playwright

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

def scrape(niche="Budget planner (planilha de orçamento)", top=5, headless=True, out=None):
    query = NICHE_QUERIES.get(niche, niche)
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
        time.sleep(3)
        if is_blocked(page):
            os.makedirs("raw", exist_ok=True)
            page.screenshot(path="raw/etsy_blocked.png")
            b.close()
            raise Blocked("Etsy returned DataDome / CAPTCHA verification; stopping (no bypass).")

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
