// Issue 002 · page 15 · GAMES & ACTIVITIES: word search, quiz, senet, hieroglyph alphabet.
// Facts: research_notes/games-words-senet-hieroglyphs.md.

const quiz = `Every answer is somewhere in this issue. Five easy, six harder, four for the experts. Answers at the foot of the page.
1. How many ships were trapped in the Great Bitter Lake in June 1967, and for how many years?
2. What does a subsidised loaf of baladi bread cost, and how many may each person buy a day?
3. What did the tomb-builders of Deir el-Medina shout as they walked past the checkpoint in year 29 of Ramesses III?
4. How many cubits did the Nile have to reach on the Roda column before the land tax could be collected?
5. How many men were hanged at Dinshaway in June 1906?
6. Which painting was stolen from the Mohamed Mahmoud Khalil Museum in 2010, and in which year had it been stolen before?
7. What was surprising about the whales of Wadi al-Hitan?
8. What fell on the fields of the western Delta on the morning of 28 June 1911?
9. Who wrote, in about AD 200: If you don't, I won't eat, I won't drink; there now!
10. Which two Scottish sisters brought the scrap of parchment that led Solomon Schechter to the Cairo Geniza?
11. Name the two lost oases that Ahmed Hassanein put on the map in 1923.
12. In whose honour was Pompey's Pillar really raised?
13. What did the river fail to do in 1064, 1200, 1201 and 1202?
14. Which founder of a museum is buried in its garden, and in which square?
15. In which city is the Strike Papyrus kept, and in which city are the love songs of Papyrus Chester Beatty I?`;

const senet = `Senet is one of the oldest board games in the world, and the one the Egyptians painted themselves playing for nearly three thousand years. Boards survive from the first dynasty of Egyptian kings, about 3100 BC, and the earliest picture of the game being played, in the tomb of the official Hesy-Ra, is some 4,600 years old. Queen Nefertari, wife of Ramesses the Great, is painted playing it in her tomb, around 1250 BC, against nobody. By then the game had become a picture of the soul's passage through the underworld, and the Book of the Dead has the dead play it against an invisible opponent.
The Egyptians never wrote the rules down, or if they did the papyrus has not turned up. What follows is the reconstruction published by Timothy Kendall in 1978, which most modern sets use.
You need a grid of 30 squares in three rows of ten, five coins each (heads for one player, tails for the other), and four flat sticks, or four more coins, to throw.
The track runs in an S: top row 1 to 10 left to right, middle row 11 to 20 right to left, bottom row 21 to 30 left to right. Both players travel the same way. Set up the coins alternately on squares 1 to 10: one player on 1, 3, 5, 7 and 9, the other on 2, 4, 6, 8 and 10. The player on square 1 begins.
Throw the four sticks and count the light sides (or heads) showing, 1 to 4; none showing counts 5. Move one piece forward that many squares. A throw of 1, 4 or 5 earns another throw; 2 or 3 ends your turn. If no forward move is legal you must move a piece backward; if that is impossible too, you lose the turn.
Never land on your own piece. Landing on a lone enemy swaps the two pieces. Two enemy pieces side by side protect each other, and three or more in a row form a wall nobody may pass.
Square 26, the House of Beauty, must be landed on exactly, and no piece may jump past it. Square 27, the House of Water, drowns a piece, which goes back to 15, the House of Rebirth, or the first free square below it. From 26, a throw of 5 carries a piece off the board; 2, 3 and 4 reach 28, 29 and 30, from which a piece can leave only with an exact 3, 2 or 1.
The first to bear off all five pieces wins. In the religious texts the game stood for the soul's safe passage into the next world. You may settle for the next game.`;

const answers = `Answers. 1. Fourteen ships, for eight years, from June 1967 to 1975 (pages 1 and 2). 2. Twenty piastres, a fifth of an Egyptian pound; five loaves a day (page 12). 3. We are hungry (page 11). 4. Sixteen cubits (page 13). 5. Four; another eight were flogged and twelve imprisoned (page 6). 6. Poppy Flowers, also called Vase with Viscaria, by Vincent van Gogh; first stolen in 1977 and recovered a decade later (page 1). 7. They had hind legs and feet (page 5). 8. About 10 kilograms of Mars, in some forty stones: the Nakhla meteorite (page 5). 9. Theon, a schoolboy of Oxyrhynchus, to his father (page 4). 10. Agnes Lewis and Margaret Gibson (page 7). 11. Arkenu and Uweinat (page 10). 12. The emperor Diocletian, by the prefect Publius, between AD 297 and 303 (page 14). 13. Rise. Those were years when the flood failed and famine followed (page 13). 14. Auguste Mariette, in the garden of the Egyptian Museum on Tahrir Square, Cairo (page 14). 15. Turin and Dublin (pages 11 and 14).
Write your name in hieroglyphs: the panel at the left gives the 24 signs Egyptologists call the alphabet, with the English letters they are usually matched to. Egyptian wrote no vowels and had no e, o, v or x and no separate l, so a modern name can only be approximated. The lion stood for l in the names of the Ptolemies and Cleopatra, which is how Champollion read them.
To write a name, pick the sign for each sound you hear, not each letter you write: Philip is f-i-l-i-p, and a double l needs only one lion. Names ran in a line, left to right or right to left, with the birds and animals facing the start of the line. A king's name went inside a loop of rope called a cartouche. You may give yourself one.
Not from Egypt, despite appearances: mummy comes from a Persian word for bitumen by way of Arabic; pyramid, sphinx and obelisk are Greek; papyrus is Greek too, of uncertain origin. Alchemy and chemistry are often traced to Khem, an old name for Egypt. The dictionaries call that unproven.`;

export default {
  template: 'games',
  section: 'GAMES & ACTIVITIES',
  wordsearch: [{
    title: 'WORD SEARCH: FOURTEEN WORDS ENGLISH OWES TO EGYPT',
    intro: 'Find them forwards, backwards, up, down and diagonally. Pharaoh and ebony came through Hebrew and Greek, adobe arrived from Spanish in the early 1700s, and ammonia was coined in 1782 after the salt of the temple of Amun.',
    words: 'PHARAOH, EBONY, ADOBE, OASIS, IBIS, ANKH, MASTABA, COPT, CANOPIC, DELTA, AMMONIA, IVORY, NATRON, BARGE',
    size: 13
  }],
  kicker: ['THE EGYPT QUIZ: FIFTEEN QUESTIONS'],
  body: [quiz, senet, answers],
  sectionhead: [null, { text: 'HOW TO PLAY: SENET, THE GAME OF PASSING' }],
  image: [{ img: 'p15-nefertari', treatment: 'none',
    caption: 'Queen Nefertari at the senet board, as painted in her tomb in the Valley of the Queens about 1250 BC, copied at half size by Nina de Garis Davies for the Metropolitan Museum, which acquired the painting in 1930. She plays against no one.',
    credit: 'FACSIMILE: NINA DE GARIS DAVIES · THE METROPOLITAN MUSEUM OF ART, NEW YORK · PUBLIC DOMAIN' }],
  stat: [{ number: '30', unit: 'squares', label: 'in three rows of ten, five pieces a side and four sticks to throw: everything senet needs.' }],
  _layout: [
    { find: { type: 'image', nth: 0 }, set: { h: 86 } },
    { remove: { type: 'stat', nth: 0 } },
    { add: { type: 'image', x: 10, y: 358, w: 101.33, h: 103, img: 'p15-alphabet', treatment: 'none', fit: 'contain',
      caption: 'The hieroglyphic alphabet as museum charts give it: 24 one-sound signs, after Gardiner (1927).',
      credit: 'DRAWING: THE WORLD POST' } }
  ]
};
