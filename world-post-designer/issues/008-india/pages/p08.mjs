// Issue 008 · page 8 · THE MAP, left half of the spread (rebuilt after the independent review, 30 Dec 2026): India at
// 1:8,500,000 across both pages, drawn as one picture (drawings/wall_map.py, 624 x 426 mm, inputs in drawings/wall_places.json)
// and cut at the fold, which falls on 84 E at 22 N. Every place in the issue is numbered on the land; its one-line hook, its
// pages and a small drawing sit in the seas, grouped west and south (page 8), north, and east (page 9). The header of
// wall_map.py gives the source of every layer: India's outline as India claims it, the neighbours, the Line of Control and
// the Line of Actual Control from Natural Earth 5.1.1's India point of view (public domain), height bands and every position
// in India from GeoNames (CC BY 4.0), rivers from Natural Earth. Option E (plan.md): the frontier as India claims it; the two
// lines inside it dashed and dotted; the held areas hatched. The map's credit is set in its key, on page 9.

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'India at 1:8,500,000, across two pages, with every place in this issue' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 426, img: 'p08-map', fit: 'contain', treatment: 'none', showCaption: false,
      credit: 'MAP: THE WORLD POST · FRONTIERS, LINES, RIVERS: NATURAL EARTH · PLACES AND HEIGHTS: GEONAMES (CC BY 4.0)' } }
  ]
};
