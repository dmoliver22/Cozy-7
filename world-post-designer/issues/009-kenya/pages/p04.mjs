// Issue 009 · page 4 · A PRESENT FOR THE EMPEROR · custom: the tall giraffe. The painting fills four columns and two-thirds of the height at the
// right; its story runs down the left under a headline as narrow as a door; across the foot, the second present from Malindi, a pilot.
// Sources (V5, Q5, Q6; C):
// - Geoff Wade (trans.), Southeast Asia in the Ming Shi-lu: 20 Sept 1414; 7 and 20 Dec 1415; 28 Dec 1416 [read]. Ma-lin = Malindi: Pelliot, Mills.
// - B. Laufer, The Giraffe in History and Art (Field Museum, 1928), pp. 44, 46 and Plate IV. The plate runs across the book's fold, which we have closed
//   (scripts/p04_pics.py). The painting: Metropolitan Museum 47.18.21, A.D. 1600-1800; toned after the museum's colour detail (scripts/review_pics.py); the museum says that it goes back to pictures of Bengal's giraffe.
// - E. G. Ravenstein (trans.), A Journal of the First Voyage of Vasco da Gama (1898), pp. 40-48, 89-91, notes 132, 228 [read]. Beaujard (2019).
// Not printed: Peking; "unicorn" without "a kind of"; "he refused to be congratulated"; Ibn Majid as the pilot; the pilot's name; a giraffe going home.
const GIRAFFE = `Lu Zhen, a minister of the emperor of China, had good news. It was 7 December 1415, and a present was on its way from the far side of the ocean. It came from a place that the Chinese wrote as Malin. Scholars take that to be Malindi, on the coast of Kenya. The present was a giraffe.
Bengal had sent one the year before, and the court had called it a qilin. That is a magic beast, a kind of unicorn, which was said to appear when a ruler was good. Now there would be two. Lu Zhen asked if he might bring all the ministers to read out an address of congratulation.
The emperor did not see why. He had allowed an address for a new edition of the classics, he said, because the classics teach people how to rule. “What sort of disadvantages or benefits will the giraffe bring?” The matter was shelved.
On 20 December the giraffe came, and the emperor received it at the Feng-tian Gate. The officials bowed to the ground and congratulated him all the same. His goodness had reached the most distant peoples, they said, and here was the sign.
“How could it be my virtuous power which brought this about?” said the emperor. It was thanks to his late father, and to them. In future they should try harder to be good. “When the distant peoples come to Court we must not become conceited.”
Nobody wrote down how you take a giraffe across an ocean. A year later the envoys of Malin set out for home with a suit of patterned silk each, and the admiral Zheng He was sent with more silk for their king.`;
const PILOT = `Nobody had come to the ships for two days, so Vasco da Gama seized one of the king’s servants and sent word that he wanted his pilot.
It was April 1498, at Malindi. The Portuguese had sailed round Africa, and they did not know the way to India. The king had promised them men who did. He had had himself carried down to the sea to ask da Gama ashore, for the second time. He had a helpless father, he said, who wanted to see the stranger. He and his sons would sit in the Portuguese ships as hostages until da Gama was safely back. Da Gama sent his excuses.
Now the pilot came. The journal of the voyage does not name him. Later writers say that he was a man from Gujarat, in India, and historians no longer think that he was the great Arab navigator Ahmad ibn Majid.
They sailed on 24 April. For twenty-three days they saw no land. Then there were mountains. When the ships were nearer the pilot told them that the mountains stood above Calicut, and “that this was the country we desired to go to”.
In January 1499 they were back at Malindi, with many men sick. The king sent out sheep. They asked him for oranges, and for an elephant’s tusk, and he had a tusk fetched at once. When they left there was a young man of Malindi on board, who wanted to see Portugal. The journal leaves out his name too. He saw it, and in 1501 he came home.`;
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'A GIRAFFE AND A PILOT', sub: 'What Malindi sent to China, and what the Portuguese took' } },
    { add: { type: 'headline', x: 10, y: 37, w: 101.33, h: 92, size: 82, leading: 0.98, text: 'What\nuse is a\ngiraffe?' } },
    { add: { type: 'body', x: 10, y: 130, w: 101.33, h: 214, columns: 2, gutter: 4, size: 11.6, leading: 1.38, justify: false, dropcap: true, text: GIRAFFE } },
    { add: { type: 'image', x: 115.33, y: 38, w: 206.67, h: 306, img: 'p04-giraffe', fit: 'cover',
      caption: 'A giraffe and two keepers, painted in China between 1600 and 1800, after older pictures of the giraffe that came from Bengal in 1414. The plate is from 1928 and has no colour: the brown of the silk is ours.', credit: 'METROPOLITAN MUSEUM OF ART · LAUFER, 1928 · PUBLIC DOMAIN' } },
    { add: { type: 'rule', x: 10, y: 349, w: 312, h: 1, color: '#1d1b18' } },
    { add: { type: 'headline', x: 10, y: 352, w: 101.33, h: 60, size: 47, leading: 1.0, text: 'The pilot who already knew the way' } },
    { add: { type: 'headline', x: 10, y: 416, w: 100, h: 30, size: 19.5, leading: 1.12, color: '#B5121B', text: 'That is how Europe found the sea road to India. It took a hostage and asked the way.' } },
    { add: { type: 'body', x: 115.33, y: 354, w: 206.67, h: 91, columns: 4, gutter: 4, size: 11, leading: 1.38, justify: false, dropcap: false, text: PILOT } },
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p04-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
