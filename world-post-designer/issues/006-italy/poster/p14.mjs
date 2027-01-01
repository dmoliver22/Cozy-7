import { fol, flood, set, text, note, pic, rule, INK, RED, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
// Jacopo da Pontormo's notebook (Florence, Biblioteca Nazionale Centrale, Magl. VIII 1490), printed letter for letter in F. M. Clapp, Jacopo Carucci da Pontormo, New Haven 1916, pp. 295-307. Every line on this page was compared with the printed page; English ours. Weekdays and Palm Sundays agree with the old calendar.
// Ladder: Vasari 1568, through Clapp. Choir: begun about 1546, Bronzino finished it, uncovered 23 July 1558, destroyed in 1742 (Clapp after Moreni; Manni says 1738).
// Recipe: B. Scappi, Opera, Venice 1570, III, ch. 278, f. 161 (page seen: "Piglinosi sei uova"). Nobody has cooked it for us; it is printed as a document.
// Not to say: mad, hermit; "his last entry"; that they quarrelled for good; "pesce d'uovo" is a real fish. The diary does not say in so many words that he kept the door shut.
// June: weekdays, solstice and Rome's sunset are our own sums (notes, part 5). Calcio storico and Nola: en.wikipedia, read.
const T = { size: 14.6, leading: 1.31, hyphens: false, gap: 0 };
const D = [
  ['5 April 1555', 'I began those backs an hour before daylight. Supper: a pound of bread, asparagus and eggs. And it was a beautiful day.'],
  ['7 April', 'Dined at Bronzino’s: certain marvellous pancakes.'],
  ['11 May', 'Supper with Piero. I ate too much, above all of the ricotta.'],
  ['10 July', 'My Battista went out in the evening, and he knew that I felt ill, and he did not come back; so that I shall have to remember it always.'],
  ['14 July', 'The boy said: I shall be back in good time. And he did not come back. I had a bunch of grapes for supper, and nothing else.'],
  ['6 October', 'I had all sorts of rubbish for supper, and enjoyed it, and was left with the toothache.'],
  ['26 October', 'Supper, a good cabbage cooked by my own hand.'],
  ['16 November', 'The day before was a most beautiful day, without clouds and without cold.'],
  ['10 February 1556', 'I ate a little beef that Battista bought me. The dogs would not have eaten it.'],
  ['20 February', 'I did that head that is shouting.'],
  ['15 March', 'Sunday there was knocking, by Bronzino, and later in the day by Daniello. I do not know what they wanted.'],
  ['22 March', 'Bronzino wanted me to dinner. Growing upset, he said to me: “It seems that you would be coming to the house of an enemy.” And he let me go.'],
];
import { lines } from './read-widths.mjs';
const X = 170, DW = 28, W = 152, L = T.size * .3528 * T.leading; let y = 203;
const diary = D.flatMap(([d, t]) => { const n = lines(t, W - DW, T.size), o = [note(d, X, y + .9, DW - 2, 12, { size: 10.6, color: RED }), text([t], X + DW, y, W - DW, n * L + 2, 1, { ...T, indent: false })]; y += n * L + 1.9; return o; });
console.log('diary ends', y.toFixed(1));
export default [
  fol('What he had for supper'),
  pic('n14-supper', 10, 18, 312, 172),
  note('Supper on Monday 22 October 1554, about life size: “a fish of eggs, 8 ounces of bread, a walnut, a dried fig and two little baked apples”. A fish of eggs was an omelette.', 10, 191.5, 312, 6, { size: 11 }),
  set(['Nobody was allowed to', 'see his painting. But', 'we know what he had', 'for supper.'], 10, 200, 158, 70, 43, { leading: 1.05 }),
  text(['Florence, 15 March 1556. Somebody knocks at the house of an old painter. His bed is at the top of a wooden ladder. It seems that he kept quiet. In his notebook he wrote that there had been knocking.',
    'For ten years Jacopo da Pontormo had been painting the walls of a church, behind boards, and let nobody look. At home he kept a notebook: his bread, his stomach, and which arm or head he had painted that day. He had an assistant, Battista. And he had a friend, Agnolo Bronzino, once his pupil and now the famous one, who often gave him dinner on Sundays.',
    'The next Sunday Bronzino asked him to dinner, and was hurt. The Sunday after that was Palm Sunday. “I dined with Bronzino,” says the notebook.',
    'Within a year Pontormo was dead. It was Bronzino who finished his walls. About 1740 they were destroyed. What is left is drawings, and a notebook. So we know that on the day he began those backs there was asparagus, and that it was a beautiful day.'], 10, 270, 152, 124, 2, T),
  ...diary,
  flood(10, 398, 312, 67, CREAM),
  set(['June 2027'], 16, 401, 90, 13, 29, {}),
  ...[['2, Wed', 'Republic Day. In June 1946 Italy voted on whether to keep its king. He lost.'],
    ['21, Mon', 'The longest day. In Rome the sun is up for 15 hours and 14 minutes.'],
    ['24, Thu', 'St John, a holiday in Florence, Genoa and Turin. By tradition Florence plays its old football for a white calf. Once it was slaughtered, now it is a symbol.'],
    ['27, Sun', 'By tradition, at Nola, near Naples, eight “lilies”, towers of wood and papier-mâché, are carried through the town on people’s shoulders.']]
    .reduce((a, [d, t]) => { const n = lines(t, 172, 13.2), h = n * 13.2 * .3528 * 1.27; a.o.push(text([d], 16, a.y, 22, 7, 1, { ...T, size: 13.2, leading: 1.27, indent: false, color: RED, weight: 700 }), text([t], 38, a.y, 174, h + 2, 1, { ...T, size: 13.2, leading: 1.27, indent: false })); a.y += h + 1.1; return a; }, { o: [], y: 414 }).o,
  flood(219, 404, .35, 55, INK),
  set(['An omelette of 1570'], 225, 401, 94, 13, 25, {}),
  text(['“Take six eggs and beat them with a little salt and three ounces of clear water, and pass them through the cloth, and make an omelette with butter in the usual way, and serve it with sugar, cinnamon and the juice of bitter oranges.”', 'Bartolomeo Scappi, the cook of a pope. We have not tried it.'], 225, 414, 92, 50, 1, { ...T, size: 13.2, leading: 1.27, indent: false }),
];
