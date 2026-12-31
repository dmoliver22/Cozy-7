import { fol, set, text, note, pic, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Sources: I. Y. Perez Cardenas, essay, UNAM 2011 (handwriting and paint of the inscriptions, pp. 24-29; the show of 1951-52); A. Ortiz Angulo, theses, UNAM 1970 and 1980 (from P. Aceves Barajas, a doctor of the next town, 1956). Notes: research_notes/new-look/C, section 1.
// Not to say: "he wrote: to see if I could"; a forger; never left his village; untaught; that he lies in the coffin he made. Names left out: the affair of 1973. Do not print Epigmenio Ortiz, Pablo Aranda, Jesus Munoz.
export default [
  fol('The ice seller who painted his town'),
  pic('m11-coffins', 10, 19, 312, 266),
  set(['He made', 'one for', 'himself'], 29, 102, 110, 100, 82, { color: WHITE, align: 'center', leading: 1.0 }),
  set(['and one', 'for his', 'wife'], 194, 106, 108, 98, 77, { color: WHITE, align: 'center', leading: 1.0 }),
  text(['Purísima del Rincón, a small town in the middle of Mexico, late in the 1800s. One room, an earth floor, one small window. There is a bed, an easel, and a chair that Hermenegildo Bustos has made himself. Against the wall stand two coffins. He made those too. They will stand there for twenty years.',
    'He sells ices. In winter he brings ice down from the mountain, and keeps it in a pit under straw until the fruit is ripe. He goes out to cry the flavours, but carrying them is beneath him. “Over there, with Joaquinita,” he tells the customers. “She sells it.” Joaquina, his wife, sells it through the window.',
    'And he paints the neighbours. On the backs he writes who they are, and often how tall. One girl would not be painted, because he wanted to measure her nose. The priest was too modest to be painted until somebody gave him a pig. He paid two women for his drinks by painting them. He signed nearly all of them in the same way: “Hermenegildo Bustos, amateur.”',
    'He was not a modest man. There were three important people in the world, he used to say: the Pope, the President, and himself. He sewed himself the uniform of no army, with a high collar and gold buttons. When he turned on the charm for visitors Joaquina would say: “Why do you ring so sweetly, plate, when you are cracked?”',
    'So the town remembered him, and a doctor from the next town wrote it down.',
    'In April 1906 Joaquina died. He shut the door and stayed alone with her all night, and let nobody in until the next day. Fourteen months later he was dead too. The pictures were put away with the lumber. In 1951 they hung in the Palace of Fine Arts in Mexico City.',
    'The words that everybody quotes are on the back of his own portrait: “I painted myself to see if I could.” Experts have tested them. It is not his handwriting, and not the paint of the picture. It does not sound like him either.'], 10, 290, 312, 174, 3, { size: 17.5, leading: 1.35, gap: 0 }),
];
