import { fol, flood, head, set, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/Q, story 2 with its SECOND ROUND (Yangtse Evening Post, 16 November and 25 December 2024, 6 April and 30 December 2025; Hohhot Daily on CRI, 27 November 2024; Inner Mongolia News, 24 November 2024).
// The wrong boy is the daughter's word, in one newspaper: always "she says". Leave out what became of the parents' marriage. Do not write that hunger lost him, that none of the 28 died, or that all the three thousand were orphans.
export default [
  fol('Two minutes. Have a handkerchief.'),
  flood(10, 18, 312, 447, RED),
  pic('n07-pegs', 10, 86, 312, 296),
  head(['His father died looking for him.', 'The boy came home 64 years late.'], 18, 21, 296, 66, { color: CREAM }),
  set(['Twenty-seven', 'children were', 'chosen. He', 'was the last.'], 234, 378, 82, 72, 40, { color: CREAM, leading: 1.06 }),
  text(['In a nursery on the grasslands of Inner Mongolia a girl of about nineteen was looking after twenty-eight small children from the cities of the south-east. Herders came and chose. “Twenty-seven were taken,” Du Guima remembered. “The last one left was Zhalagamuji.” He thought he knew why. “Maybe because I was thin and small,” he said.',
    'About three thousand children were sent there at that time, when food was very short. They came as orphans. This one had a father.',
    'In 1960 his mother had taken him to Shanghai by train. He was three. Somewhere on the way he was lost. His father went out to look for him, and hardly stopped again. “I cried in the house alone,” said his sister, Hang Qiaoyun.',
    'Once, she says, he found his son and brought him home. It was the wrong boy. He raised him to eighteen all the same, and then he gave him back.',
    'He never found the right one. On the grasslands a couple did take Zhalagamuji. They drank their tea, says a writer who has told his story, while he stood outside in the snow with the sheep. Du Guima had ridden there in a storm to see him. She took him away again. The second couple raised him as their own. They gave him his Mongolian name. It means “to carry on”.',
    '“Our father looked for his son all his life,” said Qiaoyun, “and never had his wish.” He had been dead for more than thirty years when a blood test found the family. On 16 November 2024 he got up from his wheelchair and walked to a door near Nanjing. “I’ve found you at last!” said Qiaoyun. “Home,” he said, “home!”',
    'She could not follow another word. He speaks Mongolian, and she speaks the dialect of Lishui. His grandson turns what he says into standard Chinese. Then her children turn that into hers. “It has to go through two translations,” she says, “but we enjoy it.”',
    'The next spring he bowed at his father’s grave. The family had cut a son’s name into the stone. It is his: Hang Songji.'], 18, 271, 204, 182, 3, { size: 13.9, leading: 1.31, gap: 7, color: CREAM }),
  note('Twenty-eight pegs for the twenty-eight children in Du Guima’s care. The coat is nobody’s real one. Drawn by The World Post.', 18, 457, 296, 6, { color: CREAM }),
];
