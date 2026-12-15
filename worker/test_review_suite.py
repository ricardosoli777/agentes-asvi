"""Comprehensive local review suite (runs against http://localhost:8765):
1) All 8 Amazon BR niches live scrape
2) Amazon BR UI flow: flag switch -> custom 'relacionamento amoroso' -> Approval Gate -> 5 matched MP4s + 5 images -> pagina & checkout check
3) YouTube (/dores/) live flow -> Approval Gate -> #s5 delivery check"""
import json, os, sys
from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scrapers import amazon as sc_amazon

NICHES = [
    "Self-Help (Autoajuda)",
    "Parenting (Criação de filhos)",
    "Personal Finance (Finanças)",
    "Diets & Weight Loss",
    "Relationships (Relacionamentos)",
    "Produtos Digitais",
    "Software",
    "SaaS",
]

print("=== 1. ALL 8 AMAZON BR NICHES ===")
br_summary = []
for n in NICHES:
    r = sc_amazon.scrape(country="br", niche=n, top=8)
    top2 = [f"{i['rank']} {i['title'][:45]}" for i in r["items"][:2]]
    br_summary.append({"niche": n, "count": len(r["items"]), "fonte": r["fonte"], "top2": top2})
    print(f"BR [{n}] -> {len(r['items'])} items | {r['fonte']} | {top2}")

print("\n=== 2. UI E2E ON http://localhost:8765 ===")
with sync_playwright() as p:
    b = p.chromium.launch(headless=True)

    # Amazon BR + custom "relacionamento amoroso" + Approval Gate
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    errs_amz = []
    pg.on("pageerror", lambda e: errs_amz.append(str(e)))
    pg.goto("http://localhost:8765/amazon/", wait_until="networkidle")
    pg.wait_for_timeout(400)
    pill_txt = pg.locator(".hero .pill").inner_text()
    pg.locator(".flag[data-p='Brasil']").click()
    kick_txt = pg.locator(".hero .kick small").inner_text()
    pg.locator("#custom").fill("relacionamento amoroso")
    pg.locator("#custom").dispatch_event("input")
    pg.locator("#go").click()
    pg.wait_for_function('() => !document.querySelector("#s3").classList.contains("hide")', timeout=70000)

    con_txt = pg.locator("#con").inner_text()
    s2_title = pg.locator("#s2 .lbl").inner_text()
    first_book = pg.locator("#res .item h4").first.inner_text()
    is_live_br = ("amazon.com.br" in con_txt) and ("49.832" not in con_txt)

    # Click #mk -> Approval Gate
    pg.locator("#mk").click()
    pg.wait_for_selector("#approve-gen", timeout=20000)
    bumps_checked = pg.locator(".ap-bump:checked").count()
    upsell_checked = pg.locator("#ap-upsell:checked").count()
    pg.locator("input[name='chk-model'][value='2step']").check()
    pg.locator("#approve-gen").click()

    # Wait for #s5 delivery with 5 videos + 5 images + checkout card
    pg.wait_for_function('() => !document.querySelector("#s5").classList.contains("hide")', timeout=90000)
    vid_srcs = [pg.locator("#ent .grid5 video").nth(i).get_attribute("src") for i in range(pg.locator("#ent .grid5 video").count())]
    img_srcs = [pg.locator("#ent .grid5 img").nth(i).get_attribute("src") for i in range(pg.locator("#ent .grid5 img").count())]
    pag_href = pg.locator("#ent .dv", has_text="PÁGINA DE VENDAS").get_attribute("href")
    chk_href = pg.locator("#ent .dv", has_text="MODELO DE CHECKOUT").get_attribute("href")
    mem_href = pg.locator("#ent .dv", has_text="ENTREGÁVEL COM LOGIN").get_attribute("href")

    # Verify generated pagina/ & checkout/
    pg2 = b.new_page()
    errs_pag = []
    pg2.on("pageerror", lambda e: errs_pag.append(str(e)))
    pg2.goto("http://localhost:8765" + pag_href, wait_until="networkidle")
    pag_h1 = pg2.locator("h1").inner_text()
    pag_imgs = [pg2.locator("img").nth(i).get_attribute("src") for i in range(min(6, pg2.locator("img").count()))]
    pag_body = pg2.locator("body").inner_text()

    pg3 = b.new_page()
    errs_chk = []
    pg3.on("pageerror", lambda e: errs_chk.append(str(e)))
    pg3.goto("http://localhost:8765" + chk_href, wait_until="networkidle")
    tot_before = pg3.locator("#tot").inner_text()
    pg3.locator(".bchk").first.check()
    tot_after = pg3.locator("#tot").inner_text()

    print("AMAZON_UI:", json.dumps({
        "pill": pill_txt, "kick_after_flag": kick_txt, "is_live_br": is_live_br,
        "s2_title": s2_title, "first_book": first_book,
        "approval_gate": {"bumps": bumps_checked, "upsell": upsell_checked},
        "vids_count": len(vid_srcs), "vids_sample": vid_srcs[:2],
        "imgs_count": len(img_srcs), "imgs_sample": img_srcs[:2],
        "pag_href": pag_href, "chk_href": chk_href, "mem_href": mem_href,
        "pag_h1": pag_h1, "pag_has_overthinking": "overthinking" in pag_body.lower(),
        "pag_imgs_sample": pag_imgs[:3],
        "checkout_tot": f"{tot_before} -> {tot_after}",
        "errs": errs_amz + errs_pag + errs_chk,
    }, ensure_ascii=False, indent=2))

    # YouTube (/dores/) live test
    pg_yt = b.new_page(viewport={"width": 1440, "height": 900})
    errs_yt = []
    pg_yt.on("pageerror", lambda e: errs_yt.append(str(e)))
    pg_yt.goto("http://localhost:8765/dores/", wait_until="networkidle")
    pg_yt.locator("#go").click()
    pg_yt.wait_for_function('() => !document.querySelector("#s3").classList.contains("hide")', timeout=120000)
    yt_pillars = pg_yt.locator("#res .pillar").count()
    yt_quotes = pg_yt.locator("#res .quote").count()
    pg_yt.locator("#mk").click()
    pg_yt.wait_for_selector("#approve-gen", timeout=20000)
    pg_yt.locator("#approve-gen").click()
    pg_yt.wait_for_function('() => !document.querySelector("#s5").classList.contains("hide")', timeout=90000)
    yt_s5_vids = pg_yt.locator("#ent .grid5 video").count()
    yt_s5_imgs = pg_yt.locator("#ent .grid5 img").count()

    print("YOUTUBE_UI:", json.dumps({
        "pillars": yt_pillars, "quotes": yt_quotes,
        "s5_vids": yt_s5_vids, "s5_imgs": yt_s5_imgs, "errs": errs_yt,
    }, ensure_ascii=False, indent=2))

    b.close()
