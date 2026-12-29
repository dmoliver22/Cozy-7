// Issue 006 · page 8 · THE MAP, left half: Italy at 1:3,250,000 across the spread, every place in this issue numbered.
// The drawing is drawings/wall_map.py, 624 x 420 mm, cut at the fold (13.1 E). Its header gives the source of every layer;
// research_notes/verify-map.md gives the source of every position (GeoNames, Natural Earth, the Civil Protection list).
// The one-line descriptions repeat what the pages say. Rechecked against pages 10 to 16 as written (29 Dec 2026):
// every page that tells part of a place's story is listed; passing mentions are not. The map's PLACES list must match.
// Italy in numbers (sources in research_notes/verify-V3-official-figures.md and verify-map.md):
//   302,110 km2: ISTAT, the sum of the comuni at 31 Dec 2021 (302,109.6). 58,907,354 people at 31 Dec 2025 (ISTAT,
//   17 Dec 2026), Rome 2,749,047; 7,896 comuni, Morterone the smallest (31 residents) in the same release.
//   Sicily the largest region (25,832 km2), Valle d'Aosta the smallest (3,261): ISTAT, the same page as the area.
//   "More than 8,300 km" of coast, islands included: ISPRA press release 2024. Two active volcanoes: the Civil Protection
//   Department's list. San Marino 61.2 km2 and the Vatican City 0.44 km2: GeoNames countryInfo (CC BY 4.0).

const places = `The red numbers follow the pages. The figures at the end of each line are the pages to turn to.
1\u00a0·\u00a0Pompeii: the walls that talk, and the last day\u00a0·\u00a01,\u00a02
2\u00a0·\u00a0Naples: the pizzas of 1858, the scroll unrollers, the macaroni-eaters and the dream numbers\u00a0·\u00a01,\u00a03,\u00a07,\u00a014,\u00a015
3\u00a0·\u00a0Misenum: where the nephew watched the cloud\u00a0·\u00a02
4\u00a0·\u00a0Stabiae: where the admiral died\u00a0·\u00a02
5\u00a0·\u00a0San Marino: the republic that paid for its presents\u00a0·\u00a03
6\u00a0·\u00a0Rome: Caesar’s cats, Galileo on his knees, the republic, and the first Children’s House\u00a0·\u00a03,\u00a05,\u00a012,\u00a013
7\u00a0·\u00a0Venice: black gondolas, forty days, and the high water\u00a0·\u00a03,\u00a05,\u00a09
8\u00a0·\u00a0Reggio Emilia: the bank that lends against cheese\u00a0·\u00a03
9\u00a0·\u00a0Campione d’Italia: the Italian town inside Switzerland\u00a0·\u00a03
10\u00a0·\u00a0Florence: the wine windows, Galileo’s grave, and Artusi’s kitchen\u00a0·\u00a03,\u00a05,\u00a014
11\u00a0·\u00a0Dubrovnik, once Ragusa: the first quarantine, 1377\u00a0·\u00a03
12\u00a0·\u00a0Catania: the city the lava reached in 1669\u00a0·\u00a04
13\u00a0·\u00a0Nicolosi: where the eruption of 1669 broke out\u00a0·\u00a04
14\u00a0·\u00a0Padua: Galileo’s telescope, and the first woman doctor\u00a0·\u00a05,\u00a016
15\u00a0·\u00a0Siena: Galileo’s first stop after the trial\u00a0·\u00a05
16\u00a0·\u00a0Pisa: the tower they saved by taking earth away, and Fibonacci\u00a0·\u00a06,\u00a015
17\u00a0·\u00a0Herculaneum: the library burnt to charcoal\u00a0·\u00a07
18\u00a0·\u00a0Pozzuoli: the ground that rises and falls\u00a0·\u00a09
19\u00a0·\u00a0Tisenjoch: where the Iceman lay for more than 5,300 years\u00a0·\u00a010
20\u00a0·\u00a0Bolzano: the museum that keeps him\u00a0·\u00a010
21\u00a0·\u00a0Solferino and Castiglione: the battle of 1859 and its wounded\u00a0·\u00a011`;

const numbers = `302,110 square kilometres, divided into 7,896 comuni.
58,907,354 people at the end of 2025, 2,749,047 of them in Rome. The comune with the fewest, Morterone, had 31.
20 regions. Sicily is the largest, Valle d’Aosta the smallest.
More than 8,300 kilometres of coast, islands included.
2 active volcanoes, Etna and Stromboli, and 9 dormant.
2 countries inside its borders: San Marino, 61 square kilometres, and the Vatican City, less than half of one.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'Every place in this issue, numbered in the order of the pages' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 426, img: 'p08-map', fit: 'contain', treatment: 'none',
      caption: 'Italy at 1:3,250,000, with every place in this issue. The map runs on across the fold.',
      credit: 'MAP: THE WORLD POST · LAND © OPENSTREETMAP CONTRIBUTORS (ODBL) · BORDERS, RIVERS, LAKES: NATURAL EARTH · PLACES: GEONAMES (CC BY 4.0)' } },
    { add: { type: 'box', x: 14, y: 42, w: 98, h: 62, fill: '#ffffff', border: 0.3 } },
    { add: { type: 'kicker', x: 18, y: 46, w: 90, h: 7, text: 'ITALY IN NUMBERS', color: 'ink' } },
    { add: { type: 'body', x: 18, y: 55, w: 90, h: 47, columns: 1, size: 9.2, leading: 1.28, gap: 0.6, dropcap: false, indent: false, justify: false, text: numbers } },
    { add: { type: 'box', x: 14, y: 122, w: 98, h: 236, fill: '#ffffff', border: 0.3 } },
    { add: { type: 'kicker', x: 18, y: 126, w: 90, h: 7, text: 'PLACES IN THIS ISSUE', color: 'ink' } },
    { add: { type: 'body', x: 18, y: 135, w: 90, h: 220, columns: 1, size: 9.4, leading: 1.3, gap: 1.0, dropcap: false, indent: false, justify: false, text: places } }
  ]
};
