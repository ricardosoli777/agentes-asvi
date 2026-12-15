"""Builds worker/raw/heat_table.json for every niche chip across all agents,
applying the exact log-scaled 1..10 formula from app/assets/heat.js."""
import json, math, os, sys
from playwright.sync_api import sync_playwright

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scrapers.heat import heat

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SAMPLES = os.path.join(ROOT, "contract", "samples")

NICHE_MAP = {
    "amazon": ("US", ["self help books", "parenting books", "personal finance", "weight loss diet", "relationship advice"]),
    "dores": ("BR", ["cachorro ansiedade", "como emagrecer", "finanças pessoais", "maternidade", "concurso público"]),
    "reclama": ("BR", ["curso de inglês", "suplementos alimentares", "educação a distância", "curso técnico", "cosméticos skincare"]),
    "nutra": ("BR", ["rejuvenescimento colágeno", "emagrecimento", "saúde respiratória", "insônia sono", "cabelo e unhas"]),
    "etsy": ("US", ["budget planner", "digital planner", "editable invitation", "printable wall art", "wedding planner"]),
    "app": ("US", ["fitness health app", "productivity app", "education app", "finance budget app", "lifestyle habit app"]),
}

def main():
    table = {"_meta": "Generated with Playwright public proxies (YouTube suggest + search views). Log-scaled 1-10 matching heat.js.", "agents": {}}
    with sync_playwright() as p:
        b = p.chromium.launch(headless=True)
        page = b.new_context(locale="pt-BR").new_page()
        for agent_id, (country, kws) in NICHE_MAP.items():
            sample = json.load(open(os.path.join(SAMPLES, f"{agent_id}.json"), encoding="utf-8"))
            nichos = sample["AGENT"]["nichos"]
            entries = []
            for label, kw in zip(nichos, kws):
                h = heat(label, country, kw=kw, page=page)
                h["label"] = label
                entries.append(h)
            mx = max(e["buscas_est"] for e in entries) or 1
            for e in entries:
                m = e["buscas_est"]
                e["nota"] = 10.0 if m == mx else max(1.0, round(10 * (10 + 2.5 * math.log10(max(m, 1) / mx))) / 10)
            table["agents"][agent_id] = entries
            print(agent_id, [(e["label"][:18], e["nota"], e["buscas_est"]) for e in entries])
        b.close()

    out_path = os.path.join(ROOT, "worker", "raw", "heat_table.json")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    json.dump(table, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("WROTE", out_path)

if __name__ == "__main__":
    main()
