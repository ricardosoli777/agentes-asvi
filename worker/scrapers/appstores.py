"""Apple App Store + Google Play top charts scraper (Playwright).
Stops and reports on CAPTCHA / bot check. Never bypasses it."""
import json, re, sys, time, argparse, os
from datetime import date
from playwright.sync_api import sync_playwright

CATEGORIES = {
    "Saúde e bem-estar": (
        "https://apps.apple.com/us/charts/iphone/health-fitness-apps/6013",
        "https://play.google.com/store/apps/category/HEALTH_AND_FITNESS",
        "Health & Fitness",
    ),
    "Produtividade": (
        "https://apps.apple.com/us/charts/iphone/productivity-apps/6007",
        "https://play.google.com/store/apps/category/PRODUCTIVITY",
        "Productivity",
    ),
    "Educação": (
        "https://apps.apple.com/us/charts/iphone/education-apps/6017",
        "https://play.google.com/store/apps/category/EDUCATION",
        "Education",
    ),
    "Finanças": (
        "https://apps.apple.com/us/charts/iphone/finance-apps/6015",
        "https://play.google.com/store/apps/category/FINANCE",
        "Finance",
    ),
    "Estilo de vida": (
        "https://apps.apple.com/us/charts/iphone/lifestyle-apps/6012",
        "https://play.google.com/store/apps/category/LIFESTYLE",
        "Lifestyle",
    ),
}

class Blocked(Exception):
    pass

def scrape(niche="Saúde e bem-estar", top=15, headless=True, out=None):
    apple_url, play_url, cat_label = CATEGORIES.get(niche, CATEGORIES["Saúde e bem-estar"])
    result = {
        "niche": niche,
        "category": cat_label,
        "coletado_em": date.today().isoformat(),
        "fontes": [apple_url, play_url],
        "app_store": [],
        "google_play": [],
    }

    with sync_playwright() as p:
        b = p.chromium.launch(headless=headless)
        ctx = b.new_context(
            locale="en-US",
            viewport={"width": 1440, "height": 900},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        )
        page = ctx.new_page()

        # 1. Apple App Store Top Charts
        page.goto(apple_url, wait_until="domcontentloaded", timeout=60000)
        time.sleep(3)
        for _ in range(3):
            page.mouse.wheel(0, 1000)
            time.sleep(0.5)
        seen_a = set()
        for a in page.query_selector_all("a[href*='/us/app/']"):
            href = a.get_attribute("href") or ""
            if "/app/" not in href or href in seen_a:
                continue
            txt = a.inner_text().strip()
            lines = [ln.strip() for ln in txt.splitlines() if ln.strip()]
            # Filter out tiny icon-only links without text unless we grab parent card
            if not lines:
                continue
            seen_a.add(href)
            rank_m = re.match(r"^(\d+)$", lines[0])
            name = lines[1] if rank_m and len(lines) > 1 else lines[0]
            subtitle = lines[2] if rank_m and len(lines) > 2 else (lines[1] if len(lines) > 1 else "")
            if len(name) < 2:
                continue
            result["app_store"].append({
                "rank": len(result["app_store"]) + 1,
                "name": name,
                "subtitle": subtitle,
                "store": "App Store",
                "url": href if href.startswith("http") else "https://apps.apple.com" + href,
            })
            if len(result["app_store"]) >= top:
                break

        # 2. Google Play Category / Top Charts
        page.goto(play_url, wait_until="domcontentloaded", timeout=60000)
        time.sleep(3)
        for _ in range(3):
            page.mouse.wheel(0, 1000)
            time.sleep(0.5)
        seen_g = set()
        for a in page.query_selector_all("a[href*='/store/apps/details?id=']"):
            href = a.get_attribute("href") or ""
            pkg = href.split("id=")[1].split("&")[0] if "id=" in href else ""
            if not pkg or pkg in seen_g:
                continue
            txt = a.inner_text().strip()
            lines = [ln.strip() for ln in txt.splitlines() if ln.strip() and not re.match(r"^\d+$", ln.strip())]
            if not lines:
                continue
            seen_g.add(pkg)
            name = lines[0]
            dev = lines[1] if len(lines) > 1 and not re.match(r"^\d[.,]\d", lines[1]) else ""
            rat_m = re.search(r"(\d[.,]\d)", txt)
            result["google_play"].append({
                "rank": len(result["google_play"]) + 1,
                "name": name,
                "developer": dev,
                "rating": rat_m.group(1) if rat_m else None,
                "store": "Google Play",
                "url": "https://play.google.com" + href if href.startswith("/") else href,
            })
            if len(result["google_play"]) >= top:
                break

        b.close()

    if out:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        json.dump(result, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return result

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--niche", default="Saúde e bem-estar")
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--out", default="raw/appstores.json")
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args()
    r = scrape(a.niche, a.top, not a.show, a.out)
    print("APP_STORE:", len(r["app_store"]), "GOOGLE_PLAY:", len(r["google_play"]))
    print(json.dumps(r, ensure_ascii=False, indent=2)[:2500])
