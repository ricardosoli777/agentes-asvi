from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto("http://127.0.0.1:8765/amazon/", wait_until="networkidle")
    pg.locator(".flag[data-p='Brasil']").click()
    pg.locator("#custom").fill("relacionamento amoroso")
    pg.locator("#custom").dispatch_event("input")
    pg.locator("#go").click()
    pg.wait_for_function('() => !document.querySelector("#s3").classList.contains("hide")', timeout=60000)

    # Pick 2nd idea to test /api/build-offer selection too!
    pg.locator("#ideas [data-i]").nth(1).click()
    chosen_title = pg.locator("#ideas [data-i].pick h4").inner_text()
    pg.locator("#mk").click()
    pg.wait_for_function('() => !document.querySelector("#s5").classList.contains("hide")', timeout=30000)

    s5_text = pg.locator("#ent").inner_text()
    pag_href = pg.locator("#ent .dv", has_text="PÁGINA DE VENDAS").get_attribute("href")
    mem_href = pg.locator("#ent .dv", has_text="ENTREGÁVEL COM LOGIN").get_attribute("href")
    banner_src = pg.locator("#ent .banner img").get_attribute("src")
    print("CHOSEN_IDEA:", chosen_title)
    print("PAG_HREF:", pag_href, "MEM_HREF:", mem_href, "BANNER:", banner_src)
    print("HAS_UPSELL:", "Upsell" in s5_text, "HAS_OVERTHINKING:", "Overthinking" in s5_text, "HAS_R$:", "R$" in s5_text)

    # Open generated sales page
    pg2 = b.new_page(viewport={"width": 1280, "height": 900})
    errs2 = []
    pg2.on("pageerror", lambda e: errs2.append(str(e)))
    pg2.goto("http://127.0.0.1:8765" + pag_href, wait_until="networkidle")
    p_h1 = pg2.locator("h1").inner_text()
    p_body = pg2.locator("body").inner_text()
    print("PAGINA H1:", p_h1)
    print("PAGINA HAS_RELACIONAMENTO:", "relacionamento" in p_body.lower(), "HAS_R$:", "R$" in p_body, "ERRS:", errs2)

    # Open generated members area and log in with demo email
    pg3 = b.new_page(viewport={"width": 1280, "height": 900})
    errs3 = []
    pg3.on("pageerror", lambda e: errs3.append(str(e)))
    pg3.goto("http://127.0.0.1:8765" + mem_href, wait_until="networkidle")
    pg3.locator("#em").fill("demo@teste.com")
    pg3.locator("button[type=submit], form button").first.click()
    pg3.wait_for_timeout(600)
    m_body = pg3.locator("body").inner_text()
    print("MEMBROS LOGGED_IN:", "sair" in m_body.lower(), "HAS_RELACIONAMENTO:", "relacionamento" in m_body.lower(), "DAYS_COUNT:", pg3.locator(".mod").count(), "ERRS:", errs3)

    print("AGENT_ERRS:", errs)
    b.close()
