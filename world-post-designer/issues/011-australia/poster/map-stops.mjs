// The nine stories on pages 8 and 9. Sheet coordinates: 0..644 across both pages, 0..447 down; page x = sheet x + 10 (page 8) or sheet x - 322 (page 9), page y = sheet y + 18.
// Sources: 1 Moore 1842 (Bidjigurdu). 2 Spencer 1914, pp. 323-324. 3 Roth 1903, pp. 10-11. 4 Fr Elimo Tapim, State Library of Queensland, ReTold. 5 Meringie Fourmile, Australian National Maritime Museum.
// 6 Smyth 1878, I, p. 478. 7 Gantevoort, Hamacher and Lischick 2016, after Robinson. 8 Smith 1880, pp. 22-23. 9 Meyer 1846. Notes: research_notes/H and Q.
// Not to say: an age for any stop; "nine peoples tell how the sea came in"; that 6 was the sea; that Moinee made the islands after he fell; anything of ceremonies.
import { set, text, note, INK, CREAM } from '../../../scripts/poster-kit.mjs';
export const S = [
  [1, 'A fire let it in', 'Wadjemup (Rottnest Island). Noongar', 'The islands off Perth were once part of the mainland, thick with trees. The trees caught fire, and it burned so hot that “the ground split asunder with a great noise”. The sea rushed in.', 166, 252.5, 120, CREAM],
  [2, 'An angry woman', 'East Alligator River. Gaagudju', 'Salt water covered the plains. A woman quarrelled with her neighbour and drove her away. Then she threw the hot stones from her oven into the sea and told it to go. One of them hit the great snake on the back. He left, and took the sea with him.', 332, 88, 64, CREAM],
  [3, 'Thunder did it', 'The people of the Pennefather River', 'Two brothers found a man’s bones inside a kangaroo. Thunder, who made people then, told them to leave it. The younger one wanted to eat. Each flash of lightning drove him deeper into the ground, and where he sank the salt water came up.', 403, 108, 68, CREAM],
  [4, 'A sneeze', 'Mer, Torres Strait. Meriam', 'Gelam kept the fat birds for himself and gave his mother the lean ones. So she dressed up as a ghost, and he ran away from home. He lay down on Mer, the wind tickled his nose, and he sneezed out two islands. As told by Father Elimo Tapim.', 502, 54, 130, INK],
  [5, 'The wrong fish', 'Great Barrier Reef. Yidinji', 'People once walked where the reef is, the Yidinji Dancers say. A hunter in a canoe saw a shadow in the water and speared it. It was a stingray, who beat his wings until the waves came, and did not stop. As told by Meringie Fourmile.', 568, 102, 66, INK],
  [6, 'A dancing eel', 'Port Albert. Gunaikurnai', 'A frog was so full of water that he did not know what to do. By the sea he saw an eel dancing on its tail. He laughed until he burst, and there was “a great flood”.', 424, 273, 92, CREAM],
  [7, 'A falling star', 'Cox Bight, Tasmania. Palawa', 'Moinee, a star, made the first man, with a tail and no knees. His brother put that right. People said that the rivers and the islands were his work too. Then the two fought, and Moinee fell out of the sky. He is a stone at Cox Bight now.', 502, 380, 118, INK],
  [8, 'A giant with a sweet tooth', 'Port MacDonnell. Boandik', 'The land once ran far to the south. A giant caught a woman taking sweet gum from his tree. He sat down, raised his arms and called the sea to drown her. It came, and “returned no more to its former bed”.', 332, 388, 94, INK],
  [9, 'Two wives', 'Encounter Bay. Ngarrindjeri', 'Ngurunderi’s two wives left him. He found them and beat them. They ran again, so he ordered the sea to drown them. They are rocks now, seen at low water.', 228, 352, 84, INK],
];
export const P = { 1: [150, 298], 2: [338.5, 40], 3: [440, 42], 4: [471, 16], 5: [487, 103], 6: [469, 373], 7: [459, 427.5], 8: [411, 361], 9: [392.4, 329.6] };
// Names on the map: sheet x and y of the town's dot, and the side its name stands on.
export const TOWNS = [['Perth', 157.5, 296.8, 'r', CREAM], ['Darwin', 306.4, 42.2, 'd', CREAM], ['Brisbane', 550.4, 242.8, 'l', CREAM], ['Sydney', 520.2, 319.1, 'l', CREAM], ['Melbourne', 452.7, 360.6, 'u', CREAM], ['Adelaide', 391.7, 321.3, 'r', CREAM], ['Tasmania', 466, 408, 'c', CREAM], ['New Guinea', 512, 40, 'c', INK]];
export const place = (page) => {
  const ox = page === 8 ? 10 : -322, mine = (x) => (page === 8 ? x < 322 : x >= 322), out = [];
  for (const [n, title, where, t, x, y, w, c] of S) if (mine(x)) {
    const X = x + ox, Y = y + 18;
    out.push(set(`${n}  ${title}`, X, Y, w, 10.5, 23, { color: c, leading: 1 }), note(where, X, Y + 9.6, w, 6.5, { size: 10.6, weight: 700, color: c }), text(t, X, Y + 15.4, w, Math.min(72, 464.5 - Y - 15.4), 1, { size: 13.6, leading: 1.3, gap: 0, indent: false, hyphens: false, color: c }));
  }
  for (const [n, [x, y]] of Object.entries(P)) if (mine(x)) out.push(set(n, x + ox - 6, y + 18 - 4.1, 12, 8.4, 18, { align: 'center', leading: 1, color: INK }));
  for (const [t, x, y, side, c] of TOWNS) if (mine(x)) {
    const o = { size: 11, weight: 700, color: c }, X = x + ox, Y = y + 18;
    out.push(side === 'd' ? note(t, X - 28, Y + 1.4, 33.6, 6.5, { ...o, align: 'right' }) : side === 'r' ? note(t, X + 2.2, Y - 3, 34, 6.5, o) : side === 'l' ? note(t, X - 36.2, Y - 3, 34, 6.5, { ...o, align: 'right' }) : note(t, X - 17, side === 'u' ? Y - 7.4 : Y - 3, 34, 6.5, { ...o, align: 'center' }));
  }
  return out;
};
