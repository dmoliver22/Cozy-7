#!/usr/bin/env node
/* Headless, exact export of a World Post project to a print-ready PDF, and optionally 300 DPI PNGs of every page.

   Usage:
     node scripts/export-pdf.mjs <project.json> [output.pdf] [--png [folder]] [--dpi 300]

   Needs Playwright with Chromium:   npm install   then   npx playwright install chromium
   (or point it at an installed Chrome / Chromium with  --chrome "/path/to/chrome"  or the WP_CHROME variable)
   pdf-lib (installed by npm install) is used to set each page box to exactly 332 × 475 mm (or 260 × 370 mm),
   because Chromium rounds page sizes by a fraction of a millimetre. */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const require = createRequire(import.meta.url);
let chromium;
for (const pkg of ['playwright', 'playwright-core']) { try { ({ chromium } = require(pkg)); break; } catch (e) { /* try the next one */ } }
if (!chromium) { console.error('Playwright is not installed. Run:  npm install   and then   npx playwright install chromium'); process.exit(1); }
let PDFDocument = null;
try { ({ PDFDocument } = require('pdf-lib')); } catch (e) { /* optional */ }

// ---- arguments
const positional = [];
let wantPng = null, dpi = 300, chromePath = process.env.WP_CHROME || null;
const argv = process.argv.slice(2);
for (let i = 0; i < argv.length; i++) {
  const a = argv[i];
  if (a === '--png') { wantPng = argv[i + 1] && !argv[i + 1].startsWith('--') ? argv[++i] : true; }
  else if (a === '--dpi') { dpi = Number(argv[++i]) || 300; }
  else if (a === '--chrome') { chromePath = argv[++i]; }
  else if (a.startsWith('--')) { console.error('Unknown option ' + a); process.exit(1); }
  else positional.push(a);
}
const input = positional[0];
if (!input) { console.error('Usage: node scripts/export-pdf.mjs <project.json> [output.pdf] [--png [folder]] [--dpi 300]'); process.exit(1); }

const issue = JSON.parse(fs.readFileSync(input, 'utf8'));
if (!issue || !Array.isArray(issue.pages)) { console.error('That file is not a World Post project (no pages array).'); process.exit(1); }
const FORMATS = { broadsheet: { w: 332, h: 475 }, tabloid: { w: 260, h: 370 } };
const f = FORMATS[issue.format] || FORMATS.broadsheet;
const base = path.basename(input).replace(/\.json$/i, '');
const outPdf = positional[1] || path.join(path.dirname(input), base + '.pdf');
const pngDir = wantPng ? (typeof wantPng === 'string' ? wantPng : path.join(path.dirname(input), base + '-pages')) : null;

const here = path.dirname(fileURLToPath(import.meta.url));
const indexUrl = pathToFileURL(path.join(here, '..', 'index.html')).href + '?print=1';
const mmToPt = (mm) => mm / 25.4 * 72;

const browser = await chromium.launch({ args: ['--no-sandbox'], ...(chromePath ? { executablePath: chromePath } : {}) });
try {
  const context = await browser.newContext({ viewport: { width: Math.ceil(f.w * 96 / 25.4) + 40, height: 1200 }, deviceScaleFactor: dpi / 96 });
  const page = await context.newPage();
  page.on('pageerror', (e) => console.error('Page error:', e.message));
  await page.addInitScript((data) => { window.__WP_PRINT_ISSUE__ = data; }, issue);
  await page.goto(indexUrl);
  await page.waitForSelector('html[data-print-ready="1"]', { timeout: 120000 });
  const lost = await page.evaluate((d) => (WP.designOf(d).load || []).filter((f) => !document.fonts.check(f)), issue);
  if (lost.length) { console.error('Typefaces not loaded, nothing exported: ' + lost.join('; ')); process.exitCode = 1; throw new Error('typefaces'); }
  const n = await page.locator('#print-root .sheet').count();

  let pdf = await page.pdf({ width: `${f.w}mm`, height: `${f.h}mm`, printBackground: true, preferCSSPageSize: true, margin: { top: 0, right: 0, bottom: 0, left: 0 } });
  let sizeNote = '';
  if (PDFDocument) {
    const doc = await PDFDocument.load(pdf);
    const W = mmToPt(f.w), H = mmToPt(f.h);
    for (const p of doc.getPages()) {
      const { height } = p.getMediaBox();
      // Keep the content anchored to the top edge: PDF y runs upwards from the bottom.
      const y0 = height - H;
      p.setMediaBox(0, y0, W, H); p.setCropBox(0, y0, W, H); p.setBleedBox(0, y0, W, H); p.setTrimBox(0, y0, W, H);
    }
    doc.setTitle(`${issue.title || 'The World Post'} — Issue ${issue.issueNo || ''} ${issue.destination || ''}`.trim());
    doc.setProducer('The World Post Designer'); doc.setCreator('The World Post Designer');
    pdf = Buffer.from(await doc.save({ useObjectStreams: false }));
    sizeNote = `, page box set to exactly ${f.w} × ${f.h} mm`;
  } else {
    sizeNote = ' (pdf-lib not installed: page size rounded by Chromium to within 0.2 mm)';
  }
  fs.mkdirSync(path.dirname(path.resolve(outPdf)), { recursive: true });
  fs.writeFileSync(outPdf, pdf);
  console.log(`PDF: ${outPdf}  (${n} pages${n % 4 ? ', WARNING: not a multiple of four pages' : ''}${sizeNote})`);

  if (pngDir) {
    fs.mkdirSync(pngDir, { recursive: true });
    const cssW = f.w * 96 / 25.4, cssH = f.h * 96 / 25.4;   // exact page size in CSS pixels
    for (let i = 0; i < n; i++) {
      const file = path.join(pngDir, `page-${String(i + 1).padStart(2, '0')}.png`);
      const bb = await page.locator('#print-root .sheet').nth(i).boundingBox();
      await page.screenshot({ path: file, type: 'png', fullPage: true, clip: { x: bb.x, y: bb.y, width: cssW, height: cssH } });
    }
    console.log(`PNG: ${n} pages at ${dpi} DPI in ${pngDir} (${Math.round(f.w / 25.4 * dpi)} × ${Math.round(f.h / 25.4 * dpi)} px each)`);
  }
} finally {
  await browser.close();
}
