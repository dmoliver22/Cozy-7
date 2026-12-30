// Issue 009 · page 14 · THE TABLE: githeri, the breakfast of an election morning; the recipe inside a pot; the pot on three stones, which hold the
// railway fares of 1906, the month ahead (September 2027) and what an hour's work buys (dated, end of 2026).
// Sources (research_notes/V6, 2, 3 and 5; H, stories 3 to 5):
// - The Standard (Nairobi), 11 Aug 2017, first paragraph read at source: Kamotho, 41, city cleaner, up at midnight, Imara Primary School, Dandora.
//   12 Aug 2017, page read this session: headline "How a man holding his precious githeri managed to unite all Kenyans", by Abong'o.
// - W. S. and K. Routledge, With a Prehistoric People, 1910, p. 65, "Epitome of Kikuyu food", no. 4, scan text read: quoted exactly.
// - M. W. H. Beech, Aids to the Study of Ki-Swahili, 1918, p. 131, no. 12: the riddle, exact.
// - FAO, technical note on Kenya tea, July 2013, p. 4: tea from India in 1903.
// - Handbook for East Africa, Uganda & Zanzibar, 1906, p. 168, page seen: times, fares, footnote. Porter, "roughly speaking, £1 per mensem"; Rs 15 = £1.
//   Three strips of the page are shown (the heading, Mombasa, Athi River and Nairobi); the caption says so.
// - Sun and Moon: our calculation (ephem), run twice. Nairobi, metre stick at the Sun's highest: 16.9, 7.6, 2.1 and 0.1 cm.
// - Prices "as reported": KNBS, Nov 2026; wage order of 2026, 161.34 an hour in the big cities; train 2026. Dollar and inflation: Central Bank of Kenya.
// The recipes are ours. Not printed: anything of Martin Kamotho's private life since; the photographer's name; the planter of the first tea.
const X = 10, Y = 130;
const STORY = `Martin Kamotho got up at midnight. It was 8 August 2017, election day, and he wanted to be one of the first to vote at Imara Primary School in Dandora, Nairobi. He was 41, and he cleaned the city’s streets.
It is a long wait for the doors to open, and he had brought something to eat: githeri, which is maize and beans boiled together, in a bag. Somebody took a picture of him holding it.
That week the whole country was waiting for the count. It fell in love with the picture instead. They called him Githeri Man, and The Standard of Nairobi said that he had “managed to unite all Kenyans”.
He had packed the right thing. In 1910 two visitors to the Kikuyu, the Routledges, made a list of what people cooked. One dish was a stiff cake of grain and whole beans, boiled. “It is eaten hot or cold,” they wrote, “and is a favourite food to carry on a journey.”`;
const NEED = `2 tins (400 g each) of red kidney beans, or 250 g dried
400 g white maize, cooked, or frozen sweetcorn
2 tablespoons of oil
1 large onion, chopped
2 cloves of garlic
3 tomatoes, chopped
2 potatoes and 2 carrots, in small cubes
300 ml water
1 teaspoon of salt
150 g kale or cabbage, shredded finely`;
const METHOD = `Dried beans first. Soak them overnight, and throw that water away. Boil them hard in fresh water for ten minutes, then gently for about an hour, until they are soft. Do not skip the hard boil: half-cooked kidney beans can make you ill. Tinned beans need none of this.
Fry the onion in the oil for eight minutes, until it is golden. Add the garlic, and a minute later the tomatoes. Give them five minutes.
Add the potatoes, the carrots, the salt and the water. Put on the lid for fifteen minutes.
Add the beans and the maize, and cook for ten minutes more. Stir in the greens for the last three.
In the old way, dried maize and beans cook together for hours, and that is all there is in the pot. The rest is how it is made in town. Like most stews, it is better tomorrow.`;
const TEA = `Boil 500 ml of water with four teaspoons of black tea and a crushed thumb of ginger. After three minutes add 500 ml of milk and four teaspoons of sugar. Bring it back to the boil, and watch it, because it climbs. Strain.
The milk is boiled with the tea, not added after. Tea came to Kenya from India in 1903. The country has not stopped drinking it since.`;
const TRAIN = `The train left Mombasa at eleven, three days a week, and reached Nairobi at a quarter past eleven the next morning. The best seat was 61 rupees 5 annas. In the last column are horses and mules, in horse boxes: 81 rupees 12 annas.
Third class was 10 rupees 4 annas. That was about two-thirds of what a porter earned in a month.
“The Railway does not guarantee punctuality,” says the foot of the page, “but every endeavour will be made to ensure it.”`;
const NOON = `Stand a metre stick in the sun in Nairobi and watch its shadow at midday. On Sunday 26 September, at 12.24, it is one millimetre long. On the equator, at Nanyuki, that happens on Thursday the 23rd, also at 12.24.
Why not at twelve? Because Kenya keeps the time of a line farther east.
The Moon is full on the 16th, at 2.03 in the morning, and new on the 30th. Mercury, the shy planet, stands in the west after sunset all month. From Kenya it is easy to see.`;
const WORK = `In 2026 the lowest legal wage for a labourer in Kenya’s big cities was reported as 161.34 shillings an hour. This is how long that person works for each of these.
Food and fuel: November 2026, as reported. Train: the cheapest seat from Nairobi, 2026. A US dollar was about 130 shillings in December 2026, and prices had risen 7.6 per cent in a year. The wage is before a housing allowance of 15 per cent.`;
const W = '#ffffff', L = '#f2d7d3';
const stone = (x, y, kick, head, hh, size = 21) => [
  { add: { type: 'kicker', x, y, w: 80, h: 5, color: '#B5121B', style: 'plain', text: kick } },
  { add: { type: 'headline', x, y: y + 5.5, w: 80, h: hh, size, leading: 1.04, text: head } },
];
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE TABLE', sub: 'Maize, beans and three stones' } },
    { add: { type: 'image', x: 10, y: 38, w: 101.33, h: 85, img: 'p14-grain', fit: 'cover', caption: 'Nandi women crushing grain, before 1909. Photograph: Rayne.', credit: 'A. C. HOLLIS, THE NANDI · PUBLIC DOMAIN' } },
    { add: { type: 'headline', x: 115.33, y: 38, w: 206.67, h: 20, size: 39.5, leading: 1, text: 'The most popular man in the queue' } },
    { add: { type: 'body', x: 115.33, y: 60, w: 206.67, h: 66, columns: 4, gutter: 4, size: 12, leading: 1.36, justify: false, dropcap: true, text: STORY } },
    { add: { type: 'image', x: X, y: Y, w: 312, h: 335, img: 'p14-hearth', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'headline', x: 40, y: Y + 4, w: 252, h: 10, size: 20, leading: 1, align: 'center', color: W, text: '“My children are three: if one goes away the other two are no use.”' } },
    { add: { type: 'body', x: 99, y: Y + 19, w: 160, h: 7, columns: 1, size: 10, leading: 1.3, justify: false, dropcap: false, color: L, text: 'A riddle from Mombasa, written down in 1918. The answer is holding up this pot.' } },
    { add: { type: 'headline', x: 60, y: Y + 43, w: 212, h: 26, size: 58, leading: 1, align: 'center', color: W, text: 'Githeri for four' } },
    { add: { type: 'body', x: 31, y: Y + 73, w: 58, h: 96, columns: 1, size: 11.8, leading: 1.36, justify: false, dropcap: false, color: W, text: NEED } },
    { add: { type: 'body', x: 97, y: Y + 73, w: 126, h: 96, columns: 2, gutter: 6, size: 11.6, leading: 1.36, justify: false, dropcap: false, color: W, text: METHOD } },
    { add: { type: 'headline', x: 231, y: Y + 72, w: 66, h: 19, size: 24, leading: 1.04, color: W, text: 'And tea, all\nin one pot' } },
    { add: { type: 'body', x: 231, y: Y + 93, w: 60, h: 76, columns: 1, size: 11.6, leading: 1.36, justify: false, dropcap: false, color: W, text: TEA } },
    ...stone(19, 327, 'THE FARES OF 1906', 'A horse paid more\nthan first class', 17),
    { add: { type: 'image', x: 19, y: 351, w: 80, h: 31.6, img: 'p14-table', fit: 'cover', caption: 'Cut from the timetable: heading, Mombasa, Nairobi.', credit: '' } },
    { add: { type: 'body', x: 19, y: 388, w: 80, h: 73, columns: 2, gutter: 4, size: 10.2, leading: 1.34, justify: false, dropcap: false, text: TRAIN } },
    ...stone(126, 337, 'THE MONTH AHEAD: SEPTEMBER 2027', 'Noon without a shadow', 9.5),
    { add: { type: 'image', x: 126, y: 353, w: 80, h: 35, img: 'p14-noon', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 126, y: 391, w: 80, h: 70, columns: 2, gutter: 4, size: 9.9, leading: 1.34, justify: false, dropcap: false, text: NOON } },
    ...stone(233, 327, 'WHAT THINGS COST, IN SHILLINGS', 'A kilo of sugar is\nan hour’s work', 17),
    { add: { type: 'image', x: 233, y: 353, w: 80, h: 44, img: 'p14-work', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 233, y: 400, w: 80, h: 61, columns: 2, gutter: 4, size: 9.9, leading: 1.34, justify: false, dropcap: false, text: WORK } },
  ],
};
