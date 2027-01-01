import { fol, flood, set, text, note, pic, rule, INK, RED, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
// Jacopo da Pontormo's notebook (Florence, Biblioteca Nazionale Centrale, Magl. VIII 1490), printed letter for letter in F. M. Clapp, Jacopo Carucci da Pontormo, New Haven 1916, pp. 295-307. Every line on this page was compared with the printed page; English ours. Weekdays and Palm Sundays agree with the old calendar.
// Ladder: Vasari 1568, through Clapp. Choir: begun about 1546, Bronzino finished it, uncovered 23 July 1558, destroyed in 1742 (Clapp after Moreni; Manni says 1738).
// Recipe: B. Scappi, Opera, Venice 1570, III, ch. 278, f. 161 (page seen: "Piglinosi sei uova"). Nobody has cooked it for us; it is printed as a document.
// Not to say: mad, hermit; "his last entry"; that they quarrelled for good; "pesce d'uovo" is a real fish. The diary does not say in so many words that he kept the door shut.
// June: weekdays, solstice and Rome's sunset are our own sums (notes, part 5). Florence, 24 June: Il Post, 12 June 2017; the calf of 17 February 1530: Varchi, in Treccani, Antichi giochi italiani. Nola: Treccani, Nola; Il Post, 13 September 2025.
// The plates are ours (art/n14_plates.py): eight suppers that the diary names, the fifty figs counted. Plates and food of 1555 may have looked otherwise.
const T = { size: 16, leading: 1.31, hyphens: false, gap: 0 };
const PL = [[2, 0, 'Friday 5 April 1555', '“A pound of bread, asparagus and eggs. And it was a beautiful day.”'], [3, 0, 'Sunday 7 April', 'At midday, at Bronzino’s: “certain marvellous pancakes.”'],
  [2, 1, 'Tuesday 7 May', '“The heart of a lamb”, with dried meat and bread.'], [3, 1, 'Saturday 11 May', '“Ricotta, eggs and artichokes … I ate too much, above all of the ricotta.”'],
  [0, 2, 'Sunday 12 May', '“In the evening I did not eat. And that was my good luck.”'], [1, 2, 'Sunday 14 July', '“A bunch of grapes, and nothing else.”'], [2, 2, 'Saturday 26 October', '“A good cabbage cooked by my own hand.”'], [3, 2, 'Saturday 30 November', '“I had supper with Piero, and he gave me fifty dried figs.”']];
const D = [
  ['5 April 1555', 'I began those backs an hour before daylight.'],
  ['7 May', 'I began that arm of that figure. Tasso died [a woodcarver].'],
  ['10 July', 'My Battista went out in the evening, and he knew that I felt ill, and he did not come back; so that I shall have to remember it always.'],
  ['14 July', 'The boy said: I shall be back in good time. And he did not come back.'],
  ['16 November', 'The day before was a most beautiful day, without clouds and without cold.'],
  ['10 February 1556', 'I ate a little beef that Battista bought me. The dogs would not have eaten it.'],
  ['20 February', 'I did that head that is shouting.'],
  ['22 March', 'Bronzino wanted me to dinner. Growing upset, he said to me: “It seems that you would be coming to the house of an enemy.” And he let me go.'],
  ['29 March', 'Palm Sunday. I dined with Bronzino.'],
];
import { lines } from './read-widths.mjs';
const X = 133, DW = 37, W = 189, L = T.size * .3528 * T.leading; let y = 244;
const diary = D.flatMap(([d, t]) => { const n = lines(t, W - DW, T.size), o = [note(d, X, y + .9, DW - 2, 7, { size: 11.4, color: RED }), text([t], X + DW, y, W - DW, n * L + 2, 1, { ...T, indent: false })]; y += n * L + 1.7; return o; });
console.log('diary ends', y.toFixed(1));
export default [
  fol('What he had for supper'),
  pic('n14-plates', 10, 18, 312, 220),
  set(['Nobody was', 'allowed to see', 'his painting.', 'But we know', 'what he had', 'for supper.'], 18, 21, 148, 142, 62, { color: CREAM, leading: 1.06 }),
  ...PL.flatMap(([c, r, d, t]) => [note([d], 10 + c * 78 + 3, 18 + r * 73 + 56.4, 72, 6.5, { size: 10.6, color: CREAM, weight: 700, align: 'center' }), text([t], 10 + c * 78 + 3, 18 + r * 73 + 62.1, 72, 12, 1, { size: 12.2, leading: 1.2, gap: 0, indent: false, hyphens: false, color: CREAM, align: 'center' })]),
  text(['On a Sunday in March 1556 somebody was knocking at Jacopo da Pontormo’s door in Florence. It was Agnolo Bronzino, once his pupil and now the famous one. Later in the day it was Daniello. “I do not know what they wanted,” Pontormo wrote.',
    'For ten years he had been painting the walls of a church, behind boards, and let nobody look. At home he slept at the top of a wooden ladder, and when he was in, he pulled it up after him. In his notebook he put down his bread, his stomach, his assistant Battista, and which arm or head he had painted that day.',
    'Within a year he was dead. It was Bronzino who finished his walls. About 1740 they were destroyed. What is left is drawings, and the notebook.',
    'So we know that on the day he began those backs there was asparagus.'], 10, 243.5, 114, 148, 1, T),
  ...diary,
  flood(10, 393, 312, 72, CREAM),
  set(['June 2027'], 16, 397, 90, 13, 29, {}),
  ...[['2, Wed', 'Republic Day. In June 1946 Italy voted on whether to keep its king. He lost.'],
    ['21, Mon', 'The longest day. In Rome the sun is up for 15 hours and 14 minutes.'],
    ['24, Thu', 'St John’s Day, and by tradition the final of Florence’s old football. In 1530, with an enemy army round the walls, they played it for a calf.'],
    ['27, Sun', 'By tradition, at Nola, near Naples, eight “lilies”, towers of wood and papier-mâché, are carried through the town on people’s shoulders.']]
    .reduce((a, [d, t]) => { const n = lines(t, 172, 13.2), h = n * 13.2 * .3528 * 1.27; a.o.push(text([d], 16, a.y, 22, 7, 1, { ...T, size: 13.2, leading: 1.27, indent: false, color: RED, weight: 700 }), text([t], 38, a.y, 174, h + 2, 1, { ...T, size: 13.2, leading: 1.27, indent: false })); a.y += h + 1.1; return a; }, { o: [], y: 411 }).o,
  flood(219, 399, .35, 60, INK),
  set(['An omelette of 1570'], 225, 397, 94, 13, 25, {}),
  text(['Pontormo’s word for an omelette was “a fish of eggs”. This is how Bartolomeo Scappi, a pope’s cook, made one:', '“Take six eggs and beat them with a little salt and three ounces of clear water, and pass them through the cloth, and make an omelette with butter in the usual way, and serve it with sugar, cinnamon and the juice of bitter oranges.”'], 225, 410, 92, 54, 1, { ...T, size: 13, leading: 1.27, indent: false }),
];
