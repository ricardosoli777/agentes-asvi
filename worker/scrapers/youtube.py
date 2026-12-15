"""YouTube search & comments scraper (Playwright, pt-BR).
Collects top videos for a niche query and extracts real comments.
Stops and reports on CAPTCHA / bot check. Never bypasses it."""
import json, re, sys, time, argparse, os, urllib.parse
from datetime import date
from playwright.sync_api import sync_playwright

class Blocked(Exception):
    pass

def is_blocked(page):
    url = page.url.lower()
    if "sorry/index" in url:
        return True
    try:
        t = page.inner_text("body").lower()
    except Exception:
        t = ""
    return "unusual traffic" in t or "tráfego incomum" in t or "i'm not a robot" in t or "não sou um robô" in t

def dismiss_consent(page):
    try:
        for sel in [
            "button[aria-label*='Accept all']",
            "button[aria-label*='Aceitar tudo']",
            "form[action*='consent'] button",
        ]:
            btn = page.query_selector(sel)
            if btn and btn.is_visible():
                btn.click()
                time.sleep(1.5)
                return
    except Exception:
        pass

def parse_count(s):
    if not s: return 0
    s = s.lower().strip()
    m = re.search(r"([\d.,]+)\s*(mil|k|m|mi)?", s)
    if not m: return 0
    num = m.group(1).replace(".", "").replace(",", ".")
    try: val = float(num)
    except ValueError: return 0
    suf = m.group(2)
    if suf in ("mil", "k"): val *= 1000
    elif suf in ("m", "mi"): val *= 1_000_000
    return int(val)

def scrape(query="cachorro ansioso sozinho", max_videos=4, comments_per_video=35, headless=True, out=None):
    q = urllib.parse.quote_plus(query)
    search_url = f"https://www.youtube.com/results?search_query={q}"
    result = {
        "fonte": search_url,
        "query": query,
        "coletado_em": date.today().isoformat(),
        "videos": [],
    }
    with sync_playwright() as p:
        b = p.chromium.launch(headless=headless)
        ctx = b.new_context(
            locale="pt-BR",
            viewport={"width": 1366, "height": 900},
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36",
        )
        page = ctx.new_page()
        page.goto(search_url, wait_until="domcontentloaded", timeout=60000)
        time.sleep(2.5)
        dismiss_consent(page)
        if is_blocked(page):
            os.makedirs("raw", exist_ok=True)
            page.screenshot(path="raw/youtube_blocked.png")
            b.close()
            raise Blocked("YouTube returned unusual traffic / CAPTCHA; stopping.")

        for _ in range(2):
            page.mouse.wheel(0, 1200)
            time.sleep(0.8)

        v_links = []
        seen_ids = set()
        for el in page.query_selector_all("ytd-video-renderer"):
            a = el.query_selector("a#video-title")
            if not a: continue
            href = a.get_attribute("href") or ""
            if "/watch?v=" not in href: continue  # skip Shorts for richer comments
            vid = href.split("v=")[1].split("&")[0]
            if vid in seen_ids: continue
            seen_ids.add(vid)
            title = (a.get_attribute("title") or a.inner_text() or "").strip()
            ch_el = el.query_selector("ytd-channel-name a")
            channel = ch_el.inner_text().strip() if ch_el else ""
            meta = el.inner_text()
            v_links.append({
                "id": vid,
                "title": title,
                "channel": channel,
                "url": f"https://www.youtube.com/watch?v={vid}",
                "meta_snippet": meta.replace("\n", " | ")[:140],
            })
            if len(v_links) >= max_videos * 2:
                break

        for v in v_links[:max_videos]:
            page.goto(v["url"], wait_until="domcontentloaded", timeout=60000)
            time.sleep(2.5)
            if is_blocked(page):
                os.makedirs("raw", exist_ok=True)
                page.screenshot(path="raw/youtube_blocked.png")
                b.close()
                raise Blocked("YouTube blocked video page; stopping.")

            # Scroll down to trigger lazy-loading of comments section
            for y in (600, 1200, 2000, 2800):
                page.mouse.wheel(0, y)
                time.sleep(1.0)

            try:
                page.wait_for_selector("ytd-comment-thread-renderer, #comments #message", timeout=10000)
            except Exception:
                pass

            # Scroll more to load target number of comments
            for _ in range(4):
                page.mouse.wheel(0, 2200)
                time.sleep(1.0)

            count_el = page.query_selector("ytd-comments-header-renderer #count .count-text, h2#count yt-formatted-string")
            comment_count_str = count_el.inner_text().strip() if count_el else "0"
            comment_count = parse_count(comment_count_str)

            comments = []
            seen_c = set()
            for th in page.query_selector_all("ytd-comment-thread-renderer"):
                txt_el = th.query_selector("#content-text")
                if not txt_el: continue
                text = txt_el.inner_text().strip()
                if not text or len(text) < 12 or text in seen_c:
                    continue
                seen_c.add(text)
                auth_el = th.query_selector("#author-text span")
                author = auth_el.inner_text().strip() if auth_el else ""
                like_el = th.query_selector("#vote-count-middle")
                likes_str = like_el.inner_text().strip() if like_el else "0"
                comments.append({
                    "text": text,
                    "author": author,
                    "likes": parse_count(likes_str),
                })
                if len(comments) >= comments_per_video:
                    break

            v["comment_count"] = comment_count or len(comments)
            v["comments"] = comments
            result["videos"].append(v)

        b.close()

    if out:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        json.dump(result, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return result

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--query", default="cachorro ansioso sozinho")
    ap.add_argument("--videos", type=int, default=4)
    ap.add_argument("--comments", type=int, default=35)
    ap.add_argument("--out", default="raw/youtube_cachorro.json")
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args()
    try:
        r = scrape(a.query, a.videos, a.comments, not a.show, a.out)
        print("VIDEOS:", len(r["videos"]), "TOTAL_EXTRACTED_COMMENTS:", sum(len(v["comments"]) for v in r["videos"]))
        for v in r["videos"]:
            print(" -", v["title"][:60], "| total:", v["comment_count"], "| extracted:", len(v["comments"]))
    except Blocked as e:
        print("BLOCKED:", e)
        sys.exit(2)
