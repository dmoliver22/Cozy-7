// Pages 8 and 9: one map across the fold, with no borders and no country named on it (research_notes/T, 2.3). The headline is a question, and every label is an answer from this issue.
// Places, distances and wording: art/n08_stories.json; drawing: art/n08_map.py. Distances are straight lines, worked out from GeoNames positions; Dunhuang to the watchtower: 93 km.
import fs from 'fs';
import { fol, set, deck, note, pic, CREAM, INK, RED } from '../../../scripts/poster-kit.mjs';
const { labels } = JSON.parse(fs.readFileSync(new URL('../art/n08_stories.json', import.meta.url)));
export const map = (page) => {
  const ox = page === 8 ? 10 : -322, mine = labels.filter((s) => (s.x < 322) === (page === 8));
  const out = [fol(page === 8 ? 'Pin it up.' : 'Every journey is in this issue.'), pic(page === 8 ? 'n08-map' : 'n09-map', page === 8 ? 10 : 0, 18, 322, 447, { fold: true })];
  for (const s of mine) {
    const x = s.x + ox, y = s.y + 18, n = s.t.split('\n').length, align = s.a || 'left';
    out.push(set(s.n, x, y, s.w, 13, 33, { color: s.sea ? CREAM : RED, align, leading: 1 }), set(s.t, x, y + 11.6, s.w, n * 7.6 + 1, 19, { color: s.sea ? CREAM : INK, weight: 400, align, leading: 1.12 }),
      deck(s.p, x, y + 12.2 + n * 7.6, s.w, 6.2, 11.6, { color: s.sea ? CREAM : INK, align }));
  }
  if (page === 8) out.push(set('How far would', 16, 18, 306, 60, 141, { color: INK, leading: 1 }), deck('Every red line is a journey in this issue.', 18, 76, 150, 9, 19, { color: INK }),
    note(['This is a map of journeys, not of frontiers. No borders are drawn on it, and no country is named. A name here is a signpost, to help you find the place. It is not an opinion on who governs it.', 'Distances are in a straight line. Very small islands are left out. Map: The World Post. Coasts, rivers and lakes: Natural Earth. Places: GeoNames, CC BY 4.0.'], 32, 372, 134, 34, { color: INK, size: 8.6, align: 'left' }));
  else out.push(set('you go?', 10, 18, 172, 60, 141, { color: INK, leading: 1 }));
  return out;
};
