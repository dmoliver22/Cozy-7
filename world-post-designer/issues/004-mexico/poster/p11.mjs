import { fol, set, text, note, pic, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Sources: I. Y. Perez Cardenas, essay, UNAM 2011 (the show of 1951-52, 114 works, pp. 11-14); A. Ortiz Angulo, theses, UNAM 1970 and 1980 (from P. Aceves Barajas, a doctor of the next town, 1956). Notes: research_notes/new-look/C, section 1.
// Not to say: "I painted myself to see if I could" (not his hand, not the paint of the picture: pp. 24-29; left out); a forger; never left his village; untaught; that he lies in the coffin he made. Names left out: the affair of 1973. Do not print Epigmenio Ortiz, Pablo Aranda, Jesus Munoz.
export default [
  fol('The ice seller who painted his town'),
  pic('m11-coffins', 10, 19, 312, 266),
  set(['He made', 'one for', 'himself'], 29, 102, 110, 100, 82, { color: WHITE, align: 'center', leading: 1.0 }),
  set(['and one', 'for his', 'wife'], 194, 106, 108, 98, 77, { color: WHITE, align: 'center', leading: 1.0 }),
  text(['The two coffins stood against the wall of the one room. Hermenegildo Bustos had made them himself, like the chair. There was a bed, an easel, an earth floor and one small window. The coffins stood there for twenty years.',
    'This was in Purísima del Rincón, a small town in the middle of Mexico, late in the 1800s. He sold ices. In winter he brought ice down from the mountain, and kept it in a pit under straw until the fruit was ripe. He went out to cry the flavours, but carrying them was beneath him. “Over there, with Joaquinita,” he told the customers. “She sells it.” Joaquina, his wife, sold it through the window.',
    'And he painted the neighbours. On the backs he wrote who they were, and often how tall. One girl would not be painted, because he wanted to measure her nose. The priest was too modest to be painted, until somebody gave him a pig. Two women let him have his drinks, and he paid them in portraits. Nearly all are signed in the same way: “Hermenegildo Bustos, amateur.”',
    'He was not a modest man. There were three important people in the world, he used to say: the Pope, the President, and himself. He sewed himself the uniform of no army, with a high collar and gold buttons. When he turned on the charm for visitors Joaquina would say: “Why do you ring so sweetly, plate, when you are cracked?”',
    'So the town remembered him, and a doctor from the next town wrote it down. The pictures were put away with the lumber. In 1951 a hundred and fourteen of the amateur’s works hung in the Palace of Fine Arts in Mexico City.',
    'Joaquina died on 14 April 1906. He shut the doors and stayed alone with her all night, and let nobody in until the next day. Fourteen months later he was dead too. Whether they were buried in the two coffins, we have not been able to find out.'], 10, 290, 312, 174, 3, { size: 17.5, leading: 1.35, gap: 0 }),
];
