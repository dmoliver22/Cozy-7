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

// Today: UNESCO World Heritage tentative list no. 6606, "Jingkieng jri: Living Root Bridge Cultural Landscapes", submitted
//   17 Feb 2022 (via search; Deccan Herald, The Diplomat and others the same: some 72 villages). Worded so that it stays true
//   whatever is decided later.
const BRIDGES = `The bridge below Cherrapunji had been made, the people of Ringhot said, by their grandfathers, and it was still growing. It was a tree. A large India-rubber tree stood on a boulder by the river, and two or three of its long roots had been stretched across the stream “whilst still easily pliable”, one above the other. Shoots from the upper root had been “bound round, and grown into the lower”, so that one made the hand-rail and the other the footway. It was more than eighty feet long and about twenty feet above the water in the dry season.
In 1844 a young lieutenant of the Bengal Engineers, Henry Yule, crossed it and put it in print, believing that “no account of any thing similar has yet been published”. The roots’ free ends, he wrote, had struck firmly into the earth on the far bank, “and now form a living bridge of great, and yearly increasing strength.”
He at first supposed it was unique, “perhaps half accidental”. It was not. He found “such bridges in every stage, from that of two slender fibres hung across the stream” to bridges like this one, and “not less than half a dozen within as many miles of Cherra”. One he measured at ninety feet in clear span. Most were grown from the roots of two trees, one on each bank, “apparently planted for the purpose”, and bound together in the middle.
Not every Khasi bridge was alive. Yule also went to see a bridge of rattan canes hung forty feet above a river. The hill people, he wrote, “are afraid to trust themselves on it”, while the men of the valleys crossed it drunk or sober. When he got there, the last year’s floods had broken it.
Root bridges are still grown and crossed in some seventy villages of these hills, and in 2022 India put them on its list of candidates for World Heritage. A bridge like this is planted by one generation and walked on by the next, and it is still growing as they cross.`;

const RAIN = `Yule had one more report from Cherra, and he wrote it “with some hesitation”. A friend there kept a rain gauge, “a large glass jar, having a funnel fitted with projecting eaves”. In August 1841, on five days running, it caught thirty inches of rain a day. The month’s total was 264 inches, “or, that there may be no mistake, twenty-two feet of rain.”
Hooker and his companion Thomas Thomson spent the rains of 1850 at Churra, as Cherrapunji was also written. They too recorded thirty inches in one day and night. The streams rose “fourteen feet in as many hours”. To dry their plants they kept “three immense coal fires” going, with fifteen men at work from morning till night.
Hooker put it down to “the abruptness of the mountains which face the Bay of Bengal”. The rain was also strangely local. At Silhet, “not thirty miles further south”, the year’s rain was under 100 inches.
The twelve months from August 1860 at Cherrapunji are the record usually given for a single year anywhere: about 26.5 metres of rain. The column down the left of this page is drawn to that scale.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE BRIDGES THAT GROW', sub: 'The Khasi hills of north-east India, where the rain is measured in feet' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 18, size: 40, text: 'The bridge their grandfathers planted' } },
    { add: { type: 'deck', x: 10, y: 57.5, w: 312, h: 12, size: 13, text: 'Under some of the heaviest rain on earth, Khasi villages grew bridges from the roots of living trees.' } },
    // the rain column, left
    { add: { type: 'image', x: 10, y: 72, w: 48.67, h: 393, img: 'p05-gauge', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    // top: the living bridge, the full five columns
    { add: { type: 'image', x: 62.67, y: 72, w: 259.33, h: 152, img: 'p05-live', fit: 'cover',
      caption: 'A “living bridge” of fig roots in the Khasi hills: a wood engraving by J. W. Whymper for Joseph Hooker’s Himalayan Journals, 1855 edition.',
      credit: 'WELLCOME COLLECTION · PUBLIC DOMAIN' } },
    { add: { type: 'rule', x: 62.67, y: 227, w: 259.33, h: 1, thickness: 0.6 } },
    // the bridges story
    { add: { type: 'body', x: 62.67, y: 231, w: 154, h: 113, columns: 3, gutter: 4, size: 9.5, leading: 1.4, dropcap: true, justify: false, text: BRIDGES } },
    { add: { type: 'image', x: 220.67, y: 231, w: 101.33, h: 80, img: 'p05-grow', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'pullquote', x: 220.67, y: 315, w: 101.33, h: 29, size: 14.5, text: '“Drunk or sober, light or laden, with indifference and security.”', attribution: 'Yule, 1844, of the valley men on a cane bridge' } },
    { add: { type: 'rule', x: 62.67, y: 347, w: 259.33, h: 1, thickness: 0.6 } },
    // the rain
    { add: { type: 'kicker', x: 62.67, y: 350, w: 259.33, h: 5, color: '#B5121B', text: 'THE RAIN THAT FEEDS THEM' } },
    { add: { type: 'headline', x: 62.67, y: 356, w: 259.33, h: 12, size: 24, text: '“Or, that there may be no mistake, twenty-two feet of rain”' } },
    { add: { type: 'image', x: 62.67, y: 370, w: 154, h: 95, img: 'p05-churra', fit: 'cover',
      caption: 'Churra from the hills, drawn by Joseph Hooker: Khasi standing stones in front, the station on its bare plateau, and the flooded plains far below. Tinted lithograph, 1854.',
      credit: 'WELLCOME COLLECTION · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: 220.67, y: 370, w: 101.33, h: 95, columns: 2, gutter: 4, size: 9.3, leading: 1.38, dropcap: false, justify: false, text: RAIN } }
  ]
};
