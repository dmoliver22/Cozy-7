import { fol, flood, head, set, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/R, story 3: the Peking Gazette, 15 October and 9 November 1876 and 25 February 1877 (pp. 26–27, page seen); H. C. Du Bose, The Dragon, Image, and Demon (1886), pp. 370–371;
// J. J. M. de Groot, The Religious System of China, vol. V (1907), p. 490, from Cordier. The file says questioned, never tortured; the head shown on the pole was the husband's.
export default [
  fol('Four minutes. Not at bedtime.'),
  flood(10, 18, 312, 447),
  pic('n04-paper', 10, 70, 312, 300),
  head(['All night they beat gongs,', 'to keep off men made of paper.'], 18, 22, 296, 62, { color: CREAM, leading: 1.12 }),
  set(['“It is', 'noted.”'], 236, 264, 84, 58, 70, { color: RED, leading: .95 }),
  note('The throne’s whole answer, when two people had been put to death for sending the paper men', 237.5, 322, 62, 16, { color: CREAM, size: 9.4 }),
  text(['Everybody in the villages knew how it was done. A sorcerer cut a little man out of paper and sent him off in the dark. The paper man came in through the roof. Then he grew, some said to the size of a cow, and lay down on you as you slept.',
    'It was the summer of 1876, along the lower Yangtze. An American missionary, Hampden Du Bose, wrote that farmers left their houses to sleep in the fields. The shops ran out of gongs. “All night long in every hamlet, was bang, bang, bang!” One night tens of thousands came out to catch the sorcerers on a temple roof. They were the shadows of trees in the moonlight.',
    'Somebody had to be sending the paper men. In Suzhou the governor’s officers seized a man called Feng and put him to death, and before he died he gave them two names, a husband and his wife.',
    'We do not know her own name. The report calls her the wife of Hü, born Sü. At first, the governor wrote, the couple’s answers were “most stubbornly evasive”. So they were questioned again and again, “without intermission even by night”.',
    'In the end she told them a story. She had met a man from far away. She did not know what he was called. He gave her some foreign money and taught her the words that send the paper men off to crush people. She told her husband, and her husband told Feng. They had told, she said, nobody else.',
    'So the story ended with a stranger, and with one man who was dead already. She gave them no new name.',
    'The two were put to death at once, and the husband’s head was set on a pole. The province, the governor reported, had its “accustomed tranquillity” again. The throne’s reply was printed under his report in February 1877. It is three words long: “It is noted.”',
    'The viceroy at Nanjing had already sent out a notice about the paper men. “Everyone talks of it,” it said, “but no one has seen it with his own eyes.”'], 18, 362, 296, 92, 4, { size: 12.4, leading: 1.33, color: CREAM, gap: 7 }),
  note('Paper men, cut from a folded sheet and drawn by The World Post. The notice of 1876 is translated from the French.', 18, 456.5, 200, 6, { color: CREAM }),
];
