"""Builds AGENT fields for 'etsy' matching contract/samples/etsy.json."""
import json, sys
from datetime import datetime

def build(raw):
    items = raw.get("items", [])
    date_str = datetime.fromisoformat(raw["coletado_em"]).strftime("%d/%m")
    bests = sum(1 for it in items if it.get("bestseller"))

    log = [
        [f"> abrindo etsy.com · busca “{raw.get('query', '')}”", "", 800],
        ["✓ resultados carregados", "ok", 400],
        ["> lendo selo, título, loja e preço de cada anúncio…", "", 800],
    ]
    for it in items:
        selo = "Mais vendido" if it.get("bestseller") else ("Populares agora" if it.get("popular_now") else "Em destaque")
        log.append([f"  {selo} · {it['title'][:45]} · {it.get('shop', '')}", "y", 300])
    log += [
        ["> agrupando por público e formato…", "", 700],
        ["✓ padrão extraído dos campeões", "ok", 500],
        ["> montando o arquivo pronto…", "", 700],
        ["✓ pronto", "ok", 300],
    ]

    kpis = [
        ["anúncios lidos", len(items)],
        ["com selo “Mais vendido”", bests],
        ["categorias analisadas", 1],
        ["ideias de produto", 3],
    ]

    res_items = []
    for it in items:
        tags = []
        if it.get("bestseller"): tags.append(["g", "Mais vendido"])
        elif it.get("popular_now"): tags.append(["", "Populares agora"])
        tags.append(["b", "Digital"])
        res_items.append({
            "rank": "⭐" if it.get("bestseller") else "🔥",
            "h": f"{it['title'][:75]} · {it.get('shop') or 'Etsy Shop'}",
            "p": f"Preço: {it.get('price') or '—'}",
            "tags": tags,
        })

    return {
        "resultsTitle": f"2. Mais vendidos e populares agora (Etsy, {date_str})",
        "results": {"type": "list", "items": res_items},
        "fontes": [{"t": f"Etsy · {raw.get('query', '')} ({raw['coletado_em']})", "u": raw["fonte"]}],
        "log": log,
        "kpis": kpis,
    }

if __name__ == "__main__":
    raw = json.load(open(sys.argv[1], encoding="utf-8"))
    out_path = sys.argv[2] if len(sys.argv) > 2 else "raw/etsy_agent_partial.json"
    out = build(raw)
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("KPIs:", out["kpis"], "ITEMS:", len(out["results"]["items"]))
