import { fol, flood, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Thomas Gage, The English-American his Travail by Sea and Land, London 1648, ch. XV-XVI, pp. 102-110 (Gutenberg 54425), read. The bishop's death in office and his grave in the Dominicans' church: Gil Gonzalez Davila, Teatro eclesiastico, I, Madrid 1649, p. 200. Notes: research_notes/new-look/A, story 3.
// Not to say: murdered by chocolate; a firm year (Davila prints 1625, Gage was there in 1626); Gage saw the brawl or the cup; the recipe is his own (Colmenero's, a Spanish book).
// The recipe is quoted as a document (pp. 107-109; cuts marked: orejuelas, mecasuchil or vanilla, roses of Alexandria), with no amounts of ours: nothing untested goes into a reader's hands. Shadows: our calculation (NOAA formula), clock time UTC-6, good to a day; second passage July-August.
const T = { size: 14.2, leading: 1.3, gap: 0 };
const DAYS = [['30 April', 'Tapachula', '12.06'], ['6 May', 'San Cristóbal', '12.07'], ['7 May', 'Acapulco', '12.36'], ['8 May', 'Oaxaca', '12.23'], ['15 May', 'Tepoztlán', '12.33'], ['17 May', 'Mexico City', '12.33'], ['25 May', 'Mérida', '11.55']];
export default [
  fol('Contains nuts, and one bishop'),
  pic('m14-cup', 10, 18, 312, 296),
  set(['The bishop', 'banned chocolate', 'in church. Then', 'he died, and', 'they blamed', 'a cup.'], 40, 77, 252, 180, 79, { color: WHITE, align: 'center', leading: 1.02 }),
  text(['About 1626, in what is now San Cristóbal de las Casas. In the middle of Mass the maids come in with hot chocolate. Their ladies have weak stomachs, they say, and cannot pray so long without a cup.',
    'Bishop Bernardino de Salazar asked them to stop. Then a paper on the doors shut out of the Church whoever ate or drank during the service. One day his priests tried to pull the cups from the maids’ hands, and swords were drawn.',
    'Then the bishop fell ill. The doctors said it was poison. He asked God to forgive whoever had done it, and died. People whispered that a lady had sent him a cup by one of his own page-boys. She said, in the hearing of an English friar, that few grieved for him, and that he had been such an enemy to chocolate in church that what he drank at home had not agreed with him. A proverb went round: “Beware of the chocolate of Chiapas.”',
    'The friar was Thomas Gage, who taught her son Latin, and later turned against his Church. The poison we have only from him.',
    'She often sent him chocolate, and one day a plantain, wrapped in jasmine and roses, with a heart cut in its skin. He cut his answer beside it and sent it back: “Fruit so cold, takes no hold.”'], 10, 319, 204, 99, 2, T),
  rule(10, 419, 204, { thickness: .8 }),
  set(['The recipe in his book, 1648'], 10, 421.5, 204, 12, 25, {}),
  text(['“To every hundred Cacao’s, two cods of Chile, called long red Pepper, one handfull of Anniseed . . . beat to powder, two drams of Cinnamon, of Almonds and Hasel-nuts, of each one dozen; of white Sugar halfe a pound, of Achiotte, enough to give it the colour.”',
    'A cod is a pod. Achiote dyes it red. Grind it in very hot water till it has “risen to a scum”, he says, “and so drinke it by sups”.'], 10, 434, 204, 31, 2, { ...T, size: 13.2, leading: 1.28, hyphens: false }),
  flood(221.5, 319, .28, 145, INK),
  note('APRIL AND MAY 2027', 229, 319, 93, 6, { color: RED, size: 10.6 }),
  set(['The day with', 'no shadow'], 229, 323.5, 93, 30, 36, { leading: 1.07 }),
  text(['Between the tropics, twice a year, the sun stands straight overhead. It never does in London or New York.', 'Stand a bottle in the sun on this day, at this minute by the local clock, and its shadow is gone. The king on page 9 had asked his towns to look for it.'], 229, 354, 93, 57, 1, { size: 15.4, leading: 1.33, gap: .3, indent: false, hyphens: false }),
  ...DAYS.flatMap(([a, b, c], i) => { const y = 412 + i * 7.5, k = { size: 15.4, leading: 1.1, gap: 0, indent: false, hyphens: false }; return [text([a], 229, y, 27, 7, 1, { ...k, color: RED }), text([b], 257, y, 48, 7, 1, k), text([c], 306.5, y, 15.4, 7, 1, k)]; }),
];
