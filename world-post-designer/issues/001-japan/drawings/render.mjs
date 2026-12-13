// node render.mjs in.svg widthMM heightMM out.png  — renders an SVG at 300 DPI with the designer's fonts embedded.
import { createRequire } from 'module';
import fs from 'node:fs';
import path from 'node:path';
const { chromium } = createRequire(import.meta.url)('/opt/node-tools/node_modules/playwright');
const [svgIn, wmm, hmm, outIn] = process.argv.slice(2); const svgPath = path.resolve(svgIn), out = path.resolve(outIn);
const DPI = Number(process.env.DPI || 300); const W = Math.round(Number(wmm) / 25.4 * DPI), H = Math.round(Number(hmm) / 25.4 * DPI);
const css = fs.readFileSync(path.join(path.dirname(svgPath), 'fonts.css'), 'utf8');
let svg = fs.readFileSync(svgPath, 'utf8').replace(/<svg([^>]*)>/, (m, a) => `<svg${a} width="${W}" height="${H}">`);
const html = `<!DOCTYPE html><html><head><meta charset="utf-8"><style>${css}
html,body{margin:0;padding:0;background:#fff}svg{display:block}</style></head><body>${svg}</body></html>`;
const htmlPath = svgPath.replace(/\.svg$/, '.html'); fs.writeFileSync(htmlPath, html);
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 });
await page.goto('file://' + htmlPath);
await page.evaluate(() => document.fonts.ready);
await page.waitForTimeout(300);
await page.screenshot({ path: out, clip: { x: 0, y: 0, width: W, height: H }, timeout: 180000, animations: 'disabled' });
await browser.close();
console.log(out, W + 'x' + H);
