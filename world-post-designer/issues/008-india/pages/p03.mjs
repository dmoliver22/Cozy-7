// Issue 008 · page 3 · STRANGE BUT TRUE · custom: the board of nine. Eight numbered squares on a 3 × 3 board, alternately sand and white,
// each with a short true story and a small drawing; Tagore's square is double, down the right, with his portrait.
// Sources (ledger F unless stated; all read at source in OCR or page image):
// 1 Strachey, The Finances and Public Works of India (1882) pp. 219–220, 225: 1869, Indus to the Mahanadi, 2,300 miles, nearly 12,000 men,
//   1,727 guard-posts, "an immense impenetrable hedge" along the greater part of the later line of more than 1,500 miles, the tigers, 1879.
// 2 Dirom (1793), glossary "Rocket" and the night attack; Congreve (1827): 1804, 1817, "no remuneration".
// 3 Ain-i-Akbari, Ain 22, Blochmann (Calcutta, 1873) pp. 55–56, as V3 corrected it: "Both at home and on travels, he drinks Ganges water",
//   sealed jars, saltpetre 2½ to 5 sers, a quarter of an hour, ice in fourteen stages from 45 kos from Lahore, "All ranks…", the
//   footnote on American ice.
// 4 Fleet, CII III (1888) No. 32, pp. 139–142: dimensions, "having the name of Chandra", "lofty standard", Vishnupada, "excellent
//   preservation… substance". Chandragupta II is the usual identification (hedged: "usually taken to be").
// 5 Kaye, Astronomical Observatories of Jai Singh (ASI, 1918) pp. 12, 52. Picture: T. and W. Daniell, "The Observatory at Delhi",
//   aquatint published 1 May 1815 (Wellcome V0024773, Public Domain Mark).
// 6 Ain-i-Akbari vol. II, Jarrett (1891) pp. ~230–231; NASA Earth Observatory, 29 Nov 2004 (archive.org lonar_ast_2004334); NASA
//   Photojournal titles PIA18541 etc. ("Lonar" crater on Mars).
// 7 Murray, A History of Chess (1913) pp. 51–53: Subandhu, Bana on Harsha, the unchequered board.
// 8 Mann 1918 pp. 6–7, 17 (page image): Singpho, 1834, 10 January 1839, Mincing Lane, eight lots, 5s first bid, "nearly sixty bids",
//   34s, Captain Pidding, "1s. per lb.", "public-spirited motive", "was not good but it was a curiosity".
// 9 Lok Sabha Debates 17 March 1992 and Rajya Sabha Debates 30 March 1992 (V1 Q3, OCR): Ordinance No. 9 of 1991, 28 December 1991;
//   Arjun Singh: "arose out of a public demand", "the national poet", "only for that specific purpose", "only for one person";
//   Bhargava: Tagore "passed away in 1941". Life + 60 still the rule (ledger G §0).

// Square 1 opening: Strachey (1882) pp. 219–220, "If put down in Europe, it would have stretched from London to Constantinople"
//   (of the 1,500-mile line). Square 4: Balasubramaniam (IIT Kanpur), Current Science 2000–04, paraphrase only (abstracts via
//   search; IUPAC Chemistry International 2005, 27:6): phosphorus at the metal–scale interface helps a protective film; slow, not no, rust.
// Square 5 of the first build (Jai Singh's sundial, "Two minutes out") was dropped to give Tagore a double square.
// Tagore portrait: frontispiece of Ernest Rhys, Rabindranath Tagore: a biographical study (Macmillan, 1915), archive.org
//   rabindranathtago00rhysuoft leaf 0008, "From a photograph by John Trevor": published 1915.
const T = [
  ['The hedge across India',
   `For years a hedge of thorns ran across British India, long enough, Sir John Strachey reckoned, to stretch from London to Constantinople. It was guarding salt.
Salt was taxed at different rates in different provinces, and the customs line kept cheap salt out of the dearer ones. In 1869 it ran 2,300 miles, from the Indus to the Mahanadi, and nearly 12,000 men watched it from 1,727 guard-posts. Most of it was “an immense impenetrable hedge of thorny trees and bushes”, patrolled night and day except in wild parts of the Central Provinces, “where tigers bar the way alike to smuggler and customs officer after dark”. It was abolished in 1879.`],
  ['The rockets that bounced',
   `British officers fighting Tipu Sultan of Mysore in the early 1790s met rockets made of an iron tube “about a foot long, and an inch in diameter, fixed to a bamboo rod of ten or twelve feet”. They could fly “upwards of a thousand yards”. The “ground rockets” would hit the ground, “rise again, and bound along till their force be spent”.
In 1804 William Congreve began making war rockets in London. He knew of the Indian ones, he wrote, but thought them small. From 1817 his rockets were shipped to India, where an East India Company officer began making copies. Congreve complained that he himself had “hitherto received no remuneration”.`],
  ['Ganges water, on ice',
   `The emperor Akbar drank Ganges water, carried to him in sealed jars from a town on the river. He called it “the water of immortality”, his historian Abu’l-Fazl wrote in the 1590s.
It was cooled with saltpetre, and there was ice too, from mountains 45 kos from Lahore (a kos was a couple of miles), by land and boat, in fourteen stages. “All ranks use ice in summer; the nobles use it throughout the whole year.”
When Henry Blochmann put the book into English in Calcutta in 1873, he added a footnote from his own day: “Here, in Calcutta, one ser of American ice costs two annas.” Two pounds of ice, for an eighth of a rupee, and it had come across the world by ship.`],
  ['Sixteen centuries in the rain',
   `Iron left out in the weather rusts away. At Mehrauli in Delhi stands a column of iron twenty-three feet eight inches high that has stood in the open for something like 1,600 years, and its writing can still be read. In 1888 the scholar J. F. Fleet found it “in a state of excellent preservation throughout”.
It does rust, but very slowly. Metallurgists who have studied it, R. Balasubramaniam of IIT Kanpur among them, found that phosphorus in the old iron helps a thin protective skin to form, and Delhi’s fairly dry air helps too.
Its inscription says this “lofty standard of the divine Vishnu” was first set up on a hill. So it was brought here later.`],
  ['The lake from the sky',
   `In the 1590s Akbar’s survey of his empire described Lonar as “a place of great sanctity”, with a lake “surrounded by lofty hills”, and a spring “of great depth”. Its water was “brackish”, but it gave the makings of “glass and soap”, and saltpetre that brought in “a considerable revenue”.
The lake fills a crater blasted out by a meteorite. NASA puts it at almost 1,830 metres across and 150 deep. The proof, published in 1973, was a glass that only the shock of an impact makes. NASA’s account of 2004 put its age at 35,000 to 50,000 years, though that is still argued over. There is now a crater on Mars called Lonar.`],
  ['A law for one poet',
   `Under India’s copyright law, the works of the poet Rabindranath Tagore, who died in 1941, would have passed to everyone fifty years later, at the end of 1991.
On 28 December 1991, with three days to go, the President of India issued an ordinance stretching copyright to sixty years after an author’s death. In Parliament the minister, Arjun Singh, said it “arose out of a public demand” that the copyright in “the works of the national poet” was running out, and that the ordinance “was passed only for that specific purpose”.
Why, then, did every author get ten more years? Because, he said, “we could not have done it for only one person”. Sixty years is still the rule.`],
  ['Frogs for chessmen',
   `Some of the oldest mentions of chess in Indian writing are puns and poetry. In the early 600s the writer Subandhu pictured the rainy season playing “its game with frogs for chessmen”, yellow and green, which “leapt up on the black field … squares”.
Bana, another writer of the time, praised King Harsha’s reign as so peaceful that “only ashtapadas teach the positions of the chaturanga”. Chaturanga, an army of four parts, was also the name of the game, and the ashtapada was its board, eight squares by eight. So the only drill left in the kingdom was on a game board.`],
  ['The dearest tea in London',
   `Tea grew wild in Assam, and the Singpho people there had long made and drunk it. The botanists in Calcutta were slow to believe it, and admitted it only in 1834.
On 10 January 1839 the first Assam tea came up for auction in Mincing Lane, London, in eight lots. The first bid was five shillings a pound. After “nearly sixty bids” the last lot was “knocked down at the extraordinary price of 34s. per lb.” to a Captain Pidding, for tea that “may be produced at 1s. per lb.” The tea, a history of 1918 put it, “was not good but it was a curiosity”.`]
];
const PIC = ['p03-hedge', 'p03-rocket', 'p03-ice', 'p03-pillar', 'p03-lonar', 'p03-tagore', 'p03-chess', 'p03-tea'];
const PH = [52, 50, 44, 52, 48, 0, 58, 58];   // the height of each drawing
const FLOOR = [0, 1, 3, 4];                   // these stand on the floor of their square, from edge to edge (103.4 mm)
// [column, row, rows spanned]
const CELL = [[0, 0, 1], [1, 0, 1], [2, 0, 1], [0, 1, 1], [1, 1, 1], [2, 1, 2], [0, 2, 1], [1, 2, 1]];

const X0 = 10, Y0 = 73, SW = 104, SH = 130.67, PAD = 4;
const L = [];
const text9 = { columns: 2, gutter: 4, size: 9.5, leading: 1.36, dropcap: false, justify: false };
T.forEach(([title, text], i) => {
  const [c, r, span] = CELL[i];
  const x = X0 + c * SW, y = Y0 + r * SH, h = SH * span;
  const sand = (c + r) % 2 === 0;
  L.push({ add: { type: 'box', x, y, w: SW, h, border: 0.25, borderColor: 'ink', fill: sand ? '#f3eee2' : '#ffffff' } });
  L.push({ add: { type: 'headline', x: x + PAD, y: y + 2.5, w: 14, h: 15, size: 34, font: 'label', color: '#B5121B', text: String(i + 1) } });
  L.push({ add: { type: 'headline', x: x + 17, y: y + 5, w: SW - 21, h: 9, size: 16, text: title } });
  if (span === 2) {
    // the double square: the poet himself, his law, and the years
    L.push({ add: { type: 'image', x: x + PAD, y: y + 17.5, w: SW - 2 * PAD, h: 133, img: 'p03-tagore-portrait', fit: 'cover',
      caption: 'Rabindranath Tagore, from a photograph by John Trevor: the frontispiece of Ernest Rhys’s life of the poet, published in London in 1915.',
      credit: 'JOHN TREVOR · MACMILLAN, 1915 · PUBLIC DOMAIN' } });
    L.push({ add: { type: 'body', x: x + PAD, y: y + 154, w: SW - 2 * PAD, h: 69, ...text9, text } });
    L.push({ add: { type: 'image', x: x + PAD, y: y + h - 36, w: SW - 2 * PAD, h: 33, img: PIC[i], fit: 'cover', treatment: 'none', showCaption: false, caption: '', credit: '' } });
  } else {
    const H = PH[i], wide = FLOOR.includes(i);
    L.push({ add: { type: 'body', x: x + PAD, y: y + 17.5, w: SW - 2 * PAD, h: SH - 17.5 - H - (wide ? 1 : 5), ...text9, text } });
    L.push({ add: { type: 'image', x: wide ? x + 0.3 : x + PAD, y: y + SH - H - (wide ? 0.3 : 3), w: wide ? SW - 0.6 : SW - 2 * PAD, h: H, img: PIC[i], fit: 'cover', treatment: 'none', showCaption: false, caption: '', credit: '' } });
  }
});
L.push({ add: { type: 'rule', x: X0, y: Y0, w: 312, h: 1, thickness: 0.8 } });
L.push({ add: { type: 'rule', x: X0, y: 463.6, w: 312, h: 1, thickness: 0.8 } });

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'STRANGE BUT TRUE', sub: 'Eight true stories from India, laid out like a game board' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 18, size: 36, text: 'Tigers on the salt line, and a law for one poet' } },
    { add: { type: 'deck', x: 10, y: 57, w: 312, h: 12, size: 13, text: 'Start anywhere. Every story here has been checked against the old books, surveys and records. There are no snakes on this board.' } },
    ...L
  ]
};
