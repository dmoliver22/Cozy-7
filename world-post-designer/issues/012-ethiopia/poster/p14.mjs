import { fol, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: James Bruce, Travels to Discover the Source of the Nile, 1790, III, pp. 303-304; Nathaniel Pearce, Life and Adventures, 1831, II, p. 91 (the Ras). Notes: research_notes/P, part 2.
// The dates: Sun, Moon, Venus, Pole Star and Southern Cross computed for Addis Ababa (ephem). 22 Dec 2027: 11 h 38 min of Sun; at noon it stands 57.5 degrees high, so 1.70 m casts 1.08 m. 7 Jan 2028, 4:45: Pole Star 9 degrees, top of the Cross 22, foot 17.
// Feasts: 19 Tahsas = 29 Dec, 11 Ter = 20 Jan, one day late after the Ethiopian leap year; Christmas kept on 7 January. Vivian, Abyssinia, 1901, p. 269.
// Not to say: that Ethiopians chew loudly today; Bruce's raw beef; that we have tried the meal on children.
const day = (y, d, t, h = 12) => [set(d, 168, y - .6, 26, 8, 15.5, { color: CREAM, leading: 1 }), text(t, 191, y - .3, 125, h, 1, { size: 12.6, leading: 1.25, gap: 0, indent: false, hyphens: false, color: CREAM })];
export default [
  fol('The table, and the weeks ahead'),
  pic('e14-bread', 10, 18, 312, 447),
  set(['Only thieves', 'chew quietly'], 53, 55, 226, 82, 103, { align: 'center', leading: 1.03 }),
  text([
    'No great man in Gondar fed himself. James Bruce, a Scot, sat at their tables about 1770 and wrote it down. The lord sat between two women. He bent forward and opened his mouth. They rolled up his food and stuffed it in.',
    '“The greater the man would seem to be, the larger piece he takes in his mouth; and the more noise he makes in chewing it, the more polite he is thought to be. They have, indeed, a proverb that says, ‘Beggars and thieves only eat small pieces, or without making a noise.’”',
    'Then the lord rolled two pieces himself, and fed both women at once, one with each hand.',
    'Forty years later an English sailor ate with Ras Wolde Selassie, who ruled Tigray. If the Ras thought his dish was better than yours, “he could not rest till he had given every one a taste”.',
    'People in Ethiopia still feed a guest by hand. It is a kindness, and it is called gursha.',
  ], 45, 139, 242, 94, 2, { size: 15.6, leading: 1.34, gutter: 10, hyphens: false }),
  note('All of it lies on injera, a flat, sour bread made of teff. You tear off a piece, and pick up the food with it.', 100, 236, 132, 14, { size: 13, align: 'center', leading: 1.3 }),
  ...[['greens', 81, 251, 40, 'left'], ['red lentils', 76, 268.5, 50, 'center'], ['chicken stew with an egg', 130, 285.5, 72, 'center'], ['fresh cheese', 206, 268.5, 50, 'center'], ['split peas', 211, 251, 40, 'right']].map(([t, x, y, w, align]) => note(t, x, y, w, 7, { size: 12, weight: 700, align })),
  set('Try it tonight', 18, 369, 140, 12, 27, { color: CREAM, leading: 1 }),
  text([
    '1. Wash your hands. Put one big plate in the middle, with flat bread or pancakes, and lentils, egg or soft vegetables.',
    '2. Nobody may feed himself. Roll a small piece for the person next to you.',
    '3. Say thank you by chewing. Loudly.',
    '4. Now make two rolls, and feed both your neighbours at once.',
  ], 18, 381, 140, 64, 1, { size: 14.4, leading: 1.32, gap: .3, indent: false, hyphens: false, color: CREAM }),
  note('Small, soft pieces, one at a time. Not with children under four. Ask about allergies first.', 18, 448, 138, 12, { size: 11, weight: 700, color: CREAM }),
  set('The weeks ahead', 168, 369, 146, 12, 27, { color: CREAM, leading: 1 }),
  ...day(381.6, '22 Dec', 'The shortest day in the north. Even so, in Addis Ababa the Sun is up for more than eleven and a half hours.', 18),
  ...day(396.4, '29 Dec', 'Pilgrims climb to Saint Gabriel’s church at Kulubi. Some carry a heavy stone.'),
  ...day(411.2, '7 Jan', 'Christmas in Ethiopia. Before dawn the Pole Star and the Southern Cross stand in one sky there, north and south.', 18),
  ...day(426, '20 Jan', 'Timkat, the feast of Christ’s baptism: crowds in white go down to the water.'),
  note('Dates for 2027 and 2028. All these weeks Venus is the bright one low in the west or south-west after sunset.', 168, 448, 146, 12, { size: 11, weight: 700, color: CREAM }),
];
