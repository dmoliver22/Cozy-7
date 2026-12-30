// Issue 009 · page 6 · SNOW ON THE EQUATOR · custom: the argument. A sketch of the mountain in the four middle columns; what its neighbours said
// about the snow runs down the left edge, what London said runs down the right; the story below in four columns, the ice at the right; and
// across the foot, white on black, the last word.
// Sources (V3, Q3-Q6; next-kenya.md 1.1-1.3; B, story 4):
// - J. L. Krapf, Travels (Boston, 1860), pp. 238, 240, 253, 258-261, 269, 442, 443 [page images].
// - W. D. Cooley, Inner Africa Laid Open (London, 1852), pp. 89-90 (Kilimanjaro), 109 (Mount Kenya) [scan's text].
// - H. J. Mackinder, Geographical Journal 15 (1900), pp. 468-475 [page images]. G. Kearns, 1997 and 2021 [read]: the list, Musa Wadi Shabani.
// - W. S. and K. Routledge, With a Prehistoric People (London, 1910), Plate II and pp. 225-226 [page images].
// - The Lewis Glacier: Hastenrath and Kruss, 1992, Table 1 [read]. Glacier photograph: Gregory, 1921, Plate XIII.
// Not printed: that Kivoi described snow or stood beside Krapf; the seven other names; how many lashes; who gave the orders as a fact;
// "96 per cent gone"; any figure after 1987; "Kenya means mist".
const STORY = `On 26 November 1849 a chief called Kivoi came out of his village at Kitui to meet a man who was sitting under a tree. Kivoi’s chief wife walked with him, carrying a black staff. The visitor was a German missionary, Ludwig Krapf. He had said that he would come, and Kivoi had not believed him, because it was so far.
Kivoi traded in ivory and kept slaves, and he had travelled. He had seen the white mountain called Kilimanjaro. There was a greater one, he said, six days’ walk away. If Krapf climbed the hill behind the village, and if the sky was clear, he would see it.
The sky was not clear. There was cloud for a week. On 3 December Krapf said goodbye, and as he was leaving Kitui the cloud lifted. He saw “two large horns or pillars” on an enormous mountain, “covered with a white substance”. It was almost on the equator.
He was the first European to report it, and in London a geographer called W. D. Cooley was not having it. You can read Cooley at the right-hand edge of the page. What the mountain’s own neighbours said is at the left.
Krapf came back in 1851 and asked them. A man from Embu, Rumu wa Kikandi, told him that he had often been to the mountain. He had not gone far up it, because of the cold, and because of “the white matter which rolled down the mountain with a great noise”.
On that second journey Kivoi was taking Krapf to the river Tana when armed men came out of the forest. Kivoi told one of his wives to open Krapf’s umbrella at them. At the sight of it they slowed down. Farther on they attacked, and Kivoi was killed.
In 1899 Halford Mackinder, who taught geography at Oxford, got to the top. He sat there for forty minutes. “There was no snow there,” he told an audience in London.
There was something that he did not tell them. In the expedition’s papers at Oxford is a list of the porters it had hired in Zanzibar. Beside eight of the names, says the geographer Gerry Kearns, somebody has written three words: “shot by orders”. One of the eight was Musa Wadi Shabani. He is “the trusted Musa” in Mackinder’s diary. He had been flogged for throwing away some of the plants that the party had collected.
Whose orders they were is disputed. Mackinder never mentioned the eight in his lectures. He did say that they had been “unfortunate enough to lose a portion of our plants on the homeward journey”.`;
const voice = (x, y, q, who, size = 19, h = 40, hb = 17) => [
  { add: { type: 'headline', x, y, w: 48.67, h, size, leading: 1.06, text: q } },
  { add: { type: 'body', x, y: y + h, w: 48.67, h: hb, columns: 1, size: 9.4, leading: 1.32, justify: false, dropcap: false, color: '#6b665c', text: who } },
];
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'SNOW ON THE EQUATOR', sub: 'Mount Kenya, 1849 to 1987' } },
    { add: { type: 'headline', x: 10, y: 36.5, w: 312, h: 36, size: 75, leading: 1, text: 'Everybody knew but London' } },
    { add: { type: 'kicker', x: 10, y: 76, w: 48.67, h: 5, color: '#B5121B', text: 'SAID IN KENYA' } },
    ...voice(10, 83, '“A white substance, producing very great cold”', 'Rumu wa Kikandi of Embu, 1851. His people called it kirira.', 24, 46),
    ...voice(10, 147, '“White flour”', 'What a man from Rabai, near the coast, thought that it looked like', 24, 11),
    ...voice(10, 180, '“Possessor of Whiteness”', 'A name for God in Kikuyu prayers, written down before 1910', 24, 20),
    { add: { type: 'image', x: 62.67, y: 76, w: 206.67, h: 154, img: 'p06-sketch', fit: 'cover',
      caption: 'Mount Kenya, from the homestead of Katherine and Scoresby Routledge at Nyeri. The sketch is hers.', credit: 'WITH A PREHISTORIC PEOPLE, 1910 · PUBLIC DOMAIN' } },
    { add: { type: 'kicker', x: 273.33, y: 76, w: 48.67, h: 5, color: '#B5121B', text: 'SAID IN LONDON' } },
    ...voice(273.33, 83, '“Wretchedly jejune”', 'W. D. Cooley on Krapf’s report, 1852. Jejune means thin, or childish.', 24, 20),
    ...voice(273.33, 140, '“A delightful mental recognition”', 'Another missionary said that he had seen snow on Kilimanjaro. Cooley wrote that he had only felt that he knew it. That was not, he said, “the evidence of the senses”.', 24, 29, 30),
    { add: { type: 'body', x: 10, y: 235, w: 206.67, h: 145, columns: 4, gutter: 4, size: 10.7, leading: 1.37, justify: false, dropcap: true, text: STORY } },
    { add: { type: 'image', x: 220.67, y: 235, w: 101.33, h: 66, img: 'p06-glacier', fit: 'cover',
      caption: 'Five people with loads on the Lewis Glacier, before 1921. The book does not name them.', credit: 'J. D. MELHUISH · PUBLIC DOMAIN' } },
    { add: { type: 'kicker', x: 220.67, y: 303.5, w: 101.33, h: 5, color: '#B5121B', text: 'THE SAME GLACIER, MEASURED THREE TIMES' } },
    { add: { type: 'image', x: 220.67, y: 310.5, w: 101.33, h: 47, img: 'p06-ice', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 220.67, y: 359, w: 101.33, h: 22, columns: 2, gutter: 4, size: 9.2, leading: 1.34, justify: false, dropcap: false, text: 'This was the mountain’s largest glacier. The squares are to one scale. The ice began to go when the climate grew drier, late in the nineteenth century, and it went on going in a warmer one.' } },
    { add: { type: 'box', x: 10, y: 384, w: 312, h: 61, fill: '#1d1b18', border: 0 } },
    { add: { type: 'headline', x: 16, y: 388, w: 196, h: 55, size: 38, leading: 1.04, color: '#ffffff', text: '“God lives on Kenya. The Swahilis and the missionaries say that he lives in the sky, but they are wrong.”' } },
    { add: { type: 'body', x: 220.67, y: 390, w: 95, h: 52, columns: 1, size: 12, leading: 1.38, justify: false, dropcap: false, color: '#ffffff', text: 'Wa-ma-heu said it (his friends the Routledges spelled the name so) as they rode home one evening, with the sunset on the summit. They asked him if the missionaries had taught him all this. “The Akikuyu,” he answered, “knew it before.”' } },
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p06-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
