import { fol, flood, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Bernardino de Sahagun, Historia general de las cosas de Nueva Espana, book 6, ch. 42, "De algunos acertijos ... de los muchachos", ed. Bustamante, II (Mexico 1829), pp. 236-237, read; English ours. Hints in brackets on the page are ours. Notes: research_notes/new-look/D, item 2.
// Living riddles: Montes de Oca Vega 2012; Amith (Tlalocan). Not to say: children wrote these; thousands of years old. Two answers are animals: the paper draws none, so those two have no picture.
const Q = ['It goes along a valley, dragging its guts behind it.', 'We go in by three places and come out by one.', 'Scarlet feathers go in front. The crows come after.', 'A white stone. Green feathers grow out of it.', 'Ten stones that somebody carries on their back.', 'It grinds with flints. Inside lies a white hide. All round it is a fence of flesh.',
  'A mirror, in a house made of pine branches.', 'It goes into the forest with its tongue hanging out.', 'It wears sandals of stone, and stands at the door of the house.', 'It says: “You jump, and I will jump.”', 'They scratch its ribs, and it screams.', 'The rascal with a pot for a head, leaning against the roof.', 'It goes along a valley clapping its hands, like a woman making bread.', 'They catch it on a black mountain, and kill it on a white mat.', 'Now make one up, about something in this room.'];
const L = 'ABCDEFGHIJKL'.split('');
export default [
  fol('Ask somebody. Do not help.'),
  flood(10, 18, 312, 447, INK),
  pic('m15-sky', 10, 18, 312, 447),
  set(['What is', 'a blue bowl', 'scattered', 'with popcorn?'], 20, 25, 215, 126, 86, { color: WHITE, leading: .97 }),
  set(['You have seen it a thousand times.'], 20, 149, 215, 16, 33, { color: WHITE }),
  pic('m15-things', 18, 174, 296, 112),
  ...L.map((l, i) => note(l, 18 + (i % 6) * 49.33 + 2.6, 174 + Math.floor(i / 6) * 56 + 2.4, 8, 7, { size: 12, color: RED })),
  text(['The boys of Mexico asked one another these riddles in the 1500s, in Nahuatl. A Spanish friar wrote them down. Twelve of the answers are pictured above. The last two are not: this paper draws no animals.'], 18, 290, 296, 16, 1, { size: 15, leading: 1.31, gap: 0, color: WHITE }),
  ...Q.flatMap((q, i) => { const c = i < 5 ? 0 : i < 10 ? 1 : 2, r = i - [0, 5, 10][c], x = 18 + c * 101, y = 310 + r * 26.6; return [set(String(i + 1), x, y - 1, 15, 12, 27, { color: WHITE }), text([q], x + 14, y, 79, 25, 1, { size: 16.8, leading: 1.27, gap: 0, indent: false, hyphens: false, color: WHITE })]; }),
  note(['THE ANSWERS. The bowl is the sky at night, and the popcorn is the stars. 1D a needle and thread. 2K a shirt. 3I a grass fire. 4C an onion. 5H fingernails. 6F a mouth. 7A an eye and its brow. 8G an axe. 9J the posts of a door. 10E a stick, talking to its drum. 11L a bone with notches, played at dances. 12B a ladder. 13 a butterfly. 14 a louse.'], 18, 443, 296, 18, { size: 11.4, leading: 1.36, rotate: 180, color: WHITE }),
];
