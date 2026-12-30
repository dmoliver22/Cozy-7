// Pages 8 and 9: one map across the fold, with no borders and no country named on it (research_notes/T, 2.3). The headline is a question, and every label is an answer from this issue.
// Places, distances and wording: art/n08_stories.json; drawing: art/n08_map.py. Distances are straight lines, worked out from GeoNames positions; Dunhuang to the watchtower: 93 km.
import fs from 'fs';
import { fol, set, deck, note, pic, CREAM, INK, RED } from '../../../scripts/poster-kit.mjs';
const { labels } = JSON.parse(fs.readFileSync(new URL('../art/n08_stories.json', import.meta.url)));
export const map = (page) => {
  const ox = page === 8 ? 10 : -322, mine = labels.filter((s) => (s.x < 322) === (page === 8));
  const out = [fol(page === 8 ? 'Pin it up.' : 'Which one would you do?'), pic(page === 8 ? 'n08-map' : 'n09-map', page === 8 ? 10 : 0, 18, 322, 447, { fold: true })];
  for (const s of mine) {
    const x = s.x + ox, y = s.y + 18, n = s.t.split('\n').length, align = s.a || 'left';
    const c = s.sea ? CREAM : INK;
    out.push(set(s.n, x, y, s.w, 16, 43, { color: s.sea ? CREAM : s.ink ? INK : RED, align, leading: 1 }), set(s.t, x, y + 15.2, s.w, n * 9.9 + 1, 24.5, { color: c, weight: 400, align, leading: 1.13 }),
      deck(s.p, x, y + 16.2 + n * 9.9, s.w, 7.6, 14.4, { color: c, align }));
  }
  if (page === 8) out.push(set('How far would', 16, 18, 306, 60, 141, { color: INK, leading: 1 }), deck('Every red line is a journey in this issue.', 18, 76, 170, 10, 23, { color: INK }),
    deck('In kilometres, shortest first:', 34, 277, 90, 9, 17, { color: INK }),
    ...[['51', 'for a friend.'], ['156', 'for a city.'], ['320', 'for Mother’s money.'], ['597', 'for a name.'], ['1,277', 'for a sister.'], ['2,354', 'for a husband.'], ['10,506', 'for a wedding.']].map(([k, t], i) => set(`[red]${k}[/] ${t}`, 34, 286 + i * 10.6, 88, 11, 24.5, { color: INK, weight: 400, leading: 1.1 })),
    note(['This is a map of journeys, not of frontiers. No borders are drawn on it, and no country is named. A name here is a signpost, to help you find the place. It is not an opinion on who governs it.', 'Distances are in a straight line. Very small islands are left out. Map: The World Post. Coasts, rivers and lakes: Natural Earth. Places: GeoNames, CC BY 4.0.'], 34, 372, 132, 34, { color: INK, size: 8.6, align: 'left' }));
  else out.push(set('you go?', 10, 18, 172, 60, 141, { color: INK, leading: 1 }));
  return out;
};
