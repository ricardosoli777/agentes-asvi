import os, hashlib, json, subprocess, time, urllib.request, sys
ROOT = r"D:\Geral\Apps\agentes ASVI"
APP = os.path.join(ROOT, "app")
ORIG = os.path.join(ROOT, "original-site")
BASE = "https://agentes-asvi.vercel.app"

def h(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

def files(d):
    out = {}
    for r, _, fs in os.walk(d):
        for f in fs:
            p = os.path.join(r, f)
            out[os.path.relpath(p, d).replace("\\", "/")] = p
    return out

a, o = files(APP), files(ORIG)
diff = [k for k in o if k not in a or h(a[k]) != h(o[k])]
print("app files", len(a), "orig files", len(o), "local-diff", len(diff))

# serve app locally and verify every crawled 200 route
srv = subprocess.Popen([sys.executable, "-m", "http.server", "8765", "--directory", APP], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(2)
log = json.load(open(r"C:\Users\comer\.gemini\antigravity\scratch\asvi-clone\crawl_log.json"))
bad = []; same_remote = 0; chk = 0
for path, st, size in log:
    if st != 200 or "${" in path: continue
    chk += 1
    try:
        d = urllib.request.urlopen("http://127.0.0.1:8765" + path, timeout=30).read()
        if len(d) != size: bad.append((path, "size", len(d), size))
    except Exception as e:
        bad.append((path, str(e)))
srv.terminate()
print("routes checked", chk, "problems", len(bad))
for b in bad[:30]: print(b)
