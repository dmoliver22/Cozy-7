import { fol, head, set, text, note, pic, rule, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Source: The Harkness Collection in the Library of Congress: Manuscripts Concerning Mexico, A Guide, Washington 1974 (public domain; its English is quoted), pp. 3-4, 49-51, 63, 99-129, 165, 175-177, 205. Notes: research_notes/new-look/A, story 2. The king's order of 1538 (Library of Congress, seen as a search summary only) is left out; appeal and unknown end: Guide, pp. 4, 50.
// Not to say: twenty townspeople; the town won; Guzmán forced them to choose a Virgin (Lucas says he asked for her, Esteban that they chose her); the king gave it back. One side's witnesses only.
const Y = 69, H = 246.2, D = { color: WHITE, align: 'center', leading: 1 };
export default [
  fol('Exhibit five'),
  head(['This painting was evidence in court.', 'The twenty people in it had been sold.'], 10, 17, 312, 52, { leading: .98 }),
  pic('m12-sheet', 10, Y, 312, H),
  pic('m12-lines', 10, Y, 312, H),
  set(['1'], 81.2, Y + 208 - 3.9, 10, 8, 19, D), set(['2'], 144.8, Y + 41.6 - 3.9, 10, 8, 19, D), set(['3'], 167.1, Y + 133.1 - 3.9, 10, 8, 19, D),
  set(['[red]1[/] Eight men and twelve', 'women, sold.'], 10, 318.5, 96, 18, 20.5, { leading: 1.1 }),
  set(['[red]2[/] What came for them: three', 'discs of gold, 180 long feathers.'], 112, 318.5, 104, 18, 20.5, { leading: 1.1 }),
  set(['[red]3[/] What the gold became:', 'a Virgin Mary for a war.'], 226, 318.5, 96, 18, 20.5, { leading: 1.1 }),
  rule(10, 338.5, 312, { thickness: .5 }),
  text(['On 3 April 1531 a man of about forty-seven stood before a clerk in Mexico City. He was Esteban now. Before he was a Christian he had been Tochel, “which in the Christian language means rabbit”. He had come over the mountains from Huejotzingo to say what his town had given to the men who governed Mexico for Spain.',
    'Turkeys, quail, eggs and chile, he and two others said, day after day. Stone, wood and lime, carried on their backs. Maize, over a pass in winter. Some of the carriers fell sick when they came home, and he saw them buried. When he did not bring men for a water channel they put him “with his head in the stocks”.',
    'Then Nuño de Guzmán, the head of the government, set out for a war, and the town gave him a Virgin Mary made of gold, more than half an arm long. It did not have the gold. “They sold twenty slaves,” said Esteban, “eight men and twelve women.” Who they were, and where they came from, he did not say. Merchants gave the gold and the feathers for them, said another witness. That is nine feathers each.',
    'He asked for the painting to be brought. This is it. The yellow discs on the right are gold too: twenty-one pieces, for a horse for the lord’s brother, who had to go to the war and “could not go on foot”.',
    'It was Hernán Cortés who had gone to court. The town’s taxes were his, and while he was in Spain others had taken them. The other side’s lawyer called the witnesses liars. As for the pictures, he said, “they could have painted whatever they wished”.',
    'Two days before Christmas the court decided. Two of Guzmán’s colleagues were told to pay three thousand pesos of gold. They were to pay them to Cortés. They appealed to Spain, and how it ended is not known.',
    'To Huejotzingo the court gave nothing. The clerk had written down the name of the rabbit, and of the man who needed a horse. Nobody had asked for the names of the twenty.'], 10, 342.5, 312, 114, 4, { size: 14.1, leading: 1.31, gutter: 6 }),
  note(['Sheet five of the Huexotzinco Codex, as scholars spell the town, painted on agave paper, 1531. The sheet is 48 centimetres wide. The red lines are ours. Library of Congress, Washington'], 10, 459, 312, 6, { size: 9.4 }),
];
