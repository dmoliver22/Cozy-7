// Issue 007 · page 8 · THE MAP, left half: Peru cut through from the sea to the Amazon, where Peruvians live, the places
// in this issue, and Acosta's sickness on the pass. The map itself is page 9.
// The section: drawings/p08_section.py, from drawings/geoprep/peru_prep.py (GeoNames heights, CC BY 4.0). Spot heights
//   are GeoNames' own, rounded to 10 m; the pass is GeoNames' survey point Señal Ticlio Bajo, 4,810 m. Exaggerated 20 times.
// Census: INEI, Perú: Perfil Sociodemográfico. Informe Nacional (Censos Nacionales 2017), 2018 (Lib1539, read in full):
//   Cuadro 1.4 (1940: 6,207,967; Costa 1,759,573, Sierra 4,033,952, Selva 414,452. 2007: Sierra 8,763,601.
//   2017: 29,381,884; Costa 17,037,297, Sierra 8,268,183, Selva 4,076,404); shares 28.3/65.0/6.7 and 58.0/28.1/13.9 and
//   the sentence "la población de ser predominantemente andina ha pasado a ser mayoritariamente costeña" (p. 18).
//   Provincia de Lima 562,885 (1940) and 8,574,974 (2017), Cuadro by department. Density 24.3 (2017); Callao 6,815.8,
//   Provincia de Lima 3,276.8, Madre de Dios 1.7 (the lowest); density up 24.3 times in Ucayali and 16.5 in Madre de Dios
//   since 1940. Area 1,285,215.6 km2, "tercer país de mayor extensión territorial" in South America after Brazil and
//   Argentina. 79.3% urban; urban = at least 100 dwellings grouped together, or a district capital. "los 24
//   departamentos, la Provincia Constitucional del Callao". Pucallpa and Puerto Maldonado: GeoNames PPLA.
// Acosta: The Natural & Moral History of the Indies, Grimston's English of 1604, ed. C. R. Markham, Hakluyt Society 1880,
//   vol. 1, lib. III cap. 9, pp. 130-131 (archive.org OCR, read): "a high mountaine which they call Pariacaca", "as well
//   prepared as I could", "so mortall and strange a pang…", "one Indian, whom I intreated to keep me on my beast", "cast
//   vp blood", "three or four houres", "fourteene or fifteene", "demaunded confession, thinking verily to die", "so
//   subtile and delicate…", "the Alpes of Italie, are as ordinarie houses in regard of hie Towers". Markham's
//   introduction, p. iii: left Spain 1570; on arrival at Lima "ordered to cross the Andes… across the mountainous province
//   of Huarochiri, and by the lofty pass of Pariacaca"; his footnote: the sickness "is called Soroche". Matucana lies in
//   the province of Huarochirí (GeoNames admin2 1507 = Provincia de Huarochirí). Pariacaca is not marked on the map:
//   Markham could not identify the pass with certainty.
// PLACES must match the map's numbers (drawings/p09_map.py) and the pages as written.

const move = `In 1940 Peru’s census counted 6,207,967 people. Almost two in three of them lived in the mountains, and fewer than one in three on the coast. By the census of 2017 there were 29,381,884 Peruvians, and the country had turned over: 58 in every 100 lived on the coast, and 28 in the mountains.
The mountains did not empty. They held twice as many people in 2017 as in 1940. But the coast held almost ten times as many, and much of that growth was in one place. The province of Lima had 562,885 people in 1940. In 2017 it had 8,574,974, fifteen times as many, and nearly three Peruvians in every ten. There were more than 3,000 of them to each square kilometre.
The forest grew too, from under 7 Peruvians in every 100 to nearly 14. Between 1940 and 2017 the number of people to each square kilometre went up 24 times in the department of Ucayali, around Pucallpa, and 16 times in Madre de Dios, in the south-east. Even so, Madre de Dios still had fewer than two people to each square kilometre, the fewest of any department.
And in 2017, for the first time in the 77 years of these censuses, the mountains held fewer people than at the count before: 8,268,183, against 8,763,601 in 2007.`;

const places = `The red numbers follow the pages. The figures at the end of each line are the pages to turn to.
1 · Machu Picchu: the boy who showed the explorer round, and the families already living there · 1, 2, 14
2 · Yungay: the town under the mountain, and the four palm trees that stood · 1, 11
3 · Cusco: the guinea pig at the Last Supper, Garcilaso’s khipus, sea fish two days old, and the force that marched out against Túpac Amaru · 2–6, 12, 13
4 · Lima and its port, Callao: the conqueror in the glass case, the idol that talked, the student who caught the fever, independence, and the sellers in the streets · 3, 4, 7, 10, 13, 14
5 · The Chincha Islands: a country that ran on bird droppings · 3, 10
6 · Q’eswachaka: the rope bridge still rebuilt every year · 5
7 · Lake Titicaca and Puno: where the potato was everyone’s bread, and the cows dived for their dinner · 6, 12
8 · Pisac: the Potato Park · 6
9 · Cerro de Pasco: where Carrión was born · 7
10 · La Oroya: the railway, the fever, and the high pass · 7, 8
11 · Paita: the seamen who named the Niño · 10
12 · Pacasmayo: where the current of 1891 brought tree trunks, and the remains of caimans · 10
13 · Nazca: the lines in the desert, and the woman who said she had married them · 12
14 · Tungasuca: where Túpac Amaru rose in 1780 · 13`;

const numbers = `1,285,216 square kilometres: the third largest country in South America, after Brazil and Argentina.
29,381,884 people counted in 2017. 79 in every 100 lived in places the census counts as urban.
24 departments, and the Constitutional Province of Callao.
24 people to the square kilometre: fewer than 2 in Madre de Dios, more than 6,800 in Callao.
Almost 5,000 metres: the climb from the sea to the high pass, in about 120 kilometres.`;

const acosta = `Soon after he reached Lima, in the early 1570s, the Jesuit José de Acosta, whose eggs and hen are on page 4, was sent across the Andes. His editor of 1880 puts his road through the province of Huarochirí, which our section crosses at Matucana, and over “a high mountaine which they call Pariacaca”.
He had been warned, and went “as well prepared as I could”. At the top the rest of the party, fourteen or fifteen of them, hurried on without waiting for each other. Acosta begged the one Indian left with him to keep him on his beast, and was sick until he “cast vp blood”. Some asked to make their confession, “thinking verily to die”. One man beat himself against the ground. It passed in three or four hours.
He crossed the mountains three more times, by other roads, and felt it every time, “although in no place so strongly as at the first in Pariacaca”. The animals felt it too: sometimes “there is no spurre can make them goe forward”. The best remedy anyone had found was to stop up nose, ears and mouth, and wrap up well, the stomach especially.
He blamed the air, “so subtile and delicate, as it is not proportionable with the breathing of man”. Beside these mountains, thought Acosta, “the Alpes of Italie” (page 7) were “as ordinarie houses in regard of hie Towers”. In Peru the sickness is called soroche.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'Peru from the Pacific to the Amazon, and every place in this issue' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 20, size: 48, text: 'Coast, mountains, forest' } },
    { add: { type: 'deck', x: 10, y: 59, w: 312, h: 12, size: 13, text: 'Peru’s census divides the country into three: the coast, the mountains and the forest. From the sea at Callao, the land climbs almost five kilometres in about 120. In 1940 most Peruvians lived in the mountains. By 2017 most lived on the coast.' } },
    { add: { type: 'image', x: 10, y: 74, w: 312, h: 115, img: 'p08-section', fit: 'contain', treatment: 'none',
      caption: 'From the sea at Callao to Atalaya on the Ucayali, along the red line on the map opposite. Heights are exaggerated 20 times.',
      credit: 'DRAWING: THE WORLD POST · HEIGHTS: GEONAMES (CC BY 4.0)' } },
    { add: { type: 'rule', x: 10, y: 191, w: 312, h: 1, orientation: 'h', style: 'solid', thickness: 0.3 } },

    { add: { type: 'kicker', x: 10, y: 194, w: 101.33, h: 7, text: 'FROM THE MOUNTAINS TO THE COAST', color: 'ink' } },
    { add: { type: 'image', x: 10, y: 203, w: 101.33, h: 122, img: 'p08-people', fit: 'contain', treatment: 'none', showCaption: false,
      credit: 'SOURCE: INEI, THE CENSUSES OF 1940 TO 2017' } },
    { add: { type: 'pullquote', x: 10, y: 327, w: 101.33, h: 28, style: 'rules', size: 14, text: '“From being mainly Andean, the population has become mostly coastal.”', attribution: 'Peru’s census office, INEI, 2018 (our translation)' } },
    { add: { type: 'body', x: 10, y: 357, w: 101.33, h: 108, columns: 2, gutter: 4, size: 9.4, leading: 1.36, dropcap: false, indent: true, text: move } },

    { add: { type: 'rule', x: 113.2, y: 194, w: 0.5, h: 271, orientation: 'v', style: 'solid', thickness: 0.3 } },
    { add: { type: 'kicker', x: 115.33, y: 194, w: 101.33, h: 7, text: 'PLACES IN THIS ISSUE', color: 'ink' } },
    { add: { type: 'body', x: 115.33, y: 202, w: 101.33, h: 263, columns: 1, size: 10.2, leading: 1.36, gap: 1.75, dropcap: false, indent: false, justify: false, text: places } },

    { add: { type: 'box', x: 220.67, y: 194, w: 101.33, h: 76, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 224.67, y: 198, w: 93.33, h: 7, text: 'PERU IN NUMBERS', color: 'ink' } },
    { add: { type: 'body', x: 224.67, y: 206, w: 93.33, h: 62, columns: 1, size: 9.4, leading: 1.3, gap: 1.2, dropcap: false, indent: false, justify: false, text: numbers } },

    { add: { type: 'box', x: 220.67, y: 274, w: 101.33, h: 191, border: 0.3, borderColor: 'ink' } },
    { add: { type: 'kicker', x: 224.67, y: 278, w: 93.33, h: 7, text: 'SICK ON THE PASS', color: 'ink' } },
    { add: { type: 'pullquote', x: 224.67, y: 286, w: 93.33, h: 36, style: 'rules', size: 14, text: '“I was suddenly surprized with so mortall and strange a pang that I was ready to fall from my beast to the ground.”', attribution: 'José de Acosta, in Edward Grimston’s English of 1604' } },
    { add: { type: 'body', x: 224.67, y: 325, w: 93.33, h: 137, columns: 2, gutter: 4, size: 9.6, leading: 1.4, dropcap: false, indent: true, text: acosta } }
  ]
};
