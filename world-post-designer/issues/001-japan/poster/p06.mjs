import { fol, head, deck, set, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/B, story 4, R1 and the third round. Both statements: Hozumi Shigetō, 離縁状と縁切寺 (1942, NDL 1267423), pp. 97-101 (hers) and 105-107 (his), read; both are in the first person there; shortened, our translation. The seven things: p. 101.
// The end: Waraku web 253505, read in full, which cites Takagi Tadashi, 三くだり半と縁切寺 (1992). Only what stands there is printed: the two offices bargained over handing her over; divorced; a light punishment; then, "it is said", two years in the temple; nobody can know who was right.
// Seen only through searches, so not printed: that the temple first refused, that the magistrate let the old charge rest, the 24 months of the temple's law.
// Never print his charge without her denial, nor her charge as proven. Not "manacles", not why she was punished, not who was right. His "fourth month" has no year.
const T = { size: 15.8, leading: 1.35 };
export default [
  fol('Make up your own mind.'),
  head(['She says she sent him her hair.', '=He says she took his robe.'], 10, 17.5, 312, 78, { leading: .98 }),
  deck('She wanted a divorce. In 1850 only a husband could write one. But a wife could run to a temple.', 10, 74, 312, 12, 22, { leading: 1.14 }),
  pic('n06-hair', 118, 90, 100, 374),
  set('She says', 10, 96, 110, 18, 46, {}),
  note('Kane, about 21, to the temple in Kamakura. 24 November 1850.', 10, 114.5, 106, 11, { size: 11.4 }),
  text(['I became Kanjirō’s wife three years ago. He was for ever going to prostitutes, and he did not stay at home. I went to my father in my trouble, and he sent us money and rice. Then my husband pawned my clothes, spent the money, and told me to go and ask for more.',
    'When I said that I could not, he grew angry and beat me about the head with whatever came to hand, a clog or anything else, and sometimes wounded me. I knew that he had a short temper, and I bore with it. But he told me again and again to go out and work as a prostitute.',
    'In the summer of last year I left in nothing but my unlined robe, and went to my uncle. I wanted Kanjirō to give me up. So I cut off my hair, put my combs and my hairpins with it, and had it sent to him.',
    'It did not work. Others have tried to settle it, and still I am not divorced. I took no money from his house, and nothing else.',
    'As for me, I have never offended against a woman’s way. I beg you, in your mercy, to let me be divorced.'], 10, 129, 116, 186, 1, T),
  set('He says', 212, 96, 110, 18, 46, {}),
  note('Kanjirō, her husband, to the magistrate in Edo, today’s Tokyo. 2 January 1851.', 212, 114.5, 106, 11, { size: 11.4 }),
  text(['I have gone to law to get my wife back.',
    'I saw that Kane was on intimate terms with Kinjirō, the matchmaker’s nephew. Then the two of them ran away. Six men stepped in. She came back. I was given the things that she had taken, and a letter of apology with Kinjirō’s own seal on it.',
    'Two things of her own were missing. They were at the pawnbroker’s. That same night I paid, and got them back for her.',
    'The next morning I went out on business. When I came home, Kane was not there. I grew uneasy and searched the house. The key of the cupboard, which I had left with her, was nowhere to be seen. She was gone, and so were my coins, the letter of apology, and my own lined robe of Yūki silk.'], 212, 129, 110, 142, 1, T),
  set('He does not mention the hair.', 212, 263, 110, 9, 21, { color: RED }),
  set('The temple says', 212, 280, 110, 18, 46, {}),
  text(['It has a law of its own. A wife who runs there, and stays long enough, is free.'], 212, 302, 110, 28, 1, T),
  set('The judges say', 212, 325, 110, 18, 46, {}),
  text(['Hand her over, says one, the magistrate of Edo. The other, the commissioner of temples, bargains with him. She gets off with a light punishment.'], 212, 347, 110, 36, 1, T),
  set(['She got her divorce.', 'And then, they say,', 'two years in the temple.'], 212, 387, 110, 44, 31, { leading: 1.06 }),
  text(['Which of them had told the truth, nobody can say.'], 212, 432, 110, 17, 1, T),
  note('Both statements are shortened, and one line of hers is moved. The translation is ours.', 212, 455, 106, 9.5, { size: 9.6 }),
  note('With her statement came a list of seven things that he had pawned: two striped silk robes, a black sash, a brocade sash, two hairpins and a mirror. She signed with the mark of her fingernail.', 10, 313, 106, 24, { size: 11.4 }),
  pic('n06-letter', 10, 375, 85.1, 89),
  note('What she needed: three and a half lines. The half is in red. Another husband gave his wife these words in about 1805. “For reasons of my own I now part from you. Whomever you marry from now on, I have no objection whatever.” (Lettering ours.)', 10, 340, 106, 32, { size: 11.4 }),
];
