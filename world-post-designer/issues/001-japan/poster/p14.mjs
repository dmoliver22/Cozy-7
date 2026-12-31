import { fol, head, set, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/D, story 4 and "Every January". Masaoka Shiki: 明治卅三年十月十五日記事 and 初夢 (Hototogisu, 31 January 1901), both read on aozora.gr.jp. He printed a dream: do not swear that he dreamt it. Leave the penknife out.
// 1 January: the diary of Shishido Tamaki, National Diet Library, read. 15 January: a library answer quoting reference books, read. Both true every year.
// The soup is ordinary kitchen knowledge in our own proportions, so "our version". It has not been cooked for this issue.
const S = { size: 13.4, leading: 1.3 }, F = (x, d, t, b) => [set(d, x, 384.5, 50, 34, 100, { color: RED }), set(t, x, 417, 95, 9, 20, {}), text(b, x, 427.5, 95, 37, 1, { size: 13.4, leading: 1.29 })], C = { size: 11.4 };
export default [
  fol('Three minutes. Then put the pan on.'),
  head(['The poet who could not stand up'], 10, 19, 312, 36, {}),
  pic('n14-tray', 10, 59, 312, 118),
  note('“Warm soft rice.” Two and a half bowls.', 24, 180, 84, 6, C),
  note('“Miso soup with sweet potato.” Two bowls.', 124, 180, 88, 6, C),
  note('“Raw bonito.” All of it. And a mouthful of brandy.', 218, 180, 104, 6, C),
  head(['had all this for lunch.'], 10, 189, 312, 46, {}),
  text(['When his mother wanted to clean the room, Masaoka Shiki had to crawl to the other bed. It was less than two metres away, and he went “a tenth of an inch at a time”. It felt, he said, like a journey of a thousand leagues. He was a poet, he was 33, and tuberculosis had got into his spine.',
    'So he wrote about lunch. In October 1900 he had asked the readers of his magazine to describe one ordinary day, and he described his own. The best thing in it came in on a tray. “I love them all,” he wrote, “and they go so well together that it is tremendously good.” Then he peeled two pears, bit the cores and sucked the skins.',
    'For the New Year he printed a dream. He sits in his best clothes and has a second bowl of New Year soup. “Hey, bring me my stick.” Which stick? “You don’t suppose I still use the crutches! Any walking stick will do.” He goes out to call on his friends. What he notices is the cold under his feet.',
    '“The illness? I was sick and tired of it, so at the end of last year I gave it the sack.” Since when can he stand? “Since this morning.”',
    'He climbs a hill that turns into Mount Fuji. He sees the sun rise, runs down through the sand, falls, and wakes. His hips hurt, his back hurts, his legs hurt. He cannot move at all. “Ah,” he writes, “another fine day.”'], 10, 242, 224, 134, 3, { size: 15.4, leading: 1.34, gap: 7 }),
  pic('n14-shiki', 242, 244, 80, 82.11),
  note('Masaoka Shiki, 1867–1902. He was 34 when he died.', 242, 330, 80, 14, C),
  rule(10, 379, 312),
  set('Our version of his soup, for two', 10, 382, 112, 11, 21, {}),
  text(['200 g of sweet potato, skin on', '450 ml of dashi, or a light stock', '2 tablespoons of miso'], 10, 394, 100, 20, 1, { ...S, indent: false, gap: 0, weight: 600 }),
  text(['Slice the sweet potato 1 cm thick and leave it in cold water for five minutes. Simmer it in the stock for about ten, until a skewer slides in. Take the pan off the heat. Loosen the miso with a little of the stock, stir it in, and do not let it boil again.', 'Contains soya, and dashi has fish in it. Some miso has barley or wheat.'], 10, 414, 100, 50, 1, { ...S, size: 12.6, indent: false, gap: .3 }),
  ...F(124, '1', 'The day December ran out', 'In 1872 the day after 2 December was New Year’s Day. Japan had moved to the calendar of the West. “With this day it ends,” an official wrote of the old one.'),
  ...F(226, '15', 'Burn the New Year', 'A tower of bamboo goes up in flames, with everybody’s decorations and the first writing of the year. Toast a rice cake in it.'),
  note('Every January', 150, 388, 60, 6, { font: 'label', size: 11.4 }), note('Every January', 262, 388, 60, 6, { font: 'label', size: 11.4 }),
];
