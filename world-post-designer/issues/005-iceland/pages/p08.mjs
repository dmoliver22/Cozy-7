// Issue 005 · page 8 · THE MAP, left half: Iceland at 1:1,000,000 across the spread, every place in this issue numbered.
// The drawing is drawings/wall_map.py, 624 x 420 mm, cut at the fold (19 W). Its header gives the source of every layer;
// research_notes/verify-map.md gives the source of every position (the 1949 US gazetteer, the Met Office's lists).
// The one-line descriptions repeat what the pages say: Heimaey (pp1-2), Þorlákshöfn (p1), Grindavík and Keflavík (p2),
// Geysir, Askja, Reyðarfjörður, the dog ban (p3), Hekla (p3 caption, p4 the climb of 1750), Laki, Kirkjubæjarklaustur and
// Nýey off Reykjanes (p4), Surtsey (p5), Þingvellir and the Althing of 1845 in Reykjavík (p6), Flatey, Skálholt, Reykholt
// and the books' return to Reykjavík (p7).
// RECHECK when pages 10-16 are written: places 18-26, the page numbers after 7 in places 1, 4 and 8, and their wording.
// The map's PLACES list in wall_map.py must match this one.

const places = `The red numbers follow the pages. The figures at the end of each line are the pages to turn to.
1 · Heimaey: the eruption of 1973 and the raid of 1627 · 1, 2, 10, 13
2 · Þorlákshöfn: where the boats landed the islanders in 1973 · 1
3 · Grindavík: the first place the corsairs raided in 1627 · 2
4 · Keflavík: where the American pumps were flown in · 2, 16
5 · Geysir: the spring that gave every geyser its name · 3
6 · Askja: where astronauts came to learn about lava · 3
7 · Reyðarfjörður: the fjord of the crystal that sees double · 3
8 · Reykjavík: the dog ban, the Althing of 1845, the books’ return, the summit, the day off, 1940 · 3, 6, 7, 10–12, 16
9 · Hekla: climbed by two young men in 1750 · 3, 4
10 · Laki’s craters: the eruption of 1783 · 4
11 · Kirkjubæjarklaustur: the fire mass of 20 July 1783 · 4
12 · Reykjanes: the new island of 1783, gone within a year · 4, 5
13 · Surtsey: the island born in 1963 and left to nature · 5
14 · Þingvellir: the assembly in the open air, and 17 June 1944 · 6
15 · Flatey: where a farmer kept the Flatey Book · 7
16 · Skálholt: the bishop who collected old books · 7
17 · Reykholt: Snorri Sturluson’s pool, and his death in 1241 · 7
18 · Papey: the island of the Irish hermits · 10
19 · Brjánslækur: Raven-Flóki and the fjord full of ice · 10
20 · Ingólfshöfði: Ingólfur’s first winter · 10
21 · Hjörleifshöfði: where Hjörleifur was killed · 10
22 · Hellnar: near Guðríður’s birthplace · 10
23 · Glaumbær: Guðríður’s last home · 10
24 · Bessastaðir: the president’s house · 11
25 · Eldey: the last great auks, 1844 · 13
26 · Grímsey: where the Arctic Circle crosses Iceland · 14`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'Every place in this issue, numbered in the order of the pages' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 426, img: 'p08-map', fit: 'contain',
      caption: 'Iceland at one millimetre to the kilometre, with every place in this issue. The map runs on across the fold.',
      credit: 'MAP: THE WORLD POST · COAST © OPENSTREETMAP CONTRIBUTORS (ODBL) · ICE TRACED FROM NASA MODIS · LOCATOR: NATURAL EARTH' } },
    { add: { type: 'box', x: 12, y: 270, w: 98, h: 186, fill: '#ffffff', border: 0.3 } },
    { add: { type: 'kicker', x: 16, y: 274, w: 90, h: 7, text: 'PLACES IN THIS ISSUE', color: 'ink' } },
    { add: { type: 'body', x: 16, y: 283, w: 90, h: 170, columns: 1, size: 8.5, leading: 1.3, gap: 0.3, dropcap: false, indent: false, justify: false, text: places } }
  ]
};
