import { fol, head, set, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
// Sources: Shinpen Jinkoki, Yoshida Mitsuyoshi, National Diet Library 3508170, volume 3: no. 1 the stepchildren (frame 47), no. 10 the silk thieves (frame 52: "15 thieves, 113 rolls"), no. 11 the oil and no. 14 the coins (frame 53).
// The ring was checked by script (art/n15_games.py). The count from the lone boy starts WITH him as "one": if it starts after him, he loses. The coins: total = 4 x last row + 12.
const T = { size: 13.4, leading: 1.29, gap: 1, indent: false }, C = [10, 117, 224], P = 344;
export default [
  fol('Get a pencil. Or some beans.'),
  pic('n15-ring', 10, 17, 312, 292),
  head(['One of these thirty children', 'gets everything. Which one?'], 71, 82, 190, 58, { leading: 1.1 }),
  text(['A woman had thirty children to bring up. Fifteen were her own, in black. Fifteen were the children of her husband’s first wife, in red. Only one of the thirty could inherit.',
    'So she stood them round the pond. “I shall count,” she said, “and every tenth child is out. The last one left gets everything.”',
    'Count for her. The child at the arrow is “one”. Go clockwise, cross out every tenth, and skip whoever is already out.',
    'Fourteen are out, and look: every one is in red. Only one red child is left, with all fifteen of hers. That boy spoke up. “This is too one-sided. From now on, count from me.”',
    'She could not refuse. Start again, with him as “one”. Who inherits?'], 64, 143, 204, 78, 2, { size: 14.6, leading: 1.3, gap: 9 }),
  note('Start', 146.6, 47.8, 16, 5, { size: 10, align: 'center' }),
  note('Four games from the Jinkōki, the arithmetic book of Japan in the 1600s.', 96, 229, 140, 5, { size: 9, align: 'center' }),
  rule(10, 314, 312),
  pic('n15-silk', C[0], 318, 50, 53.17), pic('n15-oil', C[1], 318, 64.7, 53.17), pic('n15-coins', C[2], 318, 97, 53.12),
  set('How many thieves are there?', C[0], P + 30, 98, 10, 21, {}), set('Share the oil with two jugs', C[1], P + 30, 98, 10, 21, {}), set('Count coins you cannot see', C[2], P + 30, 98, 10, 21, {}),
  text(['A man on a bridge hears thieves below, sharing out stolen silk. “Eight rolls each, and we are seven short.” “Seven each, and eight are left over.” How many thieves? How many rolls?'], C[0], P + 41, 98, 40, 1, T),
  text(['Two men buy a tub of oil: ten measures. They want five each. All they have is the tub, a jug that holds seven and a jug that holds three. The book needs ten pourings. It can be done in nine.'], C[1], P + 41, 98, 40, 1, T),
  text(['Turn your back. Your friend makes a hollow square of coins, as many on each side as they like, but five or more. They leave one side where it is and stack the rest beside it in rows of the same length. The last row is short. Ask only how many coins are in it. Now tell them how many coins there are.'], C[2], P + 41, 98, 48, 1, T),
  rule(10, 436, 312),
  note('The boy in red inherits. He is number 14, counting from the arrow, and all fifteen of hers go out before him. · Fifteen thieves, 113 rolls.', C[0], 439, 98, 24, { size: 8.6, leading: 1.35, rotate: 180 }),
  note('Tub, seven, three: 10-0-0, 3-7-0, 3-4-3, 6-4-0, 6-1-3, 9-1-0, 9-0-1, 2-7-1, 2-5-3, 5-5-0.', C[1], 439, 98, 24, { size: 8.6, leading: 1.35, rotate: 180 }),
  note('Four times the last row, plus twelve. Here the last row, in red, has four: 16 and 12 make 28. It works because the last row is always four coins shorter than a side.', C[2], 439, 98, 24, { size: 8.6, leading: 1.35, rotate: 180 }),
];
