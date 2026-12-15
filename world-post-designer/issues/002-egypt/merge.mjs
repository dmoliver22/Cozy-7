// Merges the per-page copy files into copy.json and prints word counts against the budgets.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const dir = path.join(here, 'pages');
const target = path.join(here, 'copy.json');
const copy = JSON.parse(fs.readFileSync(target, 'utf8'));
// Pictures: an image entry with img: '<name>' gets src/naturalW/naturalH from the processed-picture manifest.
const IMAGES = JSON.parse(fs.readFileSync(path.join(here, 'images', 'images.json'), 'utf8'));
const CHOSEN = {};
const place = (e) => {
  const m = IMAGES[e.img];
  if (!m) {
    console.error('WARNING: no processed picture named ' + e.img);
    e.placeholder = 'PICTURE CHOSEN, NOT YET DOWNLOADED: ' + (CHOSEN[e.img] || e.img) + '. Save the file in images/ and re-run the build; see images/CREDITS.md for the link.';
    delete e.img; return;
  }
  Object.assign(e, { src: 'issues/002-egypt/images/' + m.file, naturalW: m.naturalW, naturalH: m.naturalH });
  delete e.img; delete e.placeholder;
};
const placePictures = (spec) => {
  const walk = (s) => {
    if (!s || typeof s !== 'object') return;
    if (Array.isArray(s.image)) s.image.forEach((e) => { if (e && e.img) place(e); });
    (s._layout || []).forEach((op) => { if (op.add && op.add.type === 'image' && op.add.img) place(op.add); });
    if (s.front) Object.values(s.front).forEach(walk);
    if (s.map && s.map.wallmap) walk(s.map.wallmap);
  };
  walk(spec); return spec;
};
const wc = (s) => String(s || '').trim().split(/\s+/).filter(Boolean).length;
for (const f of fs.readdirSync(dir).filter((f) => /^p\d\d\.mjs$/.test(f)).sort()) {
  const n = Number(f.slice(1, 3));
  const mod = await import(path.join(dir, f) + '?t=' + Date.now());
  copy.pages[n - 1] = placePictures(mod.default);
}
fs.writeFileSync(target, JSON.stringify(copy, null, 1));
const show = (label, spec) => {
  for (const [type, list] of Object.entries(spec || {})) {
    if (!Array.isArray(list)) continue;
    list.forEach((e, i) => {
      if (e === null || e === undefined) return;
      const text = typeof e === 'string' ? e : (e.text ?? e.caption ?? e.label ?? e.place ?? '');
      const extra = typeof e === 'object' ? Object.entries(e).filter(([k]) => !['text','placeholder'].includes(k)).map(([k, v]) => `${k}=${wc(v)}`).join(' ') : '';
      console.log(`${label} ${type}[${i}] words=${wc(text)} chars=${String(text).length} ${extra}`);
    });
  }
};
copy.pages.forEach((p, i) => {
  if (i === 0 && p.front) { for (const [k, v] of Object.entries(p.front)) show(`p1.${k}`, v); return; }
  show(`p${i + 1}`, p);
  if (p.map && p.map.wallmap) show(`p${i + 1}.wallmap`, p.map.wallmap);
});
