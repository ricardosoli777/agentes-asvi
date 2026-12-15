// Loads each original data file in a sandbox and dumps window.AGENT/PAGE/PX/MEMB/QUIZ as JSON (functions become "[fn]").
const fs = require('fs'), path = require('path'), vm = require('vm');
const APP = path.resolve(__dirname, '..', 'app');
const OUT = path.resolve(__dirname, 'samples');
fs.mkdirSync(OUT, { recursive: true });
const agents = ['amazon', 'dores', 'reclama', 'nutra', 'etsy', 'app', 'modela'];

function load(files) {
  const window = {};
  const ctx = { window, document: { addEventListener() {}, querySelector() { return null; } }, console, Set, Object, Array, Math, JSON, Date };
  window.window = window; window.self = window;
  vm.createContext(ctx);
  for (const f of files) {
    const p = path.join(APP, f);
    if (!fs.existsSync(p)) continue;
    try { vm.runInContext(fs.readFileSync(p, 'utf8'), ctx, { filename: f }); }
    catch (e) { console.error('ERR', f, e.message); }
  }
  return ctx.window;
}
const ser = (o) => JSON.stringify(o, (k, v) => typeof v === 'function' ? '[fn] ' + v.toString() : v, 2);

for (const a of agents) {
  const w = load(['assets/media.js', 'assets/nichos.js', `data/${a}.js`, 'assets/bumps.js', 'assets/px-lang.js', `data/px-${a}.js`]);
  const out = { AGENT: w.AGENT, PAGE: w.PAGE, PX: w.PX, MEMB: w.MEMB, QUIZ: w.QUIZ, MEDIA: (w.MEDIA || {})[a], BUMPS: (w.BUMPS || {})[a] };
  fs.writeFileSync(path.join(OUT, `${a}.json`), ser(out));
  console.log(a, Object.entries(out).map(([k, v]) => k + ':' + (v ? 'ok' : 'MISSING')).join(' '));
}
const w = load(['assets/nichos.js']);
fs.writeFileSync(path.join(OUT, 'nichos.json'), ser(w.NICHOS));
const wb = load(['assets/bumps.js']);
fs.writeFileSync(path.join(OUT, 'bump_texts.json'), ser(wb.BUMP_T));
