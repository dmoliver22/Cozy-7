// Issue 007 · page 1 · front: the queue. Bingham's bird's-eye view of Machu Picchu across the top; under it the headline; down the
// left column the arrival list ("Who got there first"), the explorer last; the story in three columns; the stat and the contents right.
// Facts: Inca Land (1922) ch. XVII pp. 314–320 and p. 324, read at source (archive.org incalandexplorat00bing_0, djvu text): the drizzle,
// Arteaga "proprietor of the neighboring farm", the sol, Carrasco, ten o'clock, three quarters of an hour, the bridge, the crawl, an hour
// and twenty minutes, shortly after noon, the gourds and cumara, Richarte and Alvarez, "usually free from undesirable visitors", "He may
// have been lying", the poncho, the crops, "been here once before", the small boy, the maze, the cave, Lizarraga 1902 "lessee". Ch. X:
// "first of modern Peruvians to write his name on the granite walls" (front-machu-picchu.md §4). Peru's Ministry of Culture (Bastante,
// art. 01, verify-V1 §§1.1–1.4): el niño Richarte, Toribio Richarte, Anacleto Álvarez, Sergeant Fabián Carrasco, "no more than three
// hours"; Agustín Lizárraga, tenant (§Q4). The list: Burger et al. 2021 (c. 1420–1532, abstract); Amado Gonzales (art. 33): 1588 "Vayna
// Piccho", the survey of Diego Sanabria Catcorrayo begun 24 July 1663, "three thatched dwellings" at "Guainapicho" (verify-V1 §3.2).
// Picture: NG April 1913 p. 404, "Bird's-eye view of Machu Picchu (during clearing)", Photo by Hiram Bingham (verify-V1 Q6b).
// Stat: MIDAGRI 29 May 2023, "más de 3 mil variedades" (potato-food-table.md §2).

const opening = `“The morning of July 24th dawned in a cold drizzle.” So wrote Hiram Bingham, a Yale professor exploring the valley of the Urubamba River in 1911. A farmer, Melchor Arteaga, had told him of ruins on a mountain called Machu Picchu, high above his camp. Now Arteaga “shivered and seemed inclined to stay in his hut”. It was too hard a climb, he said, for such a wet day. “When he found that we were willing to pay him a sol, three or four times the ordinary daily wage in this vicinity, he finally agreed.” Nobody expected much.
At ten o’clock they set off: Arteaga, Bingham, and Fabián Carrasco, a police sergeant from Cusco. After three quarters of an hour the guide plunged down through the jungle to the river. A “bridge” of “half a dozen very slender logs”, spliced and “lashed together with vines”, crossed the roaring rapids. Arteaga and Carrasco took off their shoes and crept across. “I am frank to confess,” Bingham wrote, “that I got down on hands and knees and crawled across, six inches at a time.”
Then came an hour and twenty minutes of climbing, “a good part of the distance” on all fours. Shortly after noon they reached a little grass hut, and found people living there. Two farmers, Richarte and Álvarez, had made the mountain their home. They had found old terraces of rich soil and planted maize, potatoes, sugar cane, beans and peppers, and up there they were “usually free from undesirable visitors”. They welcomed the strangers with “dripping gourds full of cool, delicious water” and a few cooked sweet potatoes, and spread a soft woollen poncho on the bench for the visitor to sit on.
More ruins, they said, lay “a little farther along”. Bingham was not excited. “‘He may have been lying’ is a good footnote to affix to all hearsay evidence.” Arteaga had “been here once before”, and stayed in the hut to gossip. The farmers “sent a small boy with me as a guide”.
The boy led him round the ridge and into the forest, and Bingham “suddenly found myself in a maze of beautiful granite houses!” Under a carved rock “the little boy showed me a cave beautifully lined with the finest cut stone.” By the reckoning of Peru’s Ministry of Culture, Bingham stayed no more than three hours.
On the wall of one of the finest buildings he found a scrawl. It said that a man called Lizárraga had been there in 1902. Agustín Lizárraga rented land by the river below. Bingham called him the “first of modern Peruvians to write his name on the granite walls of Machu Picchu”.
Bingham made the place famous, and called it a discovery. But the people of the valley had known it all along. Down the left of this page are the people who got there before him, as far as anyone wrote them down. Bingham comes last.
Page 2 has the families, and their faces.`;

const inside = `The families on the ridge · page 2
Strange but true · page 3
Counted in string · page 4
The news on foot · page 5
The potato · page 6
Two who went first · page 7
The map of Peru · pages 8 and 9
The cold sea · page 10
Yungay · page 11
The lake in the sky · page 12
Free and independent · page 13
The table · page 14
Games and puzzles · page 15
Next month · page 16`;

// The arrival list: [kicker, text]
const QUEUE = [ // [kicker, text, lines]
  ['1 · FROM ABOUT 1420', 'The Incas, who built the city. Its burials show it was lived in until the 1530s.', 3],
  ['2 · 1588', 'Local people ask to settle at the place “they call Vayna Piccho”.', 3],
  ['3 · 1663', 'A noble’s land survey, begun on 24 July, finds three thatched huts at “Guainapicho”.', 3],
  ['4 · 1902', 'Agustín Lizárraga writes his name and the year on a wall.', 2],
  ['5 · BEFORE 1911', 'Melchor Arteaga, the guide, who had “been here once before”.', 2],
  ['6 · BY 1911', 'The families of Toribio Richarte and Anacleto Álvarez, farming the old terraces.', 3],
  ['7 · 24 JULY 1911', 'A small boy, Richarte’s son, who led the way in. Nobody wrote down his name.', 3],
  ['8 · LAST', 'Professor Hiram Bingham, with Sergeant Fabián Carrasco.', 2]
];
const qx = 10, qw = 48.67;
const queue = [];
let qy = 287;
queue.push({ add: { type: 'kicker', x: qx, y: qy, w: qw, h: 7, color: 'red', text: 'WHO GOT THERE FIRST' } });
queue.push({ add: { type: 'deck', x: qx, y: qy + 7.2, w: qw, h: 5.5, size: 9.5, text: 'As far as anyone wrote it down' } });
qy += 14.5;
const LINE = 8.8 * 1.3 * 0.3528; // mm per line of the entries
QUEUE.forEach(([k, t, n], i) => {
  const bh = n * LINE + 1.4;
  queue.push({ add: { type: 'headline', x: qx, y: qy, w: qw, h: 4.8, size: 9.5, color: i === 7 ? 'red' : 'ink', font: 'label', text: k } });
  queue.push({ add: { type: 'body', x: qx, y: qy + 4.9, w: qw, h: bh, columns: 1, size: 8.8, leading: 1.3, gap: 0, dropcap: false, indent: false, justify: false, text: t } });
  qy += 4.9 + bh + 1.7;
});
queue.push({ add: { type: 'body', x: qx, y: 454, w: qw, h: 11, columns: 1, size: 8, leading: 1.25, gap: 0, dropcap: false, indent: false, justify: false, color: 'soft',
  text: 'Sources: Bingham, Inca Land (1922); Peru’s Ministry of Culture (2020); Burger and others (2021).' } });

export default {
  template: 'frontsentence',
  headline: ['The explorer was the last to arrive'],
  dateline: [{ place: 'MACHU PICCHU', date: '24 JULY 1911' }],
  body: [opening, inside],
  image: [
    { img: 'p01-birdseye',
      caption: 'Machu Picchu’s ridge, with the peak of Huayna Picchu behind it and the Urubamba River looping far below, photographed by Hiram Bingham during the clearing of 1912. The ruins lie on the saddle in front of the peak.',
      credit: 'PHOTOGRAPH: HIRAM BINGHAM · NATIONAL GEOGRAPHIC, APRIL 1913 · PUBLIC DOMAIN' }
  ],
  _layout: [
    { find: { type: 'masthead', nth: 0 }, set: { h: 46 } },
    { add: { type: 'edition', x: 10, y: 59, w: 154, h: 27, size: 62 } },
    { find: { type: 'dateline', nth: 0 }, set: { x: 168, y: 63, w: 154, h: 8, align: 'right' } },
    { find: { type: 'image', nth: 0 }, set: { x: 10, y: 130, w: 312, h: 152 } },
    { find: { type: 'headline', nth: 0 }, set: { y: 90, h: 21, w: 312, size: 50, leading: 0.95 } },
    { add: { type: 'deck', x: 10, y: 112, w: 312, h: 15, size: 13,
      text: 'On a wet morning in July 1911 an American professor climbed to a ruined city in the Andes. Farmers were living there, a small boy showed him round, and a man had written his name on the wall nine years before.' } },
    ...queue,
    { add: { type: 'rule', x: 60.4, y: 287, w: 1, h: 178, orientation: 'v', thickness: 0.2, color: 'ink' } },
    { find: { type: 'body', nth: 0 }, set: { x: 62.67, y: 287, w: 154, h: 178, columns: 3, size: 10, leading: 1.36, dropcap: true } },
    { add: { type: 'stat', x: 220.67, y: 287, w: 101.33, h: 52, number: '3,000+', unit: 'varieties of potato',
      label: 'Grown in Peru, by the agriculture ministry’s count in 2023. The potato is on page 6.' } },
    { find: { type: 'rule', nth: 0 }, set: { x: 218.2, y: 287, w: 1, h: 178, orientation: 'v', thickness: 0.2 } },
    { find: { type: 'kicker', nth: 0 }, set: { x: 220.67, y: 337, w: 101.33 } },
    { find: { type: 'body', nth: 1 }, set: { x: 220.67, y: 346, w: 101.33, h: 119, columns: 1, size: 10.5, leading: 1.78 } }
  ]
};
