import { fol, flood, head, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Immigration Restriction Act, s. 3(a) as amended by Act No. 17 of 1905 (read, legislation.gov.au): 43 words. 52 of 1,359 people passed between 1902 and 1909 (Museum of Australian Democracy, through Wikipedia). Ended by the Migration Act 1958.
// Kisch: Landung in Australien, 1937, pp. 373, 397-399; High Court, 19 December 1934. The Gaelic: Report of the Committee of the Highland Society of Scotland, 1805, App. XVII, p. 276, checked letter for letter on the page picture (shinnssearaibh is broken over two lines there). Lachlan Mac Vuirich signed with a mark (p. 279).
// Not to say: that this is exactly what Kisch was read; the Lord's Prayer; that nobody passed after 1909.
// Thieves' words: James Hardy Vaux, A Vocabulary of the Flash Language, Newcastle, N.S.W., 5 July 1812, printed 1819. The letter is ours.
const o = { size: 13.4, leading: 1.36, gap: 0, indent: false, hyphens: false };
const num = (n, x, y, dark = false) => [flood(x - 4.2, y - 4.2, 8.4, 8.4, dark ? CREAM : INK, { radius: 4.2 }), note(String(n), x - 6, y - 3.2, 12, 7, { size: 12, weight: 700, align: 'center', color: dark ? INK : CREAM })];
export default [
  fol('Games. You need a pen, and somebody to read aloud'),
  set(['To get into Australia,', 'write this down in Gaelic.'], 10, 17, 312, 58, 70, { color: RED, leading: 1.04 }),
  set(['In 1934 a man was tested in Gaelic. The judges ruled', 'that in law it was not a European language.'], 10, 74, 312, 24, 30, { leading: 1.1 }),
  text(['For half a century Australia used this test to keep people out. An officer read at least fifty words aloud, and you wrote them down. He chose the language. It had to be a European one, unless Parliament had approved another. Between 1902 and 1909 the test was given to 1,359 people, and 52 passed.',
    'In 1934 the writer Egon Kisch came to speak against fascism. He knew many languages, so the officer chose Scottish Gaelic. He refused to write, and failed. But the High Court took his side.', 'Our two are shorter. You may make five mistakes.'], 10, 100, 100, 95.5, 1, { ...o, size: 13.5, gap: .3 }),
  note('First, in English: the law itself. 43 words', 118, 100, 98, 11, { size: 11.4, weight: 700 }),
  text('“Any person who fails to pass the dictation test: that is to say, who, when an officer dictates to him not less than fifty words in any prescribed language, fails to write them out in that language in the presence of the officer.”', 118, 107.5, 98, 46, 1, { ...o, size: 13.8 }),
  note('Now in a language the officer likes. 41 words', 224, 100, 98, 11, { size: 11.4, weight: 700 }),
  text('“Tha cuimhne aige gu robh leabhar ag athair ris an canadh iad an leabhar dearg, do phaiper, thainig o shinnssearaibh, anns a robh mòran do shean eachdrai na fineachan Gaidhealach, agus cuid do shaothair Oisein mar bha athair ag innse dha.”', 224, 107.5, 98, 46, 1, { ...o, size: 13.8 }),
  ...[153, 160.5, 168, 175.5, 183, 190.5].map(y => rule(118, y, 204, { thickness: .25 })),
  flood(10, 196, 312, 269, INK),
  pic('k15-house', 10, 203, 312, 262),
  head('This letter plans a burglary. Can you read it?', 18, 200, 296, 21, { color: CREAM }),
  text(['In 1812 a convict in New South Wales, James Hardy Vaux, wrote down the secret words of London’s thieves. We used twelve of them in this letter. Each of the twelve is in the picture. Which number is which?', 'Three of the numbered things are not in the letter. And why should Tom stay at home tonight?'], 80, 227, 114, 76, 1, { ...o, size: 14.4, color: CREAM, gap: .35 }),
  flood(204, 228, 110, 69, CREAM),
  text('Tom, Oliver is in town and the snow is out. The jacob is by the wall. Mind the dancers, the third one creaks. He leaves his barnacles beside his slop. Take the thimble, it ticks, and the onion on its chain. Leave the shiner, I know what I look like. Take the sawney off its hook, I am hungry. Do not stop for a steamer, or it will be ruffles for us both.', 210, 231, 98, 65, 1, { ...o, size: 14.6, leading: 1.36 }),
  note('Answers on page 16', 20, 456, 100, 7, { size: 11, weight: 700 }),
  ...num(1, 36, 246), ...num(2, 69, 352), ...num(3, 48, 418, true), ...num(4, 300, 440, true), ...num(5, 140, 347), ...num(6, 183, 352, true), ...num(7, 225, 367, true), ...num(8, 295, 351, true),
  ...num(9, 258, 358, true), ...num(10, 123, 393, true), ...num(11, 150, 412, true), ...num(12, 175, 412, true), ...num(13, 200, 412, true), ...num(14, 206, 388, true), ...num(15, 221, 436, true),
];
