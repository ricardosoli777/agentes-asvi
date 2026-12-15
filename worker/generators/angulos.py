"""20 Ângulos generator.
Input: scaled offer (name, niche, audience, ad_count).
Output: 20 angle cards [title, hook, tag] + standalone HTML identical in layout/style to app/angulos/index.html."""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import llm

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
ORIG_HTML = os.path.join(ROOT, "app", "angulos", "index.html")

def offline_angles(offer_name, niche, audience):
    base = [
        ("Sem tempo", f"15 minutos por dia aplicando {offer_name} sem parar a rotina.", "rotina"),
        ("Iniciante do zero", f"Feito pra quem nunca tentou nada em {niche}.", "iniciante"),
        ("Sem equipamento caro", f"Só o básico que você já tem em casa pra {niche}.", "prático"),
        ("Desafio de 21 dias", "Um calendário, uma tarefa por dia, um check.", "desafio"),
        ("Antes de dormir", "Rotina leve à noite pra desacelerar e avançar.", "noite"),
        ("Logo ao acordar", "10 minutos pela manhã pra começar no controle.", "manhã"),
        ("Para quem já tentou tudo", "O método direto sem enrolação e sem promessa milagrosa.", "céticos"),
        ("Economia de tempo e dinheiro", "Paga uma vez, sem mensalidade nem assinatura.", "econômico"),
        ("Em viagem ou fora de casa", "Funciona em qualquer lugar direto do celular.", "viagem"),
        ("Com privacidade total", "No seu espaço, no seu ritmo, sem ninguém olhando.", "privacidade"),
        ("Resultado em 7 dias", "Primeiras vitórias visíveis já na primeira semana.", "rápido"),
        ("Para quem trabalha fora", "Pensado para quem tem rotina apertada de trabalho.", "trabalho"),
        ("Para quem tem 45+", f"Passo a passo seguro e adaptado em {niche}.", "45+"),
        ("Com apoio passo a passo", "Checklist diário e área de membros pra não travar.", "guiado"),
        ("Gamificado", "Fases, medalhas e sequência pra manter o ritmo.", "jogo"),
        ("Para fazer em dupla", "Aplique junto com quem mora com você.", "casal"),
        ("Fim de semana", "Plano intensivo de sábado e domingo pra destravar.", "fim de semana"),
        ("Para mães ocupadas", "Enquanto sobra uma janela de 10 minutos no dia.", "mães"),
        ("Foco no essencial", "Corte o excesso e faça só o que dá resultado.", "essencial"),
        ("Plano definitivo", f"Transforme {audience} com consistência em 30 dias.", "30 dias"),
    ]
    return [[t, h, tag] for t, h, tag in base]

def generate_angles(offer_name, niche="Saúde e bem-estar", audience="público geral", ads_badge="+1 mil anúncios ativos", source_tag="oferta escalada · Raspagem ao vivo"):
    mode = "offline_fallback"
    angles = None
    if llm.has_key():
        try:
            res = llm.generate_json(
                "Você é um estrategista de tráfego direto em PT-BR.",
                f"Oferta: {offer_name}\nNicho: {niche}\nPúblico: {audience}\n"
                "Crie exatamente 20 ângulos distintos para vender a mesma oferta sem mudar o produto. "
                "Retorne JSON {\"angles\": [[titulo_curto, hook_1_frase, tag_curta], ...]} com 20 itens.",
                "{\"angles\": [[string, string, string]]}",
            )
            cand = res.get("angles")
            if isinstance(cand, list) and len(cand) == 20:
                angles = cand
                mode = "openai"
        except Exception:
            pass
    if not angles:
        angles = offline_angles(offer_name, niche, audience)

    html = open(ORIG_HTML, encoding="utf-8").read()
    # Replace offer metadata and angles array while preserving exact CSS/DOM/animation
    html = html.replace("oferta escalada · Minera ROI", source_tag)
    html = html.replace("Pilates na Parede (BetterMe)", offer_name)
    html = html.replace("+6 mil anúncios ativos", ads_badge)
    start = html.index("const A=[")
    end = html.index("];\nconst g=document.getElementById('g')") + 1
    new_array = "const A=" + json.dumps(angles, ensure_ascii=False, indent=0)
    html = html[:start] + new_array + html[end:]

    out_dir = os.path.join(ROOT, "worker", "out", "angulos")
    os.makedirs(out_dir, exist_ok=True)
    out_html = os.path.join(out_dir, "index.html")
    open(out_html, "w", encoding="utf-8").write(html)
    return {"mode": mode, "offer": offer_name, "angles_count": len(angles), "out_html": out_html, "angles": angles}

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--offer", default="The 7-Day Overthinking Reset")
    ap.add_argument("--niche", default="Autoajuda / Overthinking")
    ap.add_argument("--audience", default="pessoas com mente acelerada")
    a = ap.parse_args()
    r = generate_angles(a.offer, a.niche, a.audience)
    print("MODE:", r["mode"], "COUNT:", r["angles_count"], "OUT:", r["out_html"])
