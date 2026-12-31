import { fol, set, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
// Sources (research_notes/new-look):
// Peralta: C section 2 (two register entries of 30 August 1883; Gamboa, Mi diario, III, 15-16 May 1902, in Bivian 2014, pp. 285-297; her letter of 15 August 1873 in the album, the same pp. 180-181; the table, p. 10, a paper of 1874; the dead: Espiral 2006). Manager and publisher: the title page of the Album musical, 1875, reads "Editor propietario, Julian Montiel y Duarte" (seen). The nodding head is hearsay of 1943 and is left out; so are the 2,000 chairs of La Paz (written down in 1939).
// Butterflies: E story 2 (Urquhart and Urquhart, J. Lepid. Soc. 30(3), 1976, 153-158, read in full; Brower, J. Lepid. Soc. 49(4), 1995, 330-336). They weighed the stones, not the butterflies. 3,800 g / 0.61 g = 6,230.
// Ants: E story 4 (captains' letter of 19 February 1848; Leandro Poot to Edward Thompson, who printed it in 1932: three words quoted, the rest in our words). "His son said"; other reasons are given too.
// Rosas: C section 3 (Campos, 1930s, pp. 342-348; thesis 0607510). Price disputed: left out. "a writer said later" for the six pesos ninety. Died 9 July 1894 (register).
// Lukewarm: Olympedia, Felipe Munoz (read). Library: B section 6 (a). "Took", neither thief nor hero.
const T = { size: 14.2, leading: 1.32 }, X = i => 10 + i * 79.5, W = 73.5;
const SHORT = [
  [['The city was about', 'to fall. Then the', 'ants flew, and the', 'army went home.'], ['In 1848 the Maya of Yucatán rose against the whites who whipped and taxed them. “If we are killing you now,” their captains wrote, “you first showed us the way.” By spring they were near Mérida.',
    'Then they went home. Years later a chief’s son, Leandro Poot, told why. Clouds of winged ants had come out. That meant rain, and rain meant planting. No maize, and their children would starve. “I am going,” said one man after another. Historians add other reasons.']],
  [['Every circus plays', 'his waltz. A sponge', 'fisher guarded his', 'violin for 37 years.'], ['“Over the Waves” is the tune of circuses and roundabouts. Juventino Rosas, who wrote it, had fiddled in the street as a boy.',
    'In 1894 he lay ill in Cuba. He asked his publisher for money to come home, a writer said later, and was told that he still owed six pesos ninety. He was 26. Isidro Albayna, a sponge fisher who had sat with him, kept his violin in the place of honour until it went home to Mexico.']],
  [['Father: Hot Waters.', 'Mother: Cold River.', 'They called the boy', 'Lukewarm.'], ['Both are real places. Felipe Muñoz was 17, and Mexico had yet to win a gold medal at its own Olympics of 1968. Half way through the 200 metres breaststroke he lay fourth.',
    'The whole pool began to shout his name in two pieces: “Mu-ñoz! Mu-ñoz!” With twenty-five metres left Lukewarm caught the world record holder, and passed him.']],
  [['He asked to see the', 'Aztec book. He left', 'with it under', 'his clothes.'], ['In June 1982 José Luis Castañeda del Valle, 36, sat down in the national library in Paris with a painted Aztec book of days. Then he walked out with it, and took it to Mexico. Some say that he had meant to sell it.',
    'Mexico held him for a few days, and the book for good. The French were so angry that for a time they let no Mexican into the library.']],
];
export default [
  fol('Six short ones, all true'),
  pic('m03-peralta', 10, 17, 136, 166),
  set(['They were married', 'for forty-five minutes.', 'He mourned her', 'for nineteen years.'], 153, 18, 169, 76, 49.5, { leading: 1.02 }),
  text(['Hotel Iturbide, Mazatlán, 30 August 1883, half past nine in the morning. Ángela Peralta is 38. She taught her fingers the piano on a keyboard that she had made on the edge of a table. At sixteen she sang at La Scala in Milan. Now she is being married, too ill, says the register, to sign.',
    'Eight days ago her opera company, thirty-eight people, landed in a town with yellow fever. Thirty-five have caught it.',
    'The bridegroom is her manager, Julián Montiel. He had printed a book of her own songs. She was fond of the name that the world had given her, she wrote in it, “not out of pride, but for the tears it has cost me”.',
    'At a quarter past ten she was dead.',
    'He covered three walls of his rooms with her portraits and wreaths. He kept the company’s costumes, and to save them from the moths he had them aired, one opera a month. “Today Lucia, tomorrow Rigoletto . . .” He died in 1902.'], 153, 92.5, 169, 101, 2, { size: 14.4, leading: 1.33 }),
  note(['Ángela Peralta in the book that he printed, Mexico City, 1875. She signs with her first husband’s name, Castera. Lithograph by S. Hernández'], 10, 184, 136, 9, { size: 9.4, leading: 1.3 }),
  rule(10, 196, 312, { thickness: .8 }),
  set(['How do you count six', 'thousand butterflies?', 'With a bag of stones.'], 10, 200, 157, 44, 38, { leading: 1.03 }),
  text(['For nearly forty years Fred and Norah Urquhart of Toronto tried to find out where Canada’s monarch butterflies go in winter. In 1975 Ken Brugger and Catalina Aguado, searching for them in Mexico, climbed into a forest three thousand metres up. The trees were covered.',
    'A year later the Urquharts came. They measured how low one small branch hung. They picked the butterflies off it, and it sprang up. Then they tied on a bag, and put in stones until it hung as low again.',
    'The stones weighed 3.8 kilos, and a monarch weighs 0.61 of a gram. The branch had been holding 6,230. There were more than a thousand trees.'], 10, 243.5, 155, 75, 2, T),
  pic('p10-sky', 172, 200, 150, 110, { focus: [.5, .42] }),
  note(['Monarchs over Michoacán, 2018. Photograph: Carlos Domínguez-Rodríguez, CC BY 4.0'], 172, 311.5, 150, 6, { size: 9.2 }),
  rule(10, 320, 312, { thickness: .8 }),
  ...SHORT.flatMap(([h, t], i) => [set(h, X(i), 324, i < 3 ? W + 4 : W, 44, 26, { leading: 1.07 }), text(t, X(i), 368, W, 97, 1, { ...T, size: 14 })]),
];
