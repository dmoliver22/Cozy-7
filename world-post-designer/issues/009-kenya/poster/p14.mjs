// Sources: research_notes/H and V6: The Standard, August 2017; Citizen Digital, 9 August 2022, his own account of the medal, the money, the land and the furniture. He is a living private person: his health is left out.
// The recipe has not been cooked by us. Shadows: our calculation for Nairobi, 1.2833 S. Moon and Mercury: V6.
import { fol, head, set, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
const list = { indent: false, gap: 0.2, hang: 1.0, hyphens: false };
export default [
  fol('Two minutes to read. Forty to cook.'),
  pic('n14-bag', 176, 61, 146, 207.3),
  head(['He took his lunch to the polling station.', 'The president gave him a medal.'], 10, 17, 312, 52, { leading: 1.05 }),
  text([
    'Martin Kamotho got up at midnight. It was 8 August 2017, election day, and he wanted to be one of the first to vote at Imara Primary School in Nairobi. He was 41, and he worked as a cleaner for the city.',
    'It is a long wait for the doors to open, and he had brought something to eat: githeri, which is maize and beans boiled together, in a clear plastic bag. Somebody took a picture of him holding it.',
    'That week the whole country was waiting for the count. It fell in love with the picture instead. They called him Githeri Man, and The Standard of Nairobi said that he had “managed to unite all Kenyans”.',
    'The president gave him a medal and 100,000 shillings. He was taken to Mombasa for a holiday. He was given land in the hills at Ngong. Five years later nobody had built the house that had been promised. Other people used his picture, and earned from it.',
    'With the money he bought good furniture for his grandmother. She died a few days later. “I loved her,” he said.',
  ], 10, 66, 160, 200, 2, { size: 17, leading: 1.33, gutter: 7 }),
  rule(10, 266, 312, { thickness: 1 }),
  set('Now cook a pot of it yourself. It feeds four.', 10, 268, 312, 18, 40, { color: RED }),
  text([
    '2 tins (400 g each) of red kidney beans, or 250 g dried', '400 g white maize, cooked, or frozen sweetcorn', '2 tablespoons of oil', '1 large onion, chopped', '2 cloves of garlic, chopped', '3 tomatoes, chopped', '2 potatoes and 2 carrots, in small cubes', '300 ml water', '1 teaspoon of salt', '150 g kale or cabbage, shredded finely',
  ], 10, 288, 88, 84, 1, { size: 12.6, leading: 1.27, ...list }),
  text([
    'Dried beans first: soak them overnight, and throw that water away. Boil them hard in fresh water for thirty minutes, then gently until they are soft, about an hour more. Do not skip the hard boil. Half-cooked kidney beans can make you ill. Never put dried beans straight into a slow cooker. Tinned beans need none of this.',
    'Fry the onion in the oil for eight minutes, until it is golden. Add the garlic, and a minute later the tomatoes. Give them five minutes. Add the potatoes, the carrots, the salt and the water. Bring it to the boil, turn it down, and put on the lid for fifteen minutes. Add the beans and the maize, and cook for ten minutes more. Stir in the greens for the last three. It is better tomorrow.',
  ], 106, 288, 216, 83, 2, { size: 15.2, leading: 1.31, gutter: 8 }),
  rule(10, 373, 312, { thickness: 1 }),
  set('The weeks ahead', 10, 376, 92, 14, 32, {}), note('September 2027, by the clock in Nairobi', 104, 381.5, 200, 6, { size: 12 }),
  ...[['All month', 'Mercury, the shy planet, stands low in the west after sunset. Few people have ever seen it. In Kenya this is the month to look.', 10, 393],
    ['Thursday|16', 'The Moon is full at 2.03 in the morning.', 10, 428],
    ['Thursday|23', 'Day and night are almost the same length all over the world. On the equator, which runs through Nanyuki, they always are.', 170, 393],
    ['Friday|1 October', 'After sunset look for the thin new Moon in the west. It lies on its back like a boat, as on the next page.', 170, 428]]
    .flatMap(([d, t, x, y]) => [set(d.split('|'), x, y, 42, 20, 20, { color: RED, leading: 1.1 }), text(t, x + 44, y + 1, 108, 32, 1, { size: 14.2, leading: 1.33 })]),
];
