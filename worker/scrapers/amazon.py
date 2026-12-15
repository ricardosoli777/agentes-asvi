"""Amazon Best Sellers scraper (Playwright). Output matches AGENT.results.items for the 'amazon' agent.
Stops and reports on CAPTCHA / robot check. Never bypasses it."""
import json, re, sys, time, argparse, os, urllib.parse
from datetime import date
from playwright.sync_api import sync_playwright

COUNTRIES = {
    "us": ("amazon.com", "en-US"),
    "br": ("amazon.com.br", "pt-BR"),
    "gb": ("amazon.co.uk", "en-GB"),
    "es": ("amazon.es", "es-ES"),
    "mx": ("amazon.com.mx", "es-MX"),
    "fr": ("amazon.fr", "fr-FR"),
    "de": ("amazon.de", "de-DE"),
}

# Mapped Best Sellers book browse-nodes per country and niche (US verified; others use fallback search if unmapped)
NICHE_NODES = {
    "us": {
        "Self-Help (Autoajuda)": "4736",
        "Parenting (Criação de filhos)": "11401",
        "Personal Finance (Finanças)": "2717",
        "Diets & Weight Loss": "4613",
        "Relationships (Relacionamentos)": "4729",
    },
    # On BR, use exact Portuguese popularity-ranked book search so every niche returns 100% on-topic PT-BR titles
    "br": {},
    "gb": {"Self-Help (Autoajuda)": "275645", "Personal Finance (Finanças)": "268167"},
    "es": {"Self-Help (Autoajuda)": "902503031"},
    "mx": {"Self-Help (Autoajuda)": "9565864011"},
    "fr": {"Self-Help (Autoajuda)": "301987"},
    "de": {"Self-Help (Autoajuda)": "536302"},
}

NICHE_KEYWORDS = {
    "Self-Help (Autoajuda)": {"us": "self help", "br": "autoajuda desenvolvimento pessoal", "gb": "self help", "es": "autoayuda", "mx": "autoayuda", "fr": "développement personnel", "de": "ratgeber"},
    "Parenting (Criação de filhos)": {"us": "parenting", "br": "criação de filhos maternidade paternidade", "gb": "parenting", "es": "crianza", "mx": "crianza", "fr": "parentalité", "de": "erziehung"},
    "Personal Finance (Finanças)": {"us": "personal finance", "br": "finanças pessoais investimentos", "gb": "personal finance", "es": "finanzas personales", "mx": "finanzas personales", "fr": "finances personnelles", "de": "finanzen"},
    "Diets & Weight Loss": {"us": "weight loss diet", "br": "dieta emagrecimento nutrição", "gb": "weight loss", "es": "dieta adelgazar", "mx": "dieta", "fr": "régime minceur", "de": "abnehmen diät"},
    "Relationships (Relacionamentos)": {"us": "relationships", "br": "relacionamento amoroso casal", "gb": "relationships", "es": "relaciones de pareja", "mx": "relaciones", "fr": "relations amoureuses", "de": "beziehung"},
    "Produtos Digitais": {"us": "digital products online business", "br": "produtos digitais infoprodutos marketing digital", "gb": "digital products", "es": "productos digitales", "mx": "productos digitales", "fr": "produits numériques", "de": "digitale produkte"},
    "Software": {"us": "software engineering development", "br": "engenharia de software programação", "gb": "software engineering", "es": "ingeniería de software", "mx": "desarrollo de software", "fr": "génie logiciel", "de": "softwareentwicklung"},
    "SaaS": {"us": "saas software as a service business", "br": "saas negócios digitais startups", "gb": "saas business", "es": "saas negocios digitales", "mx": "saas negocios", "fr": "saas entreprise", "de": "saas geschäftsmodell"},
}

class Blocked(Exception):
    pass

def is_blocked(page):
    t = page.content().lower()
    return any(s in t for s in [
        "captcha", "robot check", "enter the characters you see",
        "digite os caracteres", "api-services-support@amazon",
        "sorry, we just need to make sure you're not a robot"
    ])

def parse_num(s):
    if not s: return None
    s = re.sub(r"[^\d,\.]", "", s)
    if not s: return None
    if s.count(",") and s.count("."):
        s = s.replace(",", "") if s.rfind(".") > s.rfind(",") else s.replace(".", "").replace(",", ".")
    elif s.count(",") and re.search(r",\d{3}$", s): s = s.replace(",", "")
    elif s.count(".") and re.search(r"\.\d{3}$", s): s = s.replace(".", "")
    else: s = s.replace(",", ".")
    try: return float(s)
    except ValueError: return None

def resolve_niche(country, niche, node=None):
    if node:
        return node, None
    mapped = NICHE_NODES.get(country, {}).get(niche)
    if mapped:
        return mapped, None
    kw = NICHE_KEYWORDS.get(niche, {}).get(country) or niche
    return None, kw

def extract_reviews(card, is_search=False):
    # First check explicit review-count spans/links (avoids matching star ratings like "4,6")
    for sel in (
        "a[href*='product-reviews'] span",
        "a[href*='#customerReviews'] span",
        "span.a-size-base.s-underline-text",
        "a[aria-label*='avalia'] span",
        "a[aria-label*='rating'] span",
    ):
        for el in card.query_selector_all(sel):
            t = el.inner_text().strip().strip("()")
            if re.fullmatch(r"[\d.,\s]+", t) and re.search(r"\d", t):
                # In search results, rating is "4,6" (1 digit, comma/dot, 1 digit) — never confuse with review count
                if is_search and re.fullmatch(r"\d[.,]\d", t):
                    continue
                val = parse_num(t)
                if val is not None:
                    return int(val) if val >= 1 and float(val).is_integer() else val
    for el in card.query_selector_all("div.a-icon-row a span.a-size-small, div.a-icon-row span.a-size-small, span.a-size-small"):
        t = el.inner_text().strip().strip("()")
        if re.fullmatch(r"[\d.,\s]+", t) and re.search(r"\d", t):
            if re.fullmatch(r"\d[.,]\d", t):
                continue
            val = parse_num(t)
            if val is not None:
                return int(val)
    return None

def scrape(country="us", node=None, niche="Self-Help (Autoajuda)", top=12, headless=True, out=None):
    domain, lang = COUNTRIES.get(country, COUNTRIES["us"])
    resolved_node, search_kw = resolve_niche(country, niche, node)
    if resolved_node:
        url = f"https://www.{domain}/gp/bestsellers/books/{resolved_node}"
        mode = "bestsellers"
    else:
        q = urllib.parse.quote_plus(search_kw)
        url = f"https://www.{domain}/s?k={q}&i=stripbooks&s=exact-aware-popularity-rank"
        mode = "search_fallback"

    result = {"fonte": url, "mode": mode, "coletado_em": date.today().isoformat(), "pais": country, "niche": niche, "items": []}
    with sync_playwright() as p:
        b = p.chromium.launch(headless=headless)
        ctx = b.new_context(
            locale=lang,
            viewport={"width": 1440, "height": 900},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        )
        page = ctx.new_page()
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        time.sleep(2.5)
        if is_blocked(page):
            os.makedirs("raw", exist_ok=True)
            page.screenshot(path="raw/amazon_blocked.png")
            b.close()
            raise Blocked("Amazon returned a robot check; stopping (no bypass).")

        for _ in range(6):
            page.mouse.wheel(0, 1800)
            time.sleep(0.5)

        if mode == "bestsellers":
            cards = page.query_selector_all("div#gridItemRoot") or page.query_selector_all("li.zg-item-immersion")
            if not cards:
                kw = NICHE_KEYWORDS.get(niche, {}).get(country) or niche
                url = f"https://www.{domain}/s?k={urllib.parse.quote_plus(kw)}&i=stripbooks&s=exact-aware-popularity-rank"
                result["fonte"] = url
                result["mode"] = "search_fallback"
                page.goto(url, wait_until="domcontentloaded", timeout=60000)
                time.sleep(2.5)
                if is_blocked(page):
                    os.makedirs("raw", exist_ok=True)
                    page.screenshot(path="raw/amazon_blocked.png")
                    b.close()
                    raise Blocked("Amazon returned a robot check; stopping (no bypass).")
                cards = page.query_selector_all("div[data-component-type='s-search-result']")
        else:
            cards = page.query_selector_all("div[data-component-type='s-search-result']")

        seen = set()
        for idx, c in enumerate(cards, 1):
            if len(result["items"]) >= top:
                break
            def txt(sel):
                e = c.query_selector(sel)
                return e.inner_text().strip() if e else None

            if result["mode"] == "bestsellers":
                rank = txt("span.zg-bdg-text") or f"#{idx}"
                title = txt("div[class*='p13n-sc-css-line-clamp']") or txt("a span div") or txt("a.a-link-normal span div")
                author = txt("div.a-row.a-size-small a") or txt("div.a-row.a-size-small") or txt("a.a-size-small.a-link-child")
                rating_el = c.query_selector("i.a-icon-star-small span.a-icon-alt, i.a-icon-star span.a-icon-alt")
                rating_str = rating_el.inner_text() if rating_el else None
                reviews = extract_reviews(c, is_search=False)
                img_el = c.query_selector("img")
                img = img_el.get_attribute("src") if img_el else None
                link_el = c.query_selector("a.a-link-normal")
                link = link_el.get_attribute("href") if link_el else None
            else:
                rank = f"#{len(result['items']) + 1}"
                title = (
                    txt("div[data-cy='title-recipe'] h2 span")
                    or txt("h2 a span")
                    or txt("h2 span")
                    or txt("a.a-link-normal span.a-text-normal")
                )
                author_row = txt("div[data-cy='title-recipe'] div.a-row.a-size-base") or txt("div.a-row.a-size-base.a-color-secondary") or ""
                author = re.sub(r"^(?:por|by|de|par|von)\s+", "", author_row, flags=re.I).split("|")[0].strip()
                if not author or author.lower() in ("por", "by", "de"):
                    author = txt("div[data-cy='title-recipe'] div.a-row a.a-size-base") or ""
                rating_el = c.query_selector("span.a-icon-alt")
                rating_str = rating_el.inner_text() if rating_el else None
                reviews = extract_reviews(c, is_search=True)
                img_el = c.query_selector("img.s-image")
                img = img_el.get_attribute("src") if img_el else None
                link_el = c.query_selector("h2 a, div[data-cy='title-recipe'] a.a-link-normal")
                link = link_el.get_attribute("href") if link_el else None

            if not title:
                continue
            key = (link or title).split("/ref=")[0]
            if key in seen:
                continue
            seen.add(key)
            result["items"].append({
                "rank": rank,
                "title": title,
                "author": author,
                "rating": parse_num(rating_str.split(" ")[0]) if rating_str else None,
                "reviews": reviews,
                "cover": img,
                "url": (f"https://www.{domain}" + link.split("?")[0]) if link and link.startswith("/") else link,
            })
        b.close()

    if out:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        json.dump(result, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return result

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--country", default="us")
    ap.add_argument("--node", default=None)
    ap.add_argument("--niche", default="Self-Help (Autoajuda)")
    ap.add_argument("--top", type=int, default=12)
    ap.add_argument("--out", default="raw/amazon_us_4736.json")
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args()
    try:
        r = scrape(a.country, a.node, a.niche, a.top, not a.show, a.out)
        print(json.dumps(r, ensure_ascii=False, indent=2)[:2500])
        print("ITEMS", len(r["items"]), "REVIEWS_PRESENT", sum(1 for i in r["items"] if i["reviews"] is not None))
    except Blocked as e:
        print("BLOCKED:", e)
        sys.exit(2)
