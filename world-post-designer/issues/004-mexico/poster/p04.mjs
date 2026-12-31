import { fol, head, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Source: María Guadalupe Vázquez Meza, "Las Patronas, esperanza del migrante centroamericano", UNAM 2010 (ru.dgb.unam.mx, TES01000666194), pp. 17-24, 46-60, read by the editor; IN COPYRIGHT: paraphrase and short quotations, her name printed on page 5. Notes: research_notes/new-look/M.
// Dates: 14 February 1995 (Wikipedia; the thirtieth anniversary was kept on 14 February 2025). Say nothing about papers or parties. Not "Pedro". Not 300 or 800 lunches a day. The text wavers between six sweet rolls and a dozen loaves: we say "bread", and "another twelve loaves" in her words.
const T = { size: 16.2, leading: 1.44, gutter: 7 };
export default [
  fol('A long story. Bring something to eat.'),
  set(['She was sent to buy bread.'], 10, 17, 312, 41, 82),
  pic('m04-reach-L', 10, 58, 322, 206, { fold: true }),
  set(['“Give me your bread,', 'mother.”'], 22, 186, 190, 40, 47, { color: '#ffffff', leading: 1.0 }),
  text(['Bernarda had been sent out early for bread, on credit. She was about twenty. On the way home a goods train cut her off at the crossing, long and heavy and slow, and she stood there with the bag in her hands and waited for it to end.',
    'Two men stood on a rusty wagon, dirty and tired, and stretched out their arms. “Give me your bread, mother,” one of them called.',
    'In La Patrona, a village in the state of Veracruz, the men on the trains had a name. People called them flies. Nobody could say for certain where they came from, or where they were going.',
    'Bernarda ran along beside the wagon until they had the bag.',
    'Then she went back to the shop. “What did you forget, girl?” asked doña Juanita.',
    '“Give me another twelve loaves.”',
    '“And the ones I gave you? Did you throw them away, or eat them?”',
    '“They were hungrier than I was.”',
    'She had meant well, said the shopkeeper. But they were needy themselves, and could not give away what cost them so much work.',
    '“A few loaves make us neither richer nor poorer,” said Bernarda. “Please put these on the bill too.”',
    'All the way home she prepared a good speech for her mother. When she stood in front of her it was gone, and she told her what had happened.',
    'How can I scold you, said her mother, Leonila Vázquez. You did not give that bread to those men. You gave it to Christ. I have some beans there. Help me make some tacos, in case the train comes by again.',
    'That was in February 1995. The train came by again.',
    'The men, they found out, came from Honduras, from El Salvador, from Guatemala. They wanted to get to the United States and find work. They had no money for a bus, so they climbed on to goods trains and rode on the roofs. Some of them fell.',
    'Leonila went to ask a neighbour for help. The neighbour’s own daughter had nearly died of thirst and cold in the desert of Arizona, on her own way north, so surely she would understand. She did not. Those men are criminals, she said. One day they could pull you on to the line, and the train will cut off a hand, or a foot.',
    'That day the family had twenty-five tacos. More than seventy people were on the train.'], 10, 273, 312, 191, 3, T),
];
