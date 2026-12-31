import { fol, set, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
// Sources (research_notes/new-look):
// Butterflies: E story 2 (Urquhart and Urquhart, J. Lepid. Soc. 30(3), 1976, 153-158, read in full; Brower, J. Lepid. Soc. 49(4), 1995, 330-336). They weighed the stones, not the butterflies. 3,800 g / 0.61 g = 6,230.
// Ants: E story 4 (captains' letter of 19 February 1848; Leandro Poot to Edward Thompson, who printed it in 1932: three words quoted, the rest in our words). "His son said"; other reasons are given too.
// Peralta: C section 2 (two register entries of 30 August 1883; Gamboa, Mi diario, III, 15-16 May 1902, in Bivian 2014, pp. 285-297; the dead: Espiral 2006). The nodding head is hearsay of 1943 and is left out.
// Rosas: C section 3 (Campos, 1930s, pp. 342-348; thesis 0607510). Price disputed: left out. "a writer said later" for the six pesos ninety. Died 9 July 1894 (register).
// Lukewarm: Olympedia, Felipe Munoz (read). Library: B section 6 (a). "Took", neither thief nor hero.
const T = { size: 14.2, leading: 1.32 };
export default [
  fol('Six short ones, all true'),
  set(['They picked off the butterflies. Then they', 'hung stones until the branch bent back.'], 10, 18, 312, 46, 52.5, { leading: 1.06 }),
  text(['Nearly forty years. That was how long Fred and Norah Urquhart of Toronto had been trying to find out where the monarch butterflies of Canada go in winter. In January 1975 Ken Brugger and Catalina Aguado, who were searching for them in Mexico, climbed into a forest three thousand metres up, and the trees were covered in butterflies.',
    'A year later the Urquharts came to see. They chose one small branch, a metre and a half long, and measured how low it hung. They picked the butterflies off it, and the branch sprang up. Then they tied on a bag and put in stones until the branch came down again.',
    'The stones weighed 3.8 kilos. A monarch weighs 0.61 of a gram. One small branch had been holding 6,230 butterflies, and there were more than a thousand trees. The people who lived there said that their cows ate them, and grew fat.',
    'The Urquharts would not tell other scientists where it was. One found it all the same, with a map and the mayor’s nephew.'], 10, 67, 105, 168, 1, { size: 14.5, leading: 1.33 }),
  pic('p10-sky', 122, 67, 200, 158, { focus: [.5, .42] }),
  note(['Monarchs over the firs of Michoacán, December 2018. Photograph: Carlos Domínguez-Rodríguez, CC BY 4.0'], 122, 227, 200, 6, { size: 9.4 }),
  rule(10, 239, 150, { thickness: .8 }), rule(172, 239, 150, { thickness: .8 }),
  set(['The army was about to take', 'the city. Then the ants flew.'], 10, 243, 150, 25, 31, { leading: 1.06 }),
  text(['In the spring of 1848 the Maya of Yucatán had risen against the whites who whipped and taxed them. Both sides killed without mercy. “If we are killing you now,” their captains wrote, “you first showed us the way.” They drove them back almost to the gates of Mérida. ',
    'Then the army went home. Years later Leandro Poot, a chief’s son, told an American why. Clouds of winged ants had come out. That meant rain, and rain meant planting. No maize now, and their children would starve. One after another his father’s men said, “I am going.” Historians give other reasons too.'], 10, 270, 150, 74, 2, T),
  set(['They were married for forty-five minutes.', 'He mourned her for nineteen years.'], 172, 243, 150, 25, 23.5, { leading: 1.09, color: RED }),
  text(['Ángela Peralta was a star: she had sung at La Scala in Milan at sixteen. In 1883 her opera company, thirty-eight people, landed in Mazatlán, where there was yellow fever. Thirty-five of them caught it.',
    'On 30 August, at half past nine in the morning, she was married to her manager, Julián Montiel. She was too ill, says the register, to sign. At a quarter past ten she was dead.',
    'He covered three walls with her portraits and wreaths. He kept the company’s costumes, and to save them from the moths he had them aired, one opera a month. “Today Lucia, tomorrow Rigoletto . . .” He died in 1902.'], 172, 270, 150, 74, 2, T),
  rule(10, 349, 98, { thickness: .8 }), rule(117, 349, 98, { thickness: .8 }), rule(224, 349, 98, { thickness: .8 }),
  set(['You know his waltz.', 'A sponge fisher', 'kept his violin.'], 10, 353, 98, 34, 28, { leading: 1.06 }),
  text(['“Over the Waves” is the tune of circuses and roundabouts. Juventino Rosas, who wrote it, had fiddled in the street as a boy. In 1894 he lay ill in Cuba. He asked his publisher for money to come home, a writer said later, and was told that he still owed six pesos ninety. He was 26. Isidro Albayna, a sponge fisher who had sat with him, kept his violin in the place of honour for 37 years, until it went home to Mexico.'], 10, 391, 98, 74, 1, T),
  set(['His father came from', 'Hot Waters, his mother', 'from Cold River. They', 'called him Lukewarm.'], 117, 353, 98, 44, 26.5, { leading: 1.06 }),
  text(['Both are real places. Felipe Muñoz was 17, and Mexico had yet to win a gold medal at its own Olympics of 1968. Half way through the 200 metres breaststroke he lay fourth. The whole pool began to shout his name in two pieces: “Mu-ñoz! Mu-ñoz!” With twenty-five metres left Lukewarm caught the world record holder, and passed him.'], 117, 401, 98, 64, 1, T),
  set(['He asked to see the', 'Aztec book. He left with', 'it under his clothes.'], 224, 353, 98, 34, 26.5, { leading: 1.1 }),
  text(['In June 1982 José Luis Castañeda del Valle, 36, sat down in the national library in Paris with a painted Aztec book of days. Then he walked out with it, and took it to Mexico. Some say that he had meant to sell it. Mexico held him for a few days, and the book for good. The French were so angry that for a time they let no Mexican into the library.'], 224, 391, 98, 74, 1, T),
];
