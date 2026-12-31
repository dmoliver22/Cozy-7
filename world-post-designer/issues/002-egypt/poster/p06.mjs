import { fol, flood, head, text, note, pic, set, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Source: Nabawiyya Musa, Tarikhi bi-qalami ("My History, by My Pen"; first printed in her magazine, later as a book, Cairo 2003), pp. 32-35, 82-85, 191-193, 207-208, read on the page; our translation. Notes: research_notes/new-look/F and B, story 1.
// 1914 rests on her memoir alone: "she wrote". Quotations short. Dunlop: his acts as she tells them. Salary 6 against 12 pounds; 43rd of 200 "I believe"; 1907. Portrait (Wikimedia Commons, public domain in Egypt) goes in the eye of the nib.
const T = { size: 14.2, leading: 1.31, gap: 5, color: INK };
export default [
  fol('Look neither right nor left. Those were the rules.'),
  flood(10, 18, 312, 447, CREAM),
  pic('n06-nib', 14, 18, 112, 447),
  set(['Cairo', '1907'], 44, 40, 52, 24, 24, { color: CREAM, align: 'center', leading: 1.0 }),
  head(['The ministry', 'said the teacher', 'was mad.', 'The asylum', 'wrote back.'], 134, 24, 182, 202, { leading: 1.02, maxSize: 150 }),
  text(['One desk stood in the middle of an empty hall. There was nobody beside her, but a kindly Frenchman still pointed to the rule on the paper: look neither right nor left.',
    'It was 1907, and Nabawiyya Musa was sitting the boys’ school-leaving examination. She taught in a Cairo school for six pounds a month. The men got twelve. She had asked why, and the ministry had said: they have the certificate. Then she would get it.',
    'Douglas Dunlop, the Briton who ran the ministry, came to her laughing. Would she promise to pass? Had any of the others promised, she asked. If she failed, he said, she would sink in his eyes. “I stand on the ground today,” she answered, “and you cannot dig under my feet.”',
    'In the geometry examination her nib was broken. The headmistress refused her another. They argued for a quarter of an hour, until the Frenchman handed her a new one.',
    'She came, she believed, 43rd of two hundred. The newspapers put “Miss” before her name, in case readers took her for a man. She got her twelve pounds.',
    'Seven years later, she wrote, she refused a post in Cairo. English soldiers ringed the school and let everyone out but her. For three nights she would not sign. Dunlop wrote to the director of the asylum, a Dr Warnock, that she had gone mad, and that it ran in the family.',
    'Warnock asked for a report in her own hand. He read it and found her right. On the telephone, Dunlop said that she was against the English and must be locked up for that. Then why not arrest her for politics, said Warnock. He wrote: “It is not possible to prove this lady mad so long as she is, as you say, very clever, able in the work she does, and careful in every way.”',
    'In the end she signed, for her brother’s sake: he was a judge, with children. “Madness has many forms,” she wrote, “as they say.”',
    'Later she sent Dunlop a letter. When she was in her bedroom, doors and windows shut, sure that nobody on earth could hear, this was what she said about him: he was worse than a thief, for a thief takes only money. It was her resignation.',
    'The ministry replied. As she had proved unfit to be a deputy head, it was making her a head.'], 134, 232, 180, 228, 2, T),
];
