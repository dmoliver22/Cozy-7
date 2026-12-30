// Issue 008 · page 15 · GAMES & ACTIVITIES: Akbar's chaupar, with a board to play on and the 1832 rules with coins for cowries;
// Kaprekar's 6174; a word search of words from pages 13 and 14; a quiz on this issue. Answers upside down.
// Sources:
// - Ain-i-Akbari, vol. I, tr. H. Blochmann (Calcutta, 1873), Ain 29, "The game of Chaupar", pp. 303-304 (OCR read for this
//   page): "From times of old, the people of Hindustan have been fond of this game"; sixteen pieces, four of each colour; three
//   dice, the four long sides "marked with one, two, five, and six dots"; the board; "generally played by four players, of whom
//   two play against the other two"; "As long as a player keeps two of his pieces together, the adversary cannot throw them
//   out"; four pieces home, "he throws, when his turn comes, for his companion"; the substitute: two per cent of winnings, one per
//   cent of losses; "If a player drops one of his pieces, or any of the players be late or inattentive, he is fined one rupee.
//   But a fine of a muhur is exacted if any one prompts the other, or moves his pieces over too many fields, or tries to get two
//   throws"; "Formerly many grandees took part in this game; there were often as many as two hundred players, and no one was
//   allowed to go home before he had finished sixteen games, which in some cases lasted three months. If any of them lost his
//   patience and got restless, he had to drink a cup of wine. Superficially considered, all this is mere play; but His Majesty
//   has higher aims: he weighs the talents of a man, and teaches kindness." Chandal Mandal, "invented by His Majesty": sixteen
//   parallelograms "in a circular form round a centre", sixty-four pieces, sixteen players. Muhurs are gold ("gold muhurs",
//   Blochmann's own text); the dam is copper, "the fortieth part of the rupee" (Ain 10).
// - Blochmann's own note to Plate XVII (F-regulars A2, primary for Blochmann's statement): boards "made of inlaid stones on the
//   ground in an open court yard, as in Fathpur Sikri, and slave girls were used instead of pieces". Not in Abu'l-Fazl.
// - Culin, Chess and Playing-Cards (1898), pp. 852-854, quoting Herklots, Qanoon-e-Islam (London, 1832): the board, the start,
//   the road "contrary to the sun", the twelve forts, the throws, "each goes on until he throws a two, three, or four",
//   "If the same number be thrown thrice successively, it does not count", the exact throw home, "generally played with six
//   cowries, making the highest throw twenty-five ... hence it is termed Pachisi (from pachis, twenty-five)", two players with
//   eight pieces each, "The game continues till three of the players get out. They never play for money."
// - The drawing: Cleveland Museum of Art 1936.683, "Couple Playing Chaupar on a Terrace", c. 1790-1800, India, Pahari, Kangra
//   school; drawing with red ochre underdrawing, 19.4 x 13.2 cm; CC0 (archive.org clevelandart-1936.683-couple-playing-chaup).
// - Kaprekar: our own calculation (drawings/p15_kaprekar.py header). The name "Kaprekar's constant" only; his dates and job are
//   via search and are not printed.
// - The quiz answers are taken from this issue's own pages. Nain Singh's rosary: 100 beads, a bead every hundredth pace, 2,000
//   paces to the mile (page 11), so one round of the rosary is 10,000 paces, 5 miles (our arithmetic).
// - Word search: page 13's glossary (19 entries less HOBSON-JOBSON and COT) and khichri from page 14.
// - The rice on the chessboard: labelled a legend; 2^64 - 1 = 18,446,744,073,709,551,615 (Python).
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33;

const story = `“From times of old, the people of Hindústán have been fond of this game.” So Abu’l-Fazl began his account of chaupar in the Ain-i-Akbari (page 14). It was played with sixteen pieces, four of each colour, on a cross of four arms, each of “twenty-four equal spaces in three rows”. Four played, two against two, with three long dice.
At Akbar’s court the game could go on and on. “Formerly many grandees took part in this game; there were often as many as two hundred players, and no one was allowed to go home before he had finished sixteen games, which in some cases lasted three months. If any of them lost his patience and got restless, he had to drink a cup of wine.”
This was not mere play, Abu’l-Fazl insisted. The emperor “weighs the talents of a man, and teaches kindness.” Akbar invented a bigger game too, chandal mandal: sixteen players, sixty-four pieces, sixteen arms set round a circle.
It is often said that at Fatehpur Sikri, Akbar’s city near Agra, slave girls stood in for the pieces on a board laid in a courtyard. Abu’l-Fazl does not say so. The story comes from his translator, H. Blochmann, in 1873.
Across India the same cross was played with cowrie shells instead of dice. It was called pachisi, from pachis, twenty-five, the highest throw. The rules on the left follow G. A. Herklots, who wrote them down in 1832.`;

const rules = `Our rules, after Herklots, 1832.
1. Each player has four pieces. Take turns to throw six coins, and count the heads: the table is in the top corner of the board.
2. A new piece starts on the square of your middle row next to home, which counts as the first square of the throw. Pieces travel out down your middle row, round the whole board along the outer rows, and back up your middle row into home: follow the red road.
3. Move any one of your pieces by the whole throw. After a 6, 10, 12 or 25, throw again; after a 2, 3 or 4, your turn ends. The same number three times running does not count.
4. Land on an opponent’s piece and it goes back to the start. A piece on a fort, the pink squares with a cross, is safe, and nobody may land on it.
5. To go into home you need the exact number.
6. When all your pieces are home, throw for your partner. The first pair with all eight pieces home wins.`;

const house = `Abu’l-Fazl set down the court’s own rules too.
Drop a piece, or be late or inattentive: a fine of one rupee.
Prompt another player, move a piece too far, or try to get two throws: a fine of a muhur, a gold coin.
Keep two of your pieces together and nobody can knock them off.
Leave the game, and you may name someone to play for you. He keeps two per cent of what he wins for you, and pays one per cent of what he loses.`;

const numbers = `Take any number of four digits that are not all the same: a year will do. Write its digits largest first, then smallest first, keeping any zeros, and take the smaller from the larger. Do the same with the answer. Within seven steps you will reach 6174, and there you stay. It is known as Kaprekar’s constant, after the Indian mathematician D. R. Kaprekar.`;

const tryit = `Try 1947, the year on page 1, and 1729, the taxi on page 4. One of them takes the longest road of all. With three digits, every number ends at 495.
And a legend often told about chess: its inventor asked for one grain of rice on the first square, two on the second, four on the third, doubling every square to the sixty-fourth. The whole board comes to 18,446,744,073,709,551,615 grains.`;

const quiz = `Every answer is in this issue, and upside down below.
1. In which city was Gandhi on 15 August 1947?
2. What did India’s highest mountain go by in the survey’s books?
3. How did Nain Singh keep count of his paces?
4. One round of his rosary: how many miles?
5. What did the living bridges of the Khasi hills grow from?
6. How much rain fell at Cherrapunji in August 1841?
7. How many garlands a day did the garden at Gwalior owe its temple?
8. What number was on the taxi that took Hardy to see Ramanujan?
9. What did Anandibai Joshee sell to pay her fare?
10. In which English seaside town did a surgeon from Patna teach shampooing?
11. What did Subandhu’s rainy season use for chessmen?
12. Akbar’s khichri: how many dishes?`;

const answers = `1. Calcutta (page 2). 2. Peak XV (page 10). 3. On a rosary of 100 beads, a bead every hundredth pace (page 11). 4. Five: 10,000 paces at 2,000 to the mile. 5. The roots of living trees (page 5). 6. Twenty-two feet (page 5). 7. Fifty (page 6). 8. 1729 (page 4). 9. Her bangles (page 12). 10. Brighton (page 13). 11. Frogs (page 3). 12. Seven (page 14).
6174: 1947 takes five steps (8262, 6354, 3087, 8352, 6174). 1729 takes seven, the most there is (8442, 5994, 5355, 1998, 8082, 8532, 6174).`;

const small = { columns: 1, size: 9, leading: 1.34, gap: 0.45, dropcap: false, indent: false, justify: false };
const BY = 309;   // the bottom band

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'GAMES & ACTIVITIES', sub: 'Akbar’s chaupar to play, a number that always comes home, a word search and a quiz on this issue' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 18, size: 40, text: 'Sixteen games before anyone could go home' } },
    { add: { type: 'deck', x: 10, y: 57.5, w: 312, h: 12, size: 13, text: 'At Akbar’s court the grandees played chaupar on a board shaped like a cross, sometimes for three months on end. Here is the board, with the rules written down in 1832 and six coins in place of cowrie shells.' } },

    // the board
    { add: { type: 'kicker', x: 10, y: 72, w: 154, h: 6, color: 'red', text: 'PLAY IT · CHAUPAR, OR PACHISI' } },
    { add: { type: 'image', x: 10, y: 79, w: 154, h: 154, img: 'p15-board', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'box', x: 10, y: 236, w: 154, h: 69, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 13, y: 239, w: 148, h: 6, color: 'ink', text: 'HOW TO PLAY' } },
    { add: { type: 'body', x: 13, y: 246, w: 148, h: 57, ...small, columns: 2, gutter: 4, size: 8.8, text: rules } },

    // the story
    { add: { type: 'kicker', x: X[3], y: 72, w: 48.67, h: 6, color: 'red', text: 'AT AKBAR’S COURT' } },
    { add: { type: 'body', x: X[3], y: 79, w: 48.67, h: 226, columns: 1, size: 9.2, leading: 1.38, dropcap: true, text: story } },

    // the drawing and the house rules
    { add: { type: 'image', x: X[4], y: 72, w: W2, h: 163, img: 'p15-chaupar', fit: 'cover',
      caption: 'A couple at chaupar on a terrace, the cross-shaped cloth board between them: a drawing from the hills, of the Kangra school, about 1790–1800, with its red underdrawing still showing.',
      credit: 'CLEVELAND MUSEUM OF ART · CC0' } },
    { add: { type: 'box', x: X[4], y: 239, w: W2, h: 66, fill: '#f2d7d3', border: 0 } },
    { add: { type: 'kicker', x: X[4] + 3, y: 242, w: W2 - 6, h: 6, color: 'ink', text: 'THE EMPEROR’S HOUSE RULES' } },
    { add: { type: 'body', x: X[4] + 3, y: 249, w: W2 - 6, h: 54, ...small, text: house } },

    { add: { type: 'rule', x: 10, y: BY - 2, w: 312, h: 2, orientation: 'h', style: 'double', thickness: 0.3 } },

    // the word search
    { add: { type: 'wordsearch', x: X[0], y: BY + 1, w: W2, h: 155, size: 14, seed: 8, showList: true, color: 'ink',
      title: 'WORD SEARCH · INDIA',
      intro: 'Seventeen words that English took from India (page 13) and one dish (page 14). They run forwards, backwards, up, down and diagonally.',
      words: 'BANGLE, BUNGALOW, CALICO, CHINTZ, CHIT, CURRY, DUNGAREE, JUGGERNAUT, JUNGLE, KEDGEREE, LOOT, PUNCH, PUNDIT, PYJAMAS, SHAMPOO, TEAPOY, THUG, KHICHRI' } },

    // numbers
    { add: { type: 'box', x: X[2], y: BY + 1, w: W2, h: 155, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
    { add: { type: 'kicker', x: X[2] + 3, y: BY + 4, w: W2 - 6, h: 6, color: 'red', text: 'NUMBERS · THE ROAD TO 6174' } },
    { add: { type: 'body', x: X[2] + 3, y: BY + 11, w: W2 - 6, h: 29, ...small, text: numbers } },
    { add: { type: 'image', x: X[2] + 3, y: BY + 42, w: 95, h: 76, img: 'p15-kaprekar', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: X[2] + 3, y: BY + 120, w: W2 - 6, h: 34, ...small, text: tryit } },

    // the quiz and the answers
    { add: { type: 'kicker', x: X[4], y: BY + 1, w: W2, h: 7, color: 'ink', text: 'THE INDIA QUIZ: TWELVE QUESTIONS' } },
    { add: { type: 'body', x: X[4], y: BY + 9, w: W2, h: 92, ...small, size: 9.2, text: quiz } },
    { add: { type: 'box', x: X[4], y: BY + 104, w: W2, h: 52, fill: '#f3eee2', border: 0 } },
    { add: { type: 'body', x: X[4] + 3, y: BY + 106, w: W2 - 6, h: 40, columns: 1, size: 8.0, leading: 1.28, gap: 0.25, dropcap: false, indent: false, justify: false, rotate: 180, text: answers } },
    { add: { type: 'kicker', x: X[4] + 3, y: BY + 148, w: W2 - 6, h: 6, color: 'red', rotate: 180, text: 'ANSWERS' } },
  ],
};
