"""Builds AGENT.results / log / kpis / fontes (original schema) from a raw Amazon scrape."""
import json, re, sys, os, collections
from datetime import datetime

THEMES = {
    "overthinking": "parar de pensar demais / soltar o controle",
    "let them": "parar de pensar demais / soltar o controle",
    "control": "soltar o controle",
    "controle": "soltar o controle",
    "anxiety": "ansiedade",
    "ansiedade": "ansiedade",
    "habit": "hábitos",
    "hábito": "hábitos",
    "habito": "hábitos",
    "money": "dinheiro",
    "wealth": "finanças",
    "dinheiro": "dinheiro",
    "finanças": "finanças",
    "financas": "finanças",
    "rica": "finanças",
    "rico": "finanças",
    "stoic": "estoicismo",
    "confidence": "autoestima",
    "autoestima": "autoestima",
    "bestie": "autoestima",
    "relationship": "relacionamentos",
    "relacionamento": "relacionamentos",
    "love": "relacionamento amoroso",
    "amor": "relacionamento amoroso",
    "casal": "relacionamento amoroso",
    "casamento": "relacionamento amoroso",
    "amar": "relacionamento amoroso",
    "namoro": "relacionamento amoroso",
    "reconquist": "relacionamento amoroso",
    "diet": "dieta e emagrecimento",
    "weight": "emagrecimento",
    "emagrec": "emagrecimento",
    "dieta": "dieta",
    "parent": "criação de filhos",
    "kids": "criação de filhos",
    "child": "criação de filhos",
    "filho": "criação de filhos",
    "boundaries": "limites",
    "limites": "limites",
}

def fmt(n):
    return f"{int(n):,}".replace(",", ".") if n is not None else "—"

def detect_theme(items, fallback_niche):
    cnt = collections.Counter()
    owners = collections.defaultdict(list)
    for it in items:
        t = (it.get("title") or "").lower()
        seen = set()
        for k, label in THEMES.items():
            if k in t and label not in seen:
                cnt[label] += 1
                owners[label].append(it)
                seen.add(label)
    if not cnt:
        return fallback_niche, items[:3]
    label, _ = cnt.most_common(1)[0]
    return label, owners[label]

def build(raw, niche_label, category_path):
    items = [i for i in raw.get("items", []) if i.get("title")]
    theme, theme_items = detect_theme(items, niche_label)
    tl = {id(i) for i in theme_items}
    top = max(items, key=lambda i: i.get("reviews") or 0) if items else {"reviews": 0}
    date = datetime.fromisoformat(raw["coletado_em"]).strftime("%d/%m")
    domain_m = re.search(r"https://www\.([^/]+)/", raw["fonte"])
    domain = domain_m.group(1) if domain_m else "amazon.com"
    short_url = raw["fonte"].replace("https://www.", "").split("&")[0]
    mode_lbl = "Best Sellers" if raw.get("mode") == "bestsellers" else "Busca popular"

    log = [
        ["> conectando ao navegador…", "m", 400],
        [f"> abrindo {short_url} ({mode_lbl} · {niche_label})", "", 500],
        [f"✓ página carregada: {len(items)} títulos encontrados", "ok", 400],
        [f"> lendo título, autor, nota e nº de avaliações do top {len(items)}…", "", 500],
    ]
    shown = 0
    for it in items:
        if it.get("rating") and (shown < 4 or id(it) in tl):
            rev_txt = f" · {fmt(it['reviews'])} avaliações" if it.get("reviews") else ""
            log.append([f"  {it['rank']} {it['title'].split(':')[0][:48]} · {str(it['rating']).replace('.', ',')}★{rev_txt}", "y", 250])
            shown += 1
    log += [
        ["> agrupando promessas por tema…", "", 500],
        [f"✓ tema dominante: {theme}", "ok", 400],
        ["> gerando ideias de oferta low ticket…", "", 500],
        ["✓ 5 ideias de oferta geradas", "ok", 300],
    ]

    kpis = [
        ["títulos lidos", len(items)],
        ["avaliações do maior campeão", int(top.get("reviews") or 0)],
        [f"livros no tema dominante", len(theme_items)],
        ["ideias de oferta", 5],
    ]
    res = []
    for it in items:
        tags = []
        if id(it) in tl:
            tags.append(["g", "Tema dominante"])
        parts = []
        if it.get("rating"):
            parts.append(f"{str(it['rating']).replace('.', ',')}★")
        if it.get("reviews"):
            parts.append(f"{fmt(it['reviews'])} avaliações")
        res.append({
            "rank": it["rank"],
            "h": f"{it['title'].split(':')[0]} — {it.get('author') or domain}",
            "p": " · ".join(parts) + ("." if parts else ""),
            "tags": tags,
            "cover": it.get("cover"),
            "url": it.get("url"),
        })

    return {
        "resultsTitle": f"2. O que está vendendo agora em {niche_label} ({domain}, {date})",
        "results": {"type": "list", "items": res},
        "fontes": [{"t": f"Amazon ({domain}) · {niche_label} ({raw['coletado_em']})", "u": raw["fonte"]}],
        "log": log,
        "kpis": kpis,
        "theme": theme,
    }

if __name__ == "__main__":
    raw = json.load(open(sys.argv[1], encoding="utf-8"))
    out = build(raw, sys.argv[2] if len(sys.argv) > 2 else "Self-Help", None)
    path = sys.argv[3] if len(sys.argv) > 3 else "raw/amazon_agent_partial.json"
    json.dump(out, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("theme:", out["theme"])
    print(*[l[0] for l in out["log"]], sep="\n")
    print(out["kpis"])
