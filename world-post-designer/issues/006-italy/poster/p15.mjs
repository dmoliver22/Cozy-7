import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Riddles: G. F. Straparola, Le piacevoli notti, Venice 1550, as put into English verse by W. G. Waters, The Nights of Straparola, London 1894, I (read): pigeons, night 1, Arianna; blacksmith, night 1, Cateruzza; linen, night 2, Lionora. Each answer stands in the book.
// The board and the finger puzzle are our own. Puzzle run by script over every possibility, with the two totals and the own-hand rule only: one answer (Renzo 3, 4, 5; Lucia 1, 5, 3). Renzo and Lucia are the lovers in Manzoni's The Betrothed, where two men play morra in an inn (ch. 7).
const T = { size: 14.6, leading: 1.31, gap: 0, hyphens: false }, V = { ...T, size: 14.2, indent: false }, BY = 272;
const CELL = ['VERONA', '', '', '', '', '', '', ''], N = [6, 6, 4, 4, 7, 7, 10, 8];
export default [
  fol('Ask somebody. Do not help.'),
  set(['Three friends had', 'three pigeons.', 'Each ate his pigeon.', 'Two pigeons', 'were left.'], 10, 18.5, 196, 105, 55.5, { leading: 1.06 }),
  text(['How? The riddle is from Venice, and was printed in 1550. In Straparola’s book ten young ladies and some gentlemen spend the last nights of carnival in a palace on the island of Murano, telling stories. Every story has to end with a riddle. Here are two more.'], 10, 126, 192, 29, 2, T),
  set(['Three half loaves for four to share.', 'Yet each ate one. How?'], 10, 153.9, 97, 18, 19, { leading: 1.16 }),
  text(['A sturdy blacksmith and his wife,', 'Who lived a simple honest life,', 'Sat down to dine; and for their fare', 'A loaf and a half of bread was there.', 'But ere they finished came the priest,', 'And with his sister joined the feast.', 'The loaf in twain the blacksmith cleft,', 'So three half loaves for the four were left.', 'Each ate a half, each was content.', 'Now say what paradox is meant.'], 10, 171.5, 97, 69, 1, V),
  set(['Its child', 'was a book'], 110, 153.5, 94, 18, 21, { leading: 1.12 }),
  text(['I am fine and pure and bright,', 'At my best am snowy white.', 'Maid and matron scourge and flout me,', 'Yet they cannot do without me,', 'For I serve both young and old,', 'Shield their bodies from the cold.', 'A parent mighty mothered me,', 'Mother of all mothers she.', 'And, my time of service past,', 'I’m torn and beaten at the last.'], 110, 171.5, 94, 69, 1, V),
  flood(212, 18, 110, 236, RED),
  set(['Show your fingers.', 'Shout a number.', 'Be right.'], 218, 21.5, 100, 39, 32, { color: WHITE, leading: 1.06 }),
  text(['Morra needs no cards and no board. Two people each throw out one hand, with one to five fingers. At the same moment both shout a number: their guess at all the fingers on the two hands. Right guess, one point. Both right or both wrong: no point, go on, louder.',
    'Renzo and Lucia play three rounds. They play well: nobody shouts a number that their own hand makes impossible. With one finger out, you never shout seven. With five out, you never shout five.'], 218, 61, 99, 92, 1, { ...T, size: 15.2, color: WHITE }),
  ...[['1', 'Seven!', 'Six!', 'Nobody'], ['2', 'Five!', 'Nine!', 'Lucia'], ['3', 'Eight!', 'Seven!', 'Renzo']].flatMap((r, i) => { const y = 161.5 + i * 12.5; return [rule(218, y - 1.6, 98, { thickness: .4, color: WHITE }), ...r.map((t, j) => set([t], [218, 230, 259, 288][j], y, [10, 28, 28, 29][j], 10, 21, { color: WHITE }))]; }),
  ...['Renzo shouts', 'Lucia shouts', 'Who wins'].map((t, j) => note(t, [230, 259, 288][j], 154, 29, 6, { size: 10.2, color: WHITE })),
  rule(218, 197.4, 98, { thickness: .4, color: WHITE }),
  text(['In the three rounds together Renzo showed twelve fingers, and Lucia nine.', 'What did each hand show?'], 218, 200, 99, 30, 1, { ...T, size: 15.2, color: WHITE }),
  text(['They are named after the lovers in Manzoni’s novel “The Betrothed”. In it two men play morra at an inn.'], 218, 234, 98, 19, 1, { ...T, size: 12.6, color: WHITE, indent: false }),
  set(['Say what you see, out loud. It is a name.'], 10, 241, 200, 13, 27, {}),
  note('Seven Italian towns, in Italian, and a painter. Number 1 is VER on A: VERONA. The figure is how many letters to find. Five of the eight are in this paper.', 10, 256, 312, 8, { size: 12 }),
  pic('n15-board', 10, BY - 7, 312, 164), pic('n15-letters', 10, BY - 7, 312, 164),
  ...N.flatMap((n, i) => { const x = 10 + (i % 4) * 78, y = BY - 7 + Math.floor(i / 4) * 82; return [note(String(i + 1), x + 2.6, y + 2.2, 8, 7, { size: 13, color: (i % 4 + Math.floor(i / 4)) % 2 ? RED : WHITE })]; }),
  ...N.flatMap((n, i) => { const x = 10 + (i % 4) * 78, y = 429.6 + Math.floor(i / 4) * 8; return [note(String(i + 1), x, y + 1.6, 6, 6, { size: 11, color: RED }), ...(i ? [rule(x + 6, y + 6.4, 56, { thickness: .35 })] : [set(['VERONA'], x + 6, y + .7, 50, 8, 17, {})]), note(`(${n})`, x + 63.5, y + 1.6, 12, 6, { size: 11 })]; }),
  note(['ANSWERS. Pigeons: one of the three friends was called Each. Blacksmith: they are three people, because his wife is the priest’s sister. Child: linen. It comes from the earth, and when it was old it was torn up and beaten to make paper. In those days paper was its child; yours comes from trees. Morra: Renzo 3, 4, 5; Lucia 1, 5, 3. Board: 2 TORINO (Turin), 3 PISA, 4 BARI, 5 CASERTA, 6 SALERNO, 7 CARLOFORTE (on our map), 8 PONTORMO (page 14).'], 10, 446.5, 312, 18.3, { size: 11, leading: 1.3, rotate: 180 }),
];
