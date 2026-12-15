"""Full Offer Bundle Generator (Wave 4 & 5).
Takes a scraped partial AGENT dict + agent_id and produces:
  - AGENT (5 ideas with 1 recommended, build checklist, entrega)
  - PAGE, PX, MEMB, BUMPS, optional QUIZ
matching contract/samples/<agent>.json.
Uses OpenAI when OPENAI_API_KEY is configured; otherwise adapts scraped niche & country dynamically."""
import json, os, sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import llm

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SAMPLES = os.path.join(ROOT, "contract", "samples")

CURRENCIES = {
    "br": ("R$", "27", "37", "47", "português"),
    "us": ("US$", "7", "9", "14", "inglês"),
    "gb": ("£", "7", "9", "14", "inglês"),
    "es": ("€", "7", "9", "14", "espanhol"),
    "mx": ("MX$", "149", "197", "297", "espanhol"),
    "fr": ("€", "7", "9", "14", "francês"),
    "de": ("€", "7", "9", "14", "alemão"),
}

def load_sample(agent_id):
    p = os.path.join(SAMPLES, f"{agent_id}.json")
    return json.load(open(p, encoding="utf-8"))

def _dynamic_amazon_ideas(niche, country, items):
    cur, p_low, p_mid, p_high, lang_name = CURRENCIES.get(country, CURRENCIES["us"])
    clean_niche = (niche or "Autoajuda").split("(")[0].strip()
    top_title = (items[0]["h"].split("—")[0].strip()[:42]) if items else clean_niche
    is_pt = country == "br"
    if is_pt:
        ideas = [
            {"titulo": f"Desafio 7 Dias de {clean_niche}", "formato": f"Desafio 7 dias · {cur} {p_mid}",
             "desc": f"Uma missão prática de 10 minutos por dia baseada nos livros campeões ({top_title}).",
             "score": [["Demanda", "alta"], ["Concorrência", "média"]], "built": True},
            {"titulo": f"Diário Guiado de {clean_niche} (30 dias)", "formato": f"Diário imprimível · {cur} {p_low}",
             "desc": f"30 exercícios práticos inspirados no top 5 da Amazon BR em {clean_niche}.",
             "score": [["Demanda", "alta"], ["Concorrência", "baixa"]]},
            {"titulo": f"Protocolo Prático: {top_title}", "formato": f"Guia + checklist · {cur} {p_mid}",
             "desc": f"Resumo acionável em 14 passos para aplicar o mecanismo vencedor hoje.",
             "score": [["Demanda", "média"], ["Concorrência", "baixa"]]},
            {"titulo": f"52 Cartões de {clean_niche}", "formato": f"Cards digitais · {cur} {p_low}",
             "desc": f"Cartões diários para destravar resultados rápidos em {clean_niche}.",
             "score": [["Demanda", "média"], ["Concorrência", "baixa"]]},
            {"titulo": f"Áudios Guiados de {clean_niche}", "formato": f"Áudios curtos · {cur} {p_high}",
             "desc": f"10 áudios de 5 minutos narrados em {lang_name} para aplicar no dia a dia.",
             "score": [["Demanda", "média"], ["Concorrência", "média"]]},
        ]
        entrega = {
            "nome": f"Desafio 7 Dias de {clean_niche}",
            "resumo": f"Desafio de 7 dias, {cur} {p_mid}, em {lang_name}. Baseado nos livros mais buscados em {clean_niche} na Amazon ({country.upper()}).",
        }
    else:
        ideas = [
            {"titulo": f"The 7-Day {clean_niche} Reset", "formato": f"Desafio 7 dias · {cur} {p_mid}",
             "desc": f"Missão diária de 10 minutos baseada nos líderes ({top_title}).",
             "score": [["Demanda", "alta"], ["Concorrência", "média"]], "built": True},
            {"titulo": f"{clean_niche} Action Journal (30 prompts)", "formato": f"Diário PDF · {cur} {p_low}",
             "desc": f"30 perguntas práticas inspiradas no ranking de {clean_niche} ({country.upper()}).",
             "score": [["Demanda", "alta"], ["Concorrência", "média"]]},
            {"titulo": f"{clean_niche} Quick-Start Kit", "formato": f"Checklist + guia · {cur} {p_mid}",
             "desc": f"Plano direto inspirado nos campeões de avaliações em {clean_niche}.",
             "score": [["Demanda", "alta"], ["Concorrência", "média"]]},
            {"titulo": f"{clean_niche} Daily Cards", "formato": f"Cards digitais · {cur} {p_low}",
             "desc": f"52 cartões práticos em {lang_name} para uso no celular.",
             "score": [["Demanda", "média"], ["Concorrência", "baixa"]]},
            {"titulo": f"5-Minute {clean_niche} Audios", "formato": f"Áudios guiados · {cur} {p_high}",
             "desc": f"10 áudios curtos em {lang_name} para rotina diária.",
             "score": [["Demanda", "média"], ["Concorrência", "média"]]},
        ]
        entrega = {
            "nome": f"The 7-Day {clean_niche} Reset",
            "resumo": f"Desafio de 7 dias, {cur} {p_mid}, em {lang_name}. Baseado no ranking de {clean_niche} ({country.upper()}).",
        }
    return ideas, entrega

def generate_bundle(agent_id, scraped_partial, niche="", country="us"):
    sample = load_sample(agent_id)
    agent = dict(sample["AGENT"])
    agent["entrega"] = dict(sample["AGENT"]["entrega"])

    for k in ("resultsTitle", "results", "fontes", "log", "kpis", "ideas", "ideasTitle", "ideasLayout"):
        if k in scraped_partial and scraped_partial[k]:
            agent[k] = scraped_partial[k]
    agent["data"] = datetime.now().strftime("%d/%m/%Y")

    mode = "offline_fallback"
    page = dict(sample["PAGE"])
    memb = dict(sample["MEMB"])
    bumps = dict(sample.get("BUMPS") or {})
    quiz = dict(sample["QUIZ"]) if sample.get("QUIZ") else None

    if agent_id == "amazon" and not llm.has_key():
        # Adapt fallback ideas/delivery to actual selected country & niche unless it's the exact default US Self-Help run
        is_default = (country == "us" and (not niche or niche == "Self-Help (Autoajuda)"))
        if not is_default:
            ideas, ent_patch = _dynamic_amazon_ideas(niche, country, agent["results"].get("items", []))
            agent["ideas"] = ideas
            agent["ideasTitle"] = f"3. 5 ideias de oferta low ticket para {niche} ({country.upper()})"
            agent["entrega"]["nome"] = ent_patch["nome"]
            agent["entrega"]["resumo"] = ent_patch["resumo"]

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
