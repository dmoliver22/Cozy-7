// The map's texts, shared by pages 8 and 9: boxes in spread millimetres from art/n08_entries.json (left page = x, right page = x - 332; y + 18).
import { readFileSync } from 'node:fs';
import { set, text, note, CREAM } from '../../../scripts/poster-kit.mjs';
const at = (f) => new URL(f, import.meta.url);
export const E = JSON.parse(readFileSync(at('../art/n08_entries.json'))), PL = JSON.parse(readFileSync(at('../art/n08_places_mm.json')));
export const SM = { size: 12.8, leading: 1.29, gap: 0, color: CREAM, indent: false, hyphens: false };
export function side(page) {
  const off = page === 9 ? 332 : 0, on = (x) => (page === 9 ? x >= 332 : x < 332), out = [];
  for (const e of E.entries) {
    const [x, y, w, h] = e.box;
    if (on(x)) { const d = e.big ? 12 : 9.6; out.push(set([`${e.n} ${e.title}`], x - off, y + 18, w, d, e.big ? 24 : 21, { color: e.big ? '#ffffff' : CREAM }), text([e.text], x - off, y + 18 + d, w, h - d, 1, SM)); }
    const [px, py] = PL[e.place], nw = 10;
    if (on(px)) out.push(note([String(e.n)], px - off - nw / 2, py + 18 - 2.15, nw, 5, { size: 9.6, leading: 1.2, color: '#ffffff', align: 'center' }));
    const lw = 4 + e.place.length * 2.4, lx = e.side === 'r' ? px + 5 : px - 5 - lw;
    if (on(px)) out.push(note([e.place], lx - off, py + 18 - 2.15, lw, 5, { size: 9.6, leading: 1.2, color: CREAM, align: e.side === 'r' ? 'left' : 'right' }));
  }
  return out;
}
