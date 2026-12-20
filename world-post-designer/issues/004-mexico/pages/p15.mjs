// Issue 004 · page 15 · GAMES & ACTIVITIES: patolli on a board drawn to play on, the Mexico quiz, a word search of Nahuatl words,
// and Moctezuma's game of totoloc.
// Sources, read directly:
//   Sahagún, Historia general, Book VIII ch. X (Robredo ed., 1938; Wellcome scan, text only): the lords played patolli to pass the
//     time, "como el juego del castro o alquerque … o como el juego de los dados", with four large beans each with a hole, thrown
//     by hand onto a petate on which a figure was made, for gold beads, precious stones and very fine turquoises; this game and
//     the ballgame given up "por ser sospechoso de algunas supersticiones idolátricas". Quoted in our translation.
//   Bernal Díaz, Memoirs, tr. Lockhart (1844; Gutenberg 32474), the chapter on Motecusuma's captivity: totoloc, Alvarado's
//     scoring, "Ixoxol"; quoted from that translation.
//   The quiz answers are taken from this issue's own pages.
//   Frederick Starr, Aztec Place-Names (2nd ed., Chicago 1920; Gutenberg 74756): Xochimilco, place of fields of flowers; Coyohuacan,
//     place where are coyotes; Cuauhnahuac, near the grove, which became Cuernavaca; Mazatlan, place of deer; tepetl, mountain.
//   Popocatépetl, the smoking mountain (page 3); Chapultepec, grasshopper hill (via search, several sources).
// Via search, attributed or hedged: the 52 squares (Berdan and Anawalt, in secondary sources), the 52-year cycle; the Nahuatl
//   sources of the English words (Merriam-Webster, Dictionary.com); the argument over the word chocolate (Dakin and Wichmann
//   2000; Kaufman and Justeson 2008; Hernández Triviño 2013).
// The board's layout, the route and the rules are ours, and say so.
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W4 = 206.67;

const patolli = `When the friar Bernardino de Sahagún set down the life of the Aztecs in the 1500s, he described a game the lords played to pass the time. It was called patolli, and it was, he thought, rather like dice. The players threw four large beans, each with a hole in it, onto a reed mat with a figure drawn on it, and they played for treasure: “gold beads, precious stones, very fine turquoises”.
The friars distrusted it. By the time Sahagún wrote, he said, the people had given up patolli, and the ballgame too, because both were suspected of idolatry.
Nobody wrote the rules down, so the board and the rules here are ours, built on what was recorded: a cross, beans marked on one side, stones to move, and something at stake. Most modern versions give the cross fifty-two squares, the number of years in the great cycle of the Aztec calendar, and so does ours.`;

const rules = `1. Each player takes six stones and ten buttons to bet with. Player 1 plays from the red square, player 2 from the black.
2. Take turns to throw the five beans and count the dots. Move one stone that many squares, following the arrows. Five dots move ten. No dots: you miss your turn and pay the other player a button.
3. To bring a new stone onto the board, throw at least one dot and put it on your starting square instead of moving.
4. Only one stone may stand on a square, and you may not land on your own. Land exactly on your opponent’s and it goes back off the board, and its owner pays you a button.
5. Land exactly on a pink square and you throw again.
6. A stone that reaches or passes its own starting square again has been all the way round. It is home: take it off, and collect two buttons.
7. The game ends when one player has all six stones home, or has no buttons left. Whoever has more buttons wins.`;

const quiz = `Every answer is somewhere in this issue. The answers are at the foot of the page.
1. On what date did Dionisio Pulido’s cornfield become a volcano?
2. How did Antonio López de Santa Anna lose his leg, and what was the war called?
3. Why was Francisco Montaño lowered into the crater of Popocatépetl?
4. What did some of Auguste Duméril’s young axolotls do in Paris in 1865?
5. The poinsettia is named after a man. Who was he?
6. Who made the first Catrina, and about when?
7. Who found the great stone of Coyolxauhqui, and when?
8. How many steps did the Angel of Independence have when it was unveiled, and how many have been added since?
9. What did the town of Huexotzinco sell to pay for its banner of the Virgin, and what did it get?
10. What did the makers of ancient rubber mix with the sap?
11. Where and when had the monarch with the tag on its wing been tagged?
12. If Aristotle had cooked, what would he have done, according to Sor Juana?
13. What gives away the edge of the Chicxulub crater on the ground?
14. Which vitamin does cooking maize with lime set free, and which disease does it keep away?
15. In Tlaxcala in 1545, what could you buy for one cacao bean?
Scoring, on your honour. Twelve or more: you may set next month’s. Eight to eleven: you read it properly. Under eight: read the issue again, which was the idea.`;

const totoloc = `A prisoner in his own palace, Moctezuma sometimes passed the time with a game against Cortés himself. Bernal Díaz del Castillo, who was there, called the game totoloc. Small, smooth balls of gold were pitched at a mark, also of gold; five throws made a game, and they played for jewels.
Pedro de Alvarado kept score for Cortés, and a nephew of Moctezuma’s for the emperor. Moctezuma noticed that Alvarado “continually scored one too many for Cortes”, and said, “with a pleasing smile”, that he did not like Tonatio, as they called Alvarado, keeping the score, “for he was guilty of Ixoxol in scoring, which means that he scored falsely”.
The Spaniards on guard could not stop laughing. Both men, Díaz says, gave away whatever they won. Within months Moctezuma was dead.
Books sometimes say that he played patolli with Cortés. Díaz, who watched them, says it was this.`;

const answers = `1. Saturday 20 February 1943 (page 1). 2. He was wounded driving the French from Veracruz, 5 December 1838; the Pastry War (page 3). 3. To bring up sulphur for gunpowder (page 3). 4. They lost their gills and fins and turned into land salamanders (page 3). 5. Joel Roberts Poinsett, the first United States minister to Mexico (page 3). 6. José Guadalupe Posada, about 1912 (page 3). 7. Workers from the city’s power company, 21 February 1978 (page 4). 8. Nine; fourteen (page 5). 9. Twenty people, eight men and twelve women, as slaves; three bars of gold (page 6). 10. Juice from a morning-glory vine (page 7). 11. Chaska, Minnesota, 6 September 1975 (page 10). 12. Written much more (page 12). 13. A shallow trough with a scatter of cenotes along it (page 13). 14. Niacin; pellagra (page 14). 15. A fully ripe avocado, or a large tomato (page 14).
The names: Xochimilco 5, Coyoacán 6, Cuernavaca 4 (it was once Cuauhnahuac), Mazatlán 1, Popocatépetl 3, Chapultepec 2.`;

const namesIntro = `Mexico’s map is full of Nahuatl. Match each place to what its name means. Two clues: tepetl means a mountain, and the endings co, tlan and can mean a place.`;
const names = `A. Xochimilco
B. Coyoacán
C. Cuernavaca
D. Mazatlán
E. Popocatépetl
F. Chapultepec`;
const meanings = `1. Place of deer
2. Grasshopper hill
3. The smoking mountain
4. Near the grove
5. Place of fields of flowers
6. Place where there are coyotes`;

const small = { size: 8.6, leading: 1.38, gap: 0.2, dropcap: false, indent: false, justify: false };
const RY = 259;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'GAMES & ACTIVITIES', sub: 'An Aztec board game to play, a quiz on this issue, and fourteen words from Nahuatl' } },

    // patolli: the board, and how to play
    { add: { type: 'image', x: 10, y: 38, w: W4, h: 215.4, img: 'p15-patolli', fit: 'contain',
      caption: 'A patolli board to play on, drawn for this issue after the usual modern reconstruction: four arms and a middle, fifty-two squares. Play on the page, or copy it onto card.',
      credit: 'DRAWING: THE WORLD POST' } },
    { add: { type: 'kicker', x: X[4], y: 38, w: W2, h: 7, text: 'HOW TO PLAY · PATOLLI', color: 'ink' } },
    { add: { type: 'headline', x: X[4], y: 46, w: W2, h: 20, size: 22, leading: 1.0, text: 'The board game Aztec lords played for turquoise' } },
    { add: { type: 'body', x: X[4], y: 68, w: W2, h: 77, columns: 2, size: 9.5, dropcap: false, text: patolli } },
    { add: { type: 'box', x: X[4], y: 148, w: W2, h: 105.4, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[4] + 4, y: 152, w: W2 - 8, h: 7, text: 'THE RULES · OURS, NOT THE AZTECS’', color: 'ink' } },
    { add: { type: 'body', x: X[4] + 4, y: 160.5, w: W2 - 8, h: 90, columns: 2, ...small, size: 9.2, text: rules } },

    // the word search
    { add: { type: 'wordsearch', x: 10, y: RY, w: W2, h: 170, size: 13, seed: 4, showList: true, color: 'ink',
      title: 'WORD SEARCH · FROM NAHUATL',
      intro: 'Fourteen words English took from Nahuatl, the language of the Aztecs, nearly all by way of Spanish. Find them forwards, backwards, up, down and diagonally. Tomato was tomatl and coyote was coyotl; an ocelot, ocelotl, was a jaguar; guacamole was ahuacamolli, avocado sauce. Chocolate is the one argued over: it came from Nahuatl, but scholars disagree about which word.',
      words: 'CHOCOLATE, TOMATO, AVOCADO, GUACAMOLE, CHILLI, CHIPOTLE, COYOTE, OCELOT, AXOLOTL, MESQUITE, TAMALE, CHIA, COPAL, MEXICO' } },

    // the quiz
    { add: { type: 'kicker', x: X[2], y: RY, w: W2, h: 7, text: 'THE MEXICO QUIZ: FIFTEEN QUESTIONS', color: 'ink' } },
    { add: { type: 'body', x: X[2], y: RY + 9, w: W2, h: 160, columns: 2, size: 9.5, dropcap: false, indent: false, justify: false, text: quiz } },

    // the answers, across the foot
    { add: { type: 'kicker', x: 10, y: 431, w: 312, h: 7, text: 'ANSWERS', color: 'ink' } },
    { add: { type: 'body', x: 10, y: 439.5, w: 312, h: 25.5, columns: 6, ...small, text: answers } },

    // Moctezuma's game
    { add: { type: 'kicker', x: X[4], y: RY, w: W2, h: 7, text: 'THE EMPEROR’S GAME', color: 'ink' } },
    { add: { type: 'headline', x: X[4], y: RY + 8, w: W2, h: 16, size: 18, leading: 1.0, text: 'Moctezuma caught the cheat, and smiled' } },
    { add: { type: 'body', x: X[4], y: RY + 26, w: W2, h: 77, columns: 2, size: 9.5, dropcap: false, text: totoloc } },

    // the names
    { add: { type: 'box', x: X[4], y: 365, w: W2, h: 64, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[4] + 4, y: 369, w: W2 - 8, h: 7, text: 'SIX NAMES, SIX MEANINGS', color: 'ink' } },
    { add: { type: 'body', x: X[4] + 4, y: 377, w: W2 - 8, h: 17, columns: 1, size: 9.5, dropcap: false, indent: false, justify: false, text: namesIntro } },
    { add: { type: 'body', x: X[4] + 4, y: 396, w: 34, h: 32.5, columns: 1, size: 9.5, leading: 1.5, gap: 0, dropcap: false, indent: false, justify: false, text: names } },
    { add: { type: 'body', x: X[4] + 40, y: 396, w: W2 - 44, h: 32.5, columns: 1, size: 9.5, leading: 1.5, gap: 0, dropcap: false, indent: false, justify: false, text: meanings } },
  ],
};
