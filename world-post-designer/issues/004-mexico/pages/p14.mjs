// Issue 004 · page 14 · THE TABLE: maize cooked with lime, cacao beans as money, the month ahead and what things cost.
// Sources, read directly:
//   FAO, Maize in human nutrition (Food and Nutrition Series 25, Rome 1992), fao.org/4/t0395e: maize reached Europe through
//     Spain at the end of the fifteenth century and spread round the Mediterranean (ch. 1); the process "as carried out in
//     Mexico": maize in about 1% lime solution, heated to 80 C for 20-45 minutes, left to stand overnight, the liquor poured
//     off and the nixtamal washed two or three times to remove the seed-coats and excess lime; originally ground with a flat
//     stone; masa (ch. 4); niacin in maize "bound and therefore not available"; pellagra "prevalent in populations consuming
//     high amounts of maize" (ch. 2); lime "significantly increases calcium content" (ch. 5); "The alkaline treatment of maize
//     has been reported to destroy its pellagragenic factor", the debate between bound niacin and amino-acid balance, "lime
//     treatment results in release of the bound niacin" (ch. 5 part II).
//   Frances Calderón de la Barca, Life in Mexico (1843; Gutenberg 9364): Letter the Seventh (Mexico City, 1840: "rather good
//     when very hot and fresh-baked, but insipid by themselves"; "a throat lined with tin"); Letter the Fiftieth (an island in
//     Lake Pátzcuaro, after 1 December 1841: the women baking tortillas, quoted in full); the introduction: her husband was
//     "the first Spanish Envoy to the young Republic".
//   Bernal Díaz, Memoirs, tr. Lockhart (1844; Gutenberg 32474): the market's dealers in "cotton, twisted thread, and cacao";
//     gold dust in tubes of goose bone, taken "for so many mantles, xiquipiles of cacao"; note 59 (Torquemada: a xiquipil is 8,000); note 60
//     (cacao beans "used by the Mexicans as small coin, and even to this day, according to Humboldt, they form the smallest
//     coin among the inhabitants of New Spain").
//   Cornell University Library, "Chocolate: Food of the Gods", When Money Grew on Trees: the 1545 Tlaxcala prices (turkey hen
//     100, turkey egg 3, fully ripe avocado 1, large tomato 1).
//   Sahagún, Historia general, Book X ch. XVIII (Robredo ed., 1938; text read on the Wellcome scan; quoted in our translation).
//   Banco de México, FIX for 18 December 2026: 20.0927.
//   Calculated here: moon phases (Meeus), Mexico City sunrise and sunset (NOAA), Easter 2027, the dates the noon sun is overhead.
// Attributed, via search: Casal at Oviedo, 1735, the mal de la rosa in Asturias, the Italian name, the long search for a poison
//   and the twentieth-century deficiency explanation; the 2027 minimum wages (CONASAMI, reported by several outlets, 7 Dec 2026);
//   the Metro and Metrobús fares; Profeco's tortilla prices (April 2026); Día del Niño made official in 1924 (CNDH); Zapata
//   killed at Chinameca on 10 April 1919 (CNDH, INEHRM); maize made from Balsas teosinte about 9,000 years ago (Matsuoka et al.,
//   PNAS 2002; Piperno et al., PNAS 2009); pellagra in the American South, several thousand deaths a year at its worst (6,824 in
//   1928: Clay, Schmick and Troesken, NBER w23730); Mexico City's jacarandas flowering from late February into April (press).
// The recipe is the ordinary method printed on masa harina packets and in Mexican cookbooks.
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W1 = 48.67, W2 = 101.33, W4 = 206.67;

const story = `Every tortilla begins the night before. The dried maize goes into a pot of water with cal, slaked lime, the white powder builders mix into mortar, not the green fruit. It is heated, then left to stand overnight. In the morning the water is poured off and the grain, swollen and pale, is rinsed two or three times to wash away its tough skins and the last of the lime. It is now called nixtamal, and once ground it becomes masa, the dough of tortillas and tamales. For most of history the grinding was done by hand, on a sloping stone called a metate, like the one in the photograph.
Maize itself was made in Mexico. Its wild ancestor is a grass called teosinte, which still grows in the valley of the Balsas river in the south, and it was there, about nine thousand years ago, that people began turning it into a crop. A teosinte ear is a thin spike of a few hard seeds, each sealed in a stony case. By choosing and sowing, generation after generation, farmers made it into the fat cob that now feeds much of the world.
In December 1841 Fanny Calderón de la Barca, the wife of the first Spanish envoy to the young republic, watched it done on an island in Lake Pátzcuaro and wrote down every step, in the box on the right. She was less sure about the result. In Mexico City she had found tortillas “rather good when very hot and fresh-baked, but insipid by themselves”, and the chile that went with them so fierce that to eat it in Mexican quantities “it seems to me necessary to have a throat lined with tin”.
What she could not have known was what the lime was doing. Maize contains niacin, one of the B vitamins, which the body needs to turn food into energy, but in the raw grain it is bound up in a form the body cannot use. Cooking with lime sets it free. The lime also loosens the skins, and the grain soaks up so much of it that the dough is far richer in calcium than the maize was. Scientists have argued over how much of the good comes from the freed niacin and how much from changes in the grain’s proteins, but both point the same way: cooked with lime, maize loses its power to cause a dreadful illness.
Maize crossed the Atlantic soon after Columbus, entering Europe through Spain and spreading round the warm lands of the Mediterranean. The lime stayed behind. In 1735 Gaspar Casal, a doctor in Oviedo, described a sickness he found among the peasants of Asturias, where maize had become the food of the poor. The skin on the backs of their hands and feet turned red and rough, and he called it the mal de la rosa, the rose sickness. The Italians, who knew it too, called it pellagra, rough skin, and that is the name it kept. It began with the skin and went on to the stomach and the mind, and it could kill.
For almost two centuries, doctors blamed the maize itself: a poison in it, or something carried by spoiled grain. It reached the United States too: in the South, where poor families lived on cornmeal, it killed several thousand people a year at its worst. Not until the twentieth century was pellagra shown to be a disease of something missing from the diet, and the missing thing was niacin. As late as 1992, a United Nations report still described pellagra as common wherever people ate a great deal of maize.
Today most tortillas are made by machine and sold by the kilo, wrapped hot in paper, from the tortillería on the corner. Much of the dough now starts as masa harina, maize cooked with lime and then dried and ground into flour. The lime is in that too, which is why the recipe at the foot of this page works anywhere in the world.
When the women of ancient Mexico first steeped their maize in lime, or why, nobody knows exactly. They had found a way of cooking that made the grain easier to grind and the tortilla better to eat. It took the chemists until the twentieth century to find out what else it did.`;

const fanny = `We staid some hours on the island, and went into some of the huts, where the women were baking tortillas, one Indian custom, at least, which has descended to these days without variation. They first cook the grain in water with a little lime, and when it is soft peel off the skin; then grind it on a large block of stone, the metate, or, as the Indians (who know best) call it, the metatl. For the purpose of grinding it, they use a sort of stone roller, with which it is crushed, and rolled into a bowl placed below the stone. They then take some of this paste, and clap it between their hands till they form it into light round cakes, which are afterwards toasted on a smooth plate, called the comalli (comal they call it in Mexico), and which ought to be eaten as hot as possible.`;

const cacao = `In the markets of Aztec Mexico, small things were bought with cacao beans, the seeds that chocolate is made from. Bernal Díaz del Castillo, who came with Cortés, saw the cacao dealers in the great market, and gold dust, sold in tubes of goose bone so thin that the gold shone through, traded for so many cloaks, or so many xiquipiles of cacao. A xiquipil, his translator noted, was 8,000.
A list of prices from Tlaxcala in 1545 shows what they would buy, as drawn below.
Money that grows on trees invites forgery, and Bernardino de Sahagún, the friar who recorded Aztec life in the 1500s, set down how it was done. The bad dealer, he wrote, “roasts them in hot ashes and then coats them with clay or wet earth, so that the small ones look plump and new. Another way they cheat: into the empty shells of the beans he puts a black dough, or black wax, that looks like the kernel; and sometimes they break avocado stones into pieces, round them off, and put them inside the empty shells.” (Our translation.)
The beans outlived the Aztecs. A note to the 1844 English translation of Bernal Díaz says that, according to Humboldt, they were still the smallest coin in New Spain.`;

const almanac = `Easter Sunday falls on 28 March, so April begins in Easter week.
The moon is new on 6 April and full on 20 April. In Mexico City the sun rises at 6.30 on 1 April and sets at 6.51 in the evening; on 30 April it rises at 6.09 and sets at 6.59.
On 10 April 1919 Emiliano Zapata was shot dead at the hacienda of Chinameca, in Morelos.
The monarchs have gone. By April the fir forests of Michoacán where they spent the winter are empty, and the butterflies that left are laying their eggs in the southern United States (page 10).
In Mexico City the jacaranda trees flower from late winter, and in early April many streets are still purple.
The noon sun passes straight overhead at Tapachula, near the border with Guatemala, around 30 April, and reaches Mexico City around 17 May. On those days, at midday, a person standing upright casts no shadow.
Friday 30 April is the Día del Niño, Children’s Day, made official in 1924 and kept in schools all over the country.`;

const prices = `These were the prices in December 2026. They will have moved by the time you read this, which is why they are dated.
The minimum wage from 1 January 2027: 348.12 pesos a day, 10.5 per cent more than in 2026, and 462.91 pesos a day in the free zone along the northern border, as agreed by the National Minimum Wages Commission in December 2026.
A ride on the Mexico City Metro, 5 pesos; on the Metrobús, 6 pesos. The city’s budget for 2027 proposed keeping both.
A kilo of tortillas from a tortillería, 24.27 pesos on average across the country in April 2026, by the consumer agency Profeco’s count; about 14 pesos in a supermarket.
One US dollar, 20.09 pesos: the Bank of Mexico’s FIX rate for 18 December 2026. A day’s minimum wage is about 17 dollars.
Measured in work at the minimum wage, 43.52 pesos an hour for an eight-hour day: a Metro ride is 7 minutes, a kilo of tortillas 33 minutes, and a dollar 28 minutes.
And in Tlaxcala in 1545: a good turkey hen, 100 cacao beans; a tomato, one.`;

const recipe = `Masa harina is maize already cooked with lime, then dried and ground. It is sold in Latin American shops; cornmeal and polenta will not do. This makes about 15 tortillas.
Mix 250 g of masa harina, a pinch of salt and about 300 ml of warm water. Knead to a soft dough like modelling clay, adding water if it cracks and flour if it sticks. Cover and leave for half an hour.
Roll it into balls the size of a walnut. Press each flat between two sheets of plastic, with a tortilla press or a heavy pan, to about 2 mm.
Cook on a hot, dry, heavy pan. After about half a minute, when it lifts away easily, turn it; give it a minute, then turn it back for a few seconds. A good one puffs up. Keep them in a cloth, and eat them as hot as possible.`;

const BOXY = 312, BOXH = 153, SMALLH = 103;
const boxText = { columns: 2, size: 8.6, leading: 1.38, gap: 0.2, dropcap: false, indent: false, justify: false };

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE TABLE', sub: 'Maize, lime, and money that grew on trees' } },

    // the photograph, and beside it the headline and Calderón's eyewitness account
    { add: { type: 'image', x: 10, y: 38, w: W4, h: 158.9, img: 'p14-tortilla',
      caption: 'Grinding maize for tortillas on a metate in Aguascalientes, photographed by William Henry Jackson between 1880 and 1897. The title is scratched into the glass negative.',
      credit: 'PHOTOGRAPH: W. H. JACKSON · LIBRARY OF CONGRESS' } },
    { add: { type: 'headline', x: X[4], y: 38, w: W2, h: 26, size: 30, leading: 1.0, text: 'Why Mexico cooks its maize with lime' } },
    { add: { type: 'deck', x: X[4], y: 66, w: W2, h: 22, size: 12, text: 'A trick of the kitchen unlocks a vitamin the raw grain keeps to itself. Europe took the maize, left the lime behind, and paid for it.' } },
    { add: { type: 'box', x: X[4], y: 92, w: W2, h: 104.9, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[4] + 4, y: 96, w: W2 - 8, h: 7, text: 'IN HER OWN WORDS · DECEMBER 1841', color: 'ink' } },
    { add: { type: 'body', x: X[4] + 4, y: 104, w: W2 - 8, h: 78, columns: 1, size: 10.6, italic: true, dropcap: false, indent: false, text: fanny } },
    { add: { type: 'body', x: X[4] + 4, y: 179, w: W2 - 8, h: 11, columns: 1, size: 8, dropcap: false, indent: false, justify: false, text: 'Fanny Calderón de la Barca, Life in Mexico (1843), on an island in Lake Pátzcuaro, Michoacán.' } },

    // the story
    { add: { type: 'body', x: 10, y: 201, w: 312, h: 106, columns: 6, size: 9.5, dropcap: true, text: story } },

    // cacao money, with the 1545 prices drawn
    { add: { type: 'box', x: 10, y: BOXY, w: W2, h: BOXH, fill: '#ffffff', border: 0.3, borderColor: 'ink' } },
    { add: { type: 'kicker', x: 14, y: BOXY + 4, w: W2 - 8, h: 7, text: 'MONEY THAT GREW ON TREES', color: 'ink' } },
    { add: { type: 'headline', x: 14, y: BOXY + 11, w: W2 - 8, h: 9, size: 17, leading: 1.0, text: 'A turkey for a hundred beans' } },
    { add: { type: 'body', x: 14, y: BOXY + 20, w: W2 - 8, h: BOXH - 62, ...boxText, text: cacao } },
    { add: { type: 'image', x: 14, y: BOXY + BOXH - 41, w: W2 - 8, h: 37, img: 'p14-beans', fit: 'contain',
      caption: 'One red bean for every cacao bean in the list.', credit: 'DRAWING: THE WORLD POST' } },

    // the month ahead and the prices, with the recipe beneath them
    { add: { type: 'box', x: X[2], y: BOXY, w: W2, h: SMALLH, fill: '#efe8d8', border: 0 } },
    { add: { type: 'kicker', x: X[2] + 4, y: BOXY + 4, w: W2 - 8, h: 7, text: 'THE MONTH AHEAD · MEXICO IN APRIL 2027', color: 'ink' } },
    { add: { type: 'body', x: X[2] + 4, y: BOXY + 12.5, w: W2 - 8, h: SMALLH - 15.5, ...boxText, text: almanac } },

    { add: { type: 'box', x: X[4], y: BOXY, w: W2, h: SMALLH, fill: '#ffffff', border: 0.3, borderColor: 'ink' } },
    { add: { type: 'kicker', x: X[4] + 4, y: BOXY + 4, w: W2 - 8, h: 7, text: 'WHAT THINGS COST', color: 'ink' } },
    { add: { type: 'body', x: X[4] + 4, y: BOXY + 12.5, w: W2 - 8, h: SMALLH - 15.5, ...boxText, text: prices } },

    { add: { type: 'box', x: X[2], y: BOXY + SMALLH + 4, w: W4, h: BOXH - SMALLH - 4, fill: '#ffffff', border: 0.3, borderColor: 'ink' } },
    { add: { type: 'kicker', x: X[2] + 4, y: BOXY + SMALLH + 8, w: W4 - 8, h: 7, text: 'AT HOME · TORTILLAS FROM MASA HARINA', color: 'ink' } },
    { add: { type: 'body', x: X[2] + 4, y: BOXY + SMALLH + 16.5, w: W4 - 8, h: BOXH - SMALLH - 19.5, ...boxText, columns: 4, text: recipe } },
  ],
};
