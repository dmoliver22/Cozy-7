import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Processo originale degli untori, Milan 1839 (trial record), pp. 29-54, 75-88, 122-137, 146, 461; Manzoni, Storia della colonna infame, 1840; English of 1845. Every quotation checked on the page image; our English. Notes: research_notes/new-look/D, story 1.
// Not to say: it was ink (say: he had been writing); she lied; a storm; 1788; 140,000 dead; the exact day of the execution (two witnesses: 1 and 2 August).
const P = [
  'It was raining in Milan, at about half past four in the morning, on 21 June 1630. There was plague in the city. Caterina Rosa stood at her window above the street. Below her went a man in a black cloak, with a paper in his hand. Now and then he drew his hand along the wall.',
  'People were saying that the plague was spread on purpose, by men who smeared walls with an ointment. There was no such ointment. But the health office had offered money for a name, and it came into her mind, Caterina said, that this might be one of them. She told the neighbours.',
  'By the evening of the next day he was in prison. Guglielmo Piazza was a health officer, who shut up the houses of the sick. He seems to have been writing as he walked, and probably wiped the ink off his fingers.',
  'Had he heard nothing of smeared walls in his quarter? He had not. “That is not likely,” said the judges, and they had him tortured. He said that he knew nothing, and they had him tortured again. He knew nothing. Then an official promised him his life, if he told everything.',
  'So he needed a name. “The barber gave me the ointment.” Which barber? Gian Giacomo, he thought; he did not know the rest of the name. How much ointment? He pointed to the inkwell on the clerk’s table. As much as would go into that.',
  'The barber, Gian Giacomo Mora, also sold an ointment against the plague. A few days before, Piazza had asked him for a little pot of it. That was the true thing from which he made his story. When they came to the shop, Mora thought it was because he had no licence to sell it. They tortured him too. “See what you want me to say,” he said, “and I will say it.”',
  'The next day he took it all back. They showed him the rope, and it was true. Away from the rope, nothing was true. They showed him the rope again. “It is all true.”',
  'When the two men were brought face to face for the second time, Piazza had a new charge against him. “And you are willing to say that?” asked the barber. “Patience. For love of you I shall die.”',
  'The judges themselves had called the motive “not likely”. At the beginning of August both men were killed, slowly, before a crowd. At least ten others followed them. The barber’s house, in which he had been born, was pulled down. The city put up a column in its place, called it the Column of Infamy, and ordered that nobody should ever build there again.',
  'It stood for 148 years. Then a neighbour was quietly encouraged to dig beside it. On the morning of 1 September 1778 it lay on the ground. Today the street carries the barber’s name.',
  'And Caterina Rosa? After that week her name is not in the record of the trial again. We do not know if she lived to see the end of the summer.',
];
export default [
  fol('Milan, 1630. In the middle of a plague.'),
  pic('n06-smear', 10, 19, 312, 70),
  set(['He wiped his hand on a', 'wall. A woman saw him.', 'Two men were executed.'], 10, 101.5, 187, 64, 52, { leading: 1.07 }),
  text(P, 10, 172, 181, 286, 2, { size: 14.8, leading: 1.335, indent: true, gutter: 7 }),
  pic('n06-column', 200, 85, 122, 122 * 3822 / 1263 * .9655),
  note('The column where the house had stood. Look up: they have climbed on to the roof to see. The last lines on the stone: “Away from here, then, away, good citizens, so that this unhappy, infamous ground does not defile you.” Detail; Wellcome Collection, CC BY 4.0.', 200, 443, 122, 22, { size: 10.4 }),
];
