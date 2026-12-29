// Issue 007 · page 4 · COUNTED IN STRING · custom: the khipu, the accountant, and the cords read aloud.
// Sources, read at source: Acosta, Natural and Moral History of the Indies, Grimston's English (1604), Hakluyt Society 1880, pp. 406–408
// (verify-V2 Q4, page images seen): the eggs, the hen and the grass; "certaine testimony and register"; the confession khipu; the maize
// reckoning; "they passe vs". Garcilaso, Royal Commentaries (1609), tr. Markham vol. II (1871) VI.VIII–IX (issue006/dl-F/garcilaso2.txt):
// fringe, colours, places, "never more than nine", the good accountant, Quipu-camayu, four to thirty a village, "in fault or none",
// what was recorded, "numbers only, and not words", "from father to son", the Curacas and his mother. Locke, American Anthropologist 14
// (1912) (dl-F/locke1912.txt and page images, verify-V2 Q3): Huando, AMNH 8713, groups of four with a top cord that sums them, "used
// purely for numerical purposes", "irony of fate", footnote "discrepancy of 100 in count"; Smith's note "earliest known decimal notation";
// born 1539, Spanish cavalier, Inca princess (Locke p. 326). Markham, note 410 to Cieza (1864). Third Council of Lima, Actio III cap. 37
// (verify-V2 Q8; our translation). KB note on drawing 143: Wassén 1931 (verify-V2 Q1b). Cleveland 1940.469: c. 1400–1532, cotton and wool,
// CC0; "about a metre across" (verify-V2 Q2). Group b and cord d2 read alike on Locke's plate and table (verify-V2 Q3).

const story = `When an inspector came round to look into a Spanish officer’s conduct, the villagers of Peru did not bring receipts. They brought string. The priest José de Acosta described it in 1590, here in Edward Grimston’s English of 1604: “the Indians come with their small reckonings verified, saying, that in such a village they have given him so many egges which he hath not payed for, in such a house a henne, in another two burdens of grasse for his horse, and that he hath paied but so much mony, and remaineth debtor so much.” And that settled it: “it remaines for a certaine testimony and register.”
The string was a khipu, the Quechua word for a knot. The Incas had no writing, and kept their records in cords. A khipu was a thick cord with thinner ones hanging from it “in the manner of a fringe”, wrote Garcilaso de la Vega in 1609. The colour told you what was counted: “a yellow string referred to gold, a white one to silver, and a red one to soldiers.” The knots told you how many.
They were numbers in tens, as ours are, the highest place nearest the main cord and the units farthest away, “exactly in the way a good accountant places his figures to make a long addition sum”. There were “never more than nine” knots in a place, as the drawing below shows.
The keepers of the knots, the khipukamayuq, recorded the tribute of every household, the men who went to war and those who died in it, and each month’s births and deaths. Even the smallest village had four, all keeping the same count, to check one another. The Incas said “that where there were many all must be in fault or none”.
Garcilaso learned to read khipus as a boy. Born in Cusco in 1539, the son of a Spanish gentleman and an Inca princess, he was the one the chiefs wanted when they came to pay their tribute. “The strange Curacas asked my mother to order me to verify their accounts, because, being a suspicious people, they would not trust the Spaniards to deal fairly with them.”
By 1864, an English scholar wrote, every modern attempt to read the khipus found in tombs had failed. Then, in 1912, an American named Leland Locke studied a khipu from Huando, on the coast north of Lima. Its cords hang in groups of four, and through each group runs one more cord, which holds their total. Locke added up the four and found the fifth. The knots, he wrote, “were used purely for numerical purposes”. A note printed with his article called it “the earliest known decimal notation of the Western World”.
One group does not add up. Its four cords come to 1,517, but its top cord says 1,417. Locke found the scrap of an extra cord on the fourth string, and noted only “discrepancy of 100 in count”. Whether an accountant slipped, or the scrap explains it, nobody can now say.`;

const words = `Garcilaso, who read khipus himself, was firm: the knots held “numbers only, and not words”. Speeches and history were learned by heart and handed down “from father to son”.
Acosta saw something that puzzled him. “I did see a handfull of these strings, wherein an Indian woman carried written a generall confession of all her life, and thereby confessed herselfe as well as I could have done it in written paper.” The cords that differed from the rest, she told him, were “certaine circumstaunces which the sin required to be fully confessed”.
Locke found only numbers. “It may be that through the irony of fate no historical quipus, if they ever existed, have been preserved,” he wrote in 1912. Scholars are still arguing about it.`;

const corn = `The man in the drawing above holds a khipu, and at his feet is a board of twenty boxes with counters in them. Guaman Poma, who drew him around 1615, called him the chief accountant and treasurer. How the board worked is still argued over; one of the first modern explanations was offered in 1931.
Acosta watched sums done with grains of maize, and could hardly believe it. “It seemes a kinde of witchcraft,” he wrote, to see them “cast vp a hard account, wherein a good Arithmetitian would be troubled with his penne to make a division”. The grains moved from pile to pile, “without erring in any poynt”. His verdict: “for my parte, I think they passe vs in those things wherevnto they do apply themselves.”`;

const council = `In 1583 the Third Council of Lima, a gathering of the Church in Peru, turned to the khipus. Its Latin decree says that the Indians, “who knew no letters”, had instead of books “certain signs made of various cords”, which kept the memory of their old “rites, ceremonies and wicked laws”. The bishops were to see that all these “pernicious instruments” were done away with (our translation).
The order was aimed at the khipus of the old religion. It said nothing about accounts, and khipus for tribute, and even for confession, went on being used. Acosta, writing seven years later, describes both.`;

const X = [10, 62.67, 115.33, 168, 220.67, 273.33], W2 = 101.33, W4 = 206.67;
const RX = X[4], RW = W2;
const box = (y, h, kick, text, size = 9.2) => [
  { add: { type: 'box', x: RX, y, w: RW, h, border: 0.4, borderColor: 'ink', fill: '#f3eee2' } },
  { add: { type: 'kicker', x: RX + 4, y: y + 3, w: RW - 8, h: 7, color: 'red', text: kick } },
  { add: { type: 'body', x: RX + 4, y: y + 11, w: RW - 8, h: h - 13.5, columns: 1, size, leading: 1.38, dropcap: false, justify: false, text } }];

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'COUNTED IN STRING', sub: 'How the Incas kept an empire’s accounts in knots, and how the knots were read again' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 20, size: 48, text: 'Eggs, a hen, and grass for his horse' } },
    { add: { type: 'deck', x: 10, y: 59, w: 312, h: 12, size: 13,
      text: 'The Incas ran their empire without writing. They kept every count in knotted string, and long after they fell, villagers brought their knots to prove what a Spanish officer owed them.' } },
    { add: { type: 'image', x: 10, y: 74, w: W4, h: 163, img: 'p04-khipu', fit: 'cover',
      caption: 'An Inca khipu, made between about 1400 and 1532, of cotton and wool, laid out flat. It is about a metre across. The pendant cords fan out from the curved main cord, and the knots show as small dark lumps.',
      credit: 'THE CLEVELAND MUSEUM OF ART, GIFT OF JOHN WISE · CC0' } },
    { add: { type: 'image', x: RX, y: 74, w: RW, h: 156, img: 'p04-poma', fit: 'cover',
      caption: '“Chief accountant and treasurer”, holding a khipu, drawn by Felipe Guaman Poma de Ayala around 1615. Bottom left, his counting board.',
      credit: 'DRAWING 143, NUEVA CORÓNICA Y BUEN GOBIERNO · ROYAL DANISH LIBRARY · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: 10, y: 242, w: W4, h: 116, columns: 4, size: 9.4, leading: 1.36, dropcap: true, text: story } },
    { add: { type: 'image', x: 10, y: 362, w: W4, h: 103, img: 'p04-reading', fit: 'cover',
      caption: 'Two readings, drawn after Leland Locke’s diagram of the Huando khipu in 1912. Left, one cord: 3 hundreds, 1 ten and a long knot of 9 turns. Right, his group b.',
      credit: 'DRAWING: THE WORLD POST, AFTER L. L. LOCKE, AMERICAN ANTHROPOLOGIST, 1912' } },
    ...box(234, 75, 'NUMBERS, OR WORDS?', words),
    ...box(313, 75, 'COUNTING WITH CORN', corn),
    ...box(392, 73, 'WHAT THE CHURCH ORDERED IN 1583', council)
  ]
};
