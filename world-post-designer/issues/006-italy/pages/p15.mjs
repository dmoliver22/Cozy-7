// Issue 006 · page 15 · GAMES & ACTIVITIES: Fibonacci's rabbits as a tree to finish; Volta's pile to build; the dream numbers of
// Naples to decode; a quiz on this issue; a word search of English words from Italian; how to say Italian. Answers upside down.
// Sources, read directly this session:
//   Leonardo Pisano, Liber abbaci, ed. B. Boncompagni, Scritti di Leonardo Pisano, vol. 1 (Rome, 1857), archive.org
//     bub_gb_CrdUBgtAZFoC, OCR text: the opening "Incipit liber Abaci Compositus a leonardo filio Bonacij Pisano In Anno M°cc°ij°";
//     ch. 1 "Nouem figure indorum he sunt 9 8 7 6 5 4 3 2 1. Cum his itaque nouem figuris, et cum hoc signo 0, quod arabice
//     zephirum appellatur, scribitur quilibet numerus"; the rabbit problem, pp. 283-284, "Quidam posuit unum par cuniculorum in
//     quodam loco, qui erat undique pariete circundatus ... cum natura eorum sit per singulum mensem aliud par germinare; et in
//     secundo mense ab eorum natiuitate germinant", the counts month by month and "paria 377"; his rule of adding each number to
//     the next. Our translation. The tree (drawings/p15_rabbits.py) is computed from his rule and checked against his counts.
//   A. Volta, letter to Sir Joseph Banks, "A Côme en Milanois, ce 20me Mars, 1800", read 26 June 1800, Phil. Trans. 90 (1800),
//     403-431, Plate XVII (Smithsonian Libraries copy, archive.org onelectricitye9021800volt, "Not in copyright"), in French:
//     "qui vous étonnera sans doute"; "30, 40, 60 pièces, ou d'avantage, de cuivre, ou mieux d'argent, appliquées chacune à une
//     pièce d'étain, ou, ce qui est beaucoup mieux, de zinc"; "l'eau salée ... ou des morceaux de carton, de peau, &c. bien imbibés";
//     "toujours dans le même ordre"; discs "d'un pouce de diamètre ... (par exemple, de monnoyes,)"; the wet discs "un peu plus
//     petites" so they do not stick out; wiped "légèrement, pour que l'humeur n'en dégoutte pas"; no need "d'être chargé d'avance";
//     "une torpille extrêmement languissante"; "Organe électrique artificiel"; the taste "décidément acide". Our translations.
//   Coin cells of copper, foil and salt water: "roughly half a volt" a cell, five or six to light an LED, from several school
//     activity sheets found by search (Univ. of Washington CEI; Instructables); hedged ("roughly", "should").
//   G. Rumeo, Nuova smorfia del giuoco del lotto (Naples, L. Chiurazzi, 1866; price L. 2), archive.org bub_gb_dFKdOcaPpX8C, OCR:
//     title-page "da altri 10,000 vocaboli tutti nuovi"; gatta, gatte, gatto e gatti 3; ubbriachezza 14; maccheroni cotti 24;
//     Natale 25; ombrelli qualunque 40; morto che parla 48; medico 52; giocar alla tombola 59; Lava del Vesuvio 61; asino e asini 64;
//     torre 74; bacio e baci 75; eruzione del Vesuvio 84; vecchia e vecchie 89; paura 90 (each read with its neighbours).
//   The 1835 title: archive.org record bub_gb_PV6KZQmdchsC, "La smorfia ossia Il nuovo metodo per perdere danaro, e cervello con
//     maggior sicurezza al gioco del lotto".
//   W. W. Skeat, An Etymological Dictionary of the English Language, 4th ed. (1910): umbrella (ombrella, "a little shade", formerly
//     against the sun), ballot (ballotta; "as they vse in Venice", Florio), gazette (gazzetta, a small coin; perhaps paid "for the
//     privilege of reading it"), influenza (influence), malaria ("bad air"), vermicelli ("little worms"), broccoli ("sprouts"),
//     zany (Zane, Zanni, forms of Giovanni, the clown "in a plaie", Florio), fiasco (far fiasco, "to make a bottle", reason
//     "unknown"), pilgrim (pellegrino), bandit, balcony, ditto, regatta, volcano.
//   W. W. Skeat, Principles of English Etymology II (1891), §212: the sounds of c, ch, g, gh, gli, gn, sc, z, h and double letters.
//     The example words are ours.
//   The quiz answers are taken from this issue's own pages.
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W4 = 206.67;

const fib = `In 1202 Leonardo of Pisa finished his Liber abbaci, the Book of Calculation. He signed it “Leonardo, son of Bonacci, of Pisa”; we know him as Fibonacci. It opens with “the nine figures of the Indians”, 9 8 7 6 5 4 3 2 1, and the sign 0, “which in Arabic is called zephirum”, with which “any number whatever can be written”. Far into the book comes this puzzle, in our translation:
“A certain man put one pair of rabbits in a place walled in on every side, to find out how many pairs would be born from it in one year; for it is their nature to bear another pair every month, and to begin to breed in the second month after their birth.”
His first pair is grown and breeds at once. Follow the tree, then carry on to the end of the year. His answer, and the shortcut he used, are printed upside down with the quiz.`;

const volta = `On 20 March 1800 Alessandro Volta wrote from Como to the Royal Society in London about an instrument that “will surprise you, no doubt”. It was only 30, 40 or 60 pieces of copper, or better silver, each laid on a piece of zinc, with card soaked in salt water between each pair, “always in the same order”. Touched with wet fingers, it gave little shocks, like “a very languid torpedo fish”. He called it an artificial electric organ. We call it a battery, and named the volt after him.`;

const steps = `You need six copper-coloured coins, foil, card, salt and a red LED.
1. Stir a heaped spoonful of salt into a cup of water.
2. Cut six squares each of foil and card, smaller than a coin.
3. Soak the card and squeeze it. Volta wiped his “lightly, so that the liquid does not drip”.
4. On a plate, stack foil, wet card, coin; foil, wet card, coin; and so on, always in the same order. Each set gives roughly half a volt; a red LED needs nearly two.
5. Touch the LED’s long leg to the top coin, its short leg to the bottom foil. In a dim room it should glow. If not, turn it round, press the pile or add a set.
Volta tasted it: “decidedly acid”. Don’t. Wash your hands after.`;

const dreams = `In old Naples every dream had a number from 1 to 90, the numbers of the lottery, and a dream-book told you which to play (page 3). Giuseppe Rumeo’s New Smorfia, sold in Naples in 1866 for two lire, promised “another 10,000 words, all new”. Some of its numbers:
3 cats · 14 drunkenness · 24 cooked macaroni · 25 Christmas · 40 any umbrella · 48 a dead man who talks · 52 a doctor · 59 playing tombola · 61 lava from Vesuvius · 64 a donkey · 74 a tower · 75 a kiss · 84 Vesuvius erupting · 89 an old woman · 90 fear
Read these five dreams. The answers are with the quiz.
A. 3, 24, 90 · B. 74, 84, 61 · C. 89, 75, 52 · D. 25, 59, 14 · E. 40, 64, 48
Then dream one up for someone at home. Another book of 1835 called itself “the new method of losing money and your wits with greater certainty at the lottery”.`;

const say = `Italian is spelt the way it sounds, once you know a few rules.
C before e or i is the ch in church: ciao, cappuccino. CH is a k: Chianti, and bruschetta is brus-KET-ta.
G before e or i is the j in jam: gelato. GH is a hard g: spaghetti.
GLI is the lli in million: tagliatelle is tal-ya-TEL-le.
GN is the ny in canyon: gnocchi is NYOK-kee, lasagne la-ZAN-ye.
SC before e or i is sh: prosciutto is pro-SHOOT-to.
Z is usually ts, as in pizza, PEET-tsa; sometimes dz, as in zero. H is always silent.
Double letters are held longer, and it matters: nono is ninth, nonno is grandfather.
Most words lean on the last syllable but one: spa-GHET-ti, Fi-bo-NAC-ci.`;

const quiz = `Every answer is somewhere in this issue. They are printed upside down below.
1. How did the scribblers of Pompeii write the letter E?
2. At Stabiae, what did the admiral’s party tie on their heads, and with what?
3. What did San Marino insist on before it would accept Bonaparte’s cannons and corn?
4. By the English merchant’s count, how many towns and villages did Etna’s lava overwhelm in 1669?
5. Which of Galileo’s fingers is kept in a glass cup, and which museum shows it?
6. How far could the engineers’ computer model of the tower of Pisa lean before it fell over?
7. What word did a student’s computer find inside a Herculaneum scroll in 2023?
8. How far inside Italy did Ötzi lie?
9. What did the women of Castiglione say of the wounded of both armies?
10. On what day did Italy vote to become a republic, and who voted in a national vote for the first time?
11. Which three words did the boy write on the roof after he shouted “I can write!”?
12. What were the names of Artusi’s two cats?
Twelve: bravissimo. Eight or more: well read. Fewer: read it again, which was the idea.`;

const answers = `1. As two straight strokes, II (page 1). 2. Pillows, tied on with napkins (page 2). 3. Paying for them (page 3). 4. Fourteen (page 4). 5. The middle finger of his right hand; the Museo Galileo in Florence (page 5). 6. 5.44 degrees; the real tower leaned 5.5 (page 6). 7. Porphyras, purple (page 7). 8. 92.56 metres from the border (page 10). 9. “Tutti fratelli”: all are brothers (page 11). 10. 2 June 1946; women (page 12). 11. Hand, chimney, roof (page 13). 12. Biancani and Sibillone (page 14).
The rabbits: 21, 34, 55, 89, 144, 233 and 377 pairs at the end of the year. Fibonacci’s shortcut: add each number to the one before it.
The dreams: A. Cats, cooked macaroni, fear. B. A tower, Vesuvius erupting, lava. C. An old woman, a kiss, a doctor. D. Christmas, tombola, drunkenness. E. An umbrella, a donkey, a dead man who talks.`;

const small = { columns: 1, size: 9, leading: 1.34, gap: 0.35, dropcap: false, indent: false, justify: false };
const RY = 258;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'GAMES & ACTIVITIES', sub: 'Fibonacci’s rabbits, Volta’s pile to build, the dream numbers of Naples, a quiz on this issue, and fifteen words English took from Italian' } },

    // Fibonacci's rabbits
    { add: { type: 'kicker', x: 10, y: 38, w: W4, h: 7, text: 'THE PUZZLE · LEONARDO OF PISA, 1202', color: 'ink' } },
    { add: { type: 'headline', x: 10, y: 46, w: W4, h: 12, size: 25, leading: 1.0, text: 'One pair of rabbits, one year: how many pairs?' } },
    { add: { type: 'body', x: 10, y: 60, w: W4, h: 38.6, columns: 3, size: 9.5, dropcap: false, indent: false, gap: 0.45, text: fib } },
    { add: { type: 'image', x: 10, y: 100, w: W4, h: 150.6, img: 'p15-rabbits', fit: 'contain', caption: '',
      credit: 'DRAWING: THE WORLD POST · AFTER LEONARDO OF PISA, LIBER ABBACI, 1202' } },

    // Volta's pile
    { add: { type: 'kicker', x: X[4], y: 38, w: W2, h: 7, text: 'MAKE IT · VOLTA’S PILE, 1800', color: 'ink' } },
    { add: { type: 'headline', x: X[4], y: 46, w: W2, h: 12, size: 22, leading: 1.0, text: 'Build the first battery' } },
    { add: { type: 'image', x: X[4], y: 59, w: W2, h: 86, img: 'p15-volta', fit: 'cover',
      caption: 'Volta’s plate of 1800: his “crown of cups” (Fig. 1), and piles of discs, A for argent, silver, and Z for zinc, with wet card between.',
      credit: 'PHILOSOPHICAL TRANSACTIONS, 1800 · SMITHSONIAN LIBRARIES · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: X[4], y: 148, w: W2, h: 37, columns: 2, size: 9, dropcap: false, indent: false, text: volta } },
    { add: { type: 'box', x: X[4], y: 187, w: W2, h: 63, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[4] + 3, y: 190, w: W2 - 6, h: 6, color: 'red', text: 'HOW TO MAKE ONE' } },
    { add: { type: 'body', x: X[4] + 3, y: 196.5, w: W2 - 6, h: 52.5, ...small, size: 8.3, leading: 1.28, gap: 0.2, text: steps } },

    // the dream numbers
    { add: { type: 'box', x: 10, y: RY, w: W2, h: 96, fill: '#f2d7d3', border: 0 } },
    { add: { type: 'kicker', x: 13, y: RY + 3, w: W2 - 6, h: 6, color: 'red', text: 'NAPLES · DREAM IN NUMBERS' } },
    { add: { type: 'body', x: 13, y: RY + 9.5, w: W2 - 6, h: 84, ...small, size: 9.6, leading: 1.36, gap: 0.5, text: dreams } },

    // how to say it
    { add: { type: 'box', x: 10, y: RY + 100, w: W2, h: 107, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
    { add: { type: 'kicker', x: 13, y: RY + 103, w: W2 - 6, h: 6, color: 'red', text: 'HOW TO SAY IT · ITALIAN SOUNDS' } },
    { add: { type: 'body', x: 13, y: RY + 109.5, w: W2 - 6, h: 95, ...small, size: 9.6, leading: 1.38, gap: 0.5, text: say } },

    // the word search
    { add: { type: 'wordsearch', x: X[2], y: RY, w: W2, h: 207, size: 13, seed: 6, showList: true, color: 'ink',
      title: 'WORD SEARCH · FROM ITALIAN',
      intro: 'Fifteen English words that came from Italian. Find them forwards, backwards, up, down and diagonally. An umbrella, ombrella, was “a little shade”, against the sun. A ballot was a little ball dropped in to vote, “as they use in Venice”. A gazette is named after the gazzetta, a small Venetian coin, paid, it has been suggested, for the right to read the news. Influenza is influence, once a word of the astrologers; malaria, bad air; vermicelli are “little worms”, and broccoli “sprouts”. A zany was Zanni, Johnny, the clown in Italian plays. Fiasco is from far fiasco, “to make a bottle”, which means to fail: why, says Skeat, is “unknown”. And pilgrim is pellegrino, Artusi’s first name (page 14).',
      words: 'UMBRELLA, BALLOT, GAZETTE, INFLUENZA, MALARIA, VERMICELLI, BROCCOLI, ZANY, FIASCO, PILGRIM, BANDIT, BALCONY, DITTO, REGATTA, VOLCANO' } },

    // the quiz
    { add: { type: 'kicker', x: X[4], y: RY, w: W2, h: 7, text: 'THE ITALY QUIZ: TWELVE QUESTIONS', color: 'ink' } },
    { add: { type: 'body', x: X[4], y: RY + 8.5, w: W2, h: 125, columns: 2, size: 9.6, dropcap: false, indent: false, justify: false, gap: 0.5, text: quiz } },

    // the answers, upside down
    { add: { type: 'box', x: X[4], y: RY + 136, w: W2, h: 71, fill: '#f3eee2', border: 0 } },
    { add: { type: 'body', x: X[4] + 3, y: RY + 138, w: W2 - 6, h: 61, columns: 2, size: 8.2, leading: 1.28, gap: 0.2, dropcap: false, indent: false, justify: false, rotate: 180, text: answers } },
    { add: { type: 'kicker', x: X[4] + 3, y: RY + 199.5, w: W2 - 6, h: 6, color: 'red', rotate: 180, text: 'ANSWERS' } },
  ],
};
