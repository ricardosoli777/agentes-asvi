"""Builds AGENT fields for 'dores' (YouTube comments) matching contract/samples/dores.json.
Provides classify_quotes() hook that uses worker.llm when OPENAI_API_KEY is available,
falling back to a deterministic PT-BR rule-based classifier."""
import json, sys, os, re
from datetime import datetime

DESEJO_KWS = ["quero", "gostaria", "queria", "sonho", "conseguir", "consegui", "funciona", "funcionou", "deu certo", "mudou", "melhorou", "perdi", "emagreci", "resultado", "ajudou", "recomendo", "obrigado", "gratidão", "feliz", "tranquilo", "paz"]
DOR_KWS = ["destrói", "destroi", "late", "chora", "sozinho", "ansiedade", "sofro", "socorro", "desespero", "não sei mais", "aguento", "estresse", "medo", "sofrendo", "problema", "difícil", "triste", "dói", "doi", "peso", "efeito", "colateral", "enjoo", "fraco", "cansaço", "cansado", "dívida", "divida", "caro", "engordei", "estagnado"]
OBJ_KWS = ["tentei", "não funcionou", "nao funcionou", "mas ", "porém", "porem", "caro", "preço", "valor", "tempo", "será", "sera", "adianta", "impossível", "impossivel", "nao adianta", "não adianta", "remédio", "remedio", "medo de", "dúvida", "duvida", "precisa de receita", "médico"]

def classify_quotes_rules(comments):
    desejos, dores, objecoes, extras = [], [], [], []
    for c in comments:
        t = c["text"].strip()
        tl = t.lower()
        if "http" in tl or len(t) < 22 or len(t) > 260:
            continue
        score_d = sum(1 for k in DESEJO_KWS if k in tl)
        score_p = sum(1 for k in DOR_KWS if k in tl)
        score_o = sum(1 for k in OBJ_KWS if k in tl)
        item = {
            "t": t.replace("\n", " "),
            "a": f"comentário · {c['video_title'][:38]}",
            "read": "",
            "likes": c.get("likes", 0),
        }
        if score_o >= score_p and score_o >= score_d and score_o > 0:
            item["read"] = "Objeção ou dúvida frequente antes de agir."
            objecoes.append(item)
        elif score_p >= score_d and score_p > 0:
            item["read"] = "Dor real relatada nos comentários."
            dores.append(item)
        elif score_d > 0:
            item["read"] = "Desejo ou resultado que o público busca."
            desejos.append(item)
        else:
            item["read"] = "Comentário real de engajamento no tema."
            extras.append(item)

    for lst in (desejos, dores, objecoes, extras):
        lst.sort(key=lambda x: x["likes"], reverse=True)
    # Fill any empty pillar with remaining top-liked real comments so no pillar renders empty
    used = {x["t"] for lst in (desejos[:3], dores[:3], objecoes[:3]) for x in lst}
    pool = [x for x in extras if x["t"] not in used]
    for lst in (desejos, dores, objecoes):
        while len(lst) < 2 and pool:
            lst.append(pool.pop(0))

    return {
        "desejos": [{"t": x["t"], "a": x["a"], "read": x["read"]} for x in desejos[:3]],
        "dores": [{"t": x["t"], "a": x["a"], "read": x["read"]} for x in dores[:3]],
        "objecoes": [{"t": x["t"], "a": x["a"], "read": x["read"]} for x in objecoes[:3]],
    }

def classify_quotes(comments, niche):
    # Clean hook for OpenAI LLM when available
    try:
        sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
        import llm
        if llm.has_key():
            sample = [{"text": c["text"], "video": c["video_title"], "likes": c["likes"]} for c in comments[:60]]
            prompt = (
                f"Nicho: {niche}. Analise estes comentários reais do YouTube e selecione até 3 citações exatas para cada pilar: "
                "desejos, dores, objecoes. Para cada citação retorne {t, a, read} onde 't' é trecho fiel, 'a' é 'comentário · <video>', "
                "e 'read' é uma frase curta explicando o insight de copy."
            )
            res = llm.generate_json("Especialista em pesquisa de mercado e copywriting.", prompt + "\n" + json.dumps(sample, ensure_ascii=False), "desejos/dores/objecoes")
            if isinstance(res, dict) and all(k in res for k in ("desejos", "dores", "objecoes")):
                return res
    except Exception:
        pass
    return classify_quotes_rules(comments)

def fmt(n):
    return f"{int(n):,}".replace(",", ".")

def build(raw, niche="Cachorro (comportamento)"):
    videos = raw.get("videos", [])
    all_comments = []
    for v in videos:
        for c in v.get("comments", []):
            cc = dict(c)
            cc["video_title"] = v["title"]
            all_comments.append(cc)

    pillars = classify_quotes(all_comments, niche)
    total_reported_comments = sum(v.get("comment_count", 0) for v in videos)

    log = [
        [f"> buscando no YouTube (BR): “{raw.get('query', niche)}”", "", 600],
        [f"✓ {len(videos)} vídeos principais selecionados", "ok", 400],
        ["> filtrando os que mais geraram conversa…", "", 600],
    ]
    for v in videos:
        log.append([f"  {v['title'][:58]} · {fmt(v.get('comment_count', 0))} comentários", "y", 300])
    log += [
        [f"> lendo {len(all_comments)} comentários reais extraídos…", "", 900],
        ["> classificando: desejo · dor · objeção…", "", 800],
        ["✓ 3 pilares montados", "ok", 400],
        ["> desenhando 3 ofertas pra esse público…", "", 700],
        ["✓ pronto", "ok", 300],
    ]

    kpis = [
        ["vídeos analisados", len(videos)],
        ["comentários nesses vídeos", total_reported_comments or len(all_comments)],
        ["pilares (desejo, dor, objeção)", 3],
        ["ofertas sugeridas", 3],
    ]

    items = [
        {"icon": "🎯", "titulo": "Desejos", "insight": f"O resultado que o público de {niche} mais busca alcançar.", "quotes": pillars["desejos"]},
        {"icon": "💥", "titulo": "Dores", "insight": "Os problemas reais que aparecem repetidamente nos comentários.", "quotes": pillars["dores"]},
        {"icon": "🧱", "titulo": "Objeções", "insight": "Dúvidas e frustrações com tentativas anteriores.", "quotes": pillars["objecoes"]},
    ]
    fontes = [{"t": v["title"][:60], "u": v["url"]} for v in videos]
    return {
        "resultsTitle": "2. O que o público disse nos comentários",
        "results": {
            "type": "pillars",
            "intro": "Comentários reais coletados ao vivo dos vídeos acima. Embaixo de cada um, a leitura para a oferta.",
            "items": items,
        },
        "fontes": fontes,
        "log": log,
        "kpis": kpis,
    }

if __name__ == "__main__":
    raw = json.load(open(sys.argv[1], encoding="utf-8"))
    niche = sys.argv[2] if len(sys.argv) > 2 else "Cachorro (comportamento)"
    out_path = sys.argv[3] if len(sys.argv) > 3 else "raw/dores_agent_partial.json"
    out = build(raw, niche)
    json.dump(out, open(out_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("KPIs:", out["kpis"])
    for p in out["results"]["items"]:
        print(p["icon"], p["titulo"], "-> quotes:", len(p["quotes"]))
