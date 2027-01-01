import { fol, flood, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// The cave: T. Bloch, "Caves and Inscriptions in Ramgarh Hill", Archaeological Survey of India, Annual Report 1903-04 (Calcutta 1906), pp. 123-131, plate XLIII b; both translations p. 129; the verse next door p. 125. Notes: 007-peru/research_notes/new-look/N, story 2; 008 P, the cave.
// The knight's poem: made for this issue (one path only with the four red squares, checked by script). Rudrata, Kavyalankara 5.15: read straight or by the knight it is the same verse, checked by script. The silent sale: Tavernier, Travels in India, tr. Ball, ed. Crooke 1925, II, pp. 53-54.
// Not to say: "the oldest love letter"; that he certainly loved her; that the cave was certainly a theatre; the date as settled; the letters at actual size.
// The eight sentences: pages 9, 9, 3, 12, 2, 7, 5 and 14; number 5 is the false one (57 notes were missing).
const G = ['I you from took no next to I', 'square one had and white looked horse the', 'were words and square me I till black', 'each to there rode up from to so'].map(l => l.split(' ')), Q = 18.75, BX = 172, BY = 62, VY = 174;
const R = ['se nā lī lī lī nā nā lī', 'lī nā nā nā nā lī lī lī', 'nā lī nā lī le nā lī nā', 'lī lī lī nā nā nā nā lī'].map(l => l.split(' ')), RH = 9.6;
const red = ['21', '10', '05', '32'], dark = (r, c) => (r + c) % 2 || red.includes(`${r}${c}`);
const S = [['shu', 7], ['ta', 29], ['nu', 54], ['ka', 78], ['na', 102], ['ma', 127]];
const E8 = ['A police pigeon has carried a message for a prime minister.', 'A snake flew by rocket, and came down whole.', 'A man sat on an emperor’s throne because he had once held out a bag of air.', 'Goats ate a family’s bread while the boy who was guarding it made a banjo.', 'A bank in Delhi got back every note that its cashier had given away.', 'A wife cried over a letter that had nothing written on it.', 'A man worked out roughly how strong a telescope was by looking at the moon.', 'In Chennai, twice a year, the midday sun leaves a bottle no shadow.'];
const A = { size: 16, leading: 1.34, gap: 0 };
export default [
  fol('The games. Two names, one horse, one diamond, one lie'),
  set(['Did he love her?', 'This rock has kept the', 'secret for 2,000 years.'], 10, 19, 158, 66, 50, { leading: 1.08 }),
  text([
    'Two names are cut in the rock of a cave, in the forest hills of Sarguja: Sutanuka, who danced in the service of a god, and Devadinna, a maker of images. Between them stands the word kamayitha. It may mean “he loved”: he loved her. Or it may mean that she made something, a resting place for girls, and he was only the painter. Theodor Bloch, who climbed up to copy the rock, thought love the natural reading, and left it open.',
    'Now read it yourself. Her name begins the first long line:',
  ], 10, 88, 152, 74, 1, { size: 16, leading: 1.37, gap: 0 }),
  pic('n15-name', 10, 163, 152, 43.4),
  ...S.map(([s, x]) => note(s, 10 + x, 207.6, 24, 9, { size: 15, color: RED, weight: 700 })),
  note('Shutanuka is how they wrote her. Na-ma means “by name”. Lower on the rock na-ma stands once more, and the four signs before it are his name. Where? (Page 16)', 10, 217.5, 152, 20, { size: 12.6, color: INK, leading: 1.36, weight: 700 }),
  pic('n15-rock', 10, 239.5, 152, 90.6),
  note('The wall of the cave, photographed about 1905', 10, 331.6, 152, 6, { size: 11, color: INK }),
  set('Read this poem like a horse', BX, 19, 150, 12, 30, { color: INK }),
  text(['Start at “I”, top left, and move like a knight at chess: two squares on and one to the side. You land on every word once, and every eighth word is on red. Read straight across, it is nonsense.'], BX, 32.5, 150, 30, 1, { ...A, size: 15.2, leading: 1.32 }),
  pic('n15-board', BX, BY, 150, 75),
  ...G.flatMap((row, r) => row.map((w, c) => note(w, BX + c * Q, BY + r * Q + 6.3, Q, 8, { size: 13.8, color: dark(r, c) ? CREAM : INK, weight: 700, align: 'center' }))),
  ...[[0, 0], [1, 2], [0, 4]].map(([r, c], i) => note(`${i + 1}`, BX + c * Q + 1.2, BY + r * Q + .8, 6, 5.4, { size: 11, color: dark(r, c) ? CREAM : RED, weight: 700 })),
  text(['We made that one. In the ninth century the poet Rudrata made this one, out of four different syllables. Read it straight across, or ride the horse’s road again. It comes out the same. Try it aloud.'], BX, 140.5, 150, 32, 1, A),
  ...R.flatMap((row, r) => [rule(BX, VY + r * RH, 150, { thickness: .3 }), ...row.map((w, c) => note(w, BX + c * Q, VY + r * RH + 1.5, Q, 7.4, { size: 14.5, color: INK, align: 'center' }))]), rule(BX, VY + 4 * RH, 150, { thickness: .3 }),
  set('Buy a diamond without speaking', BX, 225, 150, 12, 30, { color: INK }),
  text([
    'In the 1600s, at the mine of Raolconda, a seller and a buyer sat face to face like two tailors, hands hidden under a cloth. “All passes in complete silence,” wrote the jeweller Tavernier. The seller took your whole hand, and each press was 1,000 rupees, or gold coins. Five fingers, 500. One finger, 100. Half a finger, 50. The fingertip, 10.',
    'You feel this: whole hand, pressed twice. Five fingers. One finger, one finger. Half a finger. A fingertip. What does the diamond cost? (Page 16)',
    'Now play it. Our rule: whoever speaks first loses the stone.',
  ], BX, 238.5, 150, 98, 1, { ...A, size: 16.4, leading: 1.38 }),
  flood(10, 343, 312, 122, RED),
  set('One of these eight is a lie.', 18, 348, 296, 18, 46, { color: CREAM }),
  ...E8.flatMap((t, i) => { const x = i < 4 ? 18 : 170, y = 371 + (i % 4) * 23.2; return [set(`${i + 1}`, x, y - 2.4, 14, 17, 42, { color: CREAM }), text([t], x + 15, y, 127, 21, 1, { size: 17.6, leading: 1.32, gap: 0, color: CREAM, hyphens: false })]; }),
];
