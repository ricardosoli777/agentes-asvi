"""Full Cohesive Offer Bundle Generator (Wave 4 & 5).
Generates PAGE, PX, MEMB, BUMPS, UPSELL, and a matching checkout banner.svg
100% aligned with the scraped niche, selected idea, language, and currency.
Writes runnable /out/<agent>/<run_id>/{pagina/, membros/, data.js, banner.svg}."""
import html as _html
import json, os, re, sys
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import llm

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
SAMPLES = os.path.join(ROOT, "contract", "samples")

CURRENCIES = {
    "br": ("R$", "19,90", "37,00", "47,00", "97,00", "14,90", "19,90", "97,00", "pt-BR"),
    "us": ("US$", "9", "17", "27", "47", "7", "9", "37", "en"),
    "gb": ("£", "9", "17", "27", "47", "7", "9", "37", "en"),
    "es": ("€", "9", "17", "27", "47", "7", "9", "37", "es"),
    "mx": ("MX$", "149", "249", "397", "697", "99", "149", "497", "es"),
    "fr": ("€", "9", "17", "27", "47", "7", "9", "37", "en"),
    "de": ("€", "9", "17", "27", "47", "7", "9", "37", "en"),
}

THEME_META = {
    "amazon": ("#f26b1d", "#fff", "#fff8ef", "#2a1408", "#f3e6d8", "📚"),
    "dores": ("#2f9e6b", "#fff", "#f6fbf7", "#12261c", "#e3efe8", "💬"),
    "reclama": ("#1f6feb", "#fff", "#f4f8ff", "#0b1d3a", "#e2eaf7", "📣"),
    "nutra": ("#ff5fa2", "#fff", "#fff5f9", "#3a0f24", "#f7e1ea", "🧪"),
    "etsy": ("#5b8c6e", "#fff", "#f7f5ef", "#1e3327", "#ebe7dc", "🧾"),
    "app": ("#c9a227", "#111", "#f5f3ee", "#0d1530", "#e9e4d6", "📱"),
    "modela": ("#e2557b", "#fff", "#fff6f8", "#2b1220", "#f3e3e8", "🧬"),
}

def load_sample(agent_id):
    return json.load(open(os.path.join(SAMPLES, f"{agent_id}.json"), encoding="utf-8"))

def resolve_lang(agent_id, country):
    if country == "br" or agent_id in ("dores", "reclama", "nutra"):
        return "pt-BR"
    if country in ("es", "mx") or agent_id == "modela":
        return "es"
    return "en"

DEFAULT_NICHES = {
    "amazon": "Self-Help (Autoajuda)",
    "dores": "Cachorro (comportamento)",
    "reclama": "Cursos de Idiomas",
    "etsy": "Budget planner (planilha de orçamento)",
    "app": "Saúde e bem-estar",
    "nutra": "Rejuvenescimento",
}

def _currency_tuple(lang, country):
    key = "br" if lang == "pt-BR" else ("es" if lang == "es" and country not in ("es", "mx") else country)
    return CURRENCIES.get(key, CURRENCIES["us"])

def _dynamic_ideas(agent_id, niche, country, items):
    lang = resolve_lang(agent_id, country)
    cur, p_basic, p_mid, p_old_b, p_old_c, _, _, _, _ = _currency_tuple(lang, country)
    clean_niche = (niche or "Oferta").split("(")[0].strip()
    top_title = ""
    if items:
        first = items[0]
        top_title = (first.get("h") or first.get("titulo") or "").split("—")[0].split("·")[0].strip()[:42]
    top_title = top_title or clean_niche
    if lang == "pt-BR":
        ideas = [
            {"titulo": f"Protocolo 7 Dias: {clean_niche}", "formato": f"Desafio com login · {cur} {p_mid}",
             "desc": f"Passo a passo diário de 10 minutos criado em cima das dores e líderes reais de {clean_niche}.",
             "score": [["Demanda", "alta"], ["Concorrência", "média"]], "built": True},
            {"titulo": f"Guia Prático + Checklists de {clean_niche}", "formato": f"Guia digital · {cur} {p_basic}",
             "desc": f"Plano direto sem enrolação para destravar {clean_niche} ({top_title}).",
             "score": [["Demanda", "alta"], ["Concorrência", "baixa"]]},
            {"titulo": f"Plano de 21 Dias em {clean_niche}", "formato": f"Mini-curso · {cur} 47,00",
             "desc": f"Rotina guiada para manter consistência e resultado em {clean_niche}.",
             "score": [["Demanda", "média"], ["Concorrência", "baixa"]]},
        ]
        if agent_id == "amazon":
            ideas += [
                {"titulo": f"52 Cartões de {clean_niche}", "formato": f"Cards digitais · {cur} {p_basic}",
                 "desc": f"Cartões diários para aplicar {clean_niche} no celular.",
                 "score": [["Demanda", "média"], ["Concorrência", "baixa"]]},
                {"titulo": f"Áudios Guiados de {clean_niche}", "formato": f"Áudios curtos · {cur} 47,00",
                 "desc": "10 áudios de 5 minutos narrados em português.",
                 "score": [["Demanda", "média"], ["Concorrência", "média"]]},
            ]
        entrega = {
            "nome": f"Protocolo 7 Dias: {clean_niche}",
            "resumo": f"Desafio de 7 dias, {cur} {p_mid}, em português — criado ao vivo para {clean_niche}.",
        }
    elif lang == "es":
        ideas = [
            {"titulo": f"Reto 7 Días de {clean_niche}", "formato": f"Reto 7 días · {cur} {p_mid}",
             "desc": f"Una misión práctica de 10 minutos al día basada en los líderes ({top_title}).",
             "score": [["Demanda", "alta"], ["Competencia", "media"]], "built": True},
            {"titulo": f"Diario Guiado de {clean_niche} (30 días)", "formato": f"Diario imprimible · {cur} {p_basic}",
             "desc": f"30 ejercicios prácticos inspirados en el top de {clean_niche}.",
             "score": [["Demanda", "alta"], ["Competencia", "baja"]]},
            {"titulo": f"Protocolo Práctico: {top_title}", "formato": f"Guía + checklist · {cur} {p_mid}",
             "desc": "Resumen accionable en 7 pasos para aplicar hoy.",
             "score": [["Demanda", "media"], ["Competencia", "baja"]]},
            {"titulo": f"52 Tarjetas de {clean_niche}", "formato": f"Tarjetas digitales · {cur} {p_basic}",
             "desc": f"Tarjetas diarias para avanzar en {clean_niche}.",
             "score": [["Demanda", "media"], ["Competencia", "baja"]]},
            {"titulo": f"Audios Guiados de {clean_niche}", "formato": f"Audios cortos · {cur} 27",
             "desc": f"10 audios de 5 minutos en español para el día a día.",
             "score": [["Demanda", "media"], ["Competencia", "media"]]},
        ]
        entrega = {"nome": f"Reto 7 Días de {clean_niche}", "resumo": f"Reto de 7 días, {cur} {p_mid}, en español."}
    else:
        ideas = [
            {"titulo": f"The 7-Day {clean_niche} Reset", "formato": f"7-day challenge · {cur} {p_basic}",
             "desc": f"One 10-minute daily mission built on the category leaders ({top_title}).",
             "score": [["Demand", "high"], ["Competition", "medium"]], "built": True},
            {"titulo": f"{clean_niche} Action Journal (30 prompts)", "formato": f"Printable journal · {cur} {p_basic}",
             "desc": f"30 practical prompts inspired by the top ranking in {clean_niche} ({country.upper()}).",
             "score": [["Demand", "high"], ["Competition", "medium"]]},
            {"titulo": f"{clean_niche} Quick-Start Kit", "formato": f"Checklist + guide · {cur} {p_mid}",
             "desc": f"Direct action plan inspired by the highest-rated books in {clean_niche}.",
             "score": [["Demand", "high"], ["Competition", "medium"]]},
            {"titulo": f"{clean_niche} Daily Cards", "formato": f"Digital cards · {cur} {p_basic}",
             "desc": "52 practical cards ready for phone use.",
             "score": [["Demand", "medium"], ["Competition", "low"]]},
            {"titulo": f"5-Minute {clean_niche} Audios", "formato": f"Guided audios · {cur} 14",
             "desc": "10 short audios for daily routine.",
             "score": [["Demand", "medium"], ["Competition", "medium"]]},
        ]
        entrega = {"nome": f"The 7-Day {clean_niche} Reset", "resumo": f"7-day challenge, {cur} {p_basic}, in English ({country.upper()})."}
    return ideas, entrega

def _extract_price(formato, default_price):
    m = re.search(r"((?:R\$|US\$|MX\$|€|£)\s*[\d.,]+)", formato or "")
    return m.group(1) if m else default_price

def _fallback_cohesive_content(agent_id, offer_title, offer_desc, offer_price, niche, country, scraped_items, sample):
    lang = resolve_lang(agent_id, country)
    cur, p_basic, p_mid, p_old_b, p_old_c, p_b1, p_b2, p_up, _ = _currency_tuple(lang, country)
    cor, btn_txt, bg, escuro, fundo_desk, icon = THEME_META.get(agent_id, THEME_META["amazon"])
    clean_niche = (niche or offer_title).split("(")[0].strip()
    top_refs = [it.get("h", "").split("—")[0].strip()[:45] for it in (scraped_items or [])[:3] if it.get("h")]
    ref_line = ", ".join(top_refs) if top_refs else clean_niche

    if lang == "pt-BR":
        page = {
            "lang": "pt-BR",
            "nome": offer_title,
            "cor": cor,
            "btnTxt": btn_txt,
            "bg": bg,
            "topo": "Acesso imediato · 10 minutos por dia · garantia de 7 dias",
            "headline": f"{offer_title}: <span>resultados práticos em 7 dias</span> em {clean_niche}",
            "sub": f"{offer_desc} Baseado no que mais vende agora ({ref_line}).",
            "banner": "",
            "cta": f"Quero começar o {offer_title} →",
            "dorTitulo": "Você se identifica?",
            "dores": [
                f"😩 Já leu ou tentou várias dicas soltas sobre {clean_niche} e travou na prática",
                "🔁 Sente que repete os mesmos erros por falta de um passo a passo diário",
                "⏰ Não tem horas sobrando pra cursos longos e cheios de teoria",
                "📱 Fica consumindo conteúdo na internet sem ver mudança real",
                "😮‍💨 Bate a frustração de saber o que precisa mudar e não conseguir manter",
                "🎯 Quer um plano simples, de 10 minutos por dia, direto ao ponto",
            ],
            "modTitulo": "O que você vai fazer nos 7 dias",
            "modulos": [
                ["Dia 1 · Diagnóstico Rápido", f"Mapear o ponto exato que mais trava você hoje em {clean_niche}."],
                ["Dia 2 · Corte de Ruído", "Eliminar os 3 hábitos que sabotam sua evolução sem você perceber."],
                ["Dia 3 · O Mecanismo Prático", "Aplicar a técnica central validada pelos líderes do tema em 10 minutos."],
                ["Dia 4 · Conversa e Clareza", "Checklist direto de ações para destravar confiança e consistência."],
                ["Dia 5 · Plano de Contingência", "O que fazer exatamente nos dias difíceis para não voltar à estaca zero."],
                ["Dia 6 · Aceleração Guiada", "Ajuste fino de rotina baseado no que funcionou na sua semana."],
                ["Dia 7 · Rotina Blindada", f"Seu protocolo pessoal para manter resultados duradouros em {clean_niche}."],
            ],
            "galTitulo": f"Por dentro de {offer_title}",
            "imgs": sample["PAGE"]["imgs"],
            "ofTitulo": f"Comece {offer_title} hoje",
            "de": f"{cur} {p_old_c}",
            "por": offer_price,
            "ofNota": "Pagamento único · acesso imediato pelo celular · sem mensalidade",
            "demoCheckout": "Checkout de demonstração: conecte seu gateway (Stripe/Kiwify/Hotmart) para vender.",
            "garTitulo": "Garantia incondicional de 7 dias",
            "garTexto": f"Aplique as missões de {offer_title}. Se não sentir diferença real, devolvemos 100% do seu dinheiro.",
            "faqTitulo": "Dúvidas frequentes",
            "faq": [
                ["Quanto tempo leva por dia?", "Cerca de 10 minutos por dia, direto do celular."],
                ["Como recebo o acesso?", "Assim que confirmar, você entra com seu e-mail na área de membros."],
                ["Funciona para quem está começando do zero?", "Sim. Cada dia traz instruções curtas, práticas e sem complicação."],
                ["E se eu não gostar?", "Você tem 7 dias de garantia total. Basta pedir o reembolso."],
            ],
            "rodape": f"{offer_title} · página gerada ao vivo pelo agente Asvi",
        }
        px = dict(sample["PX"])
        px.update({
            "id": agent_id,
            "t": {},
            "escuro": escuro,
            "fundoDesk": fundo_desk,
            "porBasico": f"{cur} {p_basic}",
            "garDias": "7",
            "corPreco": "#16a34a",
            "barra": f"🔥 {offer_title} · acesso imediato · pagamento único",
            "selo": f"✨ {clean_niche} • 7 dias práticos",
            "checks": ["10 minutos por dia no celular", "Baseado nos líderes do tema", "Área de membros com login por e-mail", "Pagamento único, sem assinatura"],
            "ctas": ["Quero começar hoje →", "Garantir minha vaga →", "Quero o plano completo →", "Começar meus 7 dias →"],
            "numeros": [["7", "dias guiados"], ["10 min", "por dia"], ["7 dias", "de garantia"]],
            "espelho": {
                "eb": "Seja sincero",
                "h": f"Você também sente que <mark>{clean_niche}</mark> virou um ciclo difícil de quebrar?",
                "itens": page["dores"][:5],
                "verdade": f"A verdade: não falta mais informação sobre {clean_niche}. Falta um roteiro diário curto que você realmente consiga aplicar.",
            },
            "benTitulo": "Tudo o que você destrava em um só lugar",
            "beneficios": [["🎯", "Direto ao ponto"], ["⏱️", "10 min por dia"], ["📱", "No celular"], ["🧩", "Checklists prontos"], ["🔐", "Área de membros"], ["🛡️", "Garantia 7 dias"]],
            "recTitulo": "Veja o que vem por dentro",
            "recTexto": f"7 missões guiadas para aplicar {clean_niche} sem teoria cansativa.",
            "categorias": ["Dia 1 · Diagnóstico", "Dia 2 · Clareza", "Dia 3 · Prática", "Dia 4 · Rotina", "Dia 5 · Blindagem", "Dia 6 · Ajustes", "Dia 7 · Plano Final"],
            "passosTitulo": "3 passos simples por dia",
            "passos": [["Abra a missão do dia", "Leitura rápida de 2 minutos no celular."], ["Execute o exercício", "10 minutos práticos no seu ritmo."], ["Marque como concluído", "Acompanhe seu progresso até o certificado."]],
            "calc": None,
            "linha": {
                "eb": "Sua semana",
                "h": f"De travado a <mark>no controle</mark> em {clean_niche}",
                "sub": "Um passo curto por dia durante 7 dias.",
                "itens": [[f"Dia {i+1}", m[0].split("·")[-1].strip(), m[1]] for i, m in enumerate(page["modulos"][:5])],
            },
            "pqTitulo": f"{offer_title} é para você se…",
            "praQuem": [f"Quer melhorar de verdade em {clean_niche}", "Prefere passos práticos a livros enormes", "Tem pouco tempo no dia", "Quer pagar uma única vez sem mensalidade"],
            "bonTitulo": "Você ainda leva 4 bônus inclusos",
            "bonus": [
                [f"Checklist Diário de {clean_niche}", "Folha rápida pra acompanhar cada dia.", f"{cur} 27,00"],
                ["Guia de Erros Silenciosos", "O que evitar logo na primeira semana.", f"{cur} 19,00"],
                ["Roteiro de Emergência", "O que fazer quando bater vontade de desistir.", f"{cur} 27,00"],
                ["Mapa de Continuidade (30 Dias)", "Como manter os resultados depois do desafio.", f"{cur} 24,00"],
            ],
            "bonTotal": f"Total dos bônus: <s>{cur} 97,00</s> → GRÁTIS hoje no Plano Completo",
            "planos": {
                "premium": {"nome": "Plano Completo", "sub": f"{offer_title} + 4 bônus + Área de Membros", "de": f"{cur} {p_old_c}", "por": offer_price, "cta": "Quero o Plano Completo", "itens": [offer_title, "Área de membros com progresso", "Acesso vitalício", "🎁 Checklist Diário", "🎁 Guia de Erros Silenciosos", "🎁 Roteiro de Emergência", "🎁 Mapa de 30 Dias"]},
                "basico": {"nome": "Plano Básico", "sub": "Só o desafio principal", "de": f"{cur} {p_old_b}", "por": f"{cur} {p_basic}", "cta": "Quero só o básico", "itens": [offer_title, "Acesso pelo celular", "✗ 4 bônus exclusivos", "✗ Mapa de 30 Dias"]},
            },
            "faq": page["faq"],
            "ultima": [f"Comece {offer_title} hoje mesmo", "10 minutos por dia durante 7 dias, com garantia total de 7 dias."],
            "legal": "Conteúdo educacional de apoio. Resultados variam conforme dedicação pessoal. Este site não é afiliado à Amazon ou Meta.",
            "inclui": [["📘", "7 missões práticas"], ["📱", "Acesso no celular"], ["✅", "Checklists diários"], ["🎁", "4 bônus inclusos"], ["🔐", "Login por e-mail"], ["🏅", "Certificado final"]],
            "objTitulo": "Ainda em <mark>dúvida</mark>? Normal.",
            "objecoes": [
                ["Não tenho tempo pra estudar.", "Cada missão leva cerca de 10 minutos, feita pra caber na rotina."],
                ["Já tentei outras coisas antes.", "Aqui você não lê teoria longa: faz uma ação prática simples por dia."],
                ["Tem mensalidade?", "Não. Você paga uma única vez e fica com acesso vitalício."],
                ["E se não servir pra mim?", "Você tem 7 dias de garantia integral sem burocracia."],
            ],
            "depoTitulo": "O que quem aplica sente",
            "depo": [
                ["Leitor · exemplo", f"“Em 4 dias aplicando o passo a passo de {clean_niche} já senti diferença na rotina.”", clean_niche],
                ["Cliente · exemplo", "“Direto ao ponto, sem enrolação. Consegui seguir todos os dias.”", "7 dias"],
                ["Aluno · exemplo", "“Valeu cada centavo pelo plano prático.”", "Área de membros"],
            ],
        })
        memb = {
            "id": agent_id,
            "nome": offer_title,
            "icon": icon,
            "cor": cor,
            "btnTxt": btn_txt,
            "t": {"area": "Área de membros", "loginSub": "Entre com o e-mail usado na compra.", "email": "seu@email.com", "entrar": "Entrar", "loginNota": "Demonstração: qualquer e-mail entra.", "sair": "sair", "prog": "Seu progresso", "unid": "DIA", "concluir": "Marcar como concluído ✓", "feito": "Concluído ✓ (fechar)"},
            "dias": [{"t": m[0].split("·")[-1].strip(), "s": [m[1], f"Separe 10 minutos hoje focando em {clean_niche}.", "Anote a principal mudança percebida no seu dia.", "Marque o dia como concluído antes de dormir."], "tip": "Consistência de 10 minutos por dia supera intensidade de um único dia."} for m in page["modulos"]],
        }
        bumps = {
            "lang": "pt",
            "itens": [
                {"t": f"Guia de Conversas e Ações Rápidas em {clean_niche}", "p": f"Frases e roteiros prontos para destravar situações reais de {clean_niche} sem travar.", "de": f"{cur} 37,00", "por": f"{cur} {p_b1}", "img": sample["BUMPS"]["itens"][0]["img"], "capa": "PDF + áudio rápido", "oque": ["15 roteiros prontos pra usar na hora", "O que evitar nos momentos de tensão", "Checklist de bolso no celular"]},
                {"t": f"Plano de Blindagem e Manutenção (30 Dias)", "p": f"Como manter a evolução de {clean_niche} após concluir os 7 dias iniciais.", "de": f"{cur} 47,00", "por": f"{cur} {p_b2}", "img": sample["BUMPS"]["itens"][1]["img"], "capa": "Checklist 30 dias", "oque": ["Calendário semanal pronto", "Sinais de alerta para corrigir rota", "Revisão guiada de domingo em 5 min"]},
            ],
        }
        upsell = {
            "titulo": f"Mentoria Gravada: Domínio Total em {clean_niche}",
            "formato": f"Upsell Pós-Compra · {cur} {p_up} (de {cur} 197,00)",
            "sub": f"Aprofundamento completo em vídeo + casos reais para quem quer acelerar os resultados de {offer_title}.",
            "de": f"{cur} 197,00",
            "por": f"{cur} {p_up}",
            "beneficios": [f"4 aulas avançadas sobre {clean_niche}", "Estudos de caso práticos comentados", "Modelos editáveis de acompanhamento", "Acesso imediato liberado na mesma área de membros"],
        }
    elif lang == "es":
        page = dict(sample["PAGE"])
        page.update({"lang": "es", "nome": offer_title, "cor": cor, "btnTxt": btn_txt, "bg": bg,
                     "headline": f"{offer_title}: <span>resultados prácticos en 7 días</span>", "sub": offer_desc, "por": offer_price, "de": f"{cur} {p_old_c}",
                     "rodape": f"{offer_title} · página generada por Agentes Asvi"})
        px = dict(sample["PX"])
        px.update({"id": agent_id, "escuro": escuro, "fundoDesk": fundo_desk, "porBasico": f"{cur} {p_basic}", "barra": f"🔥 {offer_title}"})
        memb = dict(sample["MEMB"])
        memb.update({"nome": offer_title, "cor": cor, "btnTxt": btn_txt})
        bumps = dict(sample.get("BUMPS") or {"lang": "es", "itens": []})
        upsell = {"titulo": f"Pack Avanzado de {clean_niche}", "formato": f"Upsell · {cur} {p_up}", "sub": f"Complemento avanzado para {offer_title}.", "de": f"{cur} 97", "por": f"{cur} {p_up}", "beneficios": ["4 clases avanzadas", "Guía de 30 días", "Acceso inmediato"]}
    else:
        page = dict(sample["PAGE"])
        page.update({"lang": "en", "nome": offer_title, "cor": cor, "btnTxt": btn_txt, "bg": bg,
                     "headline": f"{offer_title}: <span>practical results in 7 days</span>", "sub": offer_desc, "por": offer_price, "de": f"{cur} {p_old_c}",
                     "rodape": f"{offer_title} · generated by Agentes Asvi"})
        px = dict(sample["PX"])
        px.update({"id": agent_id, "escuro": escuro, "fundoDesk": fundo_desk, "porBasico": f"{cur} {p_basic}", "barra": f"🔥 {offer_title}"})
        memb = dict(sample["MEMB"])
        memb.update({"nome": offer_title, "cor": cor, "btnTxt": btn_txt})
        bumps = dict(sample.get("BUMPS") or {"lang": "en", "itens": []})
        upsell = {"titulo": f"{clean_niche} 30-Day Mastery Bundle", "formato": f"Upsell · {cur} {p_up}", "sub": f"Advanced toolkit for {offer_title}.", "de": f"{cur} 97", "por": f"{cur} {p_up}", "beneficios": ["4 deep-dive lessons", "30-day continuity roadmap", "Instant access"]}

    return {"PAGE": page, "PX": px, "MEMB": memb, "BUMPS": bumps, "UPSELL": upsell, "lang": lang}

def build_cohesive_offer(agent_id, idea, niche, country, scraped_items, sample):
    offer_title = idea.get("titulo") or sample["AGENT"]["entrega"]["nome"]
    offer_desc = idea.get("desc") or sample["AGENT"]["entrega"]["resumo"]
    lang = resolve_lang(agent_id, country)
    ct = _currency_tuple(lang, country)
    cur = ct[0]
    default_p = f"{cur} {ct[2]}"
    offer_price = _extract_price(idea.get("formato", ""), default_p)

    # Check if this is the untouched default run (keep original rich sample when exact default)
    is_default = (
        (agent_id == "amazon" and country == "us" and (not niche or niche == "Self-Help (Autoajuda)") and "Overthinking" in offer_title)
        or (agent_id != "amazon" and offer_title == sample["AGENT"]["ideas"][0]["titulo"])
    )
    if is_default and not llm.has_key():
        lang = resolve_lang(agent_id, country)
        upsell = {
            "titulo": f"{offer_title} · Próximo Nível (30 Dias)" if lang == "pt-BR" else f"{offer_title} · 30-Day Pro Pack",
            "formato": f"Upsell · {cur} {CURRENCIES.get(country, CURRENCIES['us'])[7]}",
            "sub": "Acompanhamento avançado para quem acabou de comprar e quer acelerar os resultados.",
            "de": f"{cur} 147",
            "por": f"{cur} {CURRENCIES.get(country, CURRENCIES['us'])[7]}",
            "beneficios": ["Plano de continuidade de 30 dias", "Aulas extras práticas", "Checklists editáveis", "Acesso imediato"],
        }
        return {
            "mode": "default_sample",
            "PAGE": dict(sample["PAGE"]),
            "PX": dict(sample["PX"]),
            "MEMB": dict(sample["MEMB"]),
            "BUMPS": dict(sample.get("BUMPS") or {"lang": lang[:2], "itens": []}),
            "UPSELL": upsell,
            "lang": lang,
        }

    fb = _fallback_cohesive_content(agent_id, offer_title, offer_desc, offer_price, niche, country, scraped_items, sample)
    mode = "offline_cohesive"

    if llm.has_key():
        try:
            lang = fb["lang"]
            ctx = json.dumps({"offer": offer_title, "desc": offer_desc, "price": offer_price, "niche": niche, "lang": lang, "scraped_top": (scraped_items or [])[:5]}, ensure_ascii=False)[:5000]
            res = llm.generate_json(
                f"Você gera funis completos (página, área de membros, 2 order bumps e 1 upsell) 100% coesos no idioma {lang}.",
                "Com base na oferta escolhida abaixo, gere JSON com:\n"
                "- headline, sub, dores (6 strings), modulos (7 pares [titulo, desc])\n"
                "- dias (7 objetos {t, s:[3 passos], tip})\n"
                "- bumps (2 objetos {t, p, de, por, capa, oque:[3 itens]})\n"
                "- upsell ({titulo, sub, de, por, beneficios:[4 itens]})\n"
                "- bonus (4 trios [titulo, desc, de_preco])\n"
                "- faq (4 pares [pergunta, resposta])\n" + ctx,
                "{headline, sub, dores, modulos, dias, bumps, upsell, bonus, faq}",
            )
            if isinstance(res, dict) and res.get("headline") and res.get("modulos"):
                fb["PAGE"]["headline"] = res["headline"]
                fb["PAGE"]["sub"] = res.get("sub", fb["PAGE"]["sub"])
                if res.get("dores"):
                    fb["PAGE"]["dores"] = res["dores"][:6]
                    fb["PX"]["espelho"]["itens"] = res["dores"][:5]
                fb["PAGE"]["modulos"] = res["modulos"][:7]
                if res.get("dias"):
                    fb["MEMB"]["dias"] = res["dias"][:7]
                if res.get("bumps") and len(res["bumps"]) >= 2:
                    for idx in range(2):
                        b_src = res["bumps"][idx]
                        b_dst = fb["BUMPS"]["itens"][idx]
                        b_dst.update({k: b_src[k] for k in ("t", "p", "de", "por", "capa", "oque") if k in b_src})
                if res.get("upsell"):
                    fb["UPSELL"].update(res["upsell"])
                    fb["UPSELL"]["formato"] = f"Upsell · {fb['UPSELL'].get('por', '')}"
                if res.get("bonus"):
                    fb["PX"]["bonus"] = res["bonus"][:4]
                if res.get("faq"):
                    fb["PAGE"]["faq"] = res["faq"][:4]
                    fb["PX"]["faq"] = res["faq"][:4]
                mode = "openai"
        except Exception:
            pass

    fb["mode"] = mode
    return fb

def render_banner_svg(title, niche, price, cor, out_path):
    t = _html.escape(title[:52])
    n = _html.escape((niche or "").split("(")[0].strip()[:36].upper())
    p = _html.escape(price)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1376" height="768" viewBox="0 0 1376 768">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#0b0d12"/>
      <stop offset="100%" stop-color="#171c26"/>
    </linearGradient>
    <radialGradient id="gl" cx="80%" cy="25%" r="60%">
      <stop offset="0%" stop-color="{cor}" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="{cor}" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <rect width="1376" height="768" fill="url(#bg)"/>
  <rect width="1376" height="768" fill="url(#gl)"/>
  <rect x="64" y="64" width="1248" height="640" rx="28" fill="none" stroke="{cor}" stroke-opacity="0.35" stroke-width="2"/>
  <rect x="110" y="130" width="380" height="44" rx="22" fill="{cor}" fill-opacity="0.18" stroke="{cor}" stroke-opacity="0.5"/>
  <text x="300" y="159" text-anchor="middle" fill="{cor}" font-family="Poppins,Arial,sans-serif" font-size="18" font-weight="700" letter-spacing="2">{n or "OFERTA LOW TICKET"}</text>
  <text x="110" y="295" fill="#eef1f6" font-family="Poppins,Arial,sans-serif" font-size="60" font-weight="800">{t}</text>
  <text x="110" y="370" fill="#8b93a5" font-family="Poppins,Arial,sans-serif" font-size="28" font-weight="500">Acesso imediato · Área de membros inclusa · Pagamento único</text>
  <rect x="110" y="460" width="290" height="106" rx="20" fill="{cor}"/>
  <text x="255" y="527" text-anchor="middle" fill="#0b0d12" font-family="Poppins,Arial,sans-serif" font-size="44" font-weight="900">{p}</text>
  <text x="440" y="505" fill="#3ddc84" font-family="Poppins,Arial,sans-serif" font-size="24" font-weight="700">✓ Entrega automática por e-mail</text>
  <text x="440" y="545" fill="#cfd5e2" font-family="Poppins,Arial,sans-serif" font-size="22">✓ Garantia total · Compra segura</text>
</svg>'''
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    open(out_path, "w", encoding="utf-8").write(svg)

def _parse_money(s):
    m = re.search(r"([\d.,]+)", str(s or ""))
    if not m: return 0.0
    v = m.group(1)
    if "," in v and "." in v: v = v.replace(".", "").replace(",", ".")
    elif "," in v: v = v.replace(",", ".")
    try: return float(v)
    except ValueError: return 0.0

def _fmt_money(val, ref_str):
    cur = "R$ " if "R$" in ref_str else ("US$ " if "US$" in ref_str else ("€ " if "€" in ref_str else ("£ " if "£" in ref_str else "R$ ")))
    if "," in ref_str or "R$" in ref_str:
        return cur + f"{val:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return cur + (f"{val:.0f}" if float(val).is_integer() else f"{val:.2f}")

def write_checkout_page(out_dir, bundle, checkout_model="1step"):
    chk_dir = os.path.join(out_dir, "checkout")
    os.makedirs(chk_dir, exist_ok=True)
    page = bundle["PAGE"]
    bumps = bundle["BUMPS"].get("itens", [])
    upsell = bundle.get("UPSELL") or {}
    cor = page.get("cor", "#22c55e")
    nome = _html.escape(page["nome"])
    por = _html.escape(page["por"])
    banner = page["banner"]
    base_val = _parse_money(page["por"])

    bumps_html = ""
    for i, b in enumerate(bumps):
        b_val = _parse_money(b["por"])
        bumps_html += f'''<label class="ob-chk"><input type="checkbox" class="bchk" data-val="{b_val}">
          <img src="{b['img']}" alt=""><div><b>+ {_html.escape(b['t'])}</b><small>{_html.escape(b['p'])}</small><span class="pr">{_html.escape(b['por'])}</span></div></label>'''

    up_html = f'''<div class="up-box" id="up-modal">
      <div class="up-card"><span class="tag">OFERTA ESPECIAL 1-CLICK</span>
      <h3>{_html.escape(upsell.get('titulo',''))}</h3>
      <p>{_html.escape(upsell.get('sub',''))}</p>
      <ul>{"".join(f"<li>✓ {_html.escape(x)}</li>" for x in upsell.get('beneficios',[]))}</ul>
      <div class="up-pr">Por apenas <b>{_html.escape(upsell.get('por',''))}</b></div>
      <button type="button" class="cta" onclick="document.getElementById('up-modal').classList.remove('open');alert('Pedido completo simulado! O próximo passo seria redirecionar para a área de membros.')">Sim, adicionar ao meu pedido →</button>
      <button type="button" class="skip" onclick="document.getElementById('up-modal').classList.remove('open')">Não, ir direto para o acesso</button></div></div>''' if upsell else ""

    html = f'''<!DOCTYPE html><html lang="{page.get('lang','pt-BR')}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Checkout · {nome}</title>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f4f6f9;color:#141923;font-family:Poppins,sans-serif;padding:24px 16px}}
.wrap{{max-width:540px;margin:0 auto;background:#fff;border-radius:20px;overflow:hidden;box-shadow:0 20px 50px rgba(0,0,0,.08);border:1px solid #e4e8ef}}
.ban{{width:100%;display:block;aspect-ratio:16/9;object-fit:cover;background:#0b0d12}}
.bd{{padding:22px}}.tag{{display:inline-block;background:{cor}22;color:{cor};font:700 11px Poppins,sans-serif;padding:4px 10px;border-radius:99px}}
h1{{font-size:21px;margin:8px 0 4px}}.sub{{color:#5a6577;font-size:13px;margin:0 0 16px}}
.sec{{font-size:12px;text-transform:uppercase;letter-spacing:1.2px;color:#5a6577;font-weight:700;margin:18px 0 8px}}
input.inp{{width:100%;padding:11px 13px;border:1px solid #d7dde6;border-radius:10px;font:400 14px Poppins,sans-serif;margin-bottom:10px}}
.tabs{{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-bottom:12px}}
.tab{{padding:10px;border:2px solid #e2e6ee;border-radius:10px;background:#fff;font:700 13px Poppins,sans-serif;cursor:pointer}}
.tab.on{{border-color:{cor};background:{cor}12;color:{cor}}}
.ob-chk{{display:flex;gap:12px;align-items:center;padding:12px;border:2px dashed #f59e0b;background:#fffbeb;border-radius:12px;margin-bottom:10px;cursor:pointer}}
.ob-chk img{{width:54px;height:54px;border-radius:8px;object-fit:cover}}.ob-chk b{{display:block;font-size:13.5px}}.ob-chk small{{display:block;font-size:12px;color:#5a6577}}.ob-chk .pr{{font-weight:800;color:#16a34a;font-size:13px}}
.tot{{display:flex;justify-content:space-between;align-items:center;padding:14px 0;border-top:1px solid #e6eaf0;margin-top:12px;font-size:16px}}
.cta{{width:100%;padding:15px;border:0;border-radius:12px;background:#22c55e;color:#05210f;font:800 16px Poppins,sans-serif;cursor:pointer}}
.up-box{{position:fixed;inset:0;background:rgba(10,13,20,.78);display:none;align-items:center;justify-content:center;padding:18px;z-index:99}}
.up-box.open{{display:flex}}.up-card{{background:#fff;border-radius:18px;padding:24px;max-width:440px;width:100%}}.up-card ul{{padding-left:18px;font-size:13px}}.up-pr{{font-size:18px;margin:12px 0}}
.skip{{margin-top:8px;width:100%;background:transparent;border:0;color:#64748b;font:600 13px Poppins,sans-serif;cursor:pointer}}
</style></head><body>
<div class="wrap"><img class="ban" src="{banner}" alt="">
<div class="bd"><span class="tag">MODELO DE CHECKOUT · {checkout_model.upper()}</span>
<h1>{nome}</h1><p class="sub">Acesso imediato no seu e-mail · Garantia total</p>
<div class="sec">1. Seus dados</div>
<input class="inp" type="text" placeholder="Seu nome completo"><input class="inp" type="email" placeholder="Seu melhor e-mail (para receber o acesso)">
<div class="sec">2. Pagamento</div>
<div class="tabs"><button type="button" class="tab on" onclick="this.classList.add('on');this.nextElementSibling.classList.remove('on')">⚡ Pix (aprovação na hora)</button><button type="button" class="tab" onclick="this.classList.add('on');this.previousElementSibling.classList.remove('on')">💳 Cartão de Crédito</button></div>
{f'<div class="sec">3. Aproveite também (Order Bumps)</div>{bumps_html}' if bumps_html else ''}
<div class="tot"><span>Total hoje</span><b id="tot">{por}</b></div>
<button type="button" class="cta" onclick="const m=document.getElementById('up-modal');if(m)m.classList.add('open');else alert('Checkout de demonstração concluído!')">Finalizar compra →</button>
</div></div>{up_html}
<script>
const base={base_val}, ref={json.dumps(page['por'])};
function fmt(v){{const c=ref.includes('R$')?'R$ ':(ref.includes('US$')?'US$ ':(ref.includes('€')?'€ ':'R$ '));return c+(ref.includes('R$')||ref.includes(',')?v.toFixed(2).replace('.',','):Math.round(v));}}
document.querySelectorAll('.bchk').forEach(c=>c.onchange=()=>{{let t=base;document.querySelectorAll('.bchk:checked').forEach(x=>t+=parseFloat(x.dataset.val||0));document.getElementById('tot').textContent=fmt(t);}});
</script></body></html>'''
    open(os.path.join(chk_dir, "index.html"), "w", encoding="utf-8").write(html)

def _write_data_and_html(out_dir, agent_id, bundle, mp_patch):
    px_out = dict(bundle["PX"])
    js_lines = [
        f"window.PAGE = {json.dumps(bundle['PAGE'], ensure_ascii=False)};",
        f"window.PX = {json.dumps(px_out, ensure_ascii=False)};",
        "if (window.PX_EN && window.PAGE.lang === 'en') window.PX.t = window.PX_EN;",
        f"window.PX.img = {json.dumps(mp_patch, ensure_ascii=False)} || (window.MP || {{}})[{json.dumps(agent_id)}] || {{}};",
        f"window.MEMB = {json.dumps(bundle['MEMB'], ensure_ascii=False)};",
        "window.BUMPS = window.BUMPS || {};",
        f"window.BUMPS[{json.dumps(agent_id)}] = {json.dumps(bundle['BUMPS'], ensure_ascii=False)};",
    ]
    open(os.path.join(out_dir, "data.js"), "w", encoding="utf-8").write("\n".join(js_lines) + "\n")

    pag_html = """<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet"></head>
<body><script src="/assets/media.js"></script><script src="/assets/px-lang.js"></script><script src="/assets/media-paginas.js"></script><script src="/assets/bumps.js"></script><script src="../data.js"></script><script src="/assets/page.js"></script></body></html>"""
    open(os.path.join(out_dir, "pagina", "index.html"), "w", encoding="utf-8").write(pag_html)

    mem_html = """<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800&display=swap" rel="stylesheet"></head>
<body><script src="/assets/media.js"></script><script src="/assets/bumps.js"></script><script src="../data.js"></script><script src="/assets/members.js"></script></body></html>"""
    open(os.path.join(out_dir, "membros", "index.html"), "w", encoding="utf-8").write(mem_html)

def write_run_site(agent_id, run_id, bundle):
    from generators import creatives as cr
    out_dir = os.path.join(ROOT, "worker", "out", agent_id, run_id)
    os.makedirs(os.path.join(out_dir, "pagina"), exist_ok=True)
    os.makedirs(os.path.join(out_dir, "membros"), exist_ok=True)

    url_prefix = f"/out/{agent_id}/{run_id}"
    banner_path = os.path.join(out_dir, "banner.svg")
    banner_url = f"{url_prefix}/banner.svg"
    render_banner_svg(
        bundle["PAGE"]["nome"],
        bundle.get("niche") or agent_id,
        bundle["PAGE"]["por"],
        bundle["PAGE"]["cor"],
        banner_path,
    )
    if bundle.get("AGENT", {}).get("entrega"):
        bundle["AGENT"]["entrega"]["banner"] = banner_url
    bundle["PAGE"]["banner"] = banner_url

    # Generate matched SVG visuals for sales page + bumps (replaces Overthinking assets!)
    if bundle.get("mode") != "default_sample":
        mp_patch, _ = cr.generate_page_visuals(bundle, out_dir, url_prefix)
        bundle["PAGE"]["imgs"] = mp_patch["paginas"]
    else:
        mp_patch = None

    _write_data_and_html(out_dir, agent_id, bundle, mp_patch)
    write_checkout_page(out_dir, bundle, checkout_model=bundle.get("checkout_model", "1step"))
    bundle["mp_patch"] = mp_patch
    json.dump(bundle, open(os.path.join(out_dir, "bundle.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return {
        "paginaUrl": f"{url_prefix}/pagina/",
        "membrosUrl": f"{url_prefix}/membros/",
        "checkoutUrl": f"{url_prefix}/checkout/",
        "bannerUrl": banner_url,
    }

def finalize_creatives(agent_id, run_id, approved_bumps=None, approved_upsell=None, checkout_model="1step"):
    from generators import creatives as cr
    out_dir = os.path.join(ROOT, "worker", "out", agent_id, run_id)
    bpath = os.path.join(out_dir, "bundle.json")
    bundle = json.load(open(bpath, encoding="utf-8"))
    url_prefix = f"/out/{agent_id}/{run_id}"

    if approved_bumps is not None:
        bundle["BUMPS"]["itens"] = approved_bumps
    if approved_upsell is not None:
        bundle["UPSELL"] = approved_upsell
    bundle["checkout_model"] = checkout_model or "1step"

    mp_patch = bundle.get("mp_patch")
    _write_data_and_html(out_dir, agent_id, bundle, mp_patch)
    write_checkout_page(out_dir, bundle, checkout_model=bundle["checkout_model"])

    if bundle.get("mode") != "default_sample":
        imgs, vids = cr.generate_creatives(bundle, out_dir, url_prefix)
        bundle["AGENT"]["entrega"]["imgs"] = imgs
        if vids:
            bundle["AGENT"]["entrega"]["vids"] = vids
    else:
        imgs = bundle["AGENT"]["entrega"]["imgs"]
        vids = bundle["AGENT"]["entrega"]["vids"]

    json.dump(bundle, open(bpath, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    return {
        "ok": True,
        "imgs": imgs,
        "vids": vids,
        "bannerUrl": f"{url_prefix}/banner.svg",
        "paginaUrl": f"{url_prefix}/pagina/",
        "membrosUrl": f"{url_prefix}/membros/",
        "checkoutUrl": f"{url_prefix}/checkout/",
        "bumps": bundle["BUMPS"],
        "upsell": bundle.get("UPSELL"),
    }

def generate_bundle(agent_id, scraped_partial, niche="", country="us", idea_index=0, custom_idea=None):
    sample = load_sample(agent_id)
    agent = dict(sample["AGENT"])
    agent["entrega"] = dict(sample["AGENT"]["entrega"])

    for k in ("resultsTitle", "results", "fontes", "log", "kpis", "ideas", "ideasTitle", "ideasLayout"):
        if k in scraped_partial and scraped_partial[k]:
            agent[k] = scraped_partial[k]
    agent["data"] = datetime.now().strftime("%d/%m/%Y")

    if agent_id != "modela" and not llm.has_key():
        def_niche = DEFAULT_NICHES.get(agent_id, "")
        is_default = (not niche or niche == def_niche) and (agent_id != "amazon" or country == "us")
        if not is_default:
            ideas, ent_patch = _dynamic_ideas(agent_id, niche, country, agent["results"].get("items", []))
            agent["ideas"] = ideas
            agent["ideasTitle"] = f"3. {len(ideas)} ideias de oferta low ticket para {niche}"
            agent["entrega"]["nome"] = ent_patch["nome"]
            agent["entrega"]["resumo"] = ent_patch["resumo"]

    if llm.has_key() and agent_id != "modela" and not custom_idea:
        try:
            ctx = json.dumps({"agent": agent_id, "niche": niche, "country": country, "results": agent["results"]}, ensure_ascii=False)[:6000]
            res = llm.generate_json(
                "Você cria ofertas digitais low-ticket baseadas em dados reais raspados, no formato exato de Agentes ASVI.",
                "Com base nos resultados raspados abaixo, gere em JSON:\n"
                "1) 'ideas': lista de 5 ideias ({titulo, formato, desc, score:[[k,v],[k,v]], built: bool}) com apenas a 1a como built:true.\n"
                "2) 'entrega_nome' e 'entrega_resumo'.\n" + ctx,
                "{ideas, entrega_nome, entrega_resumo}",
            )
            if isinstance(res, dict) and isinstance(res.get("ideas"), list) and len(res["ideas"]) >= 3:
                agent["ideas"] = res["ideas"]
                agent["entrega"]["nome"] = res.get("entrega_nome", agent["entrega"]["nome"])
                agent["entrega"]["resumo"] = res.get("entrega_resumo", agent["entrega"]["resumo"])
        except Exception:
            pass

    ideas_list = agent.get("ideas") or []
    idx = max(0, min(int(idea_index or 0), max(0, len(ideas_list) - 1)))
    chosen_idea = custom_idea or (ideas_list[idx] if ideas_list else {"titulo": agent["entrega"]["nome"], "desc": agent["entrega"]["resumo"]})

    # If user picked a non-recommended idea, mark it as built in the ideas array
    for i, it in enumerate(ideas_list):
        it["built"] = (i == idx)

    cohesive = build_cohesive_offer(agent_id, chosen_idea, niche, country, agent.get("results", {}).get("items", []), sample)
    agent["entrega"]["nome"] = cohesive["PAGE"]["nome"]
    agent["entrega"]["resumo"] = f"{chosen_idea.get('formato', cohesive['PAGE']['por'])} · {chosen_idea.get('desc', '')}".strip(" ·")
    if cohesive["lang"] == "pt-BR":
        agent["entrega"]["paginaNota"] = f"Página em português criada para “{cohesive['PAGE']['nome']}”."
        agent["entrega"]["membrosNota"] = f"Login por e-mail + {len(cohesive['MEMB'].get('dias', []))} aulas de “{cohesive['MEMB']['nome']}”."

    return {
        "mode": cohesive["mode"],
        "agent_id": agent_id,
        "niche": niche,
        "country": country,
        "AGENT": agent,
        "PAGE": cohesive["PAGE"],
        "PX": cohesive["PX"],
        "MEMB": cohesive["MEMB"],
        "BUMPS": cohesive["BUMPS"],
        "UPSELL": cohesive["UPSELL"],
        "QUIZ": dict(sample["QUIZ"]) if sample.get("QUIZ") else None,
    }

def write_run_output(agent_id, run_id, bundle):
    return write_run_site(agent_id, run_id, bundle)
