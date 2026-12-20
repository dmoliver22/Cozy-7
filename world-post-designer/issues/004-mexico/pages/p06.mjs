// Issue 004 · page 6 · THE EVIDENCE: the Huexotzinco Codex, 1531. The document is the page.
// Sources: research_notes/verify-p6-p7.md §6.1–6.7.
//   Read directly: the LoC item record mss47662-2657 (title, 1531, 8 panels, Harkness collection, no known restrictions);
//   en.wikipedia "Huexotzinco Codex" (which carries the LoC Treasures text and quotes the LoC 1974 Harkness guide: Cortés away,
//   the First Audiencia and Guzmán, New Galicia, the horse and Esteban's "twenty-one small gold ingots", the banner of gold and
//   feathers, twenty slaves sold to native merchants, 8 men and two groups of 6 women, Monteleone archive until 1925, Harkness via
//   Rosenbach, the 1538 ruling on two-thirds of the tribute); the LoC/WDL record of the Chavero Codex of Huexotzingo (flag = 20,
//   tuft of hair = 400); the scan itself (counts of every group named on the sheet).
//   Via search snippet, matching the above: Haude & Villafana 2023 (8 paintings, 79 leaves of testimony); LoC blog (among the
//   earliest Indigenous Madonnas); LoC finding aid and Treasures page (Harkness, 1928).
//   Also from the guide via en.wikipedia: the lord's name, Don Tomé; the twenty sold for three gold ingots (matches the three discs; the
//   'nine long feathers' is not printed, as it conflicts with the guide's nine flags of twenty). Folded and sewn in: en.wikipedia and
//   the JAIC 1990 conservation paper ('eight fold-out drawings', snippet).
//   Not printed: the judges' names besides Guzmán; "bark paper"; whether the tribute was ever repaid; Lucas's half-arm quote.
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W4 = 206.67;

const story = `The painters of this sheet needed no words. Every flag, every black tuft and every little figure on the sheet above is a number, and together they make an accusation that a court could add up.
Huejotzingo, as the town is now called, lies in the state of Puebla. In 1521 it had fought beside Hernán Cortés against the Aztecs. After the conquest the town was granted to him and paid its tribute to him. Then Cortés went back to Spain, and while he was away New Spain was run by the First Audiencia, a panel of royal judges led by Nuño de Guzmán. Guzmán took the town over in the name of the Crown and loaded it with tribute, in goods and in labour, far beyond what it owed.
He was raising an army to conquer the north-west, the country that became New Galicia, and Huexotzinco had to help pay for the war: four thousand darts, sixteen hundred pairs of sandals, cloth to buy food on the road. The town’s lord, Don Tomé, was ordered to go too, and would not go until he had a horse. Horses were still rare and dear. A witness named Esteban, who had once been called Tochtli, Rabbit, said this one cost twenty-one small bars of gold. Count the gold discs at the right of the sheet. There are twenty-one.
Guzmán also wanted a banner to carry into battle: the Virgin and Child, made with gold and rich with feathers. The town had no gold to spare. So it sold twenty people as slaves to native merchants, eight men and twelve women, and got for them, the testimony says, three bars of gold. The painters drew them in two lines beneath the banner, each with a pole at the neck. The sheet does not give their names. But every one of them is there, to be counted.
When Cortés came back, the town joined his lawsuit against the Audiencia, and in 1531 witnesses from the town gave evidence. They spoke in Nahuatl, interpreters put their words into Spanish, and the painted sheets were folded and sewn in with the testimony: eight sheets of native paper among seventy-nine leaves of written Spanish. The Virgin on this one is among the earliest images of her made by Indigenous artists in the Americas. She was painted not as a prayer but as a bill.
The town won its case in Mexico. The case was appealed to Spain, and in 1538, the Library of Congress records, King Charles upheld the judgement and ruled that two-thirds of all the tribute taken from the people of Huexotzinco be returned. Whether the town ever saw it is another matter.
The sheets stayed in the archive of Cortés’s heirs, the dukes of Monteleone, for almost four hundred years. In 1928 an American philanthropist, Edward S. Harkness, who had bought them through the dealer A. S. W. Rosenbach, gave them to the Library of Congress.
Five centuries on, anyone can still check the painters’ sums with one finger. Start with the two lines of people at the bottom of the sheet. There are twenty.`;

// the other seven sheets, all at one height across W4 (aspects of the LoC scans)
const SH = 20, GAP = 3;
const SHEETS = [['p06-s2', 1.526], ['p06-s3', 1.049], ['p06-s4', 0.403], ['p06-s5', 0.576], ['p06-s6', 1.469], ['p06-s7', 1.874], ['p06-s8', 1.017]];
const STRIP_Y = 445;
const strip = [];
{ let x = 10; for (const [img, a] of SHEETS) { const w = +(a * SH).toFixed(2); strip.push({ add: { type: 'image', x: +x.toFixed(2), y: STRIP_Y, w, h: SH, img, showCaption: false,
  caption: 'Another sheet of the Huexotzinco Codex, 1531.', credit: 'HUEXOTZINCO CODEX · LIBRARY OF CONGRESS' } }); x += w + GAP; } }

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE EVIDENCE', sub: 'A painted bill that a town took to court' } },

    { add: { type: 'image', x: 10, y: 38, w: 312, h: 252.2, img: 'p06-codex', fit: 'contain',
      caption: 'One of the eight painted sheets of the Huexotzinco Codex, 1531, on native paper. The red numbers are ours; the key is below, on the right.',
      credit: 'HUEXOTZINCO CODEX · HARKNESS COLLECTION, MANUSCRIPT DIVISION, LIBRARY OF CONGRESS' } },

    { add: { type: 'headline', x: 10, y: 295, w: W4, h: 13, size: 28, leading: 1.0, text: 'A town sold twenty people to pay for this banner' } },
    { add: { type: 'deck', x: 10, y: 309, w: W4, h: 13, size: 12, text: 'In 1531 the Nahua town of Huexotzinco painted what the colonial government had taken from it, and took the paintings to court. This is one of them, and every mark on it is a number.' } },
    { add: { type: 'body', x: 10, y: 324, w: W4, h: 117, columns: 4, size: 9.5, dropcap: true, text: story } },

    ...strip,
    { add: { type: 'body', x: 189.4, y: STRIP_Y + 1, w: 27.27, h: SH - 1, columns: 1, size: 8, italic: true, dropcap: false, indent: false, justify: false,
      text: 'The codex’s other seven painted sheets, shown at one height. Library of Congress.' } },

    { add: { type: 'image', x: X[4], y: 295, w: W2, h: 165, img: 'p06-key', fit: 'contain',
      caption: 'Readings follow the Library of Congress’s 1974 guide to the codex.',
      credit: 'DRAWING: THE WORLD POST' } },
    { add: { type: 'rule', x: X[4] - 2.5, y: 295, w: 1, h: 170, orientation: 'v', thickness: 0.3 } }
  ]
};
