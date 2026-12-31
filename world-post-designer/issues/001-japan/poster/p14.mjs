import { fol, head, set, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/D, story 4 and "Every January". Masaoka Shiki: 明治卅三年十月十五日記事 and 初夢 (Hototogisu, 31 January 1901), both read on aozora.gr.jp. He printed a dream: do not swear that he dreamt it. Leave the penknife out.
// 1 January: the diary of Shishido Tamaki, National Diet Library, read. 15 January: a library answer quoting reference books, read. Both true every year.
// Tuberculosis of the spine, after the lungs: Kobe University's papers on his hospital days (da.lib.kobe-u.ac.jp/da/kernel/0100483082, 0100482787), through a web search.
// The soup is ordinary kitchen knowledge in our own proportions, so "our version". It has not been cooked for this issue.
const S = { size: 13.4, leading: 1.3 }, C = { size: 11.4, align: 'center' };
export default [
  fol('Read this, then put the pan on.'),
  head(['The poet who could not stand up'], 10, 19, 312, 36, {}),
  pic('n14-tray', 10, 47, 312, 134),
  note('“Warm soft rice.” Two and a half bowls.', 18, 184, 84, 6, C),
  note('“Miso soup with sweet potato.” Two bowls.', 105, 184, 90, 6, C),
  note('“Raw bonito.” All of it, and a mouthful of brandy.', 199, 184, 66, 12, C),
  note('Then two pears.', 272, 184, 46, 6, C),
  head(['had all this for lunch.'], 10, 193, 312, 46, {}),
  text(['When his mother wanted to clean the room, Masaoka Shiki had to crawl to the other bed. It was less than two metres away, and he went “a tenth of an inch at a time”. It felt, he said, like a journey of a thousand leagues. He was a poet, he was 33, and tuberculosis had got into his spine.',
    'So he wrote about lunch. In October 1900 he had asked the readers of his magazine to describe one ordinary day, and he described his own. The best thing in it came in on a tray. “I love them all,” he wrote, “and they go so well together that it is tremendously good.” Then he peeled two pears, bit the cores and sucked the skins.',
    'For the New Year he printed a dream. He sits in his best clothes and has a second bowl of New Year soup. “Hey, bring me my stick.” Which stick? “You don’t suppose I still use the crutches! Any walking stick will do.” He goes out to call on his friends. What he notices is the cold under his feet.',
    '“The illness? I was sick and tired of it, so at the end of last year I gave it the sack.” Since when can he stand? “Since this morning.”',
    'He climbs a hill that turns into Mount Fuji. He sees the sun rise, runs down through the sand, falls, and wakes. His hips hurt, his back hurts, his legs hurt. He cannot move at all. “Ah,” he writes, “another fine day.”'], 10, 246, 224, 130, 3, { size: 15.4, leading: 1.34, gap: 7 }),
  pic('n14-shiki', 242, 246, 80, 82.11),
  note('Masaoka Shiki, 1867–1902. He was 34 when he died.', 242, 332, 80, 14, { size: 11.4 }),
  rule(10, 379, 312),
  set('Our version of his soup, for two', 10, 382, 112, 11, 21, {}),
  text(['200 g of sweet potato, skin on', '450 ml of dashi, or a light stock', '2 tablespoons of miso'], 10, 394, 100, 20, 1, { ...S, indent: false, gap: 0, weight: 600 }),
  text(['Slice the sweet potato 1 cm thick and leave it in cold water for five minutes. Simmer it in the stock for about ten, until a skewer slides in. Take the pan off the heat. Loosen the miso with a little of the stock, stir it in, and do not let it boil again.', 'Contains soya, and dashi has fish in it. Some miso has barley or wheat.'], 10, 414, 100, 50, 1, { ...S, size: 12.6, indent: false, gap: .3 }),
  set('Two dates in January', 124, 382, 198, 11, 21, {}),
  set('1', 124, 393, 26, 36, 104, { color: RED }),
  text(['On 1 January 1873 Japan moved to the calendar of the West. By the old one, the day before had been only 2 December. “With this day it ends,” an official wrote of it in his diary.'], 146, 394.5, 72, 66, 1, { ...S, size: 14.6, indent: false }),
  set('15', 224, 393, 44, 36, 104, { color: RED }),
  text(['Burn the New Year. A tower of bamboo goes up in flames, with everybody’s decorations and the first writing of the year. Toast a rice cake in it.'], 265, 394.5, 57, 66, 1, { ...S, size: 14.6, indent: false }),
];
