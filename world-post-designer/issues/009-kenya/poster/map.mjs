// Pages 8 and 9: one map across the fold. The small line at the top left and every label are one sentence: "This is where … a lion fought a station". Places and wording: art/n08_places.json;
// drawing: art/n08_map.py. The cave (3.6786 S, 39.7358 E) and Migingo: en.wikipedia.org, read 30 December 2026. The border note: research_notes/I and V2 (Ilemi Triangle, 1914 and 1938 lines, the Court's judgment of 12 October 2021, Migingo).
import fs from 'fs';
import { fol, head, set, deck, note, pic, CREAM, INK } from '../../../scripts/poster-kit.mjs';
const { stories } = JSON.parse(fs.readFileSync(new URL('../art/n08_places.json', import.meta.url)));
export const map = (page) => {
  const ox = page === 8 ? 10 : -322, mine = stories.filter((s) => (s.disc[0] < 322) === (page === 8));
  const out = [fol(page === 8 ? 'Pin it up.' : 'Every place is real.'), pic(page === 8 ? 'n08-map' : 'n09-map', page === 8 ? 10 : 0, 18, 322, 447, { fold: true })];
  for (const s of mine) {
    const n = s.t.split('\n').length, x = s.disc[0] + ox, y = s.disc[1] + 18, w = s.side === 'l' ? Math.min(96, x - 9 - 11) : 96;
    out.push(set(s.t, s.side === 'l' ? x - 9 - w : x + 9, y - (n === 1 ? 5.2 : 10.2), w, n === 1 ? 12 : 23, 26, { leading: 1.07, align: s.side === 'l' ? 'right' : 'left', color: s.dark ? CREAM : INK }));
  }
  if (page === 8) out.push(set(['This is', 'where …'], 18, 24, 100, 40, 52, { color: CREAM, leading: 0.98 }));
  else out.push(deck('Start at Mombasa.\nFollow the railway to the lion.', 71, 428, 130, 20, 21, { color: CREAM }), set(['It all', 'happened', 'here.'], 168, 20, 150, 112, 94, { color: CREAM, align: 'right', leading: 1.05 }),
    deck('Follow a line.\nThe number is the page.', 160, 101, 80, 20, 21, { color: CREAM, align: 'right' }),
    note('Borders are shown as they are run on the ground. Kenya runs the Ilemi Triangle, and South Sudan claims it. The dotted line at sea was set by the International Court of Justice in 2021. In Lake Victoria the border follows islands named in a British order of 1926; Kenya and Uganda have quarrelled over the tiny island of Migingo. This map takes no side. Map: The World Post. Frontiers and lakes: Natural Earth. Places and heights: GeoNames, CC BY 4.0.', 224, 429, 90, 34, { color: CREAM }));
  return out;
};
