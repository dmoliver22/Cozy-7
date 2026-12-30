import { fol, head, deck, set, text, note, pic, rule } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/B, story 4, R1 and R3. The papers of the temple Tōkeiji, printed in Hozumi Shigetō, 離縁状と縁切寺 (1942, NDL 1267423), pp. 96–108, read. The outcome is not recorded.
// Never print his charge without her denial, nor her charge as proven. His "fourth month" has no year. Hozumi's own prose: paraphrase only. The temple's words and the letter of about 1805 are free.
export default [
  fol('Three minutes. Make up your own mind.'),
  head(['She sent her husband her hair.', 'He went to court to make her come home.'], 10, 18, 312, 72, { leading: .98 }),
  deck('In 1850 only a husband could write the letter that ended a marriage. But there was a temple in Kamakura that could make him write it.', 10, 67, 312, 18, 21, { leading: 1.14 }),
  pic('n06-hair', 118, 90, 100, 374),
  set('She says', 10, 96, 110, 18, 46, {}),
  note('Kane, about 21, to the temple in Kamakura. 24 November 1850.', 10, 114.5, 106, 11, { size: 11.4 }),
  text(['She was given to Kanjirō in 1847. He did not stay at home. He went to prostitutes, pawned her clothes, spent the money, and sent her to her father for more.',
    'When she said that she could not ask again, “he grew angry and beat me about the head with whatever came to hand, his clog or anything else.” He told her to go and sell herself. She would not.',
    'In the summer of 1849 she left “in nothing but my unlined robe” and ran to her uncle. To make Kanjirō give her up, she cut off her hair, gathered up her combs and her hairpins, and sent it all to him. It did not work.',
    'She has written down the seven things that he pawned. Two striped silk robes, a black sash, a brocade sash, two hairpins and a mirror. She took nothing of his.',
    '“As for me, I have never offended against a woman’s way.”',
    'She signed with the mark of her fingernail.'], 10, 129, 116, 186, 1, { size: 15.8, leading: 1.36 }),
  set('He says', 212, 96, 110, 18, 46, {}),
  note('Kanjirō, her husband, to the magistrate in Edo, today’s Tokyo. 2 January 1851.', 212, 114.5, 106, 11, { size: 11.4 }),
  text(['He saw that his wife was on intimate terms with the matchmaker’s nephew. Then the two of them ran away.',
    'Six men settled it. He got her back, with a letter of apology under all their seals. Two of her things were at the pawnbroker’s, and he paid for them himself that same night.',
    'The next morning he went out on business. When he came home she was gone. The key to the cupboard was gone too, and his money, and his own lined robe of Yūki silk. So was the letter of apology.',
    'He is suing the nephew. He wants his wife back.',
    'He does not mention the hair.'], 212, 129, 110, 160, 1, { size: 15.8, leading: 1.36 }),
  set('The judge says', 212, 304, 110, 18, 46, {}),
  note('The file ends here. There is no judgment in it and no letter of divorce. Nobody knows what became of her.', 212, 440, 106, 18, { size: 11.4 }),
  pic('n06-letter', 10, 372, 88, 92),
  note('What she needed: three and a half lines from her husband. These are the words of a real letter, from about 1805. The lettering is ours, and the half line is in red. “For reasons of my own I now part from you. Whomever you marry from now on, I have no objection whatever.”', 10, 324, 100, 44, { size: 11.4 }),
];
