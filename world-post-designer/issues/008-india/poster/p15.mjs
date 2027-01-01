import { fol, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// The cave: T. Bloch, "Caves and Inscriptions in Ramgarh Hill", Archaeological Survey of India, Annual Report 1903-04 (Calcutta 1906), pp. 123-131, plate XLIII b; both translations p. 129; the verse next door p. 125. Notes: 007-peru/research_notes/new-look/N, story 2; 008 P, the cave.
// The knight's poem: made for this issue (H, section 2b; one path only with the four red squares, checked by script). Rudrata, Kavyalankara 5.15. The silent sale: Tavernier, Travels in India, tr. Ball, ed. Crooke 1925, II, pp. 53-54.
// Not to say: "the oldest love letter"; that he certainly loved her; that the cave was certainly a theatre; the date as settled; the letters at actual size.
const G = ['I call the moon with songs to bells', 'come and ride the road all night long', 'my heart by dawn I wake the town', 'stars will love my cry and sing so'].map(l => l.split(' ')), Q = 18.75, BX = 172, BY = 61;
const red = ['21', '10', '05', '32'], dark = (r, c) => (r + c) % 2 || red.includes(`${r}${c}`);
const S = [['shu', 7], ['ta', 29], ['nu', 54], ['ka', 78], ['na', 102], ['ma', 127]];
export default [
  fol('The games. Two names, one horse, one diamond'),
  set(['Is this a 2,000-year-old', 'love letter, or a sign', 'for a place to rest?'], 10, 19, 158, 66, 50, { color: RED, leading: 1.08 }),
  text([
    'Over two thousand years ago somebody cut two names into the rock of a cave, in the forest hills of Sarguja. Hers comes first: Sutanuka, a dancer in the service of a god. His is in the last line: Devadinna, a maker of images.',
    'Between them stands one word, kamayitha. In 1904 a French scholar took it to mean “he loved”: “The excellent among young men loved her.” That is the natural reading, said Theodor Bloch, who had climbed up to copy the rock. But it may come from the word for work. Then it is she who did something: “Sutanuka by name, a Devadasi, made this resting place for girls.” And he was only the painter.',
    'Bloch left it open. Now read it yourself. This is the start of the first long line, sign by sign:',
  ], 10, 88, 152, 110, 1, { size: 15.6, leading: 1.37, gap: 0 }),
  pic('n15-name', 10, 199.5, 152, 43.4),
  ...S.map(([s, x]) => note(s, 10 + x, 244.5, 24, 9, { size: 15, color: RED, weight: 700 })),
  note('Shutanuka is how they wrote her. Na-ma means “by name”. On the rock below, na-ma stands in big letters once more, and the four signs before it are his name. Where? (Page 16)', 10, 254.5, 152, 22, { size: 12.6, color: INK, leading: 1.38, weight: 700 }),
  set('Read this poem like a horse', BX, 19, 150, 12, 28, { color: INK }),
  text(['Start at “I”, top left, and move like a knight at chess: two squares on and one to the side. You land on every word once. Words 8, 16, 24 and 32 are red. What you say on the way is a poem.'], BX, 31.5, 150, 30, 1, { size: 14.6, leading: 1.34, gap: 0 }),
  pic('n15-board', BX, BY, 150, 75),
  ...G.flatMap((row, r) => row.map((w, c) => note(w, BX + c * Q, BY + r * Q + 6.3, Q, 8, { size: 15, color: dark(r, c) ? CREAM : INK, weight: 700, align: 'center' }))),
  text(['We made that one. Rudrata, a poet of the ninth century, made one out of only four different syllables. Read his straight or ride it like a horse: it comes out the same. Try it aloud. It begins senā līlīlīnā nālī.'], BX, 139.5, 150, 32, 1, { size: 14.6, leading: 1.34, gap: 0 }),
  rule(BX, 174, 150, { thickness: .5 }),
  set('Buy a diamond without speaking', BX, 177, 150, 12, 28, { color: INK }),
  text([
    'In the 1600s, at the mine of Raolconda, a seller and a buyer sat face to face like two tailors, hands hidden under a cloth. “All passes in complete silence,” wrote the jeweller Tavernier. The seller took your whole hand, and each press was 1,000. Five fingers, 500. One finger, 100. Half a finger, 50. The fingertip, 10.',
    'You feel this: whole hand, pressed twice. Five fingers. One finger, one finger. Half a finger. A fingertip. What does the diamond cost? (Page 16)',
    'Now play it. Our rule: whoever speaks first loses the stone.',
  ], BX, 190, 150, 86, 1, { size: 14.6, leading: 1.34, gap: 0 }),
  note('Below: the wall of the cave, photographed about 1905.', BX, 269, 150, 7, { size: 12, color: INK }),
  pic('n15-rock', 10, 279, 312, 186),
];
