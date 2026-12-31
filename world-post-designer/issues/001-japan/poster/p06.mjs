import { fol, head, deck, set, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/B, story 4, R1 and the third round. Both statements: Hozumi Shigetō, 離縁状と縁切寺 (1942, NDL 1267423), pp. 97-101 (hers) and 105-107 (his), read; both are in the first person there; shortened, our translation. The seven things: p. 101.
// The end: Takagi Tadashi (1992, 2011), through Waraku web 253505 (read), an encyclopedia and a paper of 2016 (searches). The temple's law, 24 months: Kotobank and the temple's own site (search).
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
    'When I would not, he grew angry and beat me about the head with whatever came to hand, his clog or anything else. I knew that he had a short temper, and I bore with it. But he told me again and again to go out and work as a prostitute.',
    'Last summer I left in nothing but my unlined robe, and went to my uncle. I wanted Kanjirō to give me up. So I cut off my hair, put my combs and my hairpins with it, and had it sent to him.',
    'It did not work. Others have tried to settle it, and still I am not divorced. I took no money from his house, and nothing else.',
    'As for me, I have never offended against a woman’s way. I beg you, in your mercy, to let me be divorced.'], 10, 129, 116, 186, 1, T),
  set('He says', 212, 96, 110, 18, 46, {}),
  note('Kanjirō, her husband, to the magistrate in Edo, today’s Tokyo. 2 January 1851.', 212, 114.5, 106, 11, { size: 11.4 }),
  text(['I have gone to law to get my wife back.',
    'I saw that Kane was on intimate terms with Kinjirō, the matchmaker’s nephew. Then the two of them ran away. Six men stepped in. I was given back the things that she had taken, and a letter of apology with their seals on it.',
    'Two things of her own were missing. They were at the pawnbroker’s. That same night I paid, and got them back for her.',
    'The next morning I went out on business. When I came home, Kane was not there. I grew uneasy and searched the house. The key that I had given her was nowhere to be seen. She was gone, and so were my coins, the letter of apology, and my own lined robe of Yūki silk.'], 212, 129, 110, 142, 1, T),
  set('He does not mention the hair.', 212, 260, 110, 9, 21, { color: RED }),
  set('The temple says', 212, 277, 110, 18, 46, {}),
  text(['It has a law of its own. If she stays for two years, he must write the letter.'], 212, 299, 110, 28, 1, T),
  set('The judge says', 212, 322, 110, 18, 46, {}),
  text(['Hand her over. The temple refused, and in the end gave way. But the magistrate let the old affair rest, because it had been settled once already. He gave her a light punishment, and then he gave her back.'], 212, 344, 110, 44, 1, T),
  set(['She stayed', 'her two years,', 'and she got', 'her divorce.'], 212, 386, 110, 54, 35, { leading: 1.04 }),
  text(['Which of them had told the truth, nobody can say.'], 212, 440, 110, 17, 1, T),
  note('Both statements are shortened. The translation is ours.', 212, 459, 106, 5, { size: 9.6 }),
  note('With her statement came a list of seven things that he had pawned: two striped silk robes, a black sash, a brocade sash, two hairpins and a mirror. She signed with the mark of her fingernail.', 10, 309, 106, 24, { size: 11.4 }),
  pic('n06-letter', 10, 372, 88, 92),
  note('What she needed: three and a half lines. The half is in red. Another husband gave his wife these words in about 1805. “For reasons of my own I now part from you. Whomever you marry from now on, I have no objection whatever.” (Lettering ours.)', 10, 337, 106, 32, { size: 11.4 }),
];
