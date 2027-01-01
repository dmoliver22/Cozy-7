import { fol, set, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Smritichitre: the diary, the poem, Pandharpur and the telegram pp. 63-66 (p. 64 on the page), "Forgive me" p. 144; the son's chapters pp. 178-182 (179, 180, 181 on the page). The empty letter: I Follow After, ch. "Our brother-in-law has sent us an offering". The son is Devdatt Narayan Tilak; his sentence is quoted, no more.
// The telegram is given as she remembered it. The year of the reunion is open (1899 or 1900). Her words about heaven: said again and again after his death, not on her deathbed.
const A = [
  'For nearly five years they lived apart, and the marriage went mostly by post. He wrote almost every day. When he was too angry for words he sent her an empty sheet of paper, and she sat and cried over it. The neighbours thought there must be a secret message in it.',
  'He was waiting too. One night a carriage passed, and he opened the window to see whether she and the boy had come. Somebody showed him a beautiful girl to marry instead. He answered with a poem. He did not want a string of stars, only that one flower.',
  'By then she was living with his brother in Pandharpur, and the relatives gave her no peace. In the temple she told her story to an old woman whose only son had died. The old woman and her husband were moving on to another holy town, for good. Take me with you, she asked, like a daughter. They would leave the next evening. Then a telegram came, in English, with no name on it.',
];
const B = [
  'A gosavi is a wandering holy man. So whose father was coming? They were still puzzling over it the next morning, when her husband stood at the door.',
  'He had been praying, he said, and was told to go. So he had wired: “Go, says Father. Coming.” Say it fast, and you almost hear the name. But who in a telegraph office, she wrote, thinks of God, or of his messages? Twelve hours later, and she would have been gone.',
  'Some days later he gave her until half past five to make up her mind. She went with him, and took her own kitchen and her own gods. He lived in rooms of his own and came to her table to eat. A year or so later, in her own time, she became a Christian too. They filled the house with other people’s children.',
  'One night near the end he woke her at three. “I have given you a great deal of trouble until today,” he said. “Forgive me.” He died in May 1919. When I meet him in heaven, she used to say, the first thing I shall do is quarrel with him, and properly.',
  'She wrote it all down. She could hardly manage a pen, a playwright told a packed theatre in 1935: much of the book was written with the end of a matchstick.',
  'That winter she had influenza. Her son told her to rest, and she promised. One evening about nine the children came running: Grandmother had gone to the pictures! He was so angry that for a day he did not speak to her. When he did, she told him that she had been again last night.',
  'The fever came back that same night. Some days later, early in 1936, after an operation, she died. “Just as Mother felt like quarrelling with Papa,” he wrote, “so today I feel like quarrelling with her.”',
];
export default [
  fol('Pandharpur, about 1899'),
  pic('n07-pool', 0, 18, 322, 447, { fold: true }),
  note('The story so far: Lakshmibai’s husband has become a Christian. She has not.', 10, 21, 206, 8, { size: 13, color: RED, weight: 700 }),
  text(A, 10, 30, 206, 130, 2, { size: 16.4, leading: 1.36, indent: true, gutter: 7 }),
  note(['A letter from her husband'], 226, 157, 90, 8, { size: 11.5, align: 'center' }),
  set(['“Gosavi’s', 'father coming.”'], 14, 193, 304, 98, 127, { color: CREAM, align: 'center', leading: 1.04 }),
  set(['So said the telegram. Nobody in the house knew any Gosavi.'], 16, 294.5, 300, 14, 30, { color: CREAM, align: 'center' }),
  text(B, 22, 314, 290, 146, 3, { size: 16.4, leading: 1.36, indent: true, gutter: 8, color: CREAM }),
];
