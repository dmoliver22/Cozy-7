// Issue 008 · page 6 · ZEROS IN STONE · custom: the magnifying glass. The 1892 plate tall on the left with the two numbers ringed;
// two drawn lenses enlarge "270" and "50"; the story under them; a sand box on which zero came first; the word "empty" borrowed twice,
// with the Latin page where the scribe left the digits blank.
// Sources (ledger D):
// - Hultzsch, Epigraphia Indica I (1892) pp. 154–162: the garden passage (p. 160, page image), the oil (p. 161, image), the gardeners
//   and "fifty garlands—mālā 50—…" and "for as long a time as the moon…" (pp. 161–162, page images read this session); "royal yards"
//   (p. 155, OCR); Alla built the Vishnu temple (named after his father) and the temple of the nine Durgās.
// - Cunningham, ASR II (1871): "only 12 feet square", portico on 4 pillars, the inscription inside on the left (OCR).
// - G. F. Hill (1910), quoted by Smith & Karpinski (1911) p. 52: "The earliest undoubted occurrence of a zero in India".
// - Clark (1930) for Āryabhata; Colebrooke (1817) for Brahmagupta (paraphrased); Bodleian statement (2017) for the three bark dates;
//   Cambodia 683 is hedged ("reported"; via search).
// - Boncompagni (1857) pp. 1, 3 (page images): "Dixit algoritmi", the four-dot gap and its footnote, "circulum paruulum";
//   Liber abbaci ch. 1 (OCR); Skeat for cipher and zero; Smith & Karpinski p. 97 for "algorism" (algorithm hedged).

const STORY = `In the year 876 the gardeners of Gwalior, in central India, agreed to give two temples fifty garlands of flowers every day, “for as long a time as the moon, the sun and the earth exist”. The agreement was cut in stone, and when the stone-cutter came to write the 50, he added a small ring. It is one of the oldest zeros in India, and it is in a flower order.
The stone is the inside wall of a small temple cut from the solid rock, on a bend of the road that climbs to Gwalior Fort. It is not a hymn or a king’s boast. It is a town’s paperwork. The temple had been made by Alla, the commander of the fort, who also built a second temple, to nine goddesses, across a river. In the year 933 of the local calendar, AD 876, “the whole town” gave that second temple a piece of land for a flower garden, “two hundred and seventy royal hastas—hasta 270—in length (and) one hundred and eighty-seven hastas—hasta 187—in breadth”. A hasta was a measure of length; the inscription’s translator in 1892, Eugen Hultzsch, called these ones “royal yards”.
Then came the running costs. The guild of oil-millers was to give a measure of oil from every mill, once a month. The chiefs of the gardeners, who lived on top of the fort hill, were named one by one, each with his father. With the rest of their guild they were to give the two temples “fifty garlands—mālā 50—of such market flowers as are available at the particular season”, every day.
Look at how the numbers are written. Each is given in words, the way a cheque is written out, and then again in figures. Those figures are the ancestors of the ones on this page. And in 270 and in 50, where the last place is empty, the stone-cutter put a small ring.
On the plate printed in 1892, made by pressing paper into the letters, the ring is less than half the height of the 7 beside it, and it sits high, like a degree sign. It is a zero: not the word for nothing, but a figure that holds an empty place, so that 27 becomes 270.
In 1910 G. F. Hill of the British Museum called it “the earliest undoubted occurrence of a zero in India”. It is not the oldest zero in the world, as is sometimes said, and the box on this page explains why it may not even be the oldest in India. But it is cut into a building and it carries its own date, which is why it is so often quoted.
The year 933 is written in figures too, but it has no zero, and nor has 187. The town wrote nothing only when it had to.
Over the temple door there is a second inscription, a poem of twenty-seven verses, dated a year earlier and in words alone, so it holds no figures at all. Hultzsch warned that its poet’s “extravagant hyperboles will appear startling and amusing”. Near the end it hopes the temple will stand for as long as “the oceans will contain unfathomable water”.`;

const OLDEST = `Nobody can point to the first zero. This is what the old documents allow us to say.
499. The astronomer Āryabhata describes numbers that are, in a 1930 translation, “from place to place each ten times the preceding”. That is place value. Whether he had a sign for an empty place is not known.
628. Brahmagupta sets out rules for working with zero as a number: adding it, taking it away, multiplying by it. Not all of them have lasted. He held that zero divided by zero is zero, which no mathematician would accept today.
683. Zeros written as dots are reported on a stone from Cambodia of this year, dated by an Indian calendar.
Undated. A book of sums on birch bark, found in 1881 in what is now Pakistan, uses a dot for zero. In 2017 the Bodleian Library in Oxford had three pieces of its bark radiocarbon-dated. The answers were centuries apart, from the third century to the tenth, so when the dots were written is still argued over.
876. Gwalior: a ring, cut in stone, with a date.
The idea of a mark for an empty place was not India’s alone: the Babylonians and the Maya had their own. What came out of India was the whole set, nine figures and a zero, each worth ten times more for every step to the left. It is the system the world now counts in.`;

const WORD = `In Sanskrit the empty place was called śūnya, “empty”. Arabic writers translated it as sifr, which also means empty. Latin books spelled that zephirum, and Italians wore it down to zefiro and then to zero. The same Arabic word gave English cipher.
The figures reached Europe through a book written in Baghdad around 825 by al-Khwārizmī, whose name, by most accounts, gave us the word algorithm. In 1202 Leonardo of Pisa, who had learned them as a boy at Bugia, in North Africa, where his father worked in the customs house, began his Book of the Abacus with them: “The nine figures of the Indians are these: 9 8 7 6 5 4 3 2 1. With these nine figures, and with this sign 0, which in Arabic is called zephirum, any number whatever is written.”`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'ZEROS IN STONE', sub: 'Gwalior, 876: a town’s paperwork, and the figures the world now counts in' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 18, size: 40, text: 'Fifty garlands a day, and a little ring for nothing' } },
    { add: { type: 'deck', x: 10, y: 57.5, w: 312, h: 12, size: 13, text: 'Land by the royal yard, oil by the mill, flowers by the day: under the magnifying glass, a temple’s running costs from 876.' } },
    // left: the plate, cut to its top two-thirds (both rings kept)
    { add: { type: 'image', x: 10, y: 72, w: 101.33, h: 112, img: 'p06-plate', fit: 'cover',
      caption: 'The inscription as printed in Epigraphia Indica, 1892, from a paper impression, so the letters show white. Our red rings mark the 270 and the 50.',
      credit: 'EPIGRAPHIA INDICA, VOL. I · PUBLIC DOMAIN' } },
    // left: which zero came first
    { add: { type: 'box', x: 10, y: 188, w: 101.33, h: 140, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 14, y: 192, w: 93.33, h: 5, color: 'red', text: 'THE BOX · WHAT CAME FIRST' } },
    { add: { type: 'headline', x: 14, y: 198, w: 93.33, h: 10, size: 21, text: 'Which zero is the oldest?' } },
    { add: { type: 'body', x: 14, y: 211, w: 93.33, h: 114, columns: 2, gutter: 4, size: 9.3, leading: 1.4, dropcap: false, justify: false, text: OLDEST } },
    { add: { type: 'image', x: 10, y: 332, w: 101.33, h: 133, img: 'p06-kaye', fit: 'cover',
      caption: 'Two leaves of the Bakhshali manuscript, written on birch bark and found in 1881, as photographed for G. R. Kaye’s edition of 1927.',
      credit: 'KAYE, THE BAKHSHALI MANUSCRIPT, 1927 · PUBLIC DOMAIN' } },
    // right: the lenses
    { add: { type: 'image', x: 115.33, y: 72, w: 206.67, h: 112, img: 'p06-glass', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'rule', x: 115.33, y: 187, w: 206.67, h: 1, thickness: 0.6 } },
    { add: { type: 'body', x: 115.33, y: 190, w: 206.67, h: 124, columns: 3, gutter: 4.5, size: 9.8, leading: 1.42, dropcap: true, justify: false, text: STORY } },
    { add: { type: 'rule', x: 115.33, y: 317, w: 206.67, h: 1, thickness: 0.6 } },
    { add: { type: 'kicker', x: 115.33, y: 320, w: 206.67, h: 5, color: 'red', text: 'THE WORD FOR NOTHING' } },
    { add: { type: 'headline', x: 115.33, y: 326, w: 206.67, h: 10, size: 22, text: 'How “empty” became zero, and cipher too' } },
    { add: { type: 'image', x: 115.33, y: 340, w: 101.33, h: 46, img: 'p06-word', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'pullquote', x: 115.33, y: 390, w: 101.33, h: 75, size: 28, text: 'A little circle like the letter o', attribution: 'Al-Khwārizmī, in Latin, on the sign for an empty place' } },
    { add: { type: 'body', x: 220.67, y: 340, w: 101.33, h: 78, columns: 2, gutter: 4, size: 9.6, leading: 1.4, dropcap: false, justify: false, text: WORD } },
    { add: { type: 'rule', x: 220.67, y: 421, w: 101.33, h: 1, thickness: 0.3 } },
    { add: { type: 'kicker', x: 220.67, y: 424, w: 101.33, h: 5, color: 'red', style: 'plain', text: 'LEONARDO’S NINE FIGURES, AND HIS SIGN' } },
    { add: { type: 'headline', x: 220.67, y: 431, w: 84, h: 20, size: 30, font: 'label', text: '9 8 7 6 5 4 3 2 1' } },
    { add: { type: 'headline', x: 304, y: 431, w: 18, h: 20, size: 30, font: 'label', color: 'red', text: '0' } },
    { add: { type: 'kicker', x: 220.67, y: 452, w: 101.33, h: 5, style: 'plain', color: '#6b665c', text: 'IN THE ORDER HE WROTE THEM, PISA, 1202' } }
  ]
};
