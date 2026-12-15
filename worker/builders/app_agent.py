"""Builds AGENT fields for 'app' (App Store + Google Play) matching contract/samples/app.json."""
import json, sys, re
from datetime import datetime

def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", (s or "").lower()).strip()

def build(raw):
    app_s = raw.get("app_store", [])
    play_s = raw.get("google_play", [])
    cat = raw.get("category", "Health & Fitness")
    date_str = datetime.fromisoformat(raw["coletado_em"]).strftime("%d/%m")

    play_map = {norm(x["name"]).split(" ")[0]: x for x in play_s if norm(x["name"])}
    cross = []
    for a in app_s:
        k = norm(a["name"]).split(" ")[0] if norm(a["name"]) else ""
        if k and len(k) > 3 and k in play_map:
            cross.append((a, play_map[k]))

    log = [
        [f"> abrindo App Store (EUA) · Top Charts · {cat}", "", 700],
        [f"✓ top {len(app_s)} carregado", "ok", 400],
        [f"> abrindo Google Play (EUA) · {cat}", "", 700],
        [f"✓ {len(play_s)} apps carregados", "ok", 400],
        ["> cruzando as duas listas por tema…", "", 800],
    ]
    for a in app_s[:3]:
        log.append([f"  App Store #{a['rank']}: {a['name']}", "y", 350])
    for g in play_s[:2]:
        log.append([f"  Google Play #{g['rank']}: {g['name']}", "y", 350])
    log += [
        ["> lendo a promessa de cada app…", "", 700],
        [f"✓ cruzamento concluído ({len(cross)} em comum no topo)", "ok", 400],
    ]

    kpis = [
        ["apps lidos (2 lojas)", len(app_s) + len(play_s)],
        ["apps em comum nas duas", len(cross)],
        ["apps no top App Store", len(app_s)],
        ["ofertas sugeridas", 3],
    ]

    res_items = []
    used = set()
    for a, g in cross[:2]:
        used.add(a["name"])
        res_items.append({
            "rank": f"#{a['rank']}",
            "h": a["name"],
            "p": f"App Store #{a['rank']} e Google Play #{g['rank']}. {a.get('subtitle', '')}",
            "tags": [["g", "Nas duas lojas"]],
        })
    for a in app_s:
        if len(res_items) >= 5: break
        if a["name"] in used: continue
        used.add(a["name"])
        res_items.append({
            "rank": f"#{a['rank']}",
            "h": a["name"],
            "p": f"App Store #{a['rank']}. {a.get('subtitle', '')}",
            "tags": [["b", "App Store"]],
        })
    for g in play_s:
        if len(res_items) >= 6: break
        res_items.append({
            "rank": f"#{g['rank']}",
            "h": g["name"],
            "p": f"Google Play #{g['rank']}. {g.get('developer', '')} {('★ ' + g['rating']) if g.get('rating') else ''}",
            "tags": [["b", "Google Play"]],
        })

    return {
        "resultsTitle": f"2. O que está no topo das duas lojas ({cat}, EUA, {date_str})",
        "results": {"type": "list", "items": res_items[:5]},
        "fontes": [
            {"t": f"App Store Top Charts · {cat}", "u": raw["fontes"][0]},
            {"t": f"Google Play · {cat}", "u": raw["fontes"][1]},
        ],
        "log": log,
        "kpis": kpis,
    }

if __name__ == "__main__":
    raw = json.load(open(sys.argv[1], encoding="utf-8"))
    out_path = sys.argv[2] if len(sys.argv) > 2 else "raw/app_agent_partial.json"
    out = build(raw)
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("KPIs:", out["kpis"], "ITEMS:", len(out["results"]["items"]))
