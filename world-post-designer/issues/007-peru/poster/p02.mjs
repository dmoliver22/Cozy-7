import { fol, set, text, note, pic } from '../../../scripts/poster-kit.mjs';
// The cannon in the coffin, Lima 1881. A. A. Caceres, La guerra del 79 (Memorias), p. 130 (the ruse, Navarro, "una artimana asaz peligrosa"), p. 145 (his death); E. Mendoza, La campana de la Brena I, 1993, pp. 127-129 (theatre, Lainez, bishop's gift, "por las narices de los chilenos"), pp. 195-196 (Zuleta, witness: the son); CEMHAL 2023, pp. 92-128 (Antonia Moreno: the door, the roofs, the alfalfa, the child, her burial); P. Lynch, Segunda memoria, pp. 67-68. Notes: research_notes/new-look/A, story 1.
// Not to say: that the idea was certainly hers; that she walked behind the coffin; streets, day, number of bearers, sentries; the gun's make or size; that it fired anywhere; that the son is known from more than one witness.
const P = [
  'In 1881 the army of Chile held Lima. General Andrés Cáceres of Peru had gone up into the mountains to raise a new army. He found men. He needed everything else.',
  'His wife, Antonia Moreno, had stayed behind with three small daughters. She and a secret committee sent him food, news and every gun they could lay hands on. The guns waited in a theatre, in the cellar and in the actors’ trunks.',
  'Gregoria Laínez carried them there. She was a Black woman who worked for Antonia, tall, thin and very bold, and she crossed the city with two rifles at a time tied to her waist under a long dress. The cartridges were in her basket, under the vegetables. “If the Chileans catch me,” she said, “they’ll shoot me.”',
  'The police were watching Antonia. Once, when soldiers burst in, she hid between the folding leaves of her sitting-room door. Another time she got away over the roofs in a shawl, and stood on the chemist’s stairs until the chemist had made the Chilean officer drunk.',
  'Then the bishop gave her a cannon.',
  'You cannot hide a cannon under vegetables. So it was taken to pieces, and the pieces were laid in a coffin.',
  'One day, the books do not say which, a funeral set out from the very centre of Lima. Lieutenant-Colonel Ambrosio Navarro, an artilleryman, led it. The mourners were officers in civilian clothes. They carried the coffin past the Chileans, under their noses, and came to the cemetery.',
  'That is where a funeral stops. This one went on. It took the cemetery road out of the city and up the valley, to Chosica, some forty kilometres away, where Peru’s soldiers were waiting.',
  'In Peru the trick is often told as Antonia’s. In his memoirs the general gives it to Navarro, and calls it “a most dangerous ruse”.',
  'For Chile, of course, these people were smugglers in a city full of its own men. Its commander hunted for hidden arms, and in the end had rifles bought up “at a modest price”.',
  'Navarro had got his cannon through. But his mourning was real. His own son had been killed at Miraflores, in the battle for Lima. On 5 February 1882, with the enemy attacking at Pucará, he asked the general to let him fight on foot. “I want to avenge the blood of my son!” a comrade heard him say. He was shot through the chest.',
  'Antonia got out of Lima with her girls on a cart, half hidden in green alfalfa. She followed the army for a year and a half, and on the way bore a son who lived for a few minutes. Her husband became president. A newspaper of his enemies mocked her as a market woman. The people of the mountains called her Mamay Grande, great mother.',
  'Where the cannon ended up, we do not know. Antonia died in February 1916, and there was another funeral to the cemetery of Lima. This one stopped there.',
];
export default [
  fol('Lima, 1881. A city under guard'),
  set(['Ambrosio Navarro led a false funeral', 'through Lima. He had a real son to mourn.'], 10, 20, 312, 44, 51, { leading: 1.08 }),
  pic('n02-gun', 18, 66, 296, 112),
  note('This is what lay in the coffin on page 1. No source we have read says what the cannon looked like. We have drawn a small mountain gun, in pieces.', 10, 180.5, 312, 6, { size: 11.5, align: 'center' }),
  text(P.slice(0, 9), 10, 192, 152.75, 273, 2, { size: 15.8, leading: 1.36, indent: true, gutter: 6.5 }), text(P.slice(9), 169.25, 192, 152.75, 153, 2, { size: 15.8, leading: 1.36, indent: true, gutter: 6.5 }),
  pic('n02-burial', 169.5, 349, 152.5, 105),
  note('Where a funeral stops: a burial in the cemetery of Lima, in a book of 1877.', 169.5, 455.5, 152.5, 9.5, { size: 11.5 }),
  pic('n-bead', 230.7, 86.0, 4, 4),      // one of the ten lost beads (page 15)
];
