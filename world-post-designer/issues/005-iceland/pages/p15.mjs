// Issue 005 · page 15 · GAMES & ACTIVITIES: tablut on a board drawn to play on, with Linnaeus's laws; King Heidrek's riddle; the
// Iceland quiz; a word search of English words from Old Norse; how to say þ, ð and æ. The answers are printed upside down.
// Sources, read directly this session:
//   Linnaeus, Lachesis Lapponica, tr. J. E. Smith (London, 1811), ii. 55-58 (Gutenberg text): "a checkered board, and twenty-five
//     pieces"; the king's "royal castle", "to which no other person can be admitted"; eight Swedes, sixteen Muscovites; laws 1-12
//     (rook moves, no jumping, "raichi" and "tuichu", capture between two enemies "except the king", the king taken by four round
//     the castle or by three beside it). The entry follows his diary for 21 July [1732].
//   H. J. R. Murray, A History of Chess (Oxford, 1913), pp. 444-446: hnefatafl obsolete in Iceland soon after chess came,
//     "probably before the end of the thirteenth century"; Fiske gave the problem up "as insoluble"; the Hervarar saga riddles:
//     sixteen fair men against a king and eight dark men; tablut "extremely probable" to be hnefatafl; 81 squares.
//   G. Vigfusson and F. York Powell, Corpus Poeticum Boreale (Oxford, 1883), i. 86-91, "King Heidrek's Riddles": Woden disguised
//     as a blind wayfarer visits King Heidrek at Yule-tide; riddle 19 and its answer, "The pieces of a table (hnef-tafl)"; the
//     refrain "Read my riddle, O King Heidrek!"; the king's reply "Thy riddle is good, Guest the blind; it is soon read!".
//   W. W. Skeat, A Concise Etymological Dictionary (1911 impression) and E. Weekley, An Etymological Dictionary of Modern English
//     (1921): the fifteen words; window "wind-eye", húsbóndi, rannsaka "to search a house", ský "a cloud"; saga "introduced by
//     18 cent. antiquaries"; berserk introduced by Scott. Knife left out: the two dictionaries disagree.
//   The quiz answers are taken from this issue's own pages.
// General knowledge, hedged ("roughly"): the sounds of þ, ð, æ, j and ll; stress on the first syllable; "Ye Olde".
// Ours, and said so: who moves first; the king taken by four away from the castle; a capture counts only when the enemy moves in.
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W4 = 206.67;

const intro = `Long before chess reached the North, the Norse played hne\u00adfa\u00adtafl, a war game on a board, with a king at its heart. Icelanders played it too. Then chess came, and the old game was forgotten, probably before 1300, the chess historian H. J. R. Murray thought, and its rules with it. The scholar Willard Fiske spent years trying to work them out, and gave up.
One clue is a riddle in a saga (below). It tells of a lord guarded by dark pieces and attacked by fair ones. Murray read the riddles as sixteen fair men against a king and eight dark ones.
The other clue came from Lapland. In July 1732 the young Swedish botanist Carl Linnaeus watched the Saami play a game they called tablut, and wrote down its laws: a king, eight Swedes and sixteen Muscovites on a board of 81 squares. Murray thought it “extremely probable” that this tablut was the old hne\u00adfa\u00adtafl. It is the game on this board.
You need sixteen buttons or coins of one kind, eight of another, and a bigger one for the king.`;

const riddleIntro = `In King Heidrek’s saga the god Odin, disguised as a blind wayfarer, tests the king with riddles at Yule. One is about this game:`;
const riddle = `Who are the maids that fight weaponless around their lord; the brown ever sheltering, the fair ever attacking him? Read my riddle, O King Heidrek!`;
const riddleAnswer = `The king: “Thy riddle is good, Guest the blind; it is soon read!” The maids are the pieces of hnefatafl. Tr. Vigfusson and Powell, 1883.`;

const rules = `1. Put the king on his castle, the eight Swedes on the shaded squares and the sixteen Muscovites on the stitched squares. One player takes the king and the Swedes; the other, the Muscovites.
2. The two sides take turns. Linnaeus does not say who starts; we let the Muscovites go first.
3. Every piece, the king too, moves like a rook in chess: as far as you like along a row or a column, but never corner-wise, and never over another piece.
4. No piece but the king may ever stand on the castle.
5. A man caught between two enemies in a straight line is killed and taken off. The king cannot be taken that way. (We play that it counts only when the enemy moves in to close the trap.)
6. The king’s side wins if he reaches any square on the edge of the board. When he has a clear road to the edge, his player must call “raichi!”, and with two clear roads, “tuichu!”, for then his escape cannot be stopped.
7. The Muscovites win if they hold all four squares round the king in his castle. When he stands next to the castle, three are enough, with the castle closing the fourth side. Elsewhere Linnaeus does not say; we play four.`;

const quiz = `Every answer is somewhere in this issue. They are printed upside down below.
1. Roughly how much seawater did the people of Heimaey pour onto the lava in 1973?
2. For how many years was beer banned in Iceland, and on what date did it come back?
3. On which day of the week did Icelandic television go dark, and in what year did that stop?
4. How long was the crack that opened in the highlands in 1783, and who wrote it all down?
5. What was the first flowering plant on Surtsey, and in what year did it flower?
6. What did the lawspeaker Þorgeirr do before he gave his ruling, in the year 999 or 1000?
7. How did the first two manuscripts travel home from Copenhagen in April 1971?
8. What did Ingólfur throw into the sea as he sighted Iceland?
9. What was the name of the son Guðríður had in Vínland?
10. At Höfði in 1986, what did Reagan and Gorbachev argue about in the end?
11. Whom did Iceland elect president in 1980, and why was it a first?
12. On which rock were the last two great auks caught in June 1844?
Ten or more: you may set next month’s quiz. Six to nine: you read it properly. Fewer: read it again, which was the idea.`;

const answers = `1. About six million tonnes (page 2). 2. Seventy-four years; 1 March 1989, now Beer Day (page 3). 3. Thursday; 1987 (page 3). 4. 27 kilometres; Jón Stein\u00adgríms\u00adson, the provost of Síða (page 4). 5. Sea rocket, in 1967 (page 5). 6. He lay under his cloak all that day and the night after, and said not a word (page 6). 7. On a Danish warship, the Væd\u00adderen (page 7). 8. His high-seat pillars, the carved posts of his chieftain’s seat (page 10). 9. Snorri (page 10). 10. One word, “laboratory”: whether work on Reagan’s shield in space should be kept in the laboratory (page 11). 11. Vigdís Finn\u00adboga\u00addóttir, the first woman in the world chosen head of state by a national vote (page 12). 12. Eldey, “Fire Island”, off Iceland’s south-west tip (page 13).`;

const say = `Icelandic still writes two letters that English gave up.
Þ þ, thorn, sounds like the th in thin. Þingvellir is roughly THING-vet-lir.
Ð ð, eth, sounds like the th in this. It never begins a word: Síða is SEE-tha.
Æ æ sounds like the word eye. Lækjartorg, the square on page 12, is roughly LIKE-yar-torg.
Two more: j sounds like the y in yes, and ll is often said roughly as tl. Always put the weight on the first syllable.
English once had þ too. Early printers, short of a þ, used a y, which looked like it. That is why an old sign may say “Ye Olde”. It was always read “the”.`;

const small = { columns: 1, size: 9, leading: 1.34, gap: 0.35, dropcap: false, indent: false, justify: false };
const RY = 258;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'GAMES & ACTIVITIES', sub: 'The old Norse board game to play, a riddle from a saga, a quiz on this issue, and fifteen words English took from Old Norse' } },

    // the board
    { add: { type: 'image', x: 10, y: 38, w: W4, h: 215.4, img: 'p15-board', fit: 'contain',
      caption: 'A board for tablut, the game Linnaeus saw in Lapland, which may be the old Norse hnefatafl. Play on the page with buttons or coins, or copy it onto card. The starting squares follow the usual reading of his drawing.',
      credit: 'DRAWING: THE WORLD POST · AFTER LINNAEUS, 1732, AND MURRAY, 1913' } },

    // how to play
    { add: { type: 'kicker', x: X[4], y: 38, w: W2, h: 7, text: 'HOW TO PLAY · HNEFATAFL', color: 'ink' } },
    { add: { type: 'headline', x: X[4], y: 46, w: W2, h: 19, size: 22, leading: 1.0, text: 'A king, eight guards and sixteen enemies' } },
    { add: { type: 'body', x: X[4], y: 66, w: W2, h: 86, columns: 2, size: 9.5, dropcap: false, text: intro } },
    { add: { type: 'box', x: X[4], y: 155, w: W2, h: 46.5, fill: '#f2d7d3', border: 0 } },
    { add: { type: 'kicker', x: X[4] + 3, y: 158, w: W2 - 6, h: 6, color: 'red', text: 'THE RIDDLE · KING HEIDREK’S SAGA' } },
    { add: { type: 'body', x: X[4] + 3, y: 164.5, w: W2 - 6, h: 9.5, ...small, size: 8.6, gap: 0.1, text: riddleIntro } },
    { add: { type: 'deck', x: X[4] + 8, y: 174.5, w: W2 - 16, h: 14, size: 10.5, leading: 1.2, text: riddle } },
    { add: { type: 'body', x: X[4] + 3, y: 190, w: W2 - 6, h: 10, ...small, size: 8.6, gap: 0.1, text: riddleAnswer } },
    { add: { type: 'image', x: X[4], y: 204, w: W2, h: 49.4, img: 'p15-moves', fit: 'contain', caption: '', credit: 'DRAWING: THE WORLD POST · AFTER LINNAEUS’S LAWS' } },

    // the laws
    { add: { type: 'box', x: 10, y: RY, w: W2, h: 114, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 13, y: RY + 3, w: W2 - 6, h: 6, color: 'red', text: 'THE LAWS · AS LINNAEUS WROTE THEM DOWN' } },
    { add: { type: 'body', x: 13, y: RY + 9.5, w: W2 - 6, h: 102, ...small, text: rules } },

    // how to say it
    { add: { type: 'box', x: 10, y: RY + 118, w: W2, h: 89, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
    { add: { type: 'kicker', x: 13, y: RY + 121, w: W2 - 6, h: 6, color: 'red', text: 'HOW TO SAY IT · Þ, Ð AND Æ' } },
    { add: { type: 'body', x: 13, y: RY + 127.5, w: W2 - 6, h: 77, ...small, size: 9.5, leading: 1.42, gap: 0.5, text: say } },

    // the word search
    { add: { type: 'wordsearch', x: X[2], y: RY, w: W2, h: 207, size: 13, seed: 5, showList: true, color: 'ink',
      title: 'WORD SEARCH · FROM OLD NORSE',
      intro: 'Fifteen English words from Old Norse, the language of the Vikings and the mother of Icelandic. Find them forwards, backwards, up, down and diagonally. Most came with the Vikings who settled in England: window was vindauga, the “wind-eye”; husband, húsbóndi, the master of the house; to ransack was to search a house; and sky first meant a cloud. Geyser comes from Geysir (page 3). Saga came much later, with scholars in the 1700s, and berserk, the “bear-shirt”, through Walter Scott.',
      words: 'EGG, WINDOW, SKY, SKIN, SAGA, GEYSER, EIDER, HUSBAND, RANSACK, TAKE, THEY, UGLY, SKIRT, STEAK, BERSERK' } },

    // the quiz
    { add: { type: 'kicker', x: X[4], y: RY, w: W2, h: 7, text: 'THE ICELAND QUIZ: TWELVE QUESTIONS', color: 'ink' } },
    { add: { type: 'body', x: X[4], y: RY + 8.5, w: W2, h: 128, columns: 2, size: 9.5, dropcap: false, indent: false, justify: false, gap: 0.45, text: quiz } },

    // the answers, upside down
    { add: { type: 'box', x: X[4], y: RY + 140, w: W2, h: 67, fill: '#f3eee2', border: 0 } },
    { add: { type: 'body', x: X[4] + 3, y: RY + 142, w: W2 - 6, h: 57, columns: 2, size: 8.4, leading: 1.3, gap: 0.2, dropcap: false, indent: false, justify: false, rotate: 180, text: answers } },
    { add: { type: 'kicker', x: X[4] + 3, y: RY + 199.5, w: W2 - 6, h: 6, color: 'red', rotate: 180, text: 'ANSWERS' } },
  ],
};
