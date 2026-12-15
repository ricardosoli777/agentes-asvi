"""End-to-end Playwright browser test suite across all 9 tools + settings modal on http://127.0.0.1:8765."""
import json, sys
from playwright.sync_api import sync_playwright

BASE = "http://127.0.0.1:8765"

def test_agent(b, route, setup_fn=None, timeout_ms=70000, click_mk=True):
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(BASE + route, wait_until="networkidle", timeout=30000)
    if setup_fn:
        setup_fn(pg)
    pg.locator("#go").click()
    # Wait until either #s2 becomes visible OR #fb-demo (blocked fallback) appears OR #go re-enables
    pg.wait_for_function(
        """() => {
            const s2 = document.querySelector('#s2');
            const fb = document.querySelector('#fb-demo');
            const go = document.querySelector('#go');
            return (s2 && !s2.classList.contains('hide')) || !!fb || (go && !go.disabled && document.querySelectorAll('#con .l').length > 0);
        }""",
        timeout=timeout_ms,
    )
    fb = pg.locator("#fb-demo button")
    blocked = fb.count() > 0
    if blocked:
        fb.click()
        pg.wait_for_function("() => !document.querySelector('#s2').classList.contains('hide')", timeout=45000)

    s2_title = pg.locator("#s2 .lbl").inner_text()
    res_count = pg.locator("#res .item, #res .pillar").count()
    first_res = (pg.locator("#res .item h4, #res .pillar h3").first.inner_text() if res_count else "")

    pg.wait_for_function("() => !document.querySelector('#s3').classList.contains('hide')", timeout=15000)
    ideas_count = pg.locator("#ideas [data-i]").count()
    first_idea = (pg.locator("#ideas [data-i]").first.inner_text().replace("\n", " | ")[:90] if ideas_count else "")

    s5_ok = False
    if click_mk and pg.locator("#mk").count():
        pg.locator("#mk").click()
        pg.wait_for_function("() => !document.querySelector('#s5').classList.contains('hide')", timeout=25000)
        s5_ok = pg.locator("#ent h2").count() > 0

    pg.close()
    return {
        "route": route,
        "errors": errs,
        "blocked_fallback": blocked,
        "s2_title": s2_title,
        "res_count": res_count,
        "first_res": first_res[:80],
        "ideas_count": ideas_count,
        "first_idea": first_idea,
        "s5_ok": s5_ok,
    }

def main():
    results = []
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)

        # 1. Amazon BR + Relacionamentos chip
        results.append(test_agent(b, "/amazon/", lambda pg: (
            pg.locator(".flag[data-p='Brasil']").click(),
            pg.locator("#chips .chip", has_text="Relationships").click(),
        )))

        # 2. Amazon BR + custom "relacionamento amoroso"
        results.append(test_agent(b, "/amazon/", lambda pg: (
            pg.locator(".flag[data-p='Brasil']").click(),
            pg.locator("#custom").fill("relacionamento amoroso"),
            pg.locator("#custom").dispatch_event("input"),
        )))

        # 3. YouTube Dores
        results.append(test_agent(b, "/dores/", timeout_ms=90000))

        # 4. Apps
        results.append(test_agent(b, "/app/", timeout_ms=60000))

        # 5. Nutra + Quiz
        results.append(test_agent(b, "/nutra/", timeout_ms=60000))

        # 6. Modela
        results.append(test_agent(b, "/modela/", timeout_ms=90000))

        # 7. Reclama & 8. Etsy (verify graceful handling / fallback)
        results.append(test_agent(b, "/reclama/", timeout_ms=60000))
        results.append(test_agent(b, "/etsy/", timeout_ms=60000))

        # 9. PDF + Config modal + Angulos + Nutra Quiz
        pg = b.new_page()
        errs = []
        pg.on("pageerror", lambda e: errs.append(str(e)))
        pg.goto(BASE + "/pdf/", wait_until="networkidle")
        pg.locator("#open-cfg").click()
        pg.wait_for_selector("#cfg-clis .cfg-tag.on", timeout=5000)
        clis = pg.locator("#cfg-clis .cfg-tag.on").count()
        pg.locator("#cfg-close").click()
        pg.goto(BASE + "/angulos/", wait_until="domcontentloaded")
        pg.wait_for_timeout(1200)
        ang_cards = pg.locator("#g .c").count()
        pg.goto(BASE + "/nutra/quiz/", wait_until="networkidle")
        quiz_h1 = pg.locator("h1").inner_text()
        pg.close()
        results.append({"route": "/pdf/ + #open-cfg + /angulos/ + /nutra/quiz/", "errors": errs, "clis_detected": clis, "angulos_cards": ang_cards, "quiz_h1": quiz_h1})

        b.close()

    print(json.dumps(results, ensure_ascii=False, indent=2))
    total_errs = sum(len(r["errors"]) for r in results)
    print("TOTAL_JS_ERRORS:", total_errs)
    sys.exit(1 if total_errs else 0)

if __name__ == "__main__":
    main()
