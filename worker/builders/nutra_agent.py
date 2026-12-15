"""Builds AGENT fields for 'nutra' (Meta Ad Library) matching contract/samples/nutra.json."""
import json, sys, re
from datetime import datetime

MEDICAL_WORDS = ["cura", "doença", "pressão arterial", "diabetes", "câncer", "remédio", "tratamento médico", "hipertensão"]

def build(raw, niche="Rejuvenescimento"):
    offers = raw.get("offers", [])
    ads = raw.get("ads", [])
    date_str = datetime.fromisoformat(raw["coletado_em"]).strftime("%d/%m")
    tot_str = raw.get("total_results_text") or f"{len(ads)} anúncios"

    log = [
        [f"> abrindo Biblioteca de Anúncios da Meta ({raw.get('country', 'BR')}) · “{raw.get('query', niche)}”", "", 600],
        [f"✓ resultados carregados ({tot_str})", "ok", 400],
        ["> agrupando anúncios por anunciante / oferta…", "", 700],
    ]
    for o in offers[:4]:
        log.append([f"  {o['advertiser']} · {o['ads_sampled']} anúncios na amostra", "y", 280])
    log += [
        ["> filtrando o que pode virar infoproduto sem promessa médica…", "", 800],
        ["✓ análise concluída", "ok", 400],
    ]

    kpis = [
        ["anúncios extraídos", len(ads)],
        ["anunciantes agrupados", len(offers)],
        ["nichos analisados", 1],
        ["etapas do quiz", 7],
    ]

    res_items = []
    chosen_done = False
    for idx, o in enumerate(offers[:5], 1):
        copy_l = (o.get("copy") or "").lower()
        is_med = any(w in copy_l for w in MEDICAL_WORDS)
        tags = []
        if is_med:
            tags.append(["r", "Promessa médica"])
        elif not chosen_done:
            tags.append(["g", "Escolhida"])
            chosen_done = True
        else:
            tags.append(["b", "Adaptável para info"])
        res_items.append({
            "rank": f"{idx}º",
            "h": f"{o['advertiser']} · {o['ads_sampled']} anúncios ativos na amostra",
            "p": f"<b>Copy observada:</b> {o.get('copy') or 'Sem texto'}",
            "tags": tags,
        })

    return {
        "resultsTitle": f"2. Ofertas ativas na Biblioteca da Meta — {niche} ({date_str})",
        "results": {"type": "list", "items": res_items},
        "fontes": [{"t": f"Biblioteca de Anúncios da Meta · {raw.get('query', '')}", "u": raw["fonte"]}],
        "log": log,
        "kpis": kpis,
    }

if __name__ == "__main__":
    raw = json.load(open(sys.argv[1], encoding="utf-8"))
    niche = sys.argv[2] if len(sys.argv) > 2 else "Rejuvenescimento"
    out_path = sys.argv[3] if len(sys.argv) > 3 else "raw/nutra_agent_partial.json"
    out = build(raw, niche)
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("KPIs:", out["kpis"], "ITEMS:", len(out["results"]["items"]))
