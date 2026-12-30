// Sources: research_notes/H and V6: The Standard, August 2017; Citizen Digital, 9 August 2022, his own account of the medal, the money, the land and the furniture. He is a living private person: his health is left out.
// The recipe has not been cooked by us. Shadows: our calculation for Nairobi, 1.2833 S. Moon and Mercury: V6.
import { fol, head, set, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
const list = { indent: false, gap: 0.2, hang: 1.0, hyphens: false };
export default [
  fol('Two minutes to read. Forty to cook.'),
  pic('n14-bag', 200, 88, 122, 173.2),
  head(['A whole country fell in love', 'with a man and his bag of beans.'], 10, 17, 312, 72, { leading: 1.06 }),
  text([
    'Martin Kamotho got up at midnight. It was 8 August 2017, election day, and he wanted to be one of the first to vote at Imara Primary School in Nairobi. He was 41, and he cleaned the city’s streets.',
    'It is a long wait for the doors to open, and he had brought something to eat: githeri, which is maize and beans boiled together, in a clear plastic bag. Somebody took a picture of him holding it.',
    'That week the whole country was waiting for the count. It fell in love with the picture instead. They called him Githeri Man, and The Standard of Nairobi said that he had “managed to unite all Kenyans”.',
    'The president gave him a medal and 100,000 shillings. He was taken to Mombasa for a holiday. He was given land in the hills at Ngong. Five years later nobody had built the house that had been promised. Other people used his picture, and earned from it.',
    'With the money he bought good furniture for his grandmother. She died a few days later. “I loved her,” he said.',
  ], 10, 95, 184, 166, 2, { size: 17, leading: 1.33, gutter: 7 }),
  rule(10, 266, 312, { thickness: 1 }),
  set('Now cook what was in the bag. It feeds four.', 10, 268, 312, 18, 40, { color: RED }),
  text([
    '2 tins (400 g each) of red kidney beans, or 250 g dried', '400 g white maize, cooked, or frozen sweetcorn', '2 tablespoons of oil', '1 large onion, chopped', '2 cloves of garlic, chopped', '3 tomatoes, chopped', '2 potatoes and 2 carrots, in small cubes', '300 ml water', '1 teaspoon of salt', '150 g kale or cabbage, shredded finely',
  ], 10, 288, 88, 84, 1, { size: 12.6, leading: 1.27, ...list }),
  text([
    'Dried beans first: soak them overnight, and throw that water away. Boil them hard in fresh water for thirty minutes, then gently until they are soft, about an hour more. Do not skip the hard boil. Half-cooked kidney beans can make you ill. Never put dried beans straight into a slow cooker. Tinned beans need none of this.',
    'Fry the onion in the oil for eight minutes, until it is golden. Add the garlic, and a minute later the tomatoes. Give them five minutes. Add the potatoes, the carrots, the salt and the water. Bring it to the boil, turn it down, and put on the lid for fifteen minutes. Add the beans and the maize, and cook for ten minutes more. Stir in the greens for the last three. It is better tomorrow.',
  ], 106, 288, 216, 83, 2, { size: 15.2, leading: 1.31, gutter: 8 }),
  rule(10, 373, 312, { thickness: 1 }),
  set('The month ahead: September 2027', 10, 375.5, 200, 9, 17, { color: RED }),
  head('In Nairobi, on 26 September, your shadow disappears.', 10, 383, 312, 21),
  set(['1 September', '15 September', '23 September', '[red]26 September[/]'], 10, 406, 44, 46, 20, { leading: 1.502 }),
  pic('n14-noon', 56, 407, 172, 40),
  note('The shadow of a metre stick in Nairobi when the sun is highest, at actual size. In London on the 26th, at its shortest, it would be about 1.3 metres long. All times are Kenya’s.', 56, 450, 172, 9),
  text([
    'In Nairobi, stand a metre stick in the sun and watch its shadow shrink through the month. On Sunday the 26th, at 12.24, it is one millimetre long. On the equator, at Nanyuki, it happens on Thursday the 23rd.',
    'The Moon is full on the 16th, at 2.03 in the morning, and new on the 30th. Seen from Kenya, Mercury, the shy planet, stands in the west after sunset all month.',
  ], 236, 405, 86, 60, 1, { size: 12, leading: 1.3 }),
];
