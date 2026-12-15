"""Meta Ad Library public web scraper + sales-page extractor (Playwright).
Stops and reports on login wall / CAPTCHA / bot check. Never bypasses it."""
import json, re, sys, time, argparse, os, urllib.parse, collections
from datetime import date
from playwright.sync_api import sync_playwright

class Blocked(Exception):
    pass

def is_blocked(page):
    url = page.url.lower()
    if "checkpoint" in url or "login" in url:
        return True
    try:
        body = page.inner_text("body").lower()
    except Exception:
        body = ""
    return any(s in body for s in [
        "enter the characters", "security check", "temporarily blocked",
        "bloqueado temporariamente", "log in to continue", "faça login para continuar"
    ])

def dismiss_cookies(page):
    try:
        for sel in [
            "button:has-text('Allow all cookies')",
            "button:has-text('Permitir todos os cookies')",
            "button:has-text('Accept All')",
            "button:has-text('Aceitar tudo')",
            "div[role='dialog'] button[type='submit']",
        ]:
            btn = page.query_selector(sel)
            if btn and btn.is_visible():
                btn.click()
                time.sleep(1.5)
                return
    except Exception:
        pass

def scrape_ads(query="gelatina rosa", country="BR", max_cards=25, headless=True, out=None):
    q = urllib.parse.quote_plus(query)
    url = f"https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country={country}&q={q}&search_type=keyword_unordered&media_type=all"
    result = {"fonte": url, "query": query, "country": country, "coletado_em": date.today().isoformat(), "total_results_text": None, "ads": [], "offers": []}

    with sync_playwright() as p:
        b = p.chromium.launch(headless=headless)
        ctx = b.new_context(
            locale="pt-BR" if country == "BR" else "en-US",
            viewport={"width": 1440, "height": 900},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        )
        page = ctx.new_page()
        page.goto(url, wait_until="domcontentloaded", timeout=60000)
        time.sleep(4)
        dismiss_cookies(page)
        if is_blocked(page):
            os.makedirs("raw", exist_ok=True)
            page.screenshot(path="raw/meta_blocked.png")
            b.close()
            raise Blocked("Meta Ad Library asked for login or blocked access; stopping.")

        for _ in range(3):
            page.mouse.wheel(0, 1500)
            time.sleep(1.0)

        body = page.inner_text("body")
        m_tot = re.search(r"~?\s*([\d.,]+)\s+(?:resultados|results)", body, re.I)
        if m_tot:
            result["total_results_text"] = m_tot.group(0)

        # Extract advertiser blocks / active status markers
        # Meta Ad Library uses "Biblioteca ID:" or "Library ID:" blocks
        blocks = re.split(r"(?=(?:Identificação da biblioteca|Library ID):\s*\d+)", body)
        by_page = collections.Counter()
        seen_ids = set()
        for blk in blocks[1:]:
            id_m = re.search(r"(?:Identificação da biblioteca|Library ID):\s*(\d+)", blk)
            if not id_m:
                continue
            ad_id = id_m.group(1)
            if ad_id in seen_ids:
                continue
            seen_ids.add(ad_id)
            lines = [ln.strip() for ln in blk.splitlines() if ln.strip()]
            # Usually page name appears near "Patrocinado" / "Sponsored"
            advertiser = ""
            for idx, ln in enumerate(lines):
                if ln.lower() in ("patrocinado", "sponsored") and idx > 0:
                    advertiser = lines[idx - 1]
                    break
            if not advertiser and len(lines) > 3:
                advertiser = lines[3]
            start_m = re.search(r"(?:Veiculação iniciada em|Started running on)\s+([^\n]+)", blk)
            copy_lines = [ln for ln in lines if len(ln) > 30 and not any(x in ln.lower() for x in ("biblioteca", "library id", "veiculação", "started running", "patrocinado", "sponsored", "ver detalhes", "see ad details"))]
            copy_text = " ".join(copy_lines[:2])[:220]
            if advertiser:
                by_page[advertiser] += 1
            result["ads"].append({
                "id": ad_id,
                "advertiser": advertiser or "Anunciante",
                "started": start_m.group(1).strip() if start_m else None,
                "copy": copy_text,
            })
            if len(result["ads"]) >= max_cards:
                break

        for adv, cnt in by_page.most_common(10):
            sample_ad = next((a for a in result["ads"] if a["advertiser"] == adv), {})
            result["offers"].append({
                "advertiser": adv,
                "ads_sampled": cnt,
                "copy": sample_ad.get("copy", ""),
                "started": sample_ad.get("started"),
            })

        b.close()

    if out:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        json.dump(result, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return result

def scrape_sales_page(url, headless=True):
    info = {"url": url, "title": "", "headline": "", "subheadline": "", "prices": [], "ctas": [], "sections": []}
    with sync_playwright() as p:
        b = p.chromium.launch(headless=headless)
        ctx = b.new_context(viewport={"width": 1366, "height": 900})
        page = ctx.new_page()
        try:
            page.goto(url, wait_until="domcontentloaded", timeout=45000)
            time.sleep(2.5)
            info["title"] = page.title() or ""
            h1 = page.query_selector("h1")
            info["headline"] = h1.inner_text().strip() if h1 else ""
            h2s = [h.inner_text().strip() for h in page.query_selector_all("h2, h3")[:8]]
            info["sections"] = [h for h in h2s if h]
            body = page.inner_text("body")
            info["prices"] = list(dict.fromkeys(re.findall(r"(?:R\$|US\$|\$|€)\s*\d+(?:[.,]\d{2})?", body)))[:6]
            btns = [bt.inner_text().strip() for bt in page.query_selector_all("button, a.cta, a[class*='btn']")[:6]]
            info["ctas"] = [bt for bt in btns if bt and len(bt) < 60]
        except Exception as e:
            info["error"] = str(e)
        b.close()
    return info

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", default="gelatina rosa colageno")
    ap.add_argument("--country", default="BR")
    ap.add_argument("--max", type=int, default=25)
    ap.add_argument("--out", default="raw/meta_ads.json")
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args()
    try:
        r = scrape_ads(a.query, a.country, a.max, not a.show, a.out)
        print("TOTAL_TEXT:", r["total_results_text"], "ADS_EXTRACTED:", len(r["ads"]), "OFFERS:", len(r["offers"]))
        for o in r["offers"][:5]:
            print(" -", o["advertiser"], "| ads:", o["ads_sampled"], "|", o["copy"][:70])
    except Blocked as e:
        print("BLOCKED:", e)
        sys.exit(2)
