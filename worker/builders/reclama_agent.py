"""Builds AGENT fields for 'reclama' (Reclame Aqui) matching contract/samples/reclama.json."""
import json, sys
from datetime import datetime

def fmt(n):
    return f"{int(n):,}".replace(",", ".")

def build(raw):
    items = raw.get("items", [])
    seg = raw.get("segmento", "Cursos de Idiomas")
    date_str = datetime.fromisoformat(raw["coletado_em"]).strftime("%d/%m")
    total_top = sum((it.get("complaints") or 0) for it in items)
    top1 = (items[0].get("complaints") or 0) if items else 0

    log = [
        [f"> abrindo {raw['fonte'].replace('https://www.', '')}", "", 700],
        ["✓ ranking do segmento carregado", "ok", 400],
        ["> lendo empresas e volume de reclamações…", "", 700],
    ]
    for it in items:
        c_txt = f" · {fmt(it['complaints'])} reclamações" if it.get("complaints") else ""
        log.append([f"  {it['name']}{c_txt}", "y", 300])
    log += [
        ["> abrindo as reclamações recentes do top 2…", "", 800],
        ["> extraindo brechas de mercado e objeções…", "", 700],
        ["✓ análise concluída", "ok", 400],
    ]

    kpis = [
        ["empresas lidas no segmento", len(items)],
        ["reclamações do nº 1", top1],
        ["reclamações somadas no top", total_top],
        ["dias desde a atualização", 0],
    ]

    res_items = []
    for it in items:
        c_txt = f" · {fmt(it['complaints'])} reclamações" if it.get("complaints") else ""
        rec = it.get("recent_complaints") or []
        rec_html = ("<br><b>O que reclamam:</b> " + " · ".join(f"“{r}”" for r in rec[:2])) if rec else ""
        tags = []
        if it.get("score"):
            s_val = float(it["score"].replace(",", "."))
            tags.append(["g" if s_val >= 7.0 else "r", f"Nota {it['score']}/10"])
        res_items.append({
            "rank": it["rank"],
            "h": f"{it['name']}{c_txt}",
            "p": f"{it.get('snippet', '')}{rec_html}",
            "tags": tags,
        })

    return {
        "resultsTitle": f"2. Top {len(items)} de {seg} (Reclame Aqui, {date_str})",
        "results": {"type": "list", "items": res_items},
        "fontes": [{"t": f"Reclame Aqui · {seg} ({raw['coletado_em']})", "u": raw["fonte"]}],
        "log": log,
        "kpis": kpis,
    }

if __name__ == "__main__":
    raw = json.load(open(sys.argv[1], encoding="utf-8"))
    out_path = sys.argv[2] if len(sys.argv) > 2 else "raw/reclama_agent_partial.json"
    out = build(raw)
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("KPIs:", out["kpis"], "ITEMS:", len(out["results"]["items"]))
