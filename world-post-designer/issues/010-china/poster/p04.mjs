import { fol, flood, head, set, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/R, story 3: the Peking Gazette, 15 October and 9 November 1876 and 25 February 1877 (pp. 26–27, page seen); H. C. Du Bose, The Dragon, Image, and Demon (1886), pp. 370–371;
// J. J. M. de Groot, The Religious System of China, vol. V (1907), p. 490, from Cordier. The file says questioned, never tortured; the head shown on the pole was the husband's.
export default [
  fol('Two minutes. Not at bedtime.'),
  flood(10, 18, 312, 447),
  pic('n04-paper', 10, 62, 312, 285),
  head(['Whole villages beat gongs all night', 'to keep off men made of paper.'], 18, 22, 296, 62, { color: CREAM, leading: 1.12 }),
  set(['“It is', 'noted.”'], 230, 232, 90, 58, 74, { color: CREAM, leading: .95 }),
  pic('n04-noted', 228, 293.5, 88, 29.15),
  note('The governor reported that the couple had been put to death. The throne’s whole answer:', 231, 221, 84, 10, { color: CREAM, size: 9.4 }),
  note('Peking Gazette, February 1877', 231, 325.3, 82, 6, { color: CREAM, size: 9.4 }),
  text(['In the villages they told each other how it was done. A sorcerer made a little man out of paper and sent him off in the dark. The paper man came in through the roof. Then he grew, some said to the size of a cow, and lay down on you as you slept.',
    'It was the summer of 1876, along the lower Yangtze. Farmers left their houses to sleep in the fields. Gongs had to be imported. “All night long in every hamlet, was bang, bang, bang!” wrote an American missionary.',
    'Somebody had to be sending them. In Suzhou the governor’s officers seized a man called Feng and put him to death. Before he died he gave them two names, a husband and his wife.',
    'We do not know her own name. The report calls her the wife of Hü, born Sü. At first, wrote the governor, the couple were “most stubbornly evasive”. So they were questioned again and again, “without intermission even by night”. The report does not say how.',
    'In the end she gave them a stranger from far away. He had taught her the words that send the paper men to crush people, she said, and he had given her foreign money. What was he called? She did not know. Whom had she told? Her husband, and he had told Feng. Nobody else.',
    'That was all they ever had from her: a man without a name, a man already dead, and the husband they were holding.',
    'The two were put to death at once, and his head was set on a pole. The province, the governor reported, had its “accustomed tranquillity” again.',
    'The viceroy at Nanjing had already sent out a notice, blaming rogues for the story. “Everyone talks of it,” it said, “but no one has seen it with his own eyes.”'], 18, 352, 296, 102, 4, { size: 14, leading: 1.33, color: CREAM, gap: 7 }),
  note('Paper men, cut from a folded sheet and drawn by The World Post. The notice of 1876 is translated from the French in J. J. M. de Groot, The Religious System of China, 1907.', 18, 456.5, 296, 6, { color: CREAM }),
];
