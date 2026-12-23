// Issue 005 · page 9 · THE MAP, right half: the east, the plates, the key, Iceland in numbers.
// Iceland in numbers (sources in research_notes/verify-map.md):
//   103,000 km2: Statistics Iceland, Iceland in Figures 2018, p. 30, citing the National Land Survey.
//   "about a tenth of it under ice": glaciers 11,922 km2 in the same table (11.6%); later surveys give less, so "about".
//   394,324 people and 139,804 in Reykjavík on 1 January 2026 (Statistics Iceland). "Nearly two in three" in the capital
//   area: 253,680 of 397,710 in September 2026 (Statistics Iceland's quarterly figures), 64%.
//   Hvannadalshnúkur 2,110 m; Þjórsá 230 km; coast 6,087 km: Iceland in Figures 2018, p. 30 (National Land Survey).
//   33 volcanic systems: the Icelandic Met Office's list (en.vedur.is/media/textaskrar/volcanoes.txt).
// Not printed: Vatnajökull's 8,300 km2 (an old survey; the cap has shrunk), the Ring Road's length.
const numbers = `103,000 square kilometres, about a tenth of it under ice.
394,324 people on 1 January 2026, 139,804 of them in Reykjavík. Nearly two in three live in and around the capital.
2,110 metres: Hvannadalshnúkur, the highest point.
230 kilometres: the Þjórsá, the longest river.
6,087 kilometres of coast, by the National Land Survey’s measure.
33 volcanic systems on the Icelandic Met Office’s list.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'Iceland sits on the ridge where two of the earth’s plates pull apart' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 426, img: 'p09-map', fit: 'contain',
      caption: 'The red band marks where the plates pull apart, drawn roughly through the volcanic zones the Met Office describes.',
      credit: 'MAP: THE WORLD POST · VOLCANOES: ICELANDIC MET OFFICE · RIVER: NATURAL EARTH' } },
    { add: { type: 'box', x: 220, y: 40, w: 98, h: 71, fill: '#ffffff', border: 0.3 } },
    { add: { type: 'kicker', x: 224, y: 44, w: 90, h: 7, text: 'ICELAND IN NUMBERS', color: 'ink' } },
    { add: { type: 'body', x: 224, y: 53, w: 90, h: 55, columns: 1, size: 9.5, leading: 1.3, gap: 0.6, dropcap: false, indent: false, justify: false, text: numbers } }
  ]
};
