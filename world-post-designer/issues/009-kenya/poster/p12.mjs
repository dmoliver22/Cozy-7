// Sources: research_notes/V5, Q3 and Q4. The rice is the town's own story (Owen, Narrative of Voyages, 1833, i, pp. 249-52; Guillain, 1856): always "says the chronicle". The rising, the hunger and the
// surrender in October: Boxer and Azevedo, Fort Jesus and the Portuguese in Mombasa (1960), pp. 77-81. The feast is not named; the fort was not stormed. 1698: Boxer, pp. 59-73.
import { deck, fol, flood, head, set, text, note, pic, rule, RED, CREAM } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Three minutes. Two ways to lose a fort.'),
  head(['First they took the rice.', '[red]Then they took the fort.[/]'], 10, 17, 312, 72, { leading: .98 }),
  deck('How the people of Mombasa beat a garrison in 1729, as the town’s own chronicle tells it', 11, 87, 311, 11, 20.5),
  flood(10, 100, 230, 246),
  pic('n12-rice', 10, 100, 230, 246),
  set('“Every one who had received any paddy to beat out kept the rice.”', 80, 158, 84, 88, 33, { color: CREAM, leading: 1.09 }),
  note('Rice at actual size, laid out on the plan of the fort by The World Post', 14, 339, 150, 5, { color: CREAM }),
  text([
    'Some people of Mombasa went up to the fort with a friendly warning. An army was coming from Oman, in Arabia, they said. Would it not be wise to have all the rice ready? The garrison’s store was still in the husk. Share it out among us, they said, and we will pound it for you.',
    'The Portuguese shared it out.',
    'They had got the fort back only the year before, after thirty years, and the town already wished that they had not. Its chronicle lists the wrongs. The soldiers made the leading people wait on them. They threw stones at people at prayer. They turned men out of their houses and kept the wives.',
    'The rice did not come back.',
    'Then came a Portuguese feast day, and most of the garrison went out to it. The town rose and killed them. Nobody stormed the walls after that. There was no need. The men inside were short of food, and in October they gave up.',
    'The people “seized the keys”, and every tribe put a man of its own inside, “that nothing of what was in it should be lost”.',
    'Portuguese papers tell of the rising, the hunger and the surrender. They do not mention the rice.',
  ], 248, 98.5, 74, 250, 1, { size: 14.6, leading: 1.31 }),
  rule(10, 351, 312, { thickness: 1 }),
  pic('n12-map', 10, 356, 150, 98.4),
  note('Mombasa in 1635, with the fort and its four corners. Drawn for the King of Portugal by Pedro Barreto de Resende. Public Library of Évora.', 10, 456, 150, 9),
  set(['“If they are coming tomorrow,', 'they may as well come today.”'], 168, 354, 154, 28, 33.5, { leading: 1.04 }),
  text([
    'They had lost it once before, to hunger. In 1696 an army from Oman sat down outside the walls. At one time there was no Portuguese left to command inside them. A Swahili prince, Dau of Faza, held the fort with sixteen other Swahili, four other Africans, a few women and a Portuguese boy of eleven. When help came he held out the keys. The new commander would not take them. The prince had saved the fort, he said, and must keep it.',
    'It lasted thirty-three months. By 12 December 1698 there was another governor, and there were fifteen people. The governor was ill. He told a boy to go out for herbs. The boy said that he would be caught. Then tell them that I am waiting, said the governor, and he said the words above. They came that night.',
  ], 168, 384, 154, 81, 2, { size: 13, leading: 1.31, gutter: 6 }),
];
