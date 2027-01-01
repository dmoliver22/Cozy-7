import { fol, set, text, note, pic } from '../../../scripts/poster-kit.mjs';
// The cannon in the coffin, Lima 1881. A. A. Caceres, La guerra del 79 (Memorias), p. 130 (the ruse, Navarro, "una artimana asaz peligrosa"), p. 145 (his death); E. Mendoza, La campana de la Brena I, 1993, pp. 127-129 (theatre, Lainez, bishop's gift, "por las narices de los chilenos"), pp. 195-196 (Zuleta, witness: the son); CEMHAL 2023, pp. 92-128 (Antonia Moreno: the door, the roofs, the alfalfa, the child, her burial); P. Lynch, Segunda memoria, pp. 67-68. Notes: research_notes/new-look/A, story 1.
// Not to say: that the idea was certainly hers; that she walked behind the coffin; streets, day, number of bearers, sentries; the gun's make or size; that it fired anywhere; that the son is known from more than one witness.
const P = [
  'One day in 1881, the books do not say which, a funeral set out from the very centre of Lima. The army of Chile held the city. It had taken it in January, in a war over nitrate deserts. Lieutenant-Colonel Ambrosio Navarro of Peru led the procession. The mourners were officers in civilian clothes. They carried the coffin past the Chileans, under their noses, and came to the cemetery.',
  'That is where a funeral stops. This one went on. It took the cemetery road out of the city and up the valley, to Chosica, some forty kilometres away, where Peru’s soldiers were waiting. In the coffin there was a cannon.',
  'General Andrés Cáceres had gone up into the mountains to raise a new army. He found men. He needed everything else. His wife, Antonia Moreno, had stayed behind in Lima with three small daughters.',
  'She and a secret committee sent him food, news and every gun they could lay hands on. The guns waited in a theatre, in the cellar and in the actors’ trunks. Gregoria Laínez carried them there. She was a Black woman who worked for Antonia, tall, thin and very bold, and she crossed the city with two rifles at a time tied to her waist under a long dress. The cartridges were in her basket, under the vegetables. “If the Chileans catch me,” she said, “they’ll shoot me.”',
  'The police were watching Antonia. Once, when soldiers burst in, she hid between the folding leaves of her sitting-room door. Another time she got away over the roofs in a shawl, and stood on the chemist’s stairs until the chemist had made the Chilean officer drunk.',
  'Then the bishop gave her a cannon.',
  'You cannot hide a cannon under vegetables. So it was taken to pieces, and the pieces were laid in a coffin.',
  'In Peru the trick is often told as Antonia’s. In his memoirs the general gives it to Navarro, and calls it “a most dangerous ruse”.',
  'Navarro had got his cannon through. But his mourning was real. His own son had been killed at Miraflores, in the battle for Lima.',
  'On 5 February 1882, with the enemy attacking at Pucará, he asked the general to let him fight on foot. “I want to avenge the blood of my son!” a comrade heard him say. He was shot through the chest and killed.',
  'Antonia got out of Lima with her girls on a cart, half hidden in green alfalfa. She followed the army for a year and a half, and on the way bore a son who lived for a few minutes. Her husband became president. The people of the mountains called her Mamay Grande, great mother.',
  'She died in February 1916, and there was another funeral to the cemetery of Lima. This one stopped there.',
];
const T = { size: 16, leading: 1.35, indent: true, gutter: 6.5 };
export default [
  fol('Lima, 1881. A city under guard'),
  set(['The funeral was fake.', 'Ambrosio Navarro’s grief was real.'], 10, 19, 312, 46, 58, { leading: 1.08 }),
  text(P.slice(0, 3), 10, 70, 232.4, 82, 3, T),
  pic('n02-caceres', 248.9, 70, 73.1, 80),
  note('General Cáceres, in a book of 1908.', 248.9, 150.8, 73.1, 7, { size: 11 }),
  pic('n02-gun', 18, 156, 296, 112),
  note('What lay in the coffin on page 1: a small mountain gun, in pieces. The shape is our guess; the books do not describe it.', 10, 269.5, 312, 6, { size: 11.5, align: 'center' }),
  text(P.slice(3, 9), 10, 281, 152.75, 184, 2, T), text(P.slice(9), 169.25, 281, 152.75, 95, 2, T),
  pic('n02-burial', 169.5, 379, 152.5, 78),
  note('Where a funeral stops: a burial in the cemetery of Lima, in a book of 1877.', 169.5, 458, 152.5, 7, { size: 11.5 }),
  pic('n-bead', 230.7, 176.0, 4, 4),      // one of the ten lost beads (page 15)
];
