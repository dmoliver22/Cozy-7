// Issue 008 · page 3 · STRANGE BUT TRUE · custom: the board of nine. Nine numbered squares in a 3 × 3 board, alternately sand and white,
// each with a short true story and a small drawing; the centre square has the Daniells' aquatint of Jai Singh's observatory at Delhi.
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

const T = [
  ['The hedge across India',
   `In 1869 a customs line ran right across British India, 2,300 miles from the Indus to the Mahanadi. Its job was to stop smuggled salt. Salt was taxed at different rates in different provinces, and the line kept cheap salt out of the dearer ones. Nearly 12,000 men kept watch over it from 1,727 guard-posts.
Even after it was cut back to just over 1,500 miles, most of it was, in the words of Sir John Strachey, who had run the government’s finances, “an immense impenetrable hedge of thorny trees and bushes”. Patrols watched it night and day, its commissioner reported, except in wild parts of the Central Provinces, “where tigers bar the way alike to smuggler and customs officer after dark”. It was abolished in 1879.`],
  ['The rockets that bounced',
   `British officers fighting Tipu Sultan of Mysore in the early 1790s met rockets made of an iron tube “about a foot long, and an inch in diameter, fixed to a bamboo rod of ten or twelve feet”. They could fly “upwards of a thousand yards”. Some burst like shells. Others, the “ground rockets”, had “a serpentine motion”: they hit the ground, would “rise again, and bound along till their force be spent”.
In 1804 an Englishman, William Congreve, began making war rockets of his own. He knew of the Indian ones, he wrote, but thought them small. From 1817 his rockets were shipped to India, where an East India Company officer copied them, “although I myself have hitherto received no remuneration”.`],
  ['The emperor’s ice',
   `The emperor Akbar called it “the water of immortality”, his historian Abul Fazl wrote in the 1590s. “Both at home and on travels, he drinks Ganges water.” It came to him in sealed jars from a town on the river.
Water was cooled with saltpetre, and there was ice too. It came from mountains 45 kos from Lahore, by land and boat, in fourteen stages. “All ranks use ice in summer; the nobles use it throughout the whole year.”
When Henry Blochmann put the book into English in Calcutta in 1873, he added a footnote from his own day: “Here, in Calcutta, one ser of American ice costs two annas.” It had come across the world by ship.`],
  ['The pillar that moved',
   `At Mehrauli in Delhi stands a column of iron twenty-three feet eight inches high. It is sixteen inches across at the foot, and has stood out in the weather for something like 1,600 years.
Its inscription praises a king “having the name of Chandra”, usually taken to be Chandragupta II, who ruled around AD 400. It says that “this lofty standard of the divine Vishnu” was set up on a hill called Vishnupada. So it was raised somewhere else first, and brought here later.
In 1888 the scholar J. F. Fleet found the writing “in a state of excellent preservation throughout, owing, of course, to the nature of the substance on which it is engraved”.`],
  ['Two minutes out',
   `Maharaja Jai Singh built his great sundials of stone and lime, and on a giant scale. The great sundial at Jaipur, the Samrat Yantra, is “nearly 90 feet high and 147 feet long”, and its scale is marked to tell the time to the second.
An official study of 1918, by G. R. Kaye, took a hard look at it. Seconds, he said, were “impossible in practice”, since the shadow it casts has a fuzzy edge. And its two halves disagree, “the eastern quadrant giving readings that are about two minutes out”.
The picture shows his observatory at Delhi, with a sundial of the same kind.`],
  ['The lake from the sky',
   `In the 1590s Akbar’s survey of his empire described Lonar as “a place of great sanctity”, with a lake a kos long and a kos wide, “surrounded by lofty hills”, and a spring “of great depth”. Its water was “brackish”, but it gave the makings of “glass and soap”, and saltpetre that brought in “a considerable revenue”.
The lake fills a crater blasted out by a meteorite. NASA puts it at almost 1,830 metres across and 150 deep. The proof, published in 1973, was a glass that only the shock of an impact makes. NASA’s account of 2004 put its age at 35,000 to 50,000 years, though that is still argued over. There is now a crater on Mars called Lonar.`],
  ['Frogs for chessmen',
   `Some of the oldest mentions of chess in Indian writing are puns and poetry. In the early 600s the writer Subandhu pictured the rainy season playing “its game with frogs for chessmen”, yellow and green, which “leapt up on the black field … squares”.
Bana, another writer of the time, praised King Harsha’s reign as so peaceful that “only ashtapadas teach the positions of the chaturanga”. Chaturanga, an army of four parts, was also the name of the game, and the ashtapada was its board, eight squares by eight. So the only drill left in the kingdom was on a game board. And it was a plain board: the chess historian H. J. R. Murray wrote in 1913 that Indian boards took their black and white squares from Europe.`],
  ['The dearest tea in London',
   `Tea grew wild in Assam, and the Singpho people there had long made and drunk it. The botanists in Calcutta were slow to believe it, and admitted it only in 1834.
On 10 January 1839 the first Assam tea came up for auction in Mincing Lane, London, in eight lots. The first bid was five shillings a pound. After “nearly sixty bids” the last lot was “knocked down at the extraordinary price of 34s. per lb.” to a Captain Pidding, for tea that “may be produced at 1s. per lb.” He was said to be moved by “the public-spirited motive” of giving it a fair trial. The tea, a history of 1918 put it, “was not good but it was a curiosity”.`],
  ['A law for one poet',
   `Under India’s copyright law, the works of the poet Rabindranath Tagore, who died in 1941, would have passed to everyone fifty years later, at the end of 1991.
On 28 December 1991, with three days to go, the President of India issued an ordinance stretching copyright to sixty years after an author’s death. In Parliament the minister, Arjun Singh, said it “arose out of a public demand” that the copyright in “the works of the national poet” was running out, and that the ordinance “was passed only for that specific purpose”. Why, then, did every author get ten more years? Because, he said, “we could not have done it for only one person”. Sixty years is still the rule.`]
];
const PIC = ['p03-hedge', 'p03-rocket', 'p03-ice', 'p03-pillar', null, 'p03-lonar', 'p03-chess', 'p03-tea', 'p03-tagore'];

const X0 = 10, Y0 = 73, SW = 104, SH = 130.67, PAD = 4;
const L = [];
T.forEach(([title, text], i) => {
  const x = X0 + (i % 3) * SW, y = Y0 + Math.floor(i / 3) * SH;
  const sand = i % 2 === 0;
  L.push({ add: { type: 'box', x, y, w: SW, h: SH, border: 0.25, borderColor: 'ink', fill: sand ? '#f3eee2' : '#ffffff' } });
  L.push({ add: { type: 'headline', x: x + PAD, y: y + 2.5, w: 14, h: 15, size: 34, font: 'label', color: 'red', text: String(i + 1) } });
  L.push({ add: { type: 'headline', x: x + 17, y: y + 5, w: SW - 21, h: 9, size: 16, text: title } });
  if (PIC[i]) {
    L.push({ add: { type: 'body', x: x + PAD, y: y + 17.5, w: SW - 2 * PAD, h: SH - 17.5 - 41, columns: 2, gutter: 4, size: 9.5, leading: 1.36, dropcap: false, text } });
    L.push({ add: { type: 'image', x: x + PAD, y: y + SH - 40, w: SW - 2 * PAD, h: 36, img: PIC[i], fit: 'contain', showCaption: false, caption: '', credit: '' } });
  } else {
    L.push({ add: { type: 'body', x: x + PAD, y: y + 17.5, w: SW - 2 * PAD, h: 53, columns: 2, gutter: 4, size: 9.2, leading: 1.36, dropcap: false, text } });
    L.push({ add: { type: 'image', x: x + PAD, y: y + 72, w: SW - 2 * PAD, h: SH - 72 - 3, img: 'p03-observatory', fit: 'cover',
      caption: 'Jai Singh’s observatory at Delhi: the great sundial on the right, its curved scale on the left. Aquatint by Thomas and William Daniell, published 1815.',
      credit: 'WELLCOME COLLECTION · PUBLIC DOMAIN' } });
  }
});
// the outer frame of the board
L.push({ add: { type: 'rule', x: X0, y: Y0, w: 312, h: 1, thickness: 0.8 } });
L.push({ add: { type: 'rule', x: X0, y: 463.6, w: 312, h: 1, thickness: 0.8 } });

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'STRANGE BUT TRUE', sub: 'Nine true stories from India, one to a square, like a game board' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 18, size: 36, text: 'Tigers on the salt line, and a law for one poet' } },
    { add: { type: 'deck', x: 10, y: 57, w: 312, h: 12, size: 13, text: 'Start anywhere. Every story here has been checked against the old books, surveys and records. There are no snakes on this board.' } },
    ...L
  ]
};
