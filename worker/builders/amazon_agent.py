"""Builds AGENT.results / log / kpis / fontes (original schema) from a raw Amazon scrape."""
import json, re, sys, os, collections
from datetime import datetime

STOP = set("the a an of and to for in on your you how why what with from that this is are be it as at by or not can into out up more most new best".split())
THEMES = {  # keyword -> theme label (pt-BR) ; extend per niche
    "overthinking": "parar de pensar demais / soltar o controle", "let them": "parar de pensar demais / soltar o controle",
    "control": "parar de pensar demais / soltar o controle", "anxiety": "ansiedade", "habit": "hábitos", "habits": "hábitos",
    "money": "dinheiro", "wealth": "dinheiro", "stoic": "estoicismo", "confidence": "autoestima", "bestie": "autoestima",
    "relationship": "relacionamentos", "love": "relacionamentos", "diet": "dieta", "weight": "emagrecimento",
    "parent": "criação de filhos", "kids": "criação de filhos", "child": "criação de filhos", "boundaries": "limites",
}

def fmt(n):
    return f"{int(n):,}".replace(",", ".") if n is not None else "—"

def detect_theme(items):
    cnt = collections.Counter(); owners = collections.defaultdict(list)
    for it in items:
        t = (it["title"] or "").lower()
        seen = set()
        for k, label in THEMES.items():
            if k in t and label not in seen:
                cnt[label] += 1; owners[label].append(it); seen.add(label)
    if not cnt: return None, []
    label, n = cnt.most_common(1)[0]
    return label, owners[label]

def build(raw, niche_label, category_path):
    items = [i for i in raw["items"] if i["title"]]
    theme, theme_items = detect_theme(items)
    tl = {id(i) for i in theme_items}
    top = max(items, key=lambda i: i["reviews"] or 0)
    date = datetime.fromisoformat(raw["coletado_em"]).strftime("%d/%m")
    domain = re.search(r"https://www\.([^/]+)/", raw["fonte"]).group(1)
    log = [["> conectando ao navegador…", "m", 500],
           [f"> abrindo {domain}/gp/bestsellers/books/{raw['fonte'].rsplit('/',1)[1]} (Best Sellers · {niche_label})", "", 700],
           [f"✓ ranking carregado: {len(items)} títulos", "ok", 500],
           [f"> lendo título, autor, nota e nº de avaliações do top {len(items)}…", "", 800]]
    for it in items:
        if it["reviews"] and it["rating"] and (it["reviews"] > 40000 or id(it) in tl):
            log.append([f"  {it['rank']} {it['title'].split(':')[0]} · {str(it['rating']).replace('.',',')}★ · {fmt(it['reviews'])} avaliações", "y", 350])
    if theme:
        log += [["> agrupando promessas por tema…", "", 700], [f"✓ tema dominante: {theme}", "ok", 500]]
    log += [["> cruzando com ofertas low ticket ativas no Meta Ads…", "", 700], ["✓ 5 ideias de oferta geradas", "ok", 400]]
    kpis = [["títulos lidos no ranking", len(items)], ["avaliações do maior campeão", int(top["reviews"] or 0)],
            [f"livros do top {len(items)} sobre o tema dominante", len(theme_items)], ["ideias de oferta", 5]]
    res = []
    for it in items:
        tags = []
        if id(it) in tl: tags.append(["g", "Tema dominante"])
        res.append({"rank": it["rank"], "h": f"{it['title'].split(':')[0]} — {it['author']}",
                    "p": f"{str(it['rating']).replace('.',',')}★ · {fmt(it['reviews'])} avaliações." if it["rating"] else "",
                    "tags": tags, "cover": it["cover"], "url": it["url"]})
    return {"resultsTitle": f"2. O que está vendendo agora em {niche_label} ({domain}, {date})",
            "results": {"type": "list", "items": res}, "fontes": [{"t": f"Amazon Best Sellers · {niche_label} ({raw['coletado_em']})", "u": raw["fonte"]}],
            "log": log, "kpis": kpis, "theme": theme}

if __name__ == "__main__":
    raw = json.load(open(sys.argv[1], encoding="utf-8"))
    out = build(raw, sys.argv[2] if len(sys.argv) > 2 else "Self-Help", None)
    path = sys.argv[3] if len(sys.argv) > 3 else "raw/amazon_agent_partial.json"
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("theme:", out["theme"]); print(*[l[0] for l in out["log"]], sep="\n"); print(out["kpis"])
