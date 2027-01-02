#!/usr/bin/env node
// Builds an issue in the Poster design from its page files, checks it, and renders proofs.
//   node scripts/build-poster.mjs issues/009-kenya [1,5,10]     (page numbers to proof; none = all)
// Reads issues/<issue>/issue.json { edition, price } and issues/<issue>/pages/p01.mjs … p16.mjs (see poster-kit.mjs), pictures from images/.
// Writes issue-<issue>-poster.json. PROOFS=<folder> DPI=<n> choose where and how large the proofs are.
import { createRequire } from 'module';
import { spawn, spawnSync } from 'node:child_process';
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath } from 'node:url';
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const { chromium } = createRequire(import.meta.url)(process.env.PLAYWRIGHT_DIR || '/opt/node-tools/node_modules/playwright');
const rel = process.argv[2].replace(/\/$/, ''), dir = path.join(root, rel), key = path.basename(dir);
const want = process.argv[3] ? process.argv[3].split(',').map(Number) : null;
const PROOFS = process.env.PROOFS || path.join(dir, 'proofs'), DPI = Number(process.env.DPI || 72), PORT = 8700 + (process.pid % 200);
const meta = JSON.parse(fs.readFileSync(path.join(dir, 'issue.json'), 'utf8'));
const pages = [];
for (let n = 1; n <= 16; n++) {
  const f = path.join(dir, meta.pages || 'pages', `p${String(n).padStart(2, '0')}.mjs`);
  pages.push(fs.existsSync(f) ? (await import(f + '?t=' + Date.now())).default : null);
}
const find = (img) => ['.svg', '.jpg', '.png'].map((e) => img + e).find((f) => fs.existsSync(path.join(dir, 'images', f)));
const missing = [];
pages.forEach((p, i) => (p || []).forEach(([type, b]) => {
  if (type !== 'image' || !b.img) return;
  const f = find(b.img); if (!f) { missing.push(`p${i + 1} ${b.img}`); return; }
  b.src = `${rel}/images/${f}`; b.vector = f.endsWith('.svg'); delete b.img;
}));
const srv = spawn('node', [path.join(root, 'scripts', 'serve.mjs'), String(PORT)], { stdio: 'ignore' });
await new Promise((r) => setTimeout(r, 700));
const browser = await chromium.launch(), errors = [];
let problems = missing.length;
try {
  const ctx = await browser.newContext({ viewport: { width: 1400, height: 1900 }, deviceScaleFactor: DPI / 96 });
  const page = await ctx.newPage();
  page.on('pageerror', (e) => errors.push('uncaught: ' + e.message)); page.on('response', (r) => { if (r.status() >= 400) errors.push(`HTTP ${r.status()} ${r.url()}`); });
  await page.goto(`http://127.0.0.1:${PORT}/index.html`);
  await page.waitForFunction(() => window.WP && WP.editor && WP.editor.state.issue);
  const r = await page.evaluate(async ([pages, meta, key, rev]) => {
    const issue = WP.defaultIssue('broadsheet', 'poster'); WP.applyEdition(issue, meta.edition); issue.price = meta.price;
    const faces = WP.designOf(issue).load || []; for (let k = 0; k < 3 && faces.some((f) => !document.fonts.check(f)); k++) await WP.loadDesignFonts(issue);
    await document.fonts.ready; const lost = faces.filter((f) => !document.fonts.check(f)); // a face that did not load is set in Times and fits nowhere
    for (const spec of pages) {
      const blocks = [];
      for (const [type, over] of spec || [['folio', { x: 10, y: 10, w: 312, h: 7 }]]) {
        const b = WP.newBlock(type, issue, over);
        if (type === 'image' && b.src) {
          const im = new Image(); im.src = b.src; try { await im.decode(); } catch (e) { /* reported by the response check */ }
          b.naturalW = b.vector ? Math.round(b.w * 48) : im.naturalWidth; b.naturalH = b.vector ? Math.round(b.w * 48 * im.naturalHeight / im.naturalWidth) : im.naturalHeight; delete b.vector;
        }
        blocks.push(b);
      }
      issue.pages.push({ id: WP.uid(), blocks });
    }
    issue.library = { key, revision: rev };
    const pf = WP.preflight(issue), fills = [];
    document.getElementById('toasts')?.remove(); const root = await WP.preparePrint(issue);
    [...root.querySelectorAll('.sheet')].forEach((sheet, pi) => sheet.querySelectorAll('.blk').forEach((el) => {
      const b = issue.pages[pi].blocks.find((x) => x.id === el.dataset.id), m = el.querySelector('.eot');
      if (!m || !['body', 'headline', 'deck'].includes(b.type)) return;
      const er = el.getBoundingClientRect(); let low = 0; const rg = document.createRange(), tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      while (tw.nextNode()) { rg.selectNodeContents(tw.currentNode); for (const q of rg.getClientRects()) if (q.width) low = Math.max(low, q.bottom); }
      fills.push([pi + 1, b.type, Math.round(100 * (low - er.top) / er.height), String(b.text).split(/\s+/).length, String(b.text).slice(0, 44).replace(/\n/g, ' / ')]);
    }));
    const over = []; // words printed on words: the real extent of the lines in one block against those in another 
    [...root.querySelectorAll('.sheet')].forEach((sheet, pi) => {
      const mm = sheet.getBoundingClientRect().width / 332, R = [...sheet.querySelectorAll('.blk')].filter((el) => !el.dataset.rot && issue.pages[pi].blocks.some((x) => x.id === el.dataset.id && ['body', 'headline', 'deck'].includes(x.type))).map((el) => {
        const q = [], rg = document.createRange(), tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
        while (tw.nextNode()) { rg.selectNodeContents(tw.currentNode); for (const r of rg.getClientRects()) if (r.width > 1) q.push({ left: r.left, right: r.right, top: r.top + 0.25 * r.height, bottom: r.bottom - 0.22 * r.height }); } // the letters, not the line box
        return { t: el.textContent.trim().slice(0, 30), q };
      });
      R.forEach((a, i) => R.slice(i + 1).forEach((b) => { if (a.q.some((u) => b.q.some((v) => Math.min(u.right, v.right) - Math.max(u.left, v.left) > mm && Math.min(u.bottom, v.bottom) - Math.max(u.top, v.top) > 0.5 * mm))) over.push(`p${pi + 1} words over words: «${a.t}» and «${b.t}»`); }));
    });
    // letters of one headline line that touch the letters of the next: a tail of p or g in the k below it. Measured on the ink of each letter.
    const touch = [], cx = document.createElement('canvas').getContext('2d');
    [...root.querySelectorAll('.sheet')].forEach((sheet, pi) => {
      const mm = sheet.getBoundingClientRect().width / 332;
      sheet.querySelectorAll('.blk .headline').forEach((el) => {
        const L = [], rg = document.createRange(), tw = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
        while (tw.nextNode()) {
          const nd = tw.currentNode, cs = getComputedStyle(nd.parentElement); cx.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`;
          for (let i = 0; i < nd.data.length; i++) {
            const ch = nd.data[i]; if (!ch.trim()) continue; rg.setStart(nd, i); rg.setEnd(nd, i + 1); const r = rg.getBoundingClientRect(); if (r.width < 1) continue;
            const m = cx.measureText(ch), base = r.top + (r.height - m.fontBoundingBoxAscent - m.fontBoundingBoxDescent) / 2 + m.fontBoundingBoxAscent;
            L.push({ ch, l: r.left, r: r.right, base, t: base - m.actualBoundingBoxAscent, b: base + m.actualBoundingBoxDescent });
          }
        }
        for (const a of L) { const k = L.find((q) => q.base > a.base + 2 && q.base - a.base < 60 * mm && Math.min(a.r, q.r) - Math.max(a.l, q.l) > 0.12 * Math.min(a.r - a.l, q.r - q.l) && a.b > q.t - 0.25 * mm && a.b < q.b); if (k) { touch.push(`p${pi + 1} letters touch: «${a.ch}» on «${k.ch}» in «${el.textContent.trim().slice(0, 40)}»`); break; } }
      });
    });
    const box = []; // boxes cut: pictures whose frame changes their shape
    issue.pages.forEach((p, pi) => p.blocks.forEach((b) => { if (b.type === 'image' && b.src && b.fit !== 'contain' && !b.crop) { const k = (b.naturalW / b.naturalH) / (b.w / b.h); if (Math.abs(k - 1) > 0.025) box.push(`p${pi + 1} ${b.src.split('/').pop()} shape ${k.toFixed(2)}`); } }));
    return { issue, lost, pf: pf.filter((i) => i.level !== 'info').map((i) => `${i.level} p${(i.page ?? -1) + 1} ${i.msg}` + (i.blockId ? ` «${String((issue.pages[i.page]?.blocks.find((b) => b.id === i.blockId) || {}).text || '').slice(0, 44).replace(/\n/g, ' / ')}»` : '')), fills, box, over, touch };
  }, [pages, meta, key, new Date().toISOString().replace(/\.\d{3}Z$/, 'Z')]);
  const out = path.join(dir, `issue-${key}-poster.json`);
  fs.writeFileSync(out, JSON.stringify(r.issue, null, 1));
  problems += r.pf.filter((x) => x.startsWith('error')).length + r.over.length + r.box.length + r.touch.length;
  r.pf.forEach((x) => console.log('  ' + x)); r.box.forEach((x) => console.log('  CUT ' + x)); missing.forEach((x) => console.log('  NO PICTURE ' + x)); r.over.forEach((x) => console.log('  ' + x)); r.touch.forEach((x) => console.log('  ' + x));
  const words = pages.map((p) => (p || []).filter(([t, b]) => t === 'body' && b.font !== 'label').reduce((n, [, b]) => n + String(b.text).split(/\s+/).filter(Boolean).length, 0));
  console.log('words by page:', words.join(' '), '=', words.reduce((a, b) => a + b, 0));
  if (process.env.FILLS) r.fills.filter((f) => !want || want.includes(f[0])).forEach((f) => console.log(`  p${f[0]} ${f[1]} ${f[2]}% full, ${f[3]} words: ${f[4]}`));
  const g = spawnSync('python3', ['-P', path.join(root, 'scripts', 'check-glyphs.py'), out], { encoding: 'utf8' });
  (g.stdout || '').split('\n').filter((l) => l.startsWith('GLYPH')).forEach((l) => console.log('  ' + l)); if (g.status !== 0) { problems++; if (g.stderr) console.log(g.stderr.slice(-400)); }
  fs.mkdirSync(PROOFS, { recursive: true });
  const sheets = await page.$$('#print-root .sheet');
  for (let i = 0; i < sheets.length; i++) if (!want || want.includes(i + 1)) await sheets[i].screenshot({ path: path.join(PROOFS, `p${String(i + 1).padStart(2, '0')}.png`) });
  r.lost.forEach((f) => errors.push('TYPEFACE NOT LOADED: ' + f));
  if (errors.length) console.log('page errors:', JSON.stringify(errors.slice(0, 8)));
  console.log(problems + errors.length ? `PROBLEMS: ${problems + errors.length}` : 'CLEAN');
} finally { await browser.close(); srv.kill(); }
