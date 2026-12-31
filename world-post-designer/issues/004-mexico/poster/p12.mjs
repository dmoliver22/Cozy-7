import { fol, head, set, text, note, pic, rule, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Source: The Harkness Collection in the Library of Congress: Manuscripts Concerning Mexico, A Guide, Washington 1974 (public domain; its English is quoted), pp. 3-4, 49-51, 63, 99-129, 165, 175-177, 205. Notes: research_notes/new-look/A, story 2. The king's order of 1538 (Library of Congress, seen as a search summary only) is left out; appeal and unknown end: Guide, pp. 4, 50.
// Not to say: twenty townspeople; the town won; Guzmán forced them to choose a Virgin (Lucas says he asked for her, Esteban that they chose her); the king gave it back. One side's witnesses only.
const Y = 69, H = 246.2, K = 312 / 1500, D = { color: WHITE, align: 'center', leading: 1 };
export default [
  fol('Exhibit five'),
  head(['This painting was evidence in court.', 'The twenty people in it had been sold.'], 10, 17, 312, 52, { leading: .98 }),
  pic('m12-sheet', 10, Y, 312, H),
  pic('m12-lines', 10, Y, 312, H),
  set(['1'], 81.2, Y + 208 - 3.9, 10, 8, 19, D), set(['2'], 144.8, Y + 41.6 - 3.9, 10, 8, 19, D), set(['3'], 167.1, Y + 133.1 - 3.9, 10, 8, 19, D),
  ...[['400 pots of resin', 118, 334, 130], ['400 small', 262, 330, 110], ['mantles', 262, 351, 110], ['1,600 pairs of sandals', 372, 334, 200], ['banner for the', 512, 94, 140], ['lord’s brother', 512, 115, 140], ['4,000 darts with metal tips', 40, 612, 330], ['4,000 loincloths', 40, 893, 330], ['60', 126, 1000, 90], ['leather', 126, 1021, 90], ['chests', 126, 1042, 90], ['21 pieces', 1206, 584, 82], ['of gold,', 1206, 605, 82], ['for a', 1206, 626, 82], ['horse', 1206, 647, 82]].map(([t, x, y, w]) => note([t], 10 + x * K, Y + y * K, w * K + 6, 5, { size: 9.6, color: RED, weight: 700 })),
  set(['[red]1[/] Eight men and twelve', 'women, sold.'], 10, 318.5, 96, 18, 20.5, { leading: 1.1 }),
  set(['[red]2[/] What came for them, said one', 'witness: gold and 180 feathers.'], 112, 318.5, 104, 18, 20.5, { leading: 1.1 }),
  set(['[red]3[/] What the gold became:', 'a Virgin Mary for a war.'], 226, 318.5, 96, 18, 20.5, { leading: 1.1 }),
  text(['“They sold twenty slaves,” said Esteban, “eight men and twelve women.” It was 3 April 1531, and he was standing before a clerk in Mexico City. Before he was a Christian he had been Tochel, “which in the Christian language means rabbit”. He had come over the mountains from Huejotzingo to say what his town had given to the men who governed Mexico for Spain.',
    'Turkeys, quail, eggs and chile, day after day, he and two others said. Stone, wood and lime, carried on their backs. Maize, over a pass in winter. Some of the carriers fell sick, and he saw them buried. When he did not bring men for a water channel they put him “with his head in the stocks”.',
    'Then Nuño de Guzmán, the head of the government, set out for a war. The brother of the town’s lord was to go along, and since he could not go on foot, the town bought him a horse. The town also gave Guzmán a Virgin Mary made of gold, more than half an arm long. It did not have the gold. Merchants gave gold and feathers for the twenty, another witness said: nine feathers each. Who they were, and where they came from, Esteban did not say.',
    'He asked for the painting to be brought. This is it.',
    'It was Hernán Cortés who had gone to court. Guzmán and his colleagues had taken the town’s taxes, he said, and those were his. Only his witnesses are on record. The other side’s lawyer called them liars. As for the pictures, he said, “they could have painted whatever they wished”.',
    'Two days before Christmas the court told two of Guzmán’s colleagues to pay three thousand pesos of gold, to Cortés. To Huejotzingo it gave nothing.',
    'The clerk had written down the name of the rabbit, and of the lord’s brother with the horse. Nobody had asked for the names of the twenty.'], 10, 339, 312, 118, 4, { size: 15.2, leading: 1.31, gutter: 6, hyphens: false }),
  note(['Sheet five of the Huexotzinco Codex, as scholars spell the town, painted on agave paper, 1531. The sheet is 53 centimetres wide. The red lines are ours. Library of Congress, Washington'], 10, 459, 312, 6, { size: 9.4 }),
];
