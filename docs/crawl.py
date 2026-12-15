import re, os, sys, urllib.request, urllib.parse, urllib.error, json, time
from concurrent.futures import ThreadPoolExecutor

BASE = "https://agentes-asvi.vercel.app"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")
agents = ["amazon", "dores", "reclama", "nutra", "angulos", "etsy", "app", "pdf", "modela"]
seeds = ["/"]
for a in agents:
    seeds += [f"/{a}/", f"/{a}/pagina/", f"/{a}/membros/", f"/{a}/quiz/", f"/{a}/aula/", f"/data/{a}.js", f"/data/px-{a}.js"]
seeds += ["/etsy/membros/planner.html", "/assets/style.css", "/pdf/pdf.css", "/pdf/pdf.js", "/pdf/membros/membros.css",
          "/pdf/membros/membros.js", "/pdf/membros/conteudo.js", "/assets/members.js", "/assets/membros-premium.css",
          "/assets/page.js", "/assets/px-lang.js", "/assets/quiz.js", "/assets/media-paginas.js", "/assets/media.js",
          "/assets/bumps.js", "/assets/agent.js", "/assets/demo.js", "/assets/heat.js", "/assets/nichos.js",
          "/assets/recebe.js", "/assets/hubgen-icone.png", "/pdf/membros/media/protocolo-sozinho-e-tranquilo.pdf",
          "/pdf/media/como-funciona.mp4", "/pdf/media/como-funciona.jpg", "/pdf/membros/media/aula1-capa.jpg",
          "/pdf/membros/media/aula1-fundo.mp4", "/midia/nyahi5FM4t_PrWaZcXE2LfwjmtTjVybw.mp4",
          "/audio/dores/notas-calmas.mp3", "/audio/dores/chuva-leve.mp3", "/audio/dores/ruido-marrom.mp3",
          "/audio/app/ocean-waves.mp3", "/audio/app/soft-rain.mp3", "/audio/app/brown-noise.mp3", "/audio/app/night-fan.mp3"]
seeds += [f"/pdf/membros/media/pg-{i}.jpg" for i in range(1, 9)]

seen, queue, log = set(), list(seeds), []
TEXT = (".html", ".css", ".js", ".json", ".svg", ".txt", ".xml")
pat = re.compile(r"""(?:src|href|poster)=["']([^"'#?]+(?:\?[^"']*)?)["']|url\(["']?([^"')]+)["']?\)|["']((?:\.{0,2}/)?[\w\-./]+\.(?:js|css|webp|mp4|mp3|jpg|jpeg|png|svg|pdf|html|json|woff2?|ico|gif))(?:\?[^"']*)?["']""")
ids = re.compile(r"""["']([A-Za-z0-9_\-]{32})["']""")

def local_path(u):
    p = urllib.parse.urlparse(u).path
    if p.endswith("/"):
        p += "index.html"
    return os.path.join(OUT, p.lstrip("/").replace("/", os.sep))

def fetch(path):
    url = BASE + path
    dest = local_path(url)
    if os.path.exists(dest):
        return dest, open(dest, "rb").read(), 200
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=60) as r:
            data = r.read()
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "wb").write(data)
        return dest, data, 200
    except urllib.error.HTTPError as e:
        return dest, b"", e.code
    except Exception as e:
        return dest, b"", str(e)

def resolve(cur, ref):
    if ref.startswith(("http:", "https:", "//", "data:", "mailto:", "javascript:")):
        if ref.startswith(BASE):
            ref = ref[len(BASE):]
        else:
            return None
    ref = ref.split("?")[0].split("#")[0]
    if not ref:
        return None
    if ref.startswith("/"):
        return ref
    return urllib.parse.urljoin(BASE + cur, ref)[len(BASE):]

seen_set = set()
while queue:
    batch = []
    while queue:
        p = queue.pop()
        if p in seen_set:
            continue
        seen_set.add(p)
        batch.append(p)
    with ThreadPoolExecutor(8) as ex:
        results = list(ex.map(fetch, batch))
    for p, (dest, data, st) in zip(batch, results):
        log.append((p, st, len(data)))
        print(st, p, len(data), flush=True)
        if st == 200 and p.lower().endswith(TEXT + ("/",)):
            txt = data.decode("utf-8", "ignore")
            for m in pat.finditer(txt):
                ref = next(g for g in m.groups() if g)
                r = resolve(p, ref)
                if r and r not in seen_set and not r.startswith("/_"):
                    queue.append(r)
            # media ids used as /midia/<id>.webp|mp4
            for m in ids.finditer(txt):
                for ext in (".webp", ".mp4"):
                    r = "/midia/" + m.group(1) + ext
                    if "/midia/" in txt and r not in seen_set and ("midia" in p or "assets" in p or "data" in p):
                        queue.append(r) if ext == ".webp" else None
json.dump(log, open(os.path.join(os.path.dirname(OUT), "crawl_log.json"), "w"), indent=1)
ok = [l for l in log if l[1] == 200]
print("TOTAL", len(log), "OK", len(ok), "BYTES", sum(l[2] for l in ok))
