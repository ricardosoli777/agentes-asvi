import re, os, urllib.request
from concurrent.futures import ThreadPoolExecutor
ROOT = r"D:\agentes ASVI\original-site"
BASE = "https://agentes-asvi.vercel.app"
txt = open(os.path.join(ROOT, "assets", "media.js"), encoding="utf-8").read()
m = re.search(r"new Set\(\[(.*?)\]\)", txt, re.S)
ids = re.findall(r'"([^"]+)"', m.group(1))
ids += re.findall(r"'([A-Za-z0-9_\-]{32})'", txt)
ids = sorted(set(ids))
os.makedirs(os.path.join(ROOT, "midia"), exist_ok=True)
def get(i):
    d = os.path.join(ROOT, "midia", i + ".mp4")
    if os.path.exists(d): return i, "exists"
    try:
        r = urllib.request.urlopen(urllib.request.Request(BASE + "/midia/" + i + ".mp4", headers={"User-Agent": "Mozilla/5.0"}), timeout=120)
        open(d, "wb").write(r.read()); return i, "ok"
    except Exception as e:
        return i, str(e)
with ThreadPoolExecutor(6) as ex:
    res = list(ex.map(get, ids))
for r in res: print(*r)
print(len(res), sum(1 for r in res if r[1] in ("ok", "exists")))
