// Builds the written Issue 003 · Ireland in every design from copy.json, checks it, and renders proof sheets.
//   node issues/003-ireland/build.mjs            (run from world-post-designer/)
// A page spec may name its own template ({ template: 'two', section: 'THE NATURAL WORLD' }) and _layout ops may remove a block ({ remove: { type, nth } }).
// Needs the pre-installed Playwright Chromium; the copy is mapped onto each page's blocks by type and order.
import { createRequire } from 'module';
import { spawn } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '..', '..');
const { chromium } = createRequire(import.meta.url)(process.env.PLAYWRIGHT_DIR || '/opt/node-tools/node_modules/playwright');
const PORT = process.env.PORT || 8799;
const PROOFS = process.env.PROOFS || path.join(here, 'proofs');
const designsWanted = (process.env.DESIGNS || 'society,expedition,fieldnotes,headline').split(',');
// Every build stamps the issue files with a revision, so the designer can tell a republished issue from a copy saved in a browser.
const REV = new Date().toISOString().replace(/\.\d{3}Z$/, 'Z');
const copy = JSON.parse(fs.readFileSync(path.join(here, 'copy.json'), 'utf8'));

const srv = spawn('node', [path.join(root, 'scripts', 'serve.mjs'), String(PORT)], { stdio: 'ignore' });
await new Promise((r) => setTimeout(r, 800));
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1400, height: 900 } });
const errors = [];
page.on('pageerror', (e) => errors.push('uncaught: ' + e.message)); page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
page.on('response', (r) => { if (r.status() >= 400) errors.push(`HTTP ${r.status()} ${r.url()}`); });
await page.goto(`http://127.0.0.1:${PORT}/index.html`);
await page.waitForFunction(() => window.WP && WP.editor && WP.editor.state.issue);
await page.evaluate(() => document.fonts.ready);

const result = await page.evaluate(async ([copy, designsWanted]) => {
  const out = {};
  const host = document.createElement('div'); host.style.cssText = 'position:fixed;left:-30000px;top:0;visibility:hidden;'; document.body.appendChild(host);
  const FIELDS = { headline: ['text'], deck: ['text'], kicker: ['text'], byline: ['text'], body: ['text'], dateline: ['place', 'date'],
    pullquote: ['text', 'attribution'], stat: ['number', 'unit', 'label'], image: ['caption', 'placeholder', 'credit'], wordsearch: ['title', 'intro', 'words', 'size'], box: ['text'], sectionhead: ['text', 'sub'] };
  const apply = (blocks, spec) => {
    const seen = {};
    for (const b of blocks) {
      const list = spec[b.type]; if (!list) continue;
      const n = seen[b.type] = (seen[b.type] || 0); seen[b.type]++;
      const entry = list[n]; if (entry === undefined || entry === null) continue;
      const vals = typeof entry === 'string' ? { [FIELDS[b.type][0]]: entry } : entry;
      for (const [k, v] of Object.entries(vals)) if (v !== undefined) b[k] = v;
    }
  };
  for (const design of designsWanted) {
    const issue = WP.buildDefaultIssue('broadsheet', design, copy.edition || 'ireland');
    Object.assign(issue, copy.issue || {});
    const front = WP.designOf(issue).front || 'classic';
    copy.pages.forEach((spec, pi) => {
      if (!issue.pages[pi]) return;
      if (spec.template) WP.applyTemplate(issue, pi, spec.template, WP.templateOptions(spec.template, spec.section, pi, issue));
      const s = pi === 0 ? (spec.front ? spec.front[front] || spec.front.classic : spec) : (spec.map && design === 'headline' && spec.map.wallmap ? spec.map.wallmap : spec);
      apply(issue.pages[pi].blocks, s);
      // per-issue layout adjustments: resize a template block, or add one
      (s._layout || []).forEach((op) => {
        const blocks = issue.pages[pi].blocks;
        if (op.find) {
          const hits = blocks.filter((b) => b.type === op.find.type);
          const b = hits[op.find.nth || 0]; if (b) Object.assign(b, op.set || {});
        }
        if (op.add) { const { type, ...props } = op.add; blocks.push(WP.newBlock(type, issue, props)); }
        if (op.remove) {
          const hits = blocks.filter((b) => b.type === op.remove.type);
          const b = hits[op.remove.nth || 0]; if (b) blocks.splice(blocks.indexOf(b), 1);
        }
      });
    });
    const over = [];
    issue.pages.forEach((p, pi) => {
      const sheet = WP.renderSheet(issue, pi, { mode: 'print' }); host.appendChild(sheet);
      WP.findOverflows(sheet).forEach((id) => { const b = p.blocks.find((x) => x.id === id); over.push({ page: pi + 1, type: b.type, text: String(b.text || b.caption || b.place || b.label || '').slice(0, 60), words: String(b.text || '').split(/\s+/).length }); });
      // how full each text box is: the end-of-text marker's position against the box (balanced columns share the slack evenly)
      sheet.querySelectorAll('.blk').forEach((el) => {
        const b = p.blocks.find((x) => x.id === el.dataset.id); const marker = el.querySelector('.eot');
        if (!b || !marker || !['body', 'headline', 'deck', 'pullquote'].includes(b.type)) return;
        const er = el.getBoundingClientRect(), mr = marker.getBoundingClientRect();
        const fill = Math.round(100 * (mr.bottom - er.top) / (er.height || 1));
        (out._fills = out._fills || []).push({ design, page: pi + 1, type: b.type, fill, words: String(b.text || '').split(/\s+/).length, text: String(b.text || '').slice(0, 40) });
      });
      sheet.remove();
    });
    const pf = WP.preflight(issue);
    out[design] = { issue, overflows: over, errors: pf.filter((i) => i.level === 'error').map((i) => `p${(i.page ?? -1) + 1} ${i.msg}`), warnings: pf.filter((i) => i.level === 'warn' && !/No picture|empty/i.test(i.msg)).map((i) => `p${(i.page ?? -1) + 1} ${i.msg}`) };
  }
  host.remove();
  return out;
}, [copy, designsWanted]);

fs.mkdirSync(PROOFS, { recursive: true });
let problems = 0;
for (const [design, r] of Object.entries(result)) {
  if (design.startsWith('_')) continue;
  r.issue.library = { key: '003-ireland', revision: REV };
  fs.writeFileSync(path.join(here, `issue-003-ireland-${design}.json`), JSON.stringify(r.issue, null, 1));
  console.log(`${design}: overflows ${r.overflows.length}, preflight errors ${r.errors.length}, warnings ${r.warnings.length}`);
  r.overflows.forEach((o) => console.log(`   OVERFLOW p${o.page} ${o.type} (${o.words} words) "${o.text}"`));
  r.errors.forEach((e) => console.log('   ERROR ' + e));
  r.warnings.slice(0, 12).forEach((e) => console.log('   warn ' + e));
  problems += r.overflows.length + r.errors.length;
}
if (result._fills && process.env.FILLS) result._fills.filter((f) => f.fill < Number(process.env.FILLS)).forEach((f) => console.log(`   fill ${f.design} p${f.page} ${f.type} ${f.fill}% (${f.words} words) "${f.text}"`));
// proof sheets: every page of the first design asked for, fronts of the others
const dpi = Number(process.env.DPI || 60);
const wanted = Object.keys(result).filter((d) => !d.startsWith('_')).flatMap((d, i) => (i === 0 ? result[d].issue.pages.map((_, pi) => [d, pi]) : [[d, 0]]));
for (const [design, pi] of wanted) {
  const b64 = await page.evaluate(async ([design, pi, dpi, issue]) => { const blob = await WP.pagePNG(issue, pi, dpi); const buf = new Uint8Array(await blob.arrayBuffer()); let s = ''; for (let i = 0; i < buf.length; i++) s += String.fromCharCode(buf[i]); return btoa(s); }, [design, pi, dpi, result[design].issue]);
  fs.writeFileSync(path.join(PROOFS, `${design}-p${String(pi + 1).padStart(2, '0')}.png`), Buffer.from(b64, 'base64'));
}
console.log('console errors:', JSON.stringify(errors));
console.log(problems ? `PROBLEMS: ${problems}` : 'CLEAN');
await browser.close(); srv.kill();
