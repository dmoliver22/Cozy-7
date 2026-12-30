// Issue 008 · page 5 · THE BRIDGES THAT GROW · custom: the rain column. A tall drawn column of rain down the left edge, to scale; Whymper's
// engraving of a living bridge across the top; Yule's 1844 plate and a drawn diagram of how the bridge is made; Hooker's Churra below
// with the rain story.
// Sources (ledger E, stories 1 and 3):
// - Yule, "Notes on the Kasia Hills, and People", JASB XIII pt 2 (1844) pp. 612–614 [OCR; Plate I seen]: every quotation in the
//   bridges story; the rain gauge, August 1841, "twenty-two feet of rain".
// - Hooker, Himalayan Journals (1854; Gutenberg text): "inosculate…"; 1 June, Churra, "thirty inches in one day and night", "fourteen
//   feet in as many hours", "three immense coal fires", fifteen men, "the abruptness of the mountains…", Silhet "under 100 inches";
//   Hooker and Thomson.
// - Blanford (1889) for the column's average year and the 1876 falls; the 1860–61 record is "usually given" (WMO/Guinness via search).
// Not printed (not read at source): the 2019 study, bridge ages, UNESCO status, Sohra, WMO's monthly record.

const BRIDGES = `The first outsider known to have put one in print was Henry Yule, a lieutenant of the Bengal Engineers, in 1844. Below Cherrapunji, in the Khasi hills of north-east India, he crossed a river by a bridge he thought “worthy of description, as I believe no account of any thing similar has yet been published”.
It was a tree. A large India-rubber tree grew on a boulder by the river. “Two or three of the long fibres, whilst still easily pliable, have been stretched across the stream, and their free ends fastened on the other bank. There they have struck firmly into the earth, and now form a living bridge of great, and yearly increasing strength.”
Two great roots ran one above the other, and shoots from the upper one had been “bound round, and grown into the lower”, so that one made the hand-rail and the other the footway. The bridge was more than eighty feet long and about twenty feet above the water in the dry season. It had been made by the people of Ringhot, and “the present generation say, it was made by their grandfathers.”
Yule at first supposed it was unique, “perhaps half accidental”. It was not. He found “such bridges in every stage, from that of two slender fibres hung across the stream” to bridges like this one, and “not less than half a dozen within as many miles of Cherra”. One he measured at ninety feet in clear span. Most were grown from the roots of two trees, one on each bank, “apparently planted for the purpose”, and bound together in the middle.
Not every Khasi bridge was alive. Yule also went to see a bridge of rattan canes hung between two trees, forty feet above a river. The hill people, he wrote, “are afraid to trust themselves on it”, while the men of the valleys “cross it drunk or sober, light or laden, with indifference and security”. When he got there, the last year’s floods had broken it.
In 1850 the botanist Joseph Hooker came to the same hills. He wrote of fig trees whose roots “inosculate and form natural grafts”, and which were put to use “in bridging streams, and in constructing what are called living bridges, of the most picturesque forms”. A bridge like this is planted by one generation and walked on by the next, and it is still growing as they cross.`;

const RAIN = `Yule had one more report from Cherra, and he wrote it “with some hesitation”. A friend there kept a rain gauge, “a large glass jar, having a funnel fitted with projecting eaves”. In August 1841, on five days running, it caught thirty inches of rain a day. The month’s total was 264 inches, “or, that there may be no mistake, twenty-two feet of rain.”
Hooker and his companion Thomas Thomson spent the rains of 1850 at Churra, as Cherrapunji was also written. They too recorded thirty inches in one day and night. The streams rose “fourteen feet in as many hours”. To dry their plants they kept “three immense coal fires” going, with fifteen men at work from morning till night.
Hooker put it down to “the abruptness of the mountains which face the Bay of Bengal”. The rain was also strangely local. At Silhet, “not thirty miles further south”, the year’s rain was under 100 inches. Even Hooker’s own gauges disagreed: one that read the same as the station’s gauge beside it caught “a widely different quantity” half a mile away.
The twelve months from August 1860 at Cherrapunji are the record usually given for a single year anywhere: about 26.5 metres of rain. The column down the left of this page is drawn to that scale.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE BRIDGES THAT GROW', sub: 'The Khasi hills, where the rain is measured in feet and the bridges are alive' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 18, size: 40, text: 'A bridge that grows stronger every year' } },
    { add: { type: 'deck', x: 10, y: 57.5, w: 312, h: 12, size: 13, text: 'Under some of the heaviest rain on earth, the villages of the Khasi hills grew their bridges from the roots of living trees. In 1844 a British officer described one in print, believing no one had before.' } },
    // the rain column, left
    { add: { type: 'image', x: 10, y: 72, w: 48.67, h: 393, img: 'p05-gauge', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    // top: the living bridge
    { add: { type: 'image', x: 62.67, y: 72, w: 206.67, h: 127, img: 'p05-live', fit: 'cover',
      caption: 'A “living bridge” of fig roots in the Khasi hills: a wood engraving by J. W. Whymper for Joseph Hooker’s Himalayan Journals, 1855 edition.',
      credit: 'WELLCOME COLLECTION · PUBLIC DOMAIN' } },
    { add: { type: 'stat', x: 273.33, y: 72, w: 48.67, h: 44, number: '90', unit: 'feet', label: 'the clear span of one living bridge Yule measured in 1844' } },
    { add: { type: 'pullquote', x: 273.33, y: 120, w: 48.67, h: 79, size: 16, text: 'A living bridge of great, and yearly increasing strength.', attribution: 'Henry Yule, 1844' } },
    { add: { type: 'rule', x: 62.67, y: 202, w: 259.33, h: 1, thickness: 0.6 } },
    // the bridges story
    { add: { type: 'body', x: 62.67, y: 206, w: 154, h: 124, columns: 3, gutter: 4, size: 9.5, leading: 1.4, dropcap: true, text: BRIDGES } },
    { add: { type: 'image', x: 220.67, y: 206, w: 101.33, h: 84, img: 'p05-yule', fit: 'cover',
      caption: 'Plate I of Yule’s paper, 1844: “Bridge at Temshung in the Kasia Hills”. It shows the living bridge he measured at ninety feet in clear span.',
      credit: 'JOURNAL OF THE ASIATIC SOCIETY OF BENGAL · PUBLIC DOMAIN' } },
    { add: { type: 'image', x: 220.67, y: 292, w: 101.33, h: 40, img: 'p05-grow', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'rule', x: 62.67, y: 334, w: 259.33, h: 1, thickness: 0.6 } },
    // the rain
    { add: { type: 'kicker', x: 62.67, y: 337, w: 259.33, h: 5, color: 'red', text: 'THE RAIN THAT FEEDS THEM' } },
    { add: { type: 'headline', x: 62.67, y: 343, w: 259.33, h: 12, size: 24, text: '“Or, that there may be no mistake, twenty-two feet of rain”' } },
    { add: { type: 'image', x: 62.67, y: 357, w: 154, h: 108, img: 'p05-churra', fit: 'cover',
      caption: 'Churra from the hills, drawn by Joseph Hooker: Khasi standing stones in front, the station on its bare plateau, and the flooded plains far below. Tinted lithograph, 1854.',
      credit: 'WELLCOME COLLECTION · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: 220.67, y: 357, w: 101.33, h: 108, columns: 2, gutter: 4, size: 9.3, leading: 1.38, dropcap: false, text: RAIN } }
  ]
};
