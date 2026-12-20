// Issue 004 · page 9 · THE MAP, right half: the east of the country, the Valley of Mexico enlarged, the long journeys, the key.
// Mexico in numbers (each with its year):
//   126,014,024 people and 9,209,944 in Mexico City, census of 2020 (INEGI; INEGI press release 98/21, 29 January 2021).
//   68 Indigenous language groups with 364 variants, Catálogo de las Lenguas Indígenas Nacionales, DOF 14 January 2008 (INALI).
//   11,122 km of coast (11,122.5) and Pico de Orizaba 5,610 m, INEGI (1997 environment statistics; 5,610 m again in INEGI's
//   2020 note on mountains). Other sources give 5,636 and 5,700 m for the peak, so the figure is printed as INEGI's.
//   Tijuana to Cancún: 3,237 km on a great circle (our calculation from the Natural Earth and gazetteer points).
//   31 states and Mexico City: the federal entities since 2016.
// The area is not printed: INEGI publications give different figures.
const numbers = `126,014,024 people lived in Mexico at the census of 2020, 9,209,944 of them in Mexico City.
31 states, and Mexico City.
68 Indigenous language groups besides Spanish, with 364 variants among them, in the government’s catalogue of 2008.
11,122 kilometres of coast, by the count of the national statistics office, INEGI, in 1997.
5,610 metres: Pico de Orizaba, the highest peak, by INEGI’s figure. Other surveys differ.
3,237 kilometres from Tijuana to Cancún in a straight line, by our calculation.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'The Valley of Mexico close up, and two long journeys that end in Mexico' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 426, img: 'p09-map', fit: 'contain',
      caption: 'Top right, the Valley of Mexico enlarged; beside it, the monarchs’ and the gray whales’ journeys.',
      credit: 'MAP: THE WORLD POST · COASTLINES AND BORDERS: NATURAL EARTH' } },
    { add: { type: 'box', x: 90, y: 178, w: 120, h: 79, fill: '#ffffff', border: 0.3 } },
    { add: { type: 'kicker', x: 94, y: 182, w: 112, h: 7, text: 'MEXICO IN NUMBERS', color: 'ink' } },
    { add: { type: 'body', x: 94, y: 191, w: 112, h: 63, columns: 1, size: 9.6, leading: 1.32, gap: 0.6, dropcap: false, indent: false, justify: false, text: numbers } }
  ]
};
