// Sources: research_notes/V5, Q3 and Q4. The rice is the town's own story (Owen, Narrative of Voyages, 1833, i, pp. 249-52; Guillain, 1856): always "says the chronicle". The rising, the hunger and the
// surrender in October: Boxer and Azevedo, Fort Jesus and the Portuguese in Mombasa (1960), pp. 77-81. The feast is not named; the fort was not stormed. 1698: Boxer, pp. 59-73.
import { deck, fol, flood, head, set, text, note, pic, rule, RED, CREAM } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Two minutes. Count the rice if you like.'),
  head(['First they took the rice.', '[red]Then they took the fort.[/]'], 10, 17, 312, 72, { leading: .98 }),
  deck('How the people of Mombasa beat a garrison in 1729, as the town’s own chronicle tells it', 10, 89, 312, 11, 20.5),
  flood(10, 100, 230, 246),
  pic('n12-rice', 10, 100, 230, 246),
  set(['The rice', 'did not', 'come', 'back.'], 76, 146, 92, 112, 74, { color: CREAM, leading: 1.0 }),
  set(['This is the plan of the fort', 'at Mombasa, in rice. Every grain', 'is actual size. How many? Page 15.'], 15, 318, 92, 26, 19.5, { color: CREAM, weight: 400, leading: 1.1 }),
  text([
    'Some people of Mombasa went up to the fort with a friendly warning. An army was coming from Oman, in Arabia, they said. Would it not be wise to have all the rice ready? The garrison’s store was still in the husk. Share it out among us, they said, and we will pound it for you.',
    'The Portuguese shared it out.',
    'They had got the fort back only the year before, after thirty years, and the town already wished that they had not. Its chronicle lists the wrongs. The soldiers made the leading people wait on them. They threw stones at people at prayer. They turned men out of their houses and kept the wives.',
    '“Every one who had received any paddy to beat out kept the rice.”',
    'Then came a Portuguese feast day, and most of the garrison went out to it. The town rose and killed them. Nobody stormed the walls after that. There was no need. The men inside were short of food, and in October they gave up.',
    'The people “seized the keys”, and every tribe put a man of its own inside, “that nothing of what was in it should be lost”.',
    'The historian who read the Portuguese papers, C. R. Boxer, tells of the rising, the hunger and the surrender. He does not mention the rice.',
  ], 248, 98.5, 74, 250, 1, { size: 13.8, leading: 1.31 }),
  rule(10, 351, 312, { thickness: 1 }),
  pic('n12-map', 10, 354.6, 168, 110.2),
  set(['He tried to give', 'back the keys. They', 'would not take them.'], 186, 353, 136, 38, 33, { leading: 1.04 }),
  text([
    'The Portuguese had lost the fort before. In 1696 an army from Oman sat down outside the walls. At one time no Portuguese was left inside to command. A Swahili prince, Dau of Faza, held the place with seventeen Swahili, four other Africans, a few women and a Portuguese boy of eleven.',
    'When help came, he held out the keys. At first the new commander would not take them. The prince had defended the fort, he said, and must stay its governor.',
    'It held for thirty-three months in all. In December 1698 it fell. By then there were fifteen people inside.',
  ], 186, 392, 136, 63, 2, { size: 12.6, leading: 1.3, gutter: 6 }),
  note('Mombasa in the 1630s, with the fort and its four corners. Drawn for the King of Portugal by Pedro Barreto de Resende. Public Library of Évora. Rice laid out by The World Post.', 186, 456, 136, 9),
];
