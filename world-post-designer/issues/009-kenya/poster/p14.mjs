import { fol, head, set, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
const list = { indent: false, gap: 0.2, hang: 1.0, hyphens: false };
export default [
  fol('Three minutes to read. Forty to cook.'),
  pic('n14-beans', 10, 66, 312, 172),
  head(['He was holding a bag of beans.', 'The whole country fell in love.'], 10, 17, 312, 72),
  text([
    'Martin Kamotho got up at midnight. It was 8 August 2017, election day, and he wanted to be one of the first to vote at Imara Primary School in Dandora, Nairobi. He was 41, and he cleaned the city’s streets.',
    'It is a long wait for the doors to open, and he had brought something to eat: githeri, which is maize and beans boiled together, in a bag. Somebody took a picture of him holding it.',
    'That week the whole country was waiting for the count. It fell in love with the picture instead. They called him Githeri Man, and The Standard of Nairobi said that he had “managed to unite all Kenyans”.',
  ], 10, 246, 92, 97, 1, { size: 13, leading: 1.3 }),
  note('Beans and maize at actual size. Drawn by The World Post.', 10, 361, 92, 5),
  head('Now cook what was in the bag', 112, 245, 210, 26, { color: RED }),
  text([
    '2 tins (400 g each) of red kidney beans, or 250 g dried', '400 g white maize, cooked, or frozen sweetcorn', '2 tablespoons of oil', '1 large onion, chopped', '2 cloves of garlic', '3 tomatoes, chopped', '2 potatoes and 2 carrots, in small cubes', '300 ml water', '1 teaspoon of salt', '150 g kale or cabbage, shredded finely',
  ], 112, 275, 62, 86, 1, { size: 12, leading: 1.28, ...list }),
  text([
    'It feeds four. Dried beans first: soak them overnight, and throw that water away. Boil them hard in fresh water for ten minutes, then gently for about an hour, until they are soft. Do not skip the hard boil. Half-cooked kidney beans can make you ill. Never put dried beans straight into a slow cooker. Tinned beans need none of this.',
    'Fry the onion in the oil for eight minutes, until it is golden. Add the garlic, and a minute later the tomatoes. Give them five minutes.',
    'Add the potatoes, the carrots, the salt and the water. Put on the lid for fifteen minutes.',
    'Add the beans and the maize, and cook for ten minutes more. Stir in the greens for the last three.',
    'In the old way dried maize and beans cook together for hours, and that is all there is in the pot. The rest is how it is made in town. It is better tomorrow.',
  ], 181, 275, 141, 86, 2, { size: 12, leading: 1.3, gutter: 6 }),
  rule(10, 371, 312, { thickness: 0.5 }),
  head('On 26 September your shadow disappears', 10, 375, 312, 24),
  set(['1 September', '15 September', '23 September', '[red]26 September[/]'], 10, 404, 44, 40, 19.2, { leading: 1.4 }),
  pic('n14-noon', 56, 405, 172, 36),
  note('The shadow of a metre stick in Nairobi when the sun is highest, at actual size', 56, 443, 172, 5),
  text([
    'Stand a metre stick in the sun in Nairobi and watch its shadow shrink through the month. On Sunday the 26th, at 12.24, it is one millimetre long. On the equator, at Nanyuki, it happens on Thursday the 23rd.',
    'The Moon is full on the 16th, at 2.03 in the morning, and new on the 30th. From Kenya, Mercury, the shy planet, stands in the west after sunset all month.',
  ], 236, 403, 86, 62, 1, { size: 12, leading: 1.3 }),
  note('THE MONTH AHEAD: SEPTEMBER 2027', 10, 460, 100, 5),
];
