import { fol, head, set, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/D, story 4 and "Every January". Masaoka Shiki: 明治卅三年十月十五日記事 and 初夢 (Hototogisu, 31 January 1901), both read on aozora.gr.jp. He printed a dream: do not swear that he dreamt it. Leave the penknife out.
// 1 January: the diary of Shishido Tamaki, National Diet Library. 7 and 15 January: library answers quoting reference books. 26 January: Agency for Cultural Affairs and Tokyo Fire Department, through search summaries only.
// The soup is ordinary kitchen knowledge in our own proportions. It has not been cooked for this issue.
const S = { size: 13.4, leading: 1.3 }, F = (x, y, d, t, b) => [set(d, x, y - 1.5, 26, 20, 56, { color: RED }), set(t, x + 25, y, 77, 8, 16.5, {}), text(b, x + 25, y + 8.5, 76, y > 420 ? 26 : 30, 1, { size: 12.8, leading: 1.27 })];
export default [
  fol('Three minutes. Then put the pan on.'),
  pic('n14-shiki', 178, 18, 144, 147.8),
  set(['He gave', 'his illness', 'notice.', 'Then he', 'woke up.'], 10, 17, 176, 148, 81, { leading: 1.03 }),
  text(['Masaoka Shiki was a poet. He was 33, and he had tuberculosis of the spine. He could no longer stand. When his mother wanted to clean the room he had to crawl to the other bed, less than two metres away, “a tenth of an inch at a time”. It felt, he said, like a journey of a thousand leagues.',
    'So he wrote about lunch. In October 1900 he had asked the readers of his magazine to describe one ordinary day, and he described his own. The best thing in it came in on a tray.',
    'For the New Year he printed a dream. It is the first of January. He sits before the New Year soup in his best clothes and has a second bowl. “Hey, bring me my stick.” Which stick? “You don’t suppose I still use the crutches! Any walking stick will do.” He goes out to call on his friends. What he notices is the cold under his feet.',
    '“The illness? I was sick and tired of it, so at the end of last year I gave it notice.” Since when can he stand? “Since this morning.”',
    'He climbs a hill that turns into Mount Fuji. He sees the sun rise, runs down through the sand, falls, and wakes. His hips hurt, his back hurts, his legs hurt. He cannot move at all. “Ah,” he writes, “another fine day.”'], 10, 170, 312, 72, 4, { size: 14, leading: 1.33, gap: 7 }),
  pic('n14-tray', 10, 243, 312, 118),
  note('“Warm soft rice.” Two and a half bowls.', 24, 364, 84, 6, { size: 10.8 }),
  note('“Miso soup with sweet potato.” Two bowls.', 124, 364, 88, 6, { size: 10.8 }),
  note('“Raw bonito.” All of it. And a mouthful of brandy.', 218, 364, 104, 6, { size: 10.8 }),
  note('“I love them all, and they go so well together that it is tremendously good.” Then he peeled two pears, bit the cores and sucked the skins. Lunch, 15 October 1900.', 10, 371, 312, 6, { size: 10.8 }),
  rule(10, 380, 312),
  set('His soup, for two', 10, 382, 100, 11, 25, {}),
  text(['200 g of sweet potato, skin on', '450 ml of dashi, or a light stock', '2 tablespoons of miso'], 10, 394, 96, 20, 1, { ...S, indent: false, gap: 0, weight: 600 }),
  text(['Slice the sweet potato 1 cm thick and leave it in cold water for five minutes. Simmer it in the stock for about ten, until a skewer slides in. Take the pan off the heat. Loosen the miso with a little of the stock, stir it in, and do not let it boil again.', 'Contains soya, and dashi has fish in it. Some miso has barley or wheat.'], 10, 414, 96, 50, 1, { ...S, size: 12.6, indent: false, gap: .3 }),
  set('Every January', 116, 382, 100, 9, 20, {}),
  ...F(116, 392, '1', 'The month that lasted two days', 'In 1872 the day after 2 December was New Year’s Day. Japan had moved to the calendar of the West. “With this day it ends,” an official wrote of the old one.'),
  ...F(220, 392, '7', 'Seven herbs in your porridge', 'They keep you well all year. In the snow country nothing green can be had, so in goes something lucky: a dried persimmon, say.'),
  ...F(116, 430, '15', 'Burn the New Year', 'A tower of bamboo goes up in flames, with everybody’s decorations and the first writing of the year. Toast a rice cake in it.'),
  ...F(220, 430, '26', 'Turn on the hoses', 'In 1949 a fire took most of the wall paintings in the temple Hōryū-ji. Since 1955 there have been fire drills all over Japan on this day.'),
];
