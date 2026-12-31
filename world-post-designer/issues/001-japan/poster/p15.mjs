import { fol, head, set, text, note, pic, rule, RED, INK } from '../../../scripts/poster-kit.mjs';
// Sources: Shinpen Jinkoki, Yoshida Mitsuyoshi, National Diet Library 3508170, volume 3: no. 1 the stepchildren (frame 47), no. 10 the silk thieves (frame 52: "15 thieves, 113 rolls"), no. 11 the oil and no. 14 the coins (frame 53).
// The ring was checked by script (art/n15_games.py). The count from the lone boy starts WITH him as "one": if it starts after him, he loses. The coins: total = 4 x last row + 12.
const T = { size: 13.4, leading: 1.29, gap: 1, indent: false }, C = [10, 117, 224], P = 293, A = { size: 9.4, leading: 1.36, rotate: 180 };
const RT = { size: 14.6, leading: 1.36 }, POUR = [[3, 7, 0], [3, 4, 3], [6, 4, 0], [6, 1, 3], [9, 1, 0], [9, 0, 1], [2, 7, 1], [2, 5, 3], [5, 5, 0]];   // the oil: tub, big jug, small jug after each pouring
export default [
  fol('Get a pencil. Or some beans.'),
  pic('n15-ring', 10, 17, 312, 268),
  set(['Which of these thirty children', 'gets everything?'], 76, 74, 180, 36, 40, { leading: 1.1, align: 'center' }),
  text(['A woman had thirty children to bring up. Fifteen were her own, in black. Fifteen were the children of her husband’s first wife, in red. Only one of the thirty could inherit.',
    'So she stood them round the pond. “I shall count,” she said, “and every tenth child is out. The last one left gets everything.”',
    'Count for her. The child at the arrow is “one”. Go clockwise, and skip those who are out.'], 62, 126, 99.5, 78, 1, RT),
  text(['Stop when fourteen are out, and look: every one is in red. Only one red child is left, with all fifteen of hers. That boy spoke up. “This is too one-sided. From now on, count from me.”',
    'She could not refuse. Now go on with the sixteen who are left, and with him as “one”. Who inherits?'], 170.5, 126, 99.5, 78, 1, RT),
  set('Cross out every tenth child.', 76, 107.5, 180, 14, 27, { color: RED, align: 'center' }),
  note('Start', 144, 47.8, 16, 5, { size: 10, align: 'center' }),
  rule(10, 289, 312),
  pic('n15-coins', C[0], P, 98, 76), pic('n15-silk', C[1], P, 98, 76), pic('n15-oil', C[2], P, 98, 76),
  set('How many thieves are there?', C[1], P + 79, 98, 10, 21, {}), set('Share the oil with two jugs', C[2], P + 79, 98, 10, 21, {}), set('Read your friend’s mind', C[0], P + 79, 98, 10, 21, {}),
  text(['A man on a bridge hears thieves below, sharing out stolen silk. “Eight rolls each, and we are seven short.” “Seven each, and eight are left over.” How many thieves? How many rolls?'], C[1], P + 90, 98, 40, 1, T),
  text(['Two men buy a tub of oil: ten measures. They want five each. All they have is the tub, a jug that holds seven and a jug that holds three. The book needs ten pourings. Nine will do.'], C[2], P + 90, 98, 40, 1, T),
  text(['Turn your back. A friend makes a hollow square of coins, five or more to a side, leaves one side where it is, and stacks the rest beside it in rows just as long. Ask how many are in the last, short row. Then say how many coins there are in all.'], C[0], P + 90, 98, 45, 1, T),
  note('Four games from the Jinkōki, the arithmetic book of Japan in the 1600s. The pictures of the bridge and the oil are from it. National Diet Library, Japan.', 10, 430, 312, 5, { size: 8.6 }),
  rule(10, 435.5, 312),
  note('The children: the boy in red inherits. He is number 14, counting from the arrow, and all fifteen of hers go out before him.', C[1], 453, 98, 10, A),
  note('The thieves: fifteen, and 113 rolls.', C[1], 446, 98, 5, A),
  note(['The oil: pouring', 'Tub', 'Big jug', 'Small jug'], C[2] + 68.4, 443.5, 29.6, 19.5, A),
  ...POUR.map((v, i) => note([i + 1, ...v], C[2] + 68.4 - 7.6 * (i + 1), 443.5, 7.6, 19.5, { ...A, align: 'center', weight: i === 8 ? 700 : 500, color: i === 8 ? RED : INK })),
  note('The coins: four times the last row, plus twelve. Here the last row, in red, has four: 16 and 12 make 28. It works because the last row is always four coins shorter than a side.', C[0], 448, 98, 15, A),
];
