import { fol, flood, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: Marcel Cohen, "Jeux abyssins", Journal asiatique, Nov.-Dec. 1911, pp. 491-495 (the game he calls wegg, the most usual one); the riddles: the Oromo reader of 1894 by Onesimos Nesib and Aster Ganno, in Enrico Cerulli, Folk-Literature of the Galla, 1922, pp. 15-16, 39-41, 198-199 (our own wording). Notes: research_notes/P 1b and C 3.
// Tested: 20,000 games at random by machine, first wins 34, second 64, draw 3 in a hundred. The puzzle: turn three of a real game (opening 6, reply 3); of the six holes only the fifth ends in a stab (4 pick-ups, 31 beans). Script: scratchpad work2/geb.py.
// Not to say: that she wrote the riddles; that gebeta began in Ethiopia; the age of the game.
const N = [[1, 0, 4, 2, 1, 10], [9, 3, 2, 9, 2, 5]];
export default [
  fol('Games. Clear the table, and lay the paper flat'),
  pic('e15-board', 10, 18, 312, 110),
  pic('e15-beans', 200, 129, 122, 86),
  set(['Twelve holes,', 'forty-eight beans,', 'and no crying'], 10, 131, 212, 90, 75, { leading: 1.05 }),
  text([
    'Two can play. Use dry beans or coins, and the board at the top of this page. This is how a French scholar saw it played in Addis Ababa in about 1910.',
    '1. Each of you takes one row. Put four beans in every hole. The smallest player goes second. We let a computer play this 20,000 times, moving at random, and the second player won almost twice as often.',
    '2. Take all the beans out of one of your holes. Going to your right, drop one in each hole, then come back along the other row, and round again. Leave out no hole, not even the one you emptied.',
    '3. Did your last bean fall in a hole that had beans in it? Pick up all of them and go on. (But look at rule 5 first.)',
    '4. Did it fall in an empty hole? Your turn is over.',
    '5. Did it fall in the other player’s row, and make four? Shout “Wegg!” That means “stab”. The hole is yours for good. Mark it. Your turn is over.',
    '6. Beans still go into a marked hole, but nobody takes them out. If your last bean falls in one, your turn is over.',
    '7. When nobody can move, count the beans in your marked holes. Most beans wins.',
    'We left out one of the scholar’s rules, and the shout is ours. So are these two. If you cannot move, miss a turn. If one turn goes ten times round the board, drop what is in your hand and stop.',
  ], 10, 222, 200, 178, 2, { size: 16.2, leading: 1.37, gutter: 9, gap: .45, indent: false, hyphens: false }),
  pic('e15-small', 10, 408, 96, 36),
  ...N.flatMap((r, j) => r.map((n, i) => note(String(n), 10 + 10.5 + 15 * i - 7, 408 + 10 + 16 * j - 3.9, 14, 10, { size: 15, weight: 700, color: CREAM, align: 'center' }))),
  set('The ten-minute one', 114, 404, 96, 10, 21, { leading: 1 }),
  text(['Each number is a hole with that many beans. The bottom row is yours, and it is your turn. One of your six holes ends in “Wegg!” The other five do not. Which is it?'], 114, 414.5, 96, 40, 1, { size: 13.6, leading: 1.32, indent: false, hyphens: false }),
  note('Answers: page 16. Beans are small, and not to be eaten raw: keep them from children under three.', 10, 455, 200, 8, { size: 11 }),
  flood(220, 222, 102, 243, INK),
  set(['Five riddles from', 'a book by two', 'freed slaves'], 228, 228, 90, 40, 30, { color: CREAM, leading: 1.1 }),
  text([
    'In 1886 a warship stopped a boat that was taking a girl to Arabia as a slave. She was set free, and called Aster Ganno. In 1894 she and Onesimos Nesib, who had been a slave too, printed a book of songs and riddles in Oromo, their own language. These five are in it.',
    'Call “Hibo, hibo!” Whoever dares must answer “Hip!”',
  ], 228, 271, 87, 66, 1, { size: 13.4, leading: 1.34, color: CREAM, hyphens: false }),
  text([
    '1. By day it is lower than you are. By night it is higher.',
    '2. It lies over the dead and under the living.',
    '3. Dead above, dead below, and alive in between.',
    '4. It went into everything and seized it. It went into the water, and could not.',
    '5. Run as fast as you like, you will not catch it. Here, take it!',
  ], 228, 340, 87, 120, 1, { size: 17, leading: 1.3, color: CREAM, gap: .6, indent: false, hyphens: false }),
];
