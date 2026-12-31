import { fol, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Thomas Gage, The English-American his Travail by Sea and Land, London 1648, ch. XV-XVI, pp. 102-110 (Gutenberg 54425), read. The bishop's death in office and his grave in the Dominicans' church: Gil Gonzalez Davila, Teatro eclesiastico, I, Madrid 1649, p. 200. Notes: research_notes/new-look/A, story 3.
// Not to say: murdered by chocolate; a firm year (Davila prints 1625, Gage was there in 1626); Gage saw the brawl or the cup; the recipe is his own (Colmenero's, a Spanish book).
// The recipe: half of the printed one, amounts for today ours, NOT COOKED: the page says so. Shadows: our calculation (NOAA formula), clock time UTC-6, good to a day; second passage July-August.
const T = { size: 14, leading: 1.31, gap: 0 }, K = { size: 12.8, leading: 1.29, gap: 0, indent: false, hyphens: false };
const DAYS = [['30 April', 'Tapachula', '12.06'], ['6 May', 'San Cristóbal', '12.07'], ['7 May', 'Acapulco', '12.36'], ['8 May', 'Oaxaca', '12.23'], ['15 May', 'Tepoztlán', '12.33'], ['17 May', 'Mexico City', '12.33'], ['25 May', 'Mérida', '11.55']];
export default [
  fol('Contains nuts, and one bishop'),
  pic('m14-cup', 10, 18, 312, 296),
  set(['The bishop', 'banned chocolate', 'in church. Then', 'he died, and', 'they blamed', 'a cup.'], 40, 77, 252, 180, 79, { color: WHITE, align: 'center', leading: 1.02 }),
  text(['About 1626, in the mountain city that is now San Cristóbal de las Casas. In the middle of Mass the maids come in, one after another, with hot chocolate. Their ladies have weak stomachs, they say, and cannot pray so long without a cup.',
    'Bishop Bernardino de Salazar asked them to stop. Then a paper went up on the doors: whoever ate or drank during the service was shut out of the Church. One day his priests tried to pull the cups from the maids’ hands, and swords were drawn. The ladies went to Mass elsewhere. When he forbade that too, they stayed at home.',
    'Then the bishop fell ill. The doctors said it was poison. He forgave whoever had done it, and died. People whispered that a lady had sent him a cup by one of his own pages. The lady was questioned, and we hear no more. A proverb went round: “Beware of the chocolate of Chiapas.”',
    'All this comes from one man, Thomas Gage, an English friar who later turned against his Church. The bishop’s grave is real. The poison we have only from him.',
    'The same lady sent Gage a plantain, wrapped in jasmine and roses, with a heart cut in its skin. He cut his answer beside it and sent it back: “Fruit so cold, takes no hold.”'], 10, 319, 312, 72, 3, T),
  rule(10, 394, 206, { thickness: .8 }), rule(224, 394, 98, { thickness: .8 }),
  set(['The bishop’s cup, for four'], 10, 397, 206, 12, 25, {}),
  text(['45 g chocolate, 100% cocoa', '50 g sugar (his book says 110)', '6 almonds and 6 hazelnuts', '1 mild dried red chile, no seeds', '1½ teaspoons ground cinnamon', '½ teaspoon ground aniseed', 'the seeds of 1 vanilla pod', '½ teaspoon achiote, for the red', '600 ml water'], 10, 409.4, 74, 54, 1, K),
  text(['Toast the nuts, the chile and the spices for a minute in a dry pan. Do not let them burn. Grind them to a powder and sieve it. Melt the chocolate in half the water, very hot but not boiling. Whisk in the powder and the sugar, and go on until it foams. Add the rest of the water, hot, and whisk again. It stays a little grainy.', 'From Gage’s book, after a Spanish one: his amounts halved, and the sugar cut again. We have not cooked it.'], 90, 409.4, 126, 54, 1, { ...K, gap: .35, hyphens: true }),
  note('APRIL AND MAY 2027', 224, 397, 60, 6, { color: RED, size: 10 }),
  set(['The day with no shadow'], 224, 402, 98, 10, 21.5, {}),
  text(['The king on page 9 asked for it. Stand a bottle in the sun, and at this minute its shadow will be gone.'], 224, 411.6, 98, 18, 1, K),
  ...DAYS.flatMap(([a, b, c], i) => { const y = 430 + i * 4.8, k = { ...K, size: 12.6, leading: 1.1 }; return [text([a], 224, y, 24, 6, 1, { ...k, color: RED }), text([b], 249, y, 50, 6, 1, k), text([c], 306, y, 16, 6, 1, k)]; }),
];
