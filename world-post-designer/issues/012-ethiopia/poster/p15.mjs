import { fol, flood, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: Marcel Cohen, "Jeux abyssins", Journal asiatique, Nov.-Dec. 1911, pp. 491-495 (the game he calls wegg, the most usual one); the riddles: the Oromo reader of 1894 by Onesimos Nesib and Aster Ganno, in Enrico Cerulli, Folk-Literature of the Galla, 1922, pp. 15-16, 39-41, 198-199 (our own wording). Notes: research_notes/P 1b and C 3.
// Tested: 20,000 games at random by machine, first wins 34, second 64, draw 3 in a hundred. The puzzle: turn three of a real game (opening 6, reply 3); of the six holes only the fifth ends in a stab (4 pick-ups, 31 beans). Script: scratchpad work2/geb.py.
// The drawn move: empty the third hole of a fresh board: 5, 5, 5 and, round the corner, 5 in the hole at the top right; the last bean made five, so those five are picked up.
// Not to say: that she wrote the riddles; that gebeta began in Ethiopia; the age of the game.
const N = [[1, 0, 4, 2, 1, 10], [9, 3, 2, 9, 2, 5]], A = [[4, 4, 4, 4, 4, 4], [4, 4, 4, 4, 4, 4]], B = [[4, 4, 4, 4, 4, 5], [4, 4, 0, 5, 5, 5]];
const nums = (M, x, y) => M.flatMap((r, j) => r.map((n, i) => note(String(n), x + 10.5 + 15 * i - 7, y + 10 + 16 * j - 3.9, 14, 10, { size: 15, weight: 700, color: M === B && j === 1 && i === 2 ? RED : CREAM, align: 'center' })));
export default [
  fol('Games. Clear the table, and lay the paper flat'),
  pic('e15-board', 10, 18, 312, 110),
  pic('e15-beans', 260, 132, 62, 43.7),
  set(['A board, 48 beans, and', 'the right to shout “Stab!”'], 10, 129, 256, 54, 70, { leading: 1.03 }),
  text([
    'Two can play. The game is called gebeta. Use dry beans or coins, and the board at the top of this page. A French scholar saw it played like this in Addis Ababa in about 1910.',
    '1. Each of you takes one row. Put four beans in every hole. The smallest player goes second.',
    '2. Take all the beans out of one of your holes. Going to your right, drop one in each hole, then come back along the other row, and round again. Leave out no hole, not even the one you emptied.',
    '3. Did your last bean make four in a hole of the other player’s row? Shout “Wegg!” That means “stab”. The hole is yours for good: mark it. Your turn ends.',
  ], 10, 186, 95.5, 150, 1, { size: 15.4, leading: 1.35, gap: .4, indent: false, hyphens: false }),
  text([
    '4. Did it fall in any other unmarked hole with beans in it? Pick them all up and go on.',
    '5. Did it fall in an empty hole? Your turn is over.',
    '6. Beans still go into a marked hole, but nobody takes them out. If your last bean falls in one, your turn is over.',
    '7. If you cannot move, miss a turn. If one turn goes ten times round the board, stop, and put the beans in your hand into the next hole.',
    '8. When nobody can move, count the beans in your marked holes. Most beans wins.',
    'Why should the smallest go second? We let a computer play this 20,000 times, moving at random. The second player won almost twice as often.',
  ], 114.5, 186, 95.5, 158, 1, { size: 15.4, leading: 1.35, gap: .4, indent: false, hyphens: false }),
  pic('e15-move', 10, 343, 200, 40),
  ...nums(A, 10, 347), ...nums(B, 114, 347),
  note('One move. Empty the red hole, and drop a bean in each of the next four. The last one makes five, so pick those five up and go on.', 10, 385, 200, 13, { size: 12, weight: 700 }),
  pic('e15-small', 10, 412, 96, 36), ...nums(N, 10, 412),
  set('The ten-minute one', 114, 409, 96, 10, 21, { leading: 1 }),
  text(['Each number is a hole with that many beans. The bottom row is yours, and it is your turn. One of your six holes ends in “Wegg!” The other five do not. Which is it? Lay it out with real beans. You will have to pick up four times.'], 114, 419, 96, 40, 1, { size: 13, leading: 1.3, indent: false, hyphens: false }),
  note('Beans are small, and not to be eaten raw: keep them from children under three.', 10, 452, 200, 7, { size: 11 }),
  flood(220, 184, 102, 281, INK),
  set(['Five riddles from', 'a book by two', 'freed slaves'], 228, 189, 90, 40, 30, { color: CREAM, leading: 1.1 }),
  text([
    'The book was printed in 1894, in Oromo. One of the two was Aster Ganno, and her story is on page 3.',
    'Call “Hibo, hibo!” Whoever dares must answer “Hip!”',
  ], 228, 230, 87, 32, 1, { size: 13, leading: 1.32, color: CREAM, hyphens: false }),
  text([
    '1. By day it is lower than you are. By night it is higher.',
    '2. It lies over the dead and under the living.',
    '3. Dead above, dead below, and alive in between.',
    '4. It went into everything and seized it. It went into the water, and could not.',
    '5. Run as fast as you like, you will not catch it. Here, take it!',
  ], 228, 265, 87, 104, 1, { size: 16, leading: 1.28, color: CREAM, gap: .45, indent: false, hyphens: false }),
  rule(228, 371, 86, { thickness: .5, color: RED }),
  set('Read it all? Prove it', 228, 375, 90, 12, 24, { color: CREAM, leading: 1.05 }),
  text([
    '1. Who guarded five hundred jars of honey?',
    '2. Who taught a boy not to give up?',
    '3. How many mirrors shone on the queen’s church?',
    '4. Where did baby Freedom’s mother hide letters?',
    '5. How can you tell a thief at the table?',
  ], 228, 387, 87, 66, 1, { size: 13.6, leading: 1.28, color: CREAM, gap: .35, indent: false, hyphens: false }),
  note('The answers are on page 16.', 228, 455, 87, 7, { size: 11.5, weight: 700, color: CREAM }),
];
