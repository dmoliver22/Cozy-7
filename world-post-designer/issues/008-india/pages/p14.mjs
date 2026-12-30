// Issue 008 · page 14 · THE TABLE: Akbar's kitchen and its khichri, the dish's road to the English breakfast, a kitcherie
// of 1852 to make, the month ahead (August 2027) and what things cost (dated, end of 2026).
// Sources, all read at source by me:
// - Ain-i-Akbari, vol. I, tr. H. Blochmann (Calcutta, 1873); archive.org in.ernet.dli.2015.32526. Ain 23, pp. 57–58 (page
//   images seen in the checking round, V3 Q5b): "never passes over his tongue", "In the course of twenty-four hours his Majesty
//   eats but once, and leaves off before he is fully satisfied", "a hundred dishes are served up", "Cooks from all countries",
//   the rice of "Bharáij" (errata: Bahráich), "Gwáliár", "Rájórí and Nímlah", "g'hí from Hiçár Fírúzah; ducks, water-fowls,
//   and certain vegetables from Kashmír", the kitchen garden, "fowls are never kept longer than a month", the cooks' hands, the
//   tasting by the cook, the Bakáwal and the Mír Bakáwal, red and white cloths, the dervishes' share, milk or curds.
//   Ain 24, pp. 59–60 (page images, V3 Q5c): the three heads; K'hichri with "⅓ s. salt"; Ság; Halwá; Qutáb/sanbúsah.
//   Ain 27, pp. 62–63 (page images 0124–0125 seen by me for this page): "average prices for the information of future
//   enquirers"; wheat 12 d., Suk'hdás rice 100 d., Múng dál 18 d., G'hí 105 d., milk 25 d. per man; goose 20 d., duck 1 R.
//   A rupee of 40 dáms (Ain text, OCR: "One rupee (of Akbar) = 40 dams"; "When the value of the rupee was raised to forty dams").
// - Hobson-Jobson (1886; Crooke's edition, 1903), KEDGEREE, pp. 476–477: Ibn Batuta c. 1340 ("The munj (Moong) is boiled with
//   rice, and then buttered and eaten. This is what they call Kishri, and on this dish they breakfast every day."); Grose
//   1750–60 ("generally eaten with salt-fish, butter, and pickles"); "often served at Anglo-Indian breakfast tables"; "In
//   England we find the word is often applied to a mess of re-cooked fish, served for breakfast; but this is inaccurate. Fish
//   is frequently eaten with kedgeree, but is no part of it."; Crooke's bracketed note: "'Fish Kitcherie' is an old Anglo-
//   Indian dish, see the recipe in Riddell, Indian Domestic Economy, p. 437."
// - Indian Domestic Economy and Receipt Book, 3rd edn (Bombay: Bombay Gazette Press, 1852), "KITCHERIE" (archive.org
//   b21529942, OCR): "Steep half of a pint of split dhall … half a pound of picked and washed rice with a little ginger, mace,
//   and salt … stir the whole till the water has evaporated; have ready some hard boiled eggs cut in halves, and an onion or
//   two sliced and fried in ghee … Obs.—To be well dressed, the dhall and rice should not be clammy."
// - The month ahead and prices: research_notes/V4 (read at source): DoPT OM F.No.12/2/2023-JCA of 16 July 2026 (holidays; para
//   3.2, no substitute holiday; para 5.1, Id-e-Milad by the Moon); NASA eclipse elements (Espenak) with our local circumstances
//   (Delhi 15:54–16:29–17:03, 0.169; Kanyakumari 16:02–17:00–17:52, 0.613; Luxor 6m20s total); Moon phases and Delhi sun
//   times, our calculation (two programs agree); RBI website (FBIL), 29 Dec 2026: ₹93.6424/USD, ₹99.8837/EUR; MoSPI CPI press
//   release, 14 Dec 2026: 6.17% (Nov 2026, provisional, base 2024=100), food 9.04%; Delhi labour department order of
//   15 April 2025: unskilled ₹18,456 a month (₹710 a day), skilled ₹22,411, from 1 April 2025.
// - Perseid moonsets in Delhi (about 01:58 on the 13th and 02:53 on the 14th): our calculation (F-regulars, Part D).
// - The picture: Wellcome Collection V0046171 (nzxucwkr), "A man cooking meat on an Indian barbeque", gouache on mica by an
//   Indian artist, 19th century; Public Domain Mark.
// Our own kitcherie is ours, after the 1852 book. Not used: the 1839 tea sale (page 3), the Taj fee and Metro fare (not read). The samosa's fractions are not given: the OCR garbles them.
// - Ain 24 checked in the OCR for this page: the three heads, K'hichri as no. 3, Pahit (no. 8), Ság (no. 9), Halwá (no. 10). HJ c. 1475: Athan. Nikitin, "Horses are fed on pease; also on Kichiris, boiled with sugar and oil". Zard birinj (no. 1): 10 s. rice, 5 s. sugarcandy, g'hí, raisins, almonds, pistachios, salt, fresh ginger, saffron, cinnamon, "This will make four ordinary dishes" (fractions left out). $7.58 = 710/93.6424; €7.11 = 710/99.8837. HJ c. 1443: Abdurrazzak, "The elephants of the palace are fed upon Kitchri."

const X = [10, 62.67, 115.33, 168, 220.67, 273.33];

const story = `“In the course of twenty-four hours his Majesty eats but once, and leaves off before he is fully satisfied.” So wrote Abu’l-Fazl, minister and chronicler to the Mughal emperor Akbar, in the Ain-i-Akbari, his great account of how the empire was run, late in the sixteenth century. There was no fixed hour for the meal; the kitchen was simply always ready. The emperor never had to ask, “What dinner has been prepared to-day?”
“Cooks from all countries” worked in the kitchen, and its stores came from across the empire: rice from Bahraich, Gwalior, Rajori and Nimlah, ghee from Hisar, and “ducks, water-fowls, and certain vegetables from Kashmír”. There was a kitchen garden, “that there may be a continual supply of fresh greens”, and the fowls were “never kept longer than a month”.
When the food was taken out, the cooks tucked up their sleeves and the hems of their garments “and hold their hands before their mouths and noses”. The cook tasted it, then the Bakawal, then the Mir Bakawal, who ran the kitchen, and only then did it go into the dishes. Gold and silver dishes were tied up in red cloths, copper and china in white. The dervishes’ share was set apart first, and the emperor began with milk or curds.
Then come the recipes, thirty of them: ten without meat, ten of meat and rice, and ten of “meats with spices”. The third is the shortest of all: “K’hichri. Rice, split dal, and g’hí 5 s. of each; 1/3 s. salt: this gives seven dishes.” The s. is the sér, about 600 grams, so that is some three kilos each of rice, dal and ghee: as much ghee as rice.
Khichri was old even then. About 1340 the traveller Ibn Battuta found mung beans “boiled with rice, and then buttered and eaten. This is what they call Kishri, and on this dish they breakfast every day.” A traveller of about 1443, Abdurrazzak, found that “the elephants of the palace are fed upon Kitchri”, and a Russian merchant of about 1475, Athanasius Nikitin, saw horses fed on “Kichiris, boiled with sugar and oil”.
The British in India took to it at breakfast too. A traveller of the 1750s found it “generally eaten with salt-fish, butter, and pickles”, and a Bombay household book of 1852 sent it to table with hard-boiled eggs and fried onions. Its recipe is on the right.
In England the dish became kedgeree, and changed again. In 1886 Hobson-Jobson was cross about it (page 13): the English gave the name to a breakfast of warmed-up fish, and fish had no business in it. Its editor of 1903 was gentler. “Fish Kitcherie”, he noted, “is an old Anglo-Indian dish.”`;

const recipe = `Our own, after the Bombay book of 1852, in today’s measures. Serves four.
225 g (half a pound) of long-grain rice; 250 g (about half a pint) of split mung dal; a thumb of fresh ginger, finely chopped; a good pinch of ground mace; 1½ teaspoons of salt; 4 eggs; 2 onions; 2 tablespoons of ghee.
Soak the dal in cold water for an hour, and wash the rice. Hard-boil the eggs, then peel and halve them.
Put the drained dal and the rice in a heavy pan with the ginger, mace and salt and about 1.2 litres of water. Boil gently, stirring now and then, until both are swollen and tender, 20 to 25 minutes. Then stir over a low heat until the water has gone.
Meanwhile slice the onions and fry them slowly in the ghee until brown and sweet.
Heap the kitcherie on a warm dish, with the eggs and onions on top. The old book allows dry peas instead of dal, and small boiled onions instead of fried ones. “To be well dressed,” the book warns, “the dhall and rice should not be clammy.” To eat as the emperor did, use equal weights of rice, dal and ghee.`;

const month = `Monday 2 August. A partial eclipse of the Sun, late in the afternoon, seen over most of India, though not in the far north-east. In Delhi it lasts from 3.54 to 5.03 p.m.; at Kanyakumari, from 4.02 to 5.52, when three-fifths of the Sun’s width is hidden. Look only through proper eclipse glasses. In Egypt the eclipse is total: at Luxor the Sun is gone for more than six minutes.
Friday 13 August. The Perseid meteors are at their best around now. Look in the small hours of the 13th and the 14th, after the Moon has set (about 2 and 3 a.m. in Delhi), if the monsoon clouds allow.
Sunday 15 August. Independence Day, eighty years to the day since the midnight on page 1. Milad-un-Nabi, the Prophet’s birthday, may fall on the same Sunday, if the Moon is sighted in time, and so does Parsi New Year: three holidays at once and, for central government staff, no day off in lieu.
Next month: Ganesh Chaturthi on Saturday 4 September, and Onam on Sunday 12 September.`;

// Prices: fcainfoweb.nic.in home page (Department of Consumer Affairs, Price Monitoring Division), fetched 30 Dec 2026:
//   "All India Average Retail Price(₹/Kg) As on 29/12/2026", collected "from 555 market centres". Rice 48.31, Wheat 32.91,
//   Atta 38.23, Moong Dal 115.52, Tur Dal 137.33, Sugar 60.64, Potato 22.39, Onion 41.72, Tomato 32.02, Tea Loose 275.06,
//   Mustard Oil (Packed) 224.63. Milk and ghee left out (units not clear). 710/48.31 = 14.7 kg. Mung/wheat 115.52/32.91 = 3.5;
//   Akbar 18/12 = 1.5. FX: RBI reference rate, 29 Dec 2026 (unchanged from the first build). Delhi wage: as before.
// then and now, in one table: [thing, dáms a man in the Ain's list, rupees a kilo on 29 December 2026]
const PRICES = [['Wheat', '12', '33'], ['Mung dal', '18', '116'], ['Rice', '100', '48'], ['Milk', '25', ''], ['Ghee', '105', ''],
  ['A goose', '20', ''], ['A duck', '40', ''], ['Wheat flour', '', '38'], ['Tur dal', '', '137'], ['Sugar', '', '61'], ['Potatoes', '', '22'],
  ['Onions', '', '42'], ['Tomatoes', '', '32'], ['Loose tea', '', '275'], ['Mustard oil', '', '225']];
const col = k => PRICES.map(p => p[k] || '·').join('\n');
const prices = `Then: Abu’l-Fazl’s own list, made “for the information of future enquirers”, which is us. Forty dáms made a rupee; a man was the large weight of the day; birds are by the piece. The rice is the kitchen’s Sukhdás.
Now: average shop prices, from the government’s survey of 555 market centres. A day’s work at Delhi’s minimum wage, ₹710 since April 2025, buys nearly fifteen kilos of rice. A US dollar was worth ₹93.64.`;

const inBox = { size: 9.0, leading: 1.34, gap: 0.45, dropcap: false, indent: false, justify: false };

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE TABLE', sub: 'Akbar’s kitchen, a khichri for seven, a kitcherie of 1852, the month ahead and what things cost' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 18, size: 40, text: 'Rice, dal and as much ghee again' } },
    { add: { type: 'deck', x: 10, y: 57.5, w: 312, h: 12, size: 13, text: 'Late in the sixteenth century the emperor Akbar’s minister wrote down the recipes of the imperial kitchen. The simplest of them travelled furthest: to Bombay, where it met hard-boiled eggs, and to England, where it met fish.' } },
    // the story, and Akbar's khichri as a sum
    { add: { type: 'kicker', x: 10, y: 72, w: 154, h: 6, color: '#B5121B', text: 'THE EMPEROR’S KITCHEN' } },
    { add: { type: 'body', x: 10, y: 79, w: 154, h: 184, columns: 3, gutter: 4, size: 10.4, leading: 1.44, dropcap: true, justify: false, text: story } },
    { add: { type: 'pullquote', x: 10, y: 266, w: 154, h: 22, size: 15, text: '“In the space of an hour, after the order has been given, a hundred dishes are served up.”', attribution: 'Abu’l-Fazl, on Akbar’s kitchen' } },
    { add: { type: 'image', x: 10, y: 292, w: 154, h: 37.5, img: 'p14-khichri', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    // the picture
    { add: { type: 'image', x: X[3], y: 72, w: 154, h: 170, img: 'p14-cook', fit: 'cover',
      caption: 'A cook fans the fire under a grill of meat, with a fish on a dish, bowls and a mortar and pestle about him: gouache on mica by an Indian artist, 19th century.',
      credit: 'WELLCOME COLLECTION · PUBLIC DOMAIN' } },
    // make it
    { add: { type: 'box', x: X[3], y: 246, w: 154, h: 85, fill: '#f2d7d3', border: 0 } },
    { add: { type: 'kicker', x: X[3] + 3, y: 249, w: 148, h: 6, color: 'ink', text: 'MAKE IT · KITCHERIE, FROM A BOMBAY KITCHEN BOOK OF 1852' } },
    { add: { type: 'body', x: X[3] + 3, y: 256, w: 148, h: 73, columns: 2, gutter: 4, ...inBox, size: 9.5, leading: 1.36, text: recipe } },
    // the month ahead
    { add: { type: 'box', x: 10, y: 335, w: 206.67, h: 130, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
    { add: { type: 'kicker', x: 13, y: 338, w: 200, h: 6, color: 'ink', text: 'THE MONTH AHEAD · INDIA IN AUGUST 2027' } },
    { add: { type: 'image', x: 13, y: 345, w: 98, h: 118, img: 'p14-month', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 115, y: 345, w: 98.67, h: 118, columns: 1, ...inBox, size: 10.4, leading: 1.4, gap: 0.6, text: month } },
    // what things cost
    { add: { type: 'box', x: X[4], y: 335, w: 101.33, h: 130, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[4] + 3, y: 338, w: 95.33, h: 6, color: 'ink', text: 'WHAT THINGS COST, THEN AND NOW' } },
    { add: { type: 'body', x: X[4] + 40, y: 345.5, w: 27, h: 9, columns: 1, size: 8.4, leading: 1.2, gap: 0, dropcap: false, indent: false, justify: false, color: '#6b665c', text: 'the 1590s,\ndáms a man' } },
    { add: { type: 'body', x: X[4] + 70, y: 345.5, w: 29, h: 9, columns: 1, size: 8.4, leading: 1.2, gap: 0, dropcap: false, indent: false, justify: false, color: '#6b665c', text: '29 December 2026,\nrupees a kilo' } },
    { add: { type: 'rule', x: X[4] + 3, y: 354.5, w: 95.33, h: 1, thickness: 0.3 } },
    ...[0, 1, 2].map(k => ({ add: { type: 'body', x: X[4] + [3, 40, 70][k], y: 356.5, w: [35, 27, 28][k], h: 73, columns: 1, size: 10, leading: 1.36, gap: 0, dropcap: false, indent: false, justify: false, text: col(k) } })),
    { add: { type: 'rule', x: X[4] + 3, y: 430.5, w: 95.33, h: 1, thickness: 0.3 } },
    { add: { type: 'body', x: X[4] + 3, y: 432.5, w: 95.33, h: 31.5, columns: 1, ...inBox, size: 8.4, leading: 1.28, gap: 0.3, text: prices } },
  ],
};
