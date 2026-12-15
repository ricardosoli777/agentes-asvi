"""Tests ALL remaining tools with NON-DEFAULT niches on http://localhost:8765/
verifying none of them bounce back to chip 0 / default sample offers."""
import json, sys
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8765"

def run_tool(b, route, setup_fn, expect_not_in_ideas, timeout_ms=90000):
    pg = b.new_page(viewport={"width": 1440, "height": 900})
    errs = []
    pg.on("pageerror", lambda e: errs.append(str(e)))
    pg.goto(BASE + route, wait_until="networkidle", timeout=30000)
    pg.wait_for_timeout(400)
    pill = pg.locator(".hero .pill").inner_text()
    if setup_fn:
        setup_fn(pg)
    pg.locator("#go").click()
    pg.wait_for_function(
        """() => {
            const s3 = document.querySelector('#s3');
            const fb = document.querySelector('#fb-demo');
            return (s3 && !s3.classList.contains('hide')) || !!fb;
        }""",
        timeout=timeout_ms,
    )
    blocked = pg.locator("#fb-demo button").count() > 0
    if blocked:
        con_last = pg.locator("#con .l").last.inner_text()
        pg.close()
        return {"route": route, "pill": pill, "blocked": True, "msg": con_last, "errors": errs}

    s2_title = pg.locator("#s2 .lbl").inner_text()
    res_count = pg.locator("#res .item, #res .pillar").count()
    first_res = (pg.locator("#res .item h4, #res .pillar h3, #res .quote").first.inner_text().replace("\n", " ")[:90] if res_count else "EMPTY")
    first_idea = pg.locator("#ideas [data-i]").first.inner_text().replace("\n", " | ")[:100]
    leaked_default = any(w.lower() in first_idea.lower() for w in expect_not_in_ideas)

    pg.locator("#mk").click()
    pg.wait_for_selector("#approve-gen", timeout=20000)
    pg.locator("#approve-gen").click()
    pg.wait_for_function('() => !document.querySelector("#s5").classList.contains("hide")', timeout=90000)
    s5_nome = pg.locator("#ent h2").inner_text()
    vids = pg.locator("#ent .grid5 video").count()
    imgs = pg.locator("#ent .grid5 img").count()
    pg.close()
    return {
        "route": route,
        "pill": pill,
        "blocked": False,
        "s2_title": s2_title,
        "res_count": res_count,
        "first_res": first_res,
        "first_idea": first_idea,
        "leaked_default": leaked_default,
        "s5_nome": s5_nome,
        "vids": vids,
        "imgs": imgs,
        "errors": errs,
    }

def main():
    out = []
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)

        # 1. YouTube (/dores/) -> Emagrecimento + "Mounjaro"
        print("Testing /dores/ (Emagrecimento + Mounjaro)...", flush=True)
        out.append(run_tool(b, "/dores/", lambda pg: (
            pg.locator("#chips .chip", has_text="Emagrecimento").click(),
            pg.locator("#ref").fill("Mounjaro"),
        ), expect_not_in_ideas=["Sozinho e Tranquilo", "cachorro"]))

        # 2. Apps (/app/) -> Finanças
        print("Testing /app/ (Finanças)...", flush=True)
        out.append(run_tool(b, "/app/", lambda pg: (
            pg.locator("#chips .chip", has_text="Finanças").click(),
        ), expect_not_in_ideas=["Sleep Reset", "sono"]))

        # 3. Nutra (/nutra/) -> Emagrecimento
        print("Testing /nutra/ (Emagrecimento)...", flush=True)
        out.append(run_tool(b, "/nutra/", lambda pg: (
            pg.locator("#chips .chip", has_text="Emagrecimento").click(),
        ), expect_not_in_ideas=["Gelatina Rosa"]))

        # 4. Modela (/modela/) -> 2nd preset
        print("Testing /modela/ (2nd preset)...", flush=True)
        out.append(run_tool(b, "/modela/", lambda pg: (
            pg.locator("#chips .chip").nth(1).click(),
        ), expect_not_in_ideas=[]))

        # 5. Reclame Aqui (/reclama/) -> Suplementos Alimentares
        print("Testing /reclama/ (Suplementos Alimentares)...", flush=True)
        out.append(run_tool(b, "/reclama/", lambda pg: (
            pg.locator("#chips .chip", has_text="Suplementos").click(),
        ), expect_not_in_ideas=["Inglês do Zero"]))

        # 6. Etsy (/etsy/) -> Digital planner (GoodNotes)
        print("Testing /etsy/ (Digital planner)...", flush=True)
        out.append(run_tool(b, "/etsy/", lambda pg: (
            pg.locator("#chips .chip", has_text="Digital planner").click(),
        ), expect_not_in_ideas=["Calm Money"]))

        b.close()

    print(json.dumps(out, ensure_ascii=False, indent=2), flush=True)

if __name__ == "__main__":
    main()
