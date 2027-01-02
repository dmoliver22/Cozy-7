// The nine stories on pages 8 and 9. Sheet coordinates: 0..644 across both pages, 0..447 down; page x = sheet x + 10 (page 8) or sheet x - 322 (page 9), page y = sheet y + 18.
// Sources: 1 Budge, Saints I p. 155 and Life of Takla Haymanot 1906, ch. 79. 2 Budge, Saints IV pp. 1009-1010. 3 her Life, ed. Cerulli 1956, known to us through W. Belcher and Wikipedia only (weakest). 4 Seligman 1932, pp. 109-110. 5 Cerulli 1922, pp. 45-53.
// 6 Budge, Saints IV pp. 1241-1242. 7 Budge, Saints III pp. 762-767. 8 Donaldson Smith 1897, pp. 59-60. 9 Burton 1856, chapter on Harar. Notes: research_notes/H, 1.
// Not to say: myth, legend, superstition; "saints" for all nine; that Firrisa was hanged at Guma; that the Anywaa live only in Ethiopia.
import { set, text, note, INK, CREAM } from '../../../scripts/poster-kit.mjs';
export const S = [
  [1, 'Lifted up by a serpent', 'Debre Damo', 'The way up this cliff is a rope. Aragawi, the Church tells, came up holding the tail of a serpent, and stayed. Centuries later Saint Takla Haymanot was on his way down when the rope broke. He was given six wings. The monks stood and watched him fly off.', 44, 8, 106, CREAM],
  [2, 'Ten months of road in one night', 'Abba Garima', 'An old monk in Ethiopia wrote to Isaac, emperor of Rome, and Isaac left his throne in the dark. The angel Gabriel took him on one wing: ten months and four days of road, done by the third hour. Later a reed fell from his hand. It took root that very day.', 44, 84, 100, CREAM],
  [3, 'She offered the devil peace', 'Lake Tana', 'Krestos Samra had ten children before she came to this lake as a nun. She begged Christ to forgive even the devil. Christ let her go down to hell and ask him. He refused. She came home on the angel Michael’s wings, with a crowd of souls.', 237, 62, 75, INK],
  [4, 'The fish that turned into a man', 'The Baro river. Anywaa', 'Two women caught a big fish. In their hands it turned into a snake, then a crocodile, then a man. He lived in the chief’s house until the chief’s younger daughter was expecting his child. Then he went back into the river. Her second son was the first king.', 14, 334, 116, CREAM],
  [5, 'The hanged man was gone by morning', 'Guma', 'Firrisa, heir to this small kingdom, fought the emperor’s army and lost. He asked to die holding the Koran, and called out that he would not be buried in Ethiopia. Guards stood round the gallows all night. In the morning, the storyteller Loransiyos said, he was gone.', 150, 273, 84, INK],
  [6, 'Flown out of her own wedding', 'Selale', 'A king had carried off Egzi’e Kharaya, a priest’s wife, and was marrying her. Saint Michael flew her home and put her down at the church door in her gold and silk. Her husband came out. Who was this grand lady? She let him wonder for a while.', 160, 173, 102, INK],
  [7, 'Three old men asked to be carried', 'Mount Zequala', '“The country of Ethiopia is far away,” said Gabra Manfas Qeddus in Egypt. God gave him the winds to ride on. Near here sat three tired old men, and he carried them one by one. Then their faces turned to fire. He had carried the Trinity.', 246, 273, 66, INK],
  [8, 'Two men, a rug and a cloud', 'Dirre Sheikh Hussein', 'Two holy men sat down on a rug in Harar and prayed to be taken where they could do most good. A cloud lifted them up and set them down on this hill. When Sheikh Hussein died, people here said in 1894, his tomb was built in a single night.', 345, 282, 94, INK],
  [9, 'One word brought three men from Arabia', 'Harar', 'Emir Nur, who walled this city, wanted a descendant of the Prophet to help him build it. He sat on the rock called Harar’s Navel and told his friend, the prophet Khizr, who never dies. Khizr spoke the Great Name of God, and there they stood: a father, his son and one more. They stayed.', 446, 259, 89, INK],
];
export const P = { 1: [292.5, 36.6], 2: [276.6, 48.1], 3: [224.3, 135.7], 4: [126.1, 255.4], 5: [196.2, 257.1], 6: [273.4, 200.3], 7: [275.1, 245.4], 8: [340, 273.1], 9: [389.8, 217.7] };
export const TOWNS = [['Gondar', 226.7, 100.9, 'l'], ['Maqdala', 290.2, 150.3, 'l'], ['Addis Ababa', 271.6, 228, 'l']];
export const place = (page) => {
  const ox = page === 8 ? 10 : -322, mine = (x) => (page === 8 ? x < 322 : x >= 322), out = [];
  for (const [n, title, where, t, x, y, w, c] of S) if (mine(x)) {
    const X = x + ox, Y = y + 18, two = title.length * 20 * .145 + 9 > w ? 7.6 : 0;
    out.push(set(`${n}  ${title}`, X, Y, w, 9.4 + two, 20, { color: c, leading: 1.12 }), note(where, X, Y + 8.6 + two, w, 6.5, { size: 11, weight: 700, color: c }), text(t, X, Y + 14.2 + two, w, 76, 1, { size: 14, leading: 1.3, gap: 0, indent: false, hyphens: false, color: c }));
  }
  for (const [n, [x, y]] of Object.entries(P)) if (mine(x)) out.push(set(n, x + ox - 6, y + 18 - 4.1, 12, 8.4, 18, { align: 'center', leading: 1, color: CREAM }));
  for (const [t, x, y, side] of TOWNS) if (mine(x)) { const X = x + ox, Y = y + 18, o = { size: 11, color: INK }; out.push(side === 'l' ? note(t, X - 36, Y - 3, 34, 6.5, { ...o, align: 'right' }) : note(t, X - 17, Y + 1, 34, 6.5, { ...o, align: 'center' })); }
  return out;
};
