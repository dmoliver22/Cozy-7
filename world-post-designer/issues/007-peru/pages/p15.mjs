// Issue 007 · page 15 · GAMES & ACTIVITIES: two keepers' khipus to read and check; a relay logic puzzle; tie your own khipu;
// a word search; a quiz on this issue. Answers upside down.
// Sources: the khipu rules are page 4's (Locke 1912: single knots for hundreds and tens, a long knot of n turns for 2-9 in the
//   ones, a single knot for one, an empty place for zero, the highest place nearest the main cord; the top cord holds the total
//   of its group). Four keepers in even the smallest village, "all keeping the same count, to check one another" (page 4,
//   Garcilaso). The llama counts are invented for the game (drawings/p15_keepers.py). The knot key is page 3's drawing.
// The relay: Acosta (Grimston 1604) "sea-fish in Cusco, of two dayes old or little more" (page 5). The runners, their loads and
//   the clues are invented; one answer, and every clue is needed (checked by brute force this session).
// The word search: page 3 ("jerky", condor, puma, llama, pampa, coca, guano; alpaca from paco with Arabic al-; potato from
//   batata, "a Caribbean word", not Quechua). Grid: the designer's generator, 14 x 14, seed 7 (all 19 words placed).
// The quiz answers are taken from this issue's own pages.
// Counting: C. R. Markham, Contributions towards a Grammar and Dictionary of Quichua (London, 1864), p. 34, "NUMERALS" (archive.org
//   contributionstow00mark, OCR read: 1 Huc ... 10 Chunca, 20 Yscay chunca, 30 Quimsa chunca, 40 Ttahua chunca, 100 Pachac,
//   1,000 Huaranca). The storehouses: Guaman Poma, drawing 132, manuscript p. 335 [KB 337], KB caption "Storehouses of the Inka,
//   qullqa" (research_notes/verify-V2-inca-potato.md); the archive.org scan of the manuscript, leaf 337; the figure at left is
//   labelled "topa ynga yupanqui".
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33;

const keepers = `Every Inca village kept its count more than once, so that the keepers of the knots could check one another (page 4). Here are two keepers’ khipus of the same four counts: the llamas sent by four villages, A, B, C and D, and on each khipu a top cord that holds the total.
1. Read the first keeper’s khipu. How many llamas did each village send? Do the four cords add up to the top cord?
2. The second keeper hung the cords in a different order, and made one mistake. Which village’s cord is wrong, and what did the keeper tie by mistake?
The answers are upside down at the foot of the page.`;

const relay = `The runners brought the Inca sea fish in Cusco “of two dayes old or little more”, wrote Acosta (page 5). Four runners, Amaru, Waman, Kuntur and Uturunku, ran the four legs of a relay from the coast up to Cusco. Each carried one thing on his leg: a fish, a khipu, a bag of coca leaves or a feather. Who ran which leg, carrying what?
1. The fish came up from the sea, so it was carried on the first leg.
2. Kuntur ran the last leg into Cusco.
3. Amaru ran the leg just before the runner with the feather.
4. Waman carried neither the khipu nor the coca.
5. The khipu was not carried on either of the two middle legs.
6. The coca came on the leg straight after the feather.`;

const make = `You need a thick string or a shoelace for the main cord, and some thinner strings.
1. Tie the thin strings to the main cord so that they hang like a fringe.
2. Choose a number for each: your age, your house number, the day of the month.
3. Work down each string from the main cord: a place for hundreds, then tens, then ones, with a gap between.
4. For hundreds and tens, tie that many plain knots close together.
5. For the ones, tie one long knot: make a loose knot, but wind the end round the string as many times as the number, two to nine, before you pull it tight. For one, tie a single knot. For nought, tie nothing.
6. Tie a top cord with the total, and ask someone to check your sums. That is what the keepers did.`;

const quiz = `Every answer is somewhere in this issue. They are printed upside down below.
1. Who led Hiram Bingham into the ruins of Machu Picchu?
2. What did Anacleto Álvarez call the bear cub he shot?
3. What does Rimac, the river that gave Lima its name, mean?
4. What is on the dish in the middle of the Last Supper in Cusco Cathedral?
5. How fresh was the sea fish the runners brought to Cusco?
6. What is chuño, and what makes it?
7. Which airport is named after the first man to fly over the Alps?
8. Why did the seamen of Paita call their current the Niño?
9. Besides the survivors, what was saved at Yungay, according to Peru’s state news agency?
10. What did the cows of Puno do for their dinner?
11. What was thrown to the crowd in Lima on 28 July 1821?
12. In the pieman’s game, who picked the winning pie?
Twelve: you could keep the Inca’s accounts. Eight or more: well read. Fewer: read it again, which was the idea.`;

const answers = `1. A small boy, Toribio Richarte’s son (page 1). 2. “A little animal, just like a cat” (page 2). 3. “He who speaks” (page 3). 4. A roast guinea pig, a cuy (page 3). 5. “Of two dayes old or little more” (page 5). 6. Potatoes freeze-dried by the frost of the mountains (page 6). 7. Lima’s international airport, Jorge Chávez (page 7). 8. Because it shows itself after Christmas; the Niño is the Christ Child (page 10). 9. A bus, a Christ and four palm trees (page 11). 10. They waded into Lake Titicaca and dived (page 12). 11. Silver medals (page 13). 12. A fly (page 14).
The khipus: A 132, B 47, C 205, D 28. They add up to 412, and so does each top cord. The second keeper’s cords add up to 457. Village C is wrong: 250, five knots in the tens, where the first keeper has 205, a long knot of five turns in the ones and nothing in the tens.
The relay: leg 1 Amaru, with the fish; leg 2 Waman, the feather; leg 3 Uturunku, the coca; leg 4 Kuntur, the khipu.
Forty: ttahua chunca, four tens.`;

const count = `Quechua counts in tens, as the khipus do. Here are the numbers as the English scholar Clements Markham printed them in 1864:
1 huc · 2 yscay · 3 quimsa · 4 ttahua · 5 pichca
6 socta · 7 canchis · 8 pussac · 9 yscun · 10 chunca
Twenty is yscay chunca, two tens, and thirty quimsa chunca. A hundred is pachac and a thousand huaranca. How would you say forty?`;

const small = { columns: 1, size: 9, leading: 1.34, gap: 0.4, dropcap: false, indent: false, justify: false };
const RY = 192;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'GAMES & ACTIVITIES', sub: 'Two khipus to check, a relay to solve, a khipu to tie, a word search and a quiz on this issue' } },

    // the khipu puzzle, across the page
    { add: { type: 'kicker', x: 10, y: 38, w: 312, h: 7, text: 'THE PUZZLE · READ THE KNOTS', color: 'ink' } },
    { add: { type: 'headline', x: 10, y: 46, w: 312, h: 12, size: 26, leading: 1.0, text: 'Two keepers counted the same llamas. One of them tied a knot wrong' } },
    { add: { type: 'body', x: 10, y: 60, w: 312, h: 22, columns: 3, gutter: 5, size: 9.4, dropcap: false, indent: false, justify: false, gap: 0.4, text: keepers } },
    { add: { type: 'image', x: 10, y: 84, w: 312, h: 100, img: 'p15-keepers', fit: 'contain', treatment: 'none', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'byline', x: 230, y: 184.5, w: 92, h: 4, size: 5.5, color: '#6b665c', font: 'label', text: 'DRAWING: THE WORLD POST · THE COUNTS ARE INVENTED FOR THE GAME' } },
    { add: { type: 'rule', x: 10, y: 188, w: 312, h: 3, orientation: 'h', style: 'double', thickness: 0.3 } },

    // the relay
    { add: { type: 'box', x: 10, y: RY + 2, w: W2, h: 147, fill: '#f2d7d3', border: 0 } },
    { add: { type: 'kicker', x: 13, y: RY + 5, w: W2 - 6, h: 6, color: 'red', text: 'LOGIC · THE FISH FOR THE INCA' } },
    { add: { type: 'body', x: 13, y: RY + 12, w: W2 - 6, h: 72, ...small, size: 9.2, leading: 1.34, text: relay } },
    { add: { type: 'image', x: 13, y: RY + 86, w: W2 - 6, h: 60, img: 'p15-grid', fit: 'contain', treatment: 'none', showCaption: false, caption: '', credit: '' } },

    // tie your own
    { add: { type: 'box', x: 10, y: RY + 153, w: W2, h: 120, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
    { add: { type: 'kicker', x: 13, y: RY + 156, w: W2 - 6, h: 6, color: 'red', text: 'MAKE IT · TIE YOUR OWN KHIPU' } },
    { add: { type: 'image', x: 19.67, y: RY + 164, w: 82, h: 17, img: 'p03-knotkey', fit: 'fill', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 13, y: RY + 184, w: W2 - 6, h: 87, ...small, size: 9.2, leading: 1.34, gap: 0.4, text: make } },

    // the word search
    { add: { type: 'wordsearch', x: X[2], y: RY + 2, w: W2, h: 182, size: 14, seed: 7, showList: true, color: 'ink',
      title: 'WORD SEARCH · PERU',
      intro: 'Nineteen words from this issue. Find them forwards, backwards, up, down and diagonally. Some came into English from Quechua, the language of the Incas (page 3): jerky, from ch’arki, dried meat; condor, puma, llama, pampa, coca and guano, from huanu, dung; and alpaca, the Quechua paco with the Arabic al-, “the”, stuck on the front in Spain. One only looks as if it belongs with them. Potato came from batata, a Caribbean word for the sweet potato. In Quechua, and in Peru, a potato is a papa.',
      words: 'LLAMA, ALPACA, VICUNA, CONDOR, PUMA, GUANO, PAMPA, COCA, QUINOA, JERKY, INCA, KHIPU, CHASQUI, CUSCO, LIMA, ANDES, TITICACA, CEVICHE, POTATO' } },

    { add: { type: 'image', x: X[2], y: RY + 187, w: W2, h: 86, img: 'p15-poma', fit: 'cover', treatment: 'none',
      caption: '“Storehouses of the Inka”, drawn by Felipe Guaman Poma de Ayala around 1615. The Inca, left, points; an official holds out a khipu.',
      credit: 'DRAWING 132 · ROYAL DANISH LIBRARY · PUBLIC DOMAIN' } },

    // the quiz
    { add: { type: 'kicker', x: X[4], y: RY + 2, w: W2, h: 7, text: 'THE PERU QUIZ: TWELVE QUESTIONS', color: 'ink' } },
    { add: { type: 'body', x: X[4], y: RY + 10.5, w: W2, h: 114, columns: 2, size: 9.6, dropcap: false, indent: false, justify: false, gap: 0.5, text: quiz } },

    // the answers, upside down
    { add: { type: 'box', x: X[4], y: RY + 128, w: W2, h: 60, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
    { add: { type: 'kicker', x: X[4] + 3, y: RY + 131, w: W2 - 6, h: 6, color: 'red', text: 'SAY IT · COUNT IN QUECHUA' } },
    { add: { type: 'body', x: X[4] + 3, y: RY + 138, w: W2 - 6, h: 48, ...small, size: 9.0, leading: 1.34, gap: 0.4, text: count } },
    { add: { type: 'box', x: X[4], y: RY + 192, w: W2, h: 81, fill: '#f3eee2', border: 0 } },
    { add: { type: 'body', x: X[4] + 3, y: RY + 194, w: W2 - 6, h: 69, columns: 2, size: 8.2, leading: 1.28, gap: 0.25, dropcap: false, indent: false, justify: false, rotate: 180, text: answers } },
    { add: { type: 'kicker', x: X[4] + 3, y: RY + 265, w: W2 - 6, h: 6, color: 'red', rotate: 180, text: 'ANSWERS' } },
  ],
};
