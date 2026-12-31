import { fol, flood, head, text, note, pic, set, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Source: Nabawiyya Musa, Tarikhi bi-qalami ("My History, by My Pen"; first printed in her magazine, later as a book, Cairo 2003), pp. 32-35, 82-85, 191-193, 207-208, read on the page; our translation. Notes: research_notes/new-look/F and B, story 1 (the twelve pounds: p. 93).
// 1914 rests on her memoir alone: said once, plainly. She was headmistress in Mansura then; the post she refused was in Cairo. She cannot have heard the telephone call: "by her account". Quotations short. Dunlop: his acts as she tells them. Salary 6 against 12 pounds; 43rd of 200 "she believed"; 1907. Portrait: art/n06_face.py.
const T = { size: 14.9, leading: 1.3, gap: 5, color: INK };
export default [
  fol('Look neither right nor left. Those were the rules of the examination.'),
  flood(10, 18, 312, 447, CREAM),
  pic('n06-nib', 14, 18, 112, 447),
  pic('n06-face', 50.3, 82.8, 66.1, 181.2),
  set(['Nabawiyya', 'Musa'], 40, 37, 60, 20, 22, { color: CREAM, align: 'center', leading: 1.04 }), note('headmistress', 40, 55, 60, 6, { size: 11, color: CREAM, align: 'center' }),
  head(['The ministry', 'said she was mad.', 'The asylum', 'wrote back.'], 134, 24, 182, 150, { leading: 1.055, maxSize: 122 }),
  set('“It is not possible to prove this lady mad so long as she is, as you say, very clever, able in the work she does, and careful in every way.”', 134, 180, 182, 42, 28, { color: RED, leading: 1.09 }),
  text(['In 1914 the director of the Cairo asylum had a letter about a headmistress. She had gone mad, it said, and it ran in the family. The letter came from Douglas Dunlop, the Briton who ran the ministry of education.',
    'The headmistress was Nabawiyya Musa, and it was not their first fight. In 1907 she taught in a Cairo school for six pounds a month. The men got twelve. She asked why. The men had passed the boys’ school-leaving examination, said the ministry. Then she would pass it.',
    'Dunlop came to her laughing. Would she promise to pass? Had any of the others promised, she asked. If she failed, he said, she would sink in his eyes. “I stand on the ground today,” she answered, “and you cannot dig under my feet.”',
    'She sat alone in the middle of a hall laid out for a whole school. In the geometry paper her nib was broken, and she was refused another. They argued for a quarter of an hour, until a kindly Frenchman handed her a new one. She came, she believed, 43rd of two hundred, and she got her twelve pounds.',
    'By 1914 she was running a girls’ school in Mansura. She refused a post in Cairo. English soldiers ringed the building, she wrote, and let everyone out but her. For three nights she would not give in. We have only her own book for this, and elsewhere in it Dunlop protects her.',
    'The director of the asylum, a Dr Warnock, asked for a report in her own hand, and read it. Then, by her account, he told Dunlop on the telephone that she had done nothing wrong. She was against the English, said Dunlop, and must be locked up for that. Why not arrest her for politics, then, asked Warnock. Because she was very clever, said Dunlop, able in her work and careful in every way. So Warnock wrote the letter above.',
    'Then they sent for her brother, a judge. He had children to think of, he told her. For his sake she gave in, signed, and became a deputy head in Cairo. “Madness has many forms,” she wrote, “as they say.”',
    'Later she sent Dunlop a letter. When she was in her bedroom, doors and windows shut, sure that nobody on earth could hear, this was what she said about him: he was worse than a thief, for a thief takes only money. It was her resignation.',
    'The ministry replied. As she had proved unfit to be a deputy head, it was making her a head.'], 134, 225, 180, 237, 2, T),
];
