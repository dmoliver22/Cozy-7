// Issue 008 · page 8 · THE MAP, left half: India at 1:10,000,000 on one page, every place in this issue numbered.
// The drawing is drawings/p08_map.py, 312 x 414 mm, rendered with the numbered places in scratchpad scripts M_places.json
// (PLACES env; the same list, with SKIP and PEAKS, is kept in drawings/p08_places.json). Its header gives the source of every layer: India's outline as India claims it, the
// neighbours, the Line of Control and the Line of Actual Control from Natural Earth 5.1.1's India point of view (public
// domain), height bands and every position in India from GeoNames (CC BY 4.0), rivers from Natural Earth.
// Option E (plan.md): the frontier as India claims it; the two lines inside it dashed and dotted; the held areas hatched.
// The numbers must match page 9's list, in the order of the pages where each place's story is told.

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'India at 1:10,000,000, with every place in this issue numbered in the order of the pages' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 419.1, img: 'p08-map', fit: 'contain', treatment: 'none',
      caption: 'The numbers match the list on page 9. The frontier is the one India claims; the far north is enlarged on page 9.',
      credit: 'MAP: THE WORLD POST · FRONTIERS, LINES, RIVERS: NATURAL EARTH · PLACES AND HEIGHTS: GEONAMES (CC BY 4.0)' } }
  ]
};
