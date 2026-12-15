"""Full Offer Bundle Generator (Wave 4 & 5).
Takes a scraped partial AGENT dict + agent_id and produces:
  - AGENT (5 ideas with 1 recommended, build checklist, entrega)
  - PAGE, PX, MEMB, BUMPS, optional QUIZ
matching contract/samples/<agent>.json.
Uses OpenAI when OPENAI_API_KEY is configured; otherwise merges scraped live results with structured template."""
import json, os, sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import llm

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SAMPLES = os.path.join(ROOT, "contract", "samples")

def load_sample(agent_id):
    p = os.path.join(SAMPLES, f"{agent_id}.json")
    return json.load(open(p, encoding="utf-8"))

def generate_bundle(agent_id, scraped_partial, niche="", country="us"):
    sample = load_sample(agent_id)
    agent = dict(sample["AGENT"])
    # Patch live scraped data into AGENT
    for k in ("resultsTitle", "results", "fontes", "log", "kpis", "ideas", "ideasTitle", "ideasLayout"):
        if k in scraped_partial and scraped_partial[k]:
            agent[k] = scraped_partial[k]
    agent["data"] = datetime.now().strftime("%d/%m/%Y")

    mode = "offline_fallback"
    page = dict(sample["PAGE"])
    memb = dict(sample["MEMB"])
    bumps = dict(sample.get("BUMPS") or {})
    quiz = dict(sample["QUIZ"]) if sample.get("QUIZ") else None

    if llm.has_key() and agent_id != "modela":
        try:
            ctx = json.dumps({
                "agent": agent_id,
                "niche": niche,
                "country": country,
                "results": agent["results"],
            }, ensure_ascii=False)[:6000]
            res = llm.generate_json(
                "Você cria ofertas digitais low-ticket baseadas em dados reais raspados, no formato exato de Agentes ASVI.",
                "Com base nos resultados raspados abaixo, gere em JSON:\n"
                "1) 'ideas': lista de 5 ideias ({titulo, formato, desc, score:[[k,v],[k,v]], built: bool}) com apenas a 1a como built:true.\n"
                "2) 'entrega_nome' e 'entrega_resumo'.\n"
                "3) 'headline' e 'sub' para a página de vendas.\n"
                + ctx,
                "{ideas, entrega_nome, entrega_resumo, headline, sub}",
            )
            if isinstance(res, dict) and isinstance(res.get("ideas"), list) and len(res["ideas"]) >= 3:
                agent["ideas"] = res["ideas"]
                agent["entrega"]["nome"] = res.get("entrega_nome", agent["entrega"]["nome"])
                agent["entrega"]["resumo"] = res.get("entrega_resumo", agent["entrega"]["resumo"])
                page["headline"] = res.get("headline", page["headline"])
                page["sub"] = res.get("sub", page["sub"])
                mode = "openai"
        except Exception:
            pass

    return {
        "mode": mode,
        "agent_id": agent_id,
        "niche": niche,
        "AGENT": agent,
        "PAGE": page,
        "MEMB": memb,
        "BUMPS": bumps,
        "QUIZ": quiz,
    }

def write_run_output(agent_id, run_id, bundle):
    out_dir = os.path.join(ROOT, "worker", "out", agent_id, run_id)
    os.makedirs(out_dir, exist_ok=True)
    json.dump(bundle, open(os.path.join(out_dir, "bundle.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return out_dir
