// Merges the per-page copy files (pages/p01.mjs … p16.mjs) into copy.json and prints word counts.
//   node issues/003-ireland/merge.mjs            (run from anywhere; paths are relative to this file)
// Pictures: an image entry with img: '<name>' gets src/naturalW/naturalH from images/images.json,
// the manifest that scripts/prep-picture.py writes beside the processed pictures.
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const issueDir = path.basename(here);                       // 003-ireland
const dir = path.join(here, 'pages');
const target = path.join(here, 'copy.json');
const copy = fs.existsSync(target) ? JSON.parse(fs.readFileSync(target, 'utf8')) : { edition: 'ireland', issue: { price: '$14.99' }, pages: [] };
const imagesJson = path.join(here, 'images', 'images.json');
const IMAGES = fs.existsSync(imagesJson) ? JSON.parse(fs.readFileSync(imagesJson, 'utf8')) : {};
const place = (e) => {
  const m = IMAGES[e.img];
  if (!m) {
    console.error('WARNING: no processed picture named ' + e.img);
    e.placeholder = 'PICTURE CHOSEN, NOT YET DOWNLOADED: ' + e.img + '. Save the file in images/ and re-run the build; see images/CREDITS.md for the link.';
    delete e.img; return;
  }
  Object.assign(e, { src: `issues/${issueDir}/images/` + m.file, naturalW: m.naturalW, naturalH: m.naturalH });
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
let total = 0;
for (const f of fs.readdirSync(dir).filter((f) => /^p\d\d\.mjs$/.test(f)).sort()) {
  const n = Number(f.slice(1, 3));
  const mod = await import(path.join(dir, f) + '?t=' + Date.now());
  copy.pages[n - 1] = placePictures(mod.default);
}
fs.writeFileSync(target, JSON.stringify(copy, null, 1));
const bodyWords = (spec) => {
  let n = 0;
  const walk = (s) => {
    if (!s || typeof s !== 'object') return;
    for (const t of ['body', 'box']) (s[t] || []).forEach((e) => { n += wc(typeof e === 'string' ? e : e && e.text); });
    (s._layout || []).forEach((op) => { if (op.add && ['body', 'box'].includes(op.add.type)) n += wc(op.add.text); });
  };
  walk(spec); return n;
};
const show = (label, spec) => {
  for (const [type, list] of Object.entries(spec || {})) {
    if (!Array.isArray(list)) continue;
    list.forEach((e, i) => {
      if (e === null || e === undefined) return;
      const text = typeof e === 'string' ? e : (e.text ?? e.caption ?? e.label ?? e.place ?? '');
      const extra = typeof e === 'object' ? Object.entries(e).filter(([k]) => !['text', 'placeholder'].includes(k)).map(([k, v]) => `${k}=${wc(v)}`).join(' ') : '';
      console.log(`${label} ${type}[${i}] words=${wc(text)} chars=${String(text).length} ${extra}`);
    });
  }
};
copy.pages.forEach((p, i) => {
  if (!p) return;
  if (i === 0 && p.front) { for (const [k, v] of Object.entries(p.front)) show(`p1.${k}`, v); total += bodyWords(p.front.classic); return; }
  show(`p${i + 1}`, p);
  if (p.map && p.map.wallmap) show(`p${i + 1}.wallmap`, p.map.wallmap);
  const n = bodyWords(p); total += n; console.log(`p${i + 1} BODY WORDS ${n}`);
});
console.log(`ISSUE BODY WORDS (classic front) ${total}`);
