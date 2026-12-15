"""Builds AGENT fields for 'modela' (sales page + Meta Ad Library language competition)
matching contract/samples/modela.json."""
import json, sys, os, re

LANG_CONFIG = [
    ("ES", "Espanhol", "US$ 12 · América Latina + Espanha", "pilates pared", "ES"),
    ("EN", "Inglês", "US$ 17 · EUA + Reino Unido + Canadá + Austrália", "wall pilates", "US"),
    ("FR", "Francês", "€ 12 · França + Bélgica + Suíça + Canadá", "pilates mur", "FR"),
    ("DE", "Alemão", "€ 14 · Alemanha + Áustria + Suíça", "wand pilates", "DE"),
    ("IT", "Italiano", "€ 12 · Itália", "pilates al muro", "IT"),
]

def parse_total(txt):
    if not txt: return 0
    m = re.search(r"([\d.,]+)", txt)
    if not m: return 0
    s = re.sub(r"[.,]", "", m.group(1))
    try: return int(s)
    except ValueError: return 0

def run_modela(offer_name="Desafio Pilates na Parede", sales_url="https://www.desafiopilates.com/q/simple", headless=True, out=None):
    sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    from scrapers import meta_adlibrary

    page_info = meta_adlibrary.scrape_sales_page(sales_url, headless=headless)
    lang_counts = []
    for code, titulo, paises, kw, cc in LANG_CONFIG:
        try:
            r = meta_adlibrary.scrape_ads(kw, country=cc, max_cards=10, headless=headless)
            tot = parse_total(r.get("total_results_text")) or len(r.get("ads", []))
            err = None
        except Exception as e:
            tot = 0
            err = str(e)
        lang_counts.append((code, titulo, paises, kw, cc, tot, err))

    max_tot = max([x[5] for x in lang_counts] + [1])
    ideas = []
    for idx, (code, titulo, paises, kw, cc, tot, err) in enumerate(lang_counts):
        conc = min(95, max(15, round(tot / max_tot * 80))) if tot else 30
        escala = min(95, max(45, round(100 - conc * 0.35)))
        assertiv = min(92, max(65, round((escala + (100 - conc)) / 2)))
        ideas.append({
            "code": code,
            "titulo": titulo,
            "tag": "RECOMENDADA" if idx == 0 else None,
            "tagc": "g" if idx == 0 else None,
            "paises": paises,
            "headline": page_info.get("headline") or offer_name,
            "headlineNote": f"Baseada na página analisada ({sales_url})",
            "ajuste": f"Adaptação cultural e de moeda para {titulo} com foco em dor local e pagamento único.",
            "meters": [
                ["Assertividade", assertiv, "#3ddc84"],
                ["Escala", escala, "#5aa3ff"],
                ["Concorrência", conc, "#ffd21f", f"{tot} anúncios ({cc})"],
            ],
            "minera": f"Meta Ad Library ({cc}): “{kw}” → {tot} resultados" if not err else f"Consulta {cc}: {err[:60]}",
            "ticket": paises.split("·")[0].strip(),
            "built": idx == 0,
        })

    log = [
        ["> abrindo página de vendas informada…", "", 600],
        [f"✓ página lida: {page_info.get('title', '')[:60]}", "ok", 400],
        ["> extraindo headline, seções e CTAs…", "", 600],
    ]
    for code, titulo, _, kw, cc, tot, _ in lang_counts:
        log.append([f"  “{kw}” ({cc}): {tot} anúncios ativos", "y", 300])
    log.append(["✓ 5 versões por língua montadas", "ok", 400])

    result = {
        "page_info": page_info,
        "resultsTitle": "2. O que o agente entendeu da oferta original",
        "results": {
            "type": "list",
            "items": [
                {
                    "rank": "🎯",
                    "h": "Headline e Promessa",
                    "p": page_info.get("headline") or offer_name,
                    "tags": [["", "Página lida"], ["b", "Ao vivo"]],
                },
                {
                    "rank": "🧩",
                    "h": "Estrutura do Funil",
                    "p": "Seções encontradas: " + (", ".join(page_info.get("sections", [])[:4]) or "Quiz / Página direta"),
                    "tags": [["g", "Funil mapeado"]],
                },
                {
                    "rank": "💵",
                    "h": "Preços e CTAs",
                    "p": f"Preços: {', '.join(page_info.get('prices', [])) or '—'} · CTAs: {', '.join(page_info.get('ctas', [])[:2]) or '—'}",
                    "tags": [["", "Low ticket"]],
                },
            ],
        },
        "fontes": [{"t": "Página analisada", "u": sales_url}],
        "ideasTitle": "3. 5 adaptações por língua ranqueadas",
        "ideasLayout": "langs",
        "ideas": ideas,
        "log": log,
        "kpis": [
            ["seções lidas na página", len(page_info.get("sections", []))],
            ["línguas avaliadas", len(lang_counts)],
            ["total de anúncios concorrentes", sum(x[5] for x in lang_counts)],
            ["preços detectados", len(page_info.get("prices", []))],
        ],
    }
    if out:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        json.dump(result, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return result

if __name__ == "__main__":
    out_path = sys.argv[1] if len(sys.argv) > 1 else "raw/modela_agent_partial.json"
    r = run_modela(out=out_path)
    print("KPIs:", r["kpis"])
    for it in r["ideas"]:
        print(" ", it["code"], it["titulo"], "->", it["minera"])
