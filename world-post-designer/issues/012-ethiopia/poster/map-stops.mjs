// The seven stories on pages 8 and 9. Sheet coordinates: 0..644 across both pages, 0..447 down; page x = sheet x + 10 (page 8) or sheet x - 322 (page 9), page y = sheet y + 18.
// Sources: 2 Budge, Saints I p. 155 and Life of Takla Haymanot 1906, ch. 79. 1 her Life, ed. Cerulli 1956, known to us through W. Belcher and Wikipedia only (weakest). 3 Budge 1906, chs. 16-17 (the veil, the refusal, the night's talk); short form Saints IV pp. 1241-1242. 4 Seligman 1932, pp. 109-110. 5 Cerulli 1922, pp. 45-53.
// 6 Donaldson Smith 1897, pp. 59-60. 7 Burton 1856, chapter on Harar. Notes: research_notes/H, 1 and 4. Left out after review 1: Isaac/Abba Garima, and the three old men of Zequala.
// Not to say: myth, legend, superstition; "saints" for all; where Firrisa was hanged; that the Anywaa live only in Ethiopia; "pagan".
import { set, text, note, INK, CREAM } from '../../../scripts/poster-kit.mjs';
export const S = [
  [2, 'He held on to a serpent', 'Debre Damo', 'The only way up this cliff is a rope. Aragawi, the Church tells, went up holding the tail of a serpent, and stayed. Centuries later the rope broke under Saint Takla Haymanot. He was given six wings. The monks stood on a rock and watched him fly off.', 332, 75, 84, INK],
  [3, 'Flown out of her wedding', 'Selale', 'A king had carried off Egzi’e Kharaya, a priest’s wife, and was marrying her. Saint Michael flew her home and put her down at the church door in her gold and silk. Her husband did not know her. She covered her face. The wife of a man here was gone, she had heard, and she had come to marry him instead. He will never take another wife, said the priest, and lost his temper. So she uncovered her face. They talked all night.', 220, 153, 92, INK],
  [4, 'The fish that turned into a man', 'The Baro river. An Anywaa story: they live on both sides of the border', 'Two women caught a big fish. In their hands it turned into a snake, then a crocodile, then a man. He lived in the chief’s house until the chief’s younger daughter was expecting his child. Then he went back into the river. Her second son was the first king. Later two necklaces came up out of the water, so bright, it is said, that they bring tears to the eyes. Every new king wore them.', 10, 257, 136, CREAM],
  [5, 'The dead man got away', 'Guma, his home', 'Firrisa, heir to this small kingdom, fought the emperor’s army and lost. He asked to die holding the Koran, and called out that he would not be buried in Ethiopia. All night guards stood round the gallows. By morning, the storyteller Loransiyos said, he was gone.', 232, 273, 80, INK],
  [6, 'A cloud came for two men', 'Dirre Sheikh Hussein', 'Two holy men sat down on a rug in Harar and prayed to be taken where they could do most good. A cloud lifted them up and set them down on this hill. When Sheikh Hussein died, people here said in 1894, his tomb was built in a single night.', 362, 289, 92, INK],
  [7, 'One word, and three men came', 'Harar', 'Emir Nur, who walled this city, wanted a descendant of the Prophet to help him build it. (You will meet Nur again on the next page.) He sat on the rock called Harar’s Navel and told his friend, the prophet Khizr, who never dies. Khizr spoke the Great Name of God, and there they stood: a father, his son and one more from Arabia. They stayed.', 464, 272, 98, INK],
];
const LONG = [
  'In anger, they tell, Krestos Samra once killed a servant. She prayed, and the woman lived again.',
  'A mother of ten, she left her home, became a nun, and prayed at this lake for twelve years. Then she asked Christ to forgive even the devil.',
  'Christ let her go down to hell and ask him. Would he make peace? He would not. But she did not come home alone. She came on the angel Michael’s wings, and a crowd of souls came with her.',
];
export const P = { 1: [271.3, 138.7], 2: [355, 58.8], 3: [339, 209.6], 4: [202.1, 260.8], 5: [267.3, 262.4], 6: [401, 277.3], 7: [447.3, 225.8] };
export const TOWNS = [['Gondar', 295.7, 117.2, 'l'], ['Maqdala', 354.7, 163.1, 'r'], ['Addis Ababa', 337.4, 235.4, 'r']];
const LANDS = [['Eritrea', 275, 24], ['Sudan', 182, 119], ['South Sudan', 176, 372], ['Kenya', 380, 424], ['Somalia', 578, 372], ['Djibouti', 462, 146]];
export const place = (page) => {
  const ox = page === 8 ? 10 : -322, mine = (x) => (page === 8 ? x < 322 : x >= 322), out = [];
  if (page === 8) out.push(
    set(['She offered', 'the devil', 'peace'], 10 + ox, 8 + 18, 130, 74, 62, { color: CREAM, leading: 1.04 }),
    note('1  Lake Tana', 10 + ox, 82 + 18, 100, 8, { size: 14, weight: 700, color: CREAM }),
    text(LONG, 10 + ox, 92 + 18, 154, 145, 1, { size: 22, leading: 1.34, hyphens: false, color: CREAM }));
  for (const [n, title, where, t, x, y, w, c] of S) if (mine(x)) {
    const X = x + ox, Y = y + 18;
    out.push(set(`${n}  ${title}`, X, Y, w, 9.8, 21, { color: c, leading: 1 }), note(where, X, Y + 8.8, w, 6.5, { size: 11, weight: 700, color: c }), text(t, X, Y + 14.4, w, 92, 1, { size: 15.4, leading: 1.32, gap: 0, indent: false, hyphens: false, color: c }));
  }
  for (const [n, [x, y]] of Object.entries(P)) if (mine(x)) out.push(set(n, x + ox - 6, y + 18 - 4.9, 12, 10, 21, { align: 'center', leading: 1, color: CREAM }));
  for (const [t, x, y, side] of TOWNS) if (mine(x)) { const X = x + ox, Y = y + 18, o = { size: 11, color: INK }; out.push(side === 'l' ? note(t, X - 36, Y - 3, 34, 6.5, { ...o, align: 'right' }) : note(t, X + 2, Y - 3, 34, 6.5, o)); }
  for (const [t, x, y] of LANDS) if (mine(x)) out.push(note(t, x + ox, y + 18, 34, 7, { size: 12.5, color: CREAM }));
  return out;
};
