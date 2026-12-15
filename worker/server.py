"""Local Orchestrator Server for Agentes ASVI (port 8765).
Serves app/ statically at / and /out/ from worker/out/.
Provides /api/health, POST /api/run, GET /api/run/<id>, POST /api/pdf/upload, POST /api/angulos/generate."""
import json, mimetypes, os, re, socket, sys, threading, time, uuid
from email.parser import BytesParser
from email.policy import default as email_policy
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

WORKER_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(WORKER_DIR, ".."))
APP_DIR = os.path.join(ROOT, "app")
OUT_DIR = os.path.join(WORKER_DIR, "out")
RAW_DIR = os.path.join(WORKER_DIR, "raw")
sys.path.insert(0, WORKER_DIR)

import llm, config_store, tts
from scrapers import amazon as sc_amazon, youtube as sc_youtube, reclameaqui as sc_reclama, etsy as sc_etsy, appstores as sc_app, meta_adlibrary as sc_meta
from builders import amazon_agent, dores_agent, reclama_agent, etsy_agent, app_agent, nutra_agent, modela_agent
from generators import offer_bundle, pdf_members, angulos, video_bridge

JOBS = {}
JOBS_LOCK = threading.Lock()

def _append_log(job_id, line, cls="", delay=350):
    with JOBS_LOCK:
        j = JOBS.get(job_id)
        if j is not None:
            j["logs"].append([line, cls, delay])

def _run_job(job_id, payload):
    agent = payload.get("agent", "amazon")
    niche = (payload.get("niche") or "").strip()
    country_raw = (payload.get("country") or "amazon.com · Estados Unidos")
    ref = (payload.get("ref") or "").strip()

    dom_part = country_raw.split("·")[0].strip().lower()
    country_code = "us"
    for code, (dom, _) in sorted(sc_amazon.COUNTRIES.items(), key=lambda kv: -len(kv[1][0])):
        if dom_part == dom or dom in country_raw.lower():
            country_code = code
            break

    try:
        _append_log(job_id, f"> iniciando raspagem ao vivo ({agent}) · país: {country_code.upper()} · nicho: {niche or 'padrão'}", "m", 300)
        partial = None
        if agent == "amazon":
            _append_log(job_id, f"> conectando ao navegador Playwright em {sc_amazon.COUNTRIES.get(country_code, ('amazon.com',))[0]}…", "", 300)
            raw = sc_amazon.scrape(country=country_code, niche=niche or "Self-Help (Autoajuda)", top=12)
            _append_log(job_id, f"✓ {len(raw.get('items', []))} títulos coletados, analisando temas…", "ok", 300)
            partial = amazon_agent.build(raw, niche or "Self-Help", None)
        elif agent == "dores":
            extra_ref = ref if (ref and not ref.lower().startswith("http")) else ""
            q = f"{niche} {extra_ref}".strip() if (niche or extra_ref) else "cachorro ansioso sozinho"
            _append_log(job_id, f"> buscando vídeos e comentários no YouTube BR para “{q}”…", "", 300)
            raw = sc_youtube.scrape(query=q, max_videos=4, comments_per_video=25)
            _append_log(job_id, f"✓ {len(raw.get('videos', []))} vídeos coletados, classificando dores e desejos…", "ok", 300)
            partial = dores_agent.build(raw, q)
        elif agent == "reclama":
            seg = niche or "Cursos de Idiomas"
            _append_log(job_id, f"> abrindo Reclame Aqui · segmento “{seg}”…", "", 300)
            raw = sc_reclama.scrape(
                segment=seg,
                top=5,
                headless=False,
                assisted=True,
                wait_seconds=90,
                log_cb=lambda msg, cls="": _append_log(job_id, msg, cls, 300),
            )
            partial = reclama_agent.build(raw)
        elif agent == "etsy":
            cat = niche or "Budget planner (planilha de orçamento)"
            _append_log(job_id, f"> abrindo Etsy · busca “{cat}”…", "", 300)
            raw = sc_etsy.scrape(
                niche=cat,
                top=5,
                headless=False,
                assisted=True,
                wait_seconds=90,
                log_cb=lambda msg, cls="": _append_log(job_id, msg, cls, 300),
            )
            partial = etsy_agent.build(raw)
        elif agent == "app":
            cat = niche or "Saúde e bem-estar"
            _append_log(job_id, f"> abrindo App Store + Google Play · {cat}…", "", 300)
            raw = sc_app.scrape(niche=cat, top=15)
            partial = app_agent.build(raw)
        elif agent == "nutra":
            q = niche or "gelatina rosa colageno"
            _append_log(job_id, f"> abrindo Biblioteca de Anúncios da Meta (BR) · “{q}”…", "", 300)
            raw = sc_meta.scrape_ads(query=q, country="BR", max_cards=20)
            partial = nutra_agent.build(raw, niche or q)
        elif agent == "modela":
            sales_url = ref or "https://www.desafiopilates.com/q/simple"
            _append_log(job_id, f"> analisando página de vendas e concorrência em 5 idiomas…", "", 300)
            partial = modela_agent.run_modela(offer_name=niche or "Oferta escalada", sales_url=sales_url)
        else:
            raise ValueError(f"Agente desconhecido: {agent}")

        _append_log(job_id, "> montando ideias de oferta e entregável…", "", 300)
        eff_niche = f"{niche} {ref}".strip() if (agent == "dores" and ref and not ref.lower().startswith("http")) else niche
        bundle = offer_bundle.generate_bundle(agent, partial, niche=eff_niche, country=country_code)
        urls = offer_bundle.write_run_output(agent, job_id, bundle)

        patch = {
            "run_id": job_id,
            "run_sub_id": job_id,
            "mode": bundle["mode"],
            "resultsTitle": bundle["AGENT"]["resultsTitle"],
            "results": bundle["AGENT"]["results"],
            "fontes": bundle["AGENT"]["fontes"],
            "log": partial.get("log", []),
            "kpis": bundle["AGENT"]["kpis"],
            "entrega": bundle["AGENT"].get("entrega"),
            "bumps": bundle.get("BUMPS"),
            "upsell": bundle.get("UPSELL"),
            "paginaUrl": urls["paginaUrl"],
            "membrosUrl": urls["membrosUrl"],
            "checkoutUrl": urls["checkoutUrl"],
            "bannerUrl": urls["bannerUrl"],
            "ideas": partial.get("ideas") or bundle["AGENT"].get("ideas"),
            "ideasTitle": partial.get("ideasTitle") or bundle["AGENT"].get("ideasTitle"),
            "ideasLayout": partial.get("ideasLayout") or bundle["AGENT"].get("ideasLayout"),
        }

        with JOBS_LOCK:
            JOBS[job_id]["status"] = "done"
            JOBS[job_id]["logs"] = partial.get("log", []) or JOBS[job_id]["logs"]
            JOBS[job_id]["partial"] = partial
            JOBS[job_id]["niche"] = niche
            JOBS[job_id]["country"] = country_code
            JOBS[job_id]["agent"] = agent
            JOBS[job_id]["data"] = patch

    except (sc_amazon.Blocked, sc_youtube.Blocked, sc_reclama.Blocked, sc_etsy.Blocked, sc_meta.Blocked) as e:
        with JOBS_LOCK:
            JOBS[job_id]["status"] = "blocked"
            JOBS[job_id]["error"] = str(e)
            JOBS[job_id]["logs"].append([f"✗ BLOQUEADO PELO SITE: {e}", "y", 400])
    except Exception as e:
        with JOBS_LOCK:
            JOBS[job_id]["status"] = "error"
            JOBS[job_id]["error"] = str(e)
            JOBS[job_id]["logs"].append([f"✗ ERRO: {e}", "y", 400])


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=APP_DIR, **kwargs)

    def log_message(self, format, *args):
        pass  # quiet server logs

    def _cors_headers(self):
        origin = (self.headers.get("Origin") or "").strip() if hasattr(self, "headers") and self.headers else ""
        self.send_header("Access-Control-Allow-Origin", origin or "*")
        if origin:
            self.send_header("Vary", "Origin")
        self.send_header("Access-Control-Allow-Methods", "GET, POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Private-Network", "true")

    def end_headers(self):
        p = urlparse(self.path).path.lower()
        if p.endswith((".js", ".css", ".html", "/")):
            self.send_header("Cache-Control", "no-store")
        self._cors_headers()
        super().end_headers()

    def do_OPTIONS(self):
        self.send_response(204)
        self.end_headers()

    def _send_json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def translate_path(self, path):
        parsed = urlparse(path).path
        if parsed.startswith("/out/"):
            rel = parsed[len("/out/"):].lstrip("/")
            full = os.path.abspath(os.path.join(OUT_DIR, rel))
            if full.startswith(OUT_DIR):
                if os.path.isdir(full):
                    return os.path.join(full, "index.html")
                return full
        return super().translate_path(path)

    def do_GET(self):
        parsed = urlparse(self.path).path
        if parsed == "/api/health":
            cfg = config_store.get_public_config()
            return self._send_json({
                "ok": True,
                "openai": cfg["secrets"]["OPENAI_API_KEY"]["set"],
                "gemini": cfg["secrets"]["GEMINI_API_KEY"]["set"],
                "minimax": cfg["secrets"]["MINIMAX_API_KEY"]["set"],
                "etsy": cfg["secrets"]["ETSY_API_KEY"]["set"],
                "active_agent": cfg["active_agent"],
                "detected_clis": cfg["detected_clis"],
                "tts_provider": cfg["settings"]["TTS_PROVIDER"],
                "image_engine": cfg["settings"]["IMAGE_ENGINE"],
                "video_engine": cfg["settings"]["VIDEO_ENGINE"],
                "media_policy": cfg["media_policy"],
                "fabrica": cfg["fabrica"],
                "scrapers": ["amazon", "dores", "reclama", "etsy", "app", "nutra", "modela"],
            })
        if parsed == "/api/config":
            return self._send_json(config_store.get_public_config())
        if parsed.startswith("/api/run/"):
            job_id = parsed[len("/api/run/"):].strip("/")
            with JOBS_LOCK:
                job = JOBS.get(job_id)
            if not job:
                return self._send_json({"error": "job not found"}, 404)
            return self._send_json(job)
        return super().do_GET()

    def _read_json(self, length):
        raw = self.rfile.read(length) if length else b"{}"
        try:
            txt = raw.decode("utf-8")
        except UnicodeDecodeError:
            txt = raw.decode("latin-1")
        return json.loads(txt or "{}")

    def do_POST(self):
        parsed = urlparse(self.path).path
        length = int(self.headers.get("Content-Length", "0") or 0)
        if parsed == "/api/run":
            payload = self._read_json(length)
            job_id = uuid.uuid4().hex[:10]
            with JOBS_LOCK:
                JOBS[job_id] = {"job_id": job_id, "status": "running", "logs": [], "data": None}
            t = threading.Thread(target=_run_job, args=(job_id, payload), daemon=True)
            t.start()
            return self._send_json({"job_id": job_id})

        if parsed == "/api/build-offer":
            try:
                payload = self._read_json(length)
                job_id = payload.get("job_id")
                idea_idx = int(payload.get("idea_index", 0) or 0)
                custom_idea = payload.get("idea")
                with JOBS_LOCK:
                    job = JOBS.get(job_id) or {}
                agent = payload.get("agent") or job.get("agent") or "amazon"
                niche = payload.get("niche") or job.get("niche") or ""
                country = payload.get("country") or job.get("country") or "us"
                partial = job.get("partial") or {}
                run_sub_id = f"{job_id or uuid.uuid4().hex[:8]}_i{idea_idx}"
                bundle = offer_bundle.generate_bundle(agent, partial, niche=niche, country=country, idea_index=idea_idx, custom_idea=custom_idea)
                urls = offer_bundle.write_run_output(agent, run_sub_id, bundle)
                return self._send_json({
                    "ok": True,
                    "run_sub_id": run_sub_id,
                    "mode": bundle["mode"],
                    "entrega": bundle["AGENT"]["entrega"],
                    "bumps": bundle["BUMPS"],
                    "upsell": bundle["UPSELL"],
                    "theme": bundle.get("THEME"),
                    "checkout_models": [
                        {"id": "1step", "name": "Checkout 1-Step (Pix/Cartão + Order Bumps)"},
                        {"id": "2step", "name": "Checkout 2-Step (Cadastro + Bumps + Upsell 1-Click)"},
                    ],
                    "paginaUrl": urls["paginaUrl"],
                    "membrosUrl": urls["membrosUrl"],
                    "checkoutUrl": urls["checkoutUrl"],
                    "bannerUrl": urls["bannerUrl"],
                })
            except Exception as e:
                import traceback
                traceback.print_exc()
                return self._send_json({"ok": False, "error": str(e)}, 500)

        if parsed == "/api/refine-offer":
            payload = self._read_json(length)
            agent = payload.get("agent") or "amazon"
            run_sub_id = payload.get("run_sub_id")
            message = (payload.get("message") or "").strip()
            if not run_sub_id or not message:
                return self._send_json({"error": "run_sub_id e message são obrigatórios"}, 400)
            try:
                res = offer_bundle.refine_offer(agent, run_sub_id, message)
                return self._send_json(res)
            except Exception as e:
                return self._send_json({"ok": False, "error": str(e)}, 500)

        if parsed == "/api/generate-creatives":
            try:
                payload = self._read_json(length)
                agent = payload.get("agent") or "amazon"
                run_sub_id = payload.get("run_sub_id")
                if not run_sub_id:
                    return self._send_json({"error": "missing run_sub_id"}, 400)
                res = offer_bundle.finalize_creatives(
                    agent,
                    run_sub_id,
                    approved_bumps=payload.get("approved_bumps"),
                    approved_upsell=payload.get("approved_upsell"),
                    checkout_model=payload.get("checkout_model", "1step"),
                )
                return self._send_json(res)
            except Exception as e:
                import traceback
                traceback.print_exc()
                return self._send_json({"ok": False, "error": str(e)}, 500)

        if parsed == "/api/angulos/generate":
            payload = self._read_json(length)
            r = angulos.generate_angles(
                payload.get("offer", "Oferta Escalada"),
                payload.get("niche", "Geral"),
                payload.get("audience", "público geral"),
            )
            return self._send_json({"ok": True, "url": "/out/angulos/", "mode": r["mode"], "count": r["angles_count"]})

        if parsed == "/api/pdf/upload":
            os.makedirs(RAW_DIR, exist_ok=True)
            ct = self.headers.get("Content-Type", "")
            pdf_bytes = b""
            filename = "upload.pdf"
            if "multipart/form-data" in ct:
                raw_body = self.rfile.read(length)
                msg = BytesParser(policy=email_policy).parsebytes(
                    f"Content-Type: {ct}\r\nMIME-Version: 1.0\r\n\r\n".encode("latin1") + raw_body
                )
                for part in msg.iter_parts():
                    fn = part.get_filename()
                    if fn or part.get_content_type() == "application/pdf":
                        filename = os.path.basename(fn or "upload.pdf")
                        pdf_bytes = part.get_payload(decode=True) or b""
                        break
            else:
                pdf_bytes = self.rfile.read(length) if length else b""
            if not pdf_bytes:
                return self._send_json({"error": "no PDF bytes received"}, 400)
            tmp_pdf = os.path.join(RAW_DIR, filename)
            open(tmp_pdf, "wb").write(pdf_bytes)
            r = pdf_members.build_pdf_members(tmp_pdf)
            return self._send_json({"ok": True, "url": f"/out/pdf/{r['slug']}/", "pages": r["pages"], "chapters": r["chapters"], "mode": r["mode"]})

        if parsed == "/api/config":
            payload = self._read_json(length)
            return self._send_json({"ok": True, "config": config_store.save_config(payload)})

        if parsed == "/api/video/plan":
            payload = self._read_json(length)
            cfg = config_store.get_public_config()
            r = video_bridge.route_engine(
                payload.get("description", "anúncio 15s motion com tipografia e oferta sem rosto"),
                duration=int(payload.get("duration", 15)),
                pessoa=bool(payload.get("pessoa", False)),
                variacoes=int(payload.get("variacoes", 5)),
                engine_override=cfg["settings"].get("VIDEO_ENGINE"),
            )
            return self._send_json(r)

        if parsed == "/api/tts/test":
            payload = self._read_json(length)
            text = payload.get("text") or "Olá! Narração configurada no painel Agentes Asvi."
            out_file = os.path.join(OUT_DIR, "tts_test.wav")
            try:
                r = tts.synthesize(text, out_file, provider=payload.get("provider", "auto"))
                return self._send_json({"ok": True, **r, "url": "/out/" + os.path.basename(r["path"])})
            except Exception as e:
                return self._send_json({"ok": False, "error": str(e)}, 400)

        return self._send_json({"error": "unknown endpoint"}, 404)


class ThreadingHTTPServerV6(ThreadingHTTPServer):
    address_family = socket.AF_INET6

def main():
    if sys.stdout is None or sys.stderr is None:
        os.makedirs(RAW_DIR, exist_ok=True)
        _lf = open(os.path.join(RAW_DIR, "server.log"), "a", encoding="utf-8", buffering=1)
        if sys.stdout is None: sys.stdout = _lf
        if sys.stderr is None: sys.stderr = _lf
    port = int(os.environ.get("PORT", "8765"))
    srv4 = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    try:
        srv6 = ThreadingHTTPServerV6(("::1", port), Handler)
        threading.Thread(target=srv6.serve_forever, daemon=True).start()
    except Exception:
        pass
    print(f"Agentes ASVI local server running on http://localhost:{port} (IPv4+IPv6, openai={llm.has_key()})", flush=True)
    srv4.serve_forever()

if __name__ == "__main__":
    main()
