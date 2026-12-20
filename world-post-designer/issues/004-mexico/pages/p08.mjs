// Issue 004 · page 8 · THE MAP, left half: the whole country across the spread, every place in this issue numbered.
// The drawing is drawings/wall_map.py (Natural Earth 1:10m, public domain), 624 x 420 mm, cut at the fold; its header gives the
// source of every position and marks the approximate ones. The one-line descriptions repeat what the pages say, page by page:
// Parícutin (pp1-2), Uruapan (p2 the lights, p3 the poinsettia), Veracruz 1838 and Cerro Gordo 1847 (p3), Popocatépetl (p3,
// quiz p15), Xochimilco and Chalco (p3), Cholula (p3), Mexico City (pp3-5, 12, 14), Tlaxcala (p4 allies, p14 the 1545 prices),
// Puebla (p3 the battle of 1862, p5 2017, p12 the bishop), the 1985 epicentre (p5), Huejotzingo (p6), El Manatí, Paso de la
// Amada and ulama in Sinaloa (p7), the monarch mountains (p10), the two lagoons (p11), Nepantla (p12), Chicxulub (p13), Lake
// Pátzcuaro and Aguascalientes (p14), Chinameca (pp14, 16), Anenecuilco and Cuautla (p16).
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];

const places = `Every story in this issue happened somewhere on this map. The red numbers follow the pages; the figures at the end of each line are the pages to turn to.
1 · Parícutin: the volcano born in a cornfield in 1943 · 1, 2
2 · Uruapan: where the street lights came on by day, and the poinsettias grew · 2, 3
3 · Veracruz: where Santa Anna lost his leg in 1838 · 3
4 · Cerro Gordo: where Illinois soldiers took his spare leg in 1847 · 3
5 · Popocatépetl: a soldier lowered into the crater for sulphur · 3, 15
6 · Xochimilco and Chalco: the axolotl’s last wild home · 3
7 · Cholula: the biggest pyramid on earth · 3
8 · Mexico City: the leg’s funeral, the Catrina, the city under the city, the sinking, 1985, Sor Juana · 3–5, 12, 14
9 · Tlaxcala: Cortés’s allies, and a price list of 1545 · 4, 14
10 · Puebla: the battle of 1862, and a bishop’s letter · 3, 5, 12
11 · Off Michoacán: where the earthquake of 1985 began · 5
12 · Huejotzingo: the town that took its tribute to court · 6
13 · El Manatí: rubber balls offered at a spring, 3,500 years ago · 7
14 · Paso de la Amada: a ball court 3,400 years old · 7
15 · Sinaloa: where ulama is still played · 7
16 · Cerro Pelón and El Rosario: the monarchs’ winter mountains · 10
17 · Laguna Ojo de Liebre: Scammon’s lagoon, 1857 · 11
18 · Laguna San Ignacio: the whales that come to the boats · 11
19 · Nepantla: where Sor Juana was born · 12
20 · Chicxulub: the buried crater · 13
21 · Lake Pátzcuaro: an island visited in 1841 · 14
22 · Aguascalientes: grinding maize, in an old photograph · 14
23 · Chinameca: where Zapata was killed in 1919 · 14, 16
24 · Anenecuilco and Cuautla: Zapata’s village, and where his body was shown · 16`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'Every place in this issue, numbered in the order of the pages' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 426, img: 'p08-map', fit: 'contain',
      caption: 'Mexico, with every place in this issue. The map runs on across the fold.',
      credit: 'MAP: THE WORLD POST · COASTLINES AND BORDERS: NATURAL EARTH' } },
    { add: { type: 'box', x: 14, y: 264, w: 114, h: 190, fill: '#ffffff', border: 0.3 } },
    { add: { type: 'kicker', x: 18, y: 268, w: 106, h: 7, text: 'PLACES IN THIS ISSUE', color: 'ink' } },
    { add: { type: 'body', x: 18, y: 277, w: 106, h: 174, columns: 1, size: 8.5, leading: 1.32, gap: 0.6, dropcap: false, indent: false, justify: false, text: places } }
  ]
};
