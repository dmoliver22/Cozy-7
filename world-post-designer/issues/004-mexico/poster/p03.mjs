import { fol, flood, set, text, note, pic, rule, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Sources (research_notes/new-look):
// Peralta: C section 2 (two register entries of 30 August 1883; Gamboa, Mi diario, III, 15-16 May 1902, in Bivian 2014, pp. 285-297; her letter of 15 August 1873 in the album, the same pp. 180-181; the table, p. 10, a paper of 1874; the dead: Espiral 2006). Manager and publisher: the title page of the Album musical, 1875, reads "Editor propietario, Julian Montiel y Duarte" (seen). The nodding head is hearsay of 1943 and is left out; so are the 2,000 chairs of La Paz (written down in 1939).
// Butterflies: E story 2 (Urquhart and Urquhart, J. Lepid. Soc. 30(3), 1976, 153-158, read in full; Brower, J. Lepid. Soc. 49(4), 1995, 330-336). They weighed the stones, not the butterflies. 3,800 g / 0.61 g = 6,230.
// Ants: E story 4 (captains' letter of 19 February 1848; Leandro Poot to Edward Thompson, who printed it in 1932: three words quoted, the rest in our words). "His son said"; other reasons are given too.
// Rosas: C section 3 (Campos, 1930s, pp. 342-348; thesis 0607510). Price disputed: left out. "a writer said later" for the six pesos ninety. Died 9 July 1894 (register).
// Lukewarm: Olympedia, Felipe Munoz (read). Library: B section 6 (a). "Took", neither thief nor hero.
const T = { size: 14.2, leading: 1.32 };
// The book: Boturini's papers were taken from him in the 1740s, Aubin bought it in 1841 for 2,000 francs, Paris had it from 1898 (Wikipedia, "Aubin Tonalamatl", read 31 December 2026).
const SHORT = [
  [10, 63, 26, 375, 13.6, ['The army nearly', 'took the city,', 'and went home.', 'Was it because', 'of ants?'], ['The Maya of Yucatán had risen against the whites who whipped and taxed them. In the spring of 1848 they were close to Mérida, the capital.',
    'Historians give other reasons. A chief’s son gave this one. Winged ants came out: time to plant, or their children would starve. “I am going,” said one man after another. The city was never taken.']],
  [79, 63, 26, 375, 13.6, ['You know his', 'waltz from', 'the circus. You', 'do not know', 'his name.'], ['“Over the Waves” is the tune of tightropes and merry-go-rounds. Juventino Rosas, who wrote it, had fiddled in the street as a boy.',
    'In 1894 he lay ill in Cuba. He asked his publisher for money to come home, a writer said later, and heard that he still owed six pesos ninety. He died there at 26. A sponge fisher kept his violin for thirty-six years.']],
  [148, 94.5, 35.6, 379.5, 13.9, ['Did he steal the', 'ancient book, or', 'bring it home', 'to Mexico?'], ['It is a book of days, painted in Tlaxcala about five hundred years ago. In the 1740s the Spanish governors took it from the man who had collected it. In 1841 a Frenchman bought it. In time it came to the national library in Paris.',
    'In 1982 José Luis Castañeda del Valle, 36, asked to see it there. He put it under his clothes, walked out, and took it to Mexico. Some say that he had meant to sell it.',
    'Mexico held him for a few days, and kept the book. For a time the French let no Mexican into the library.']],
];
export default [
  fol('Six short ones, all true'),
  pic('m03-peralta', 10, 17, 136, 166),
  set(['They were married', 'for forty-five minutes.', 'He mourned her', 'for eighteen years.'], 153, 18, 169, 76, 49.5, { leading: 1.02 }),
  text(['Hotel Iturbide, Mazatlán, 30 August 1883, half past nine in the morning. Ángela Peralta, 38, is being married, too ill, says the register, to sign. Some doubt that she knew. As a child she had no piano, and practised on the edge of a table. At 16 she sang opera at La Scala in Milan. They called her the Mexican Nightingale.',
    'Eight days ago her company of thirty-eight landed in a town with yellow fever. Thirty-five of them will catch it.',
    'The bridegroom is her manager, Julián Montiel. He had printed a book of her own music. She was fond of the name that the world had given her, she wrote in it, “not out of pride, but for the tears it has cost me”.',
    'At a quarter past ten she was dead.',
    'He covered three walls of a room with her diplomas and wreaths. He had the company’s costumes aired against the moths, one opera a month. “Today Lucia, tomorrow Rigoletto . . .” He died in 1902.'], 153, 92.5, 169, 101, 2, { size: 14.1, leading: 1.32 }),
  note(['Ángela Peralta in the book that he printed, Mexico City, 1875. She signs with her first husband’s name, Castera. Lithograph by S. Hernández'], 10, 184, 136, 9, { size: 9.4, leading: 1.3 }),
  rule(10, 196, 312, { thickness: .8 }),
  set(['One small branch held', '6,230 butterflies. They', 'worked it out with stones.'], 10, 200, 157, 44, 38, { leading: 1.03 }),
  text(['For more than twenty-five years Fred and Norah Urquhart of Toronto tried to find out where Canada’s monarch butterflies go in winter. In 1975 Ken Brugger and Catalina Aguado, searching for them in Mexico, climbed into a forest three thousand metres up. The trees were covered.',
    'A year later the Urquharts came to Mexico. They measured how low one small branch hung. They picked the butterflies off it, and it sprang up. Then they tied on a bag, and put in stones until it hung as low again.',
    'The stones weighed 3.8 kilos, and a monarch weighs 0.61 of a gram. By that sum the branch had held 6,230. There were more than a thousand trees.'], 10, 243.5, 155, 75, 2, T),
  pic('p10-sky', 172, 200, 150, 110, { focus: [.5, .42] }),
  note(['Monarchs over Michoacán, 2018. Photograph: Carlos Domínguez-Rodríguez, CC BY 4.0'], 172, 311.5, 150, 6, { size: 9.2 }),
  rule(10, 320, 312, { thickness: .8 }),
  ...SHORT.flatMap(([x, w, hs, y, ts, h, t]) => [set(h, x, 324, w + 4, y - 325, hs, { leading: 1.05 }), text(t, x, y, w, 464 - y, 1, { ...T, size: ts })]),
  // the shout is the picture
  flood(248.5, 324, 73.5, 140, RED),
  set(['His father came', 'from Hot Waters, his', 'mother from Cold', 'River. They called', 'him Lukewarm.'], 252, 327, 70, 42, 21.4, { leading: 1.09, color: WHITE }),
  text(['That is Aguascalientes and Río Frío, so Felipe Muñoz was El Tibio. At its own Olympics, in 1968, Mexico had no gold. Halfway he lay fourth. Then he came up, and the crowd began:'], 252, 369.5, 67, 42.5, 1, { ...T, size: 12.9, color: WHITE, indent: false }),
  set(['Mu-ñoz!', 'Mu-ñoz!'], 250.5, 407.5, 70, 37, 53, { leading: .93, color: WHITE, align: 'center' }),
  text(['At 17 he won the 200 metres breaststroke.'], 252, 446.5, 67, 17.5, 1, { ...T, size: 13.6, color: WHITE, indent: false }),
];
