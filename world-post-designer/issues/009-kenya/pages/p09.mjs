// Issue 009 · page 9 · THE MAP, right half of the spread. Kenya, 1 mm = 2.7 km, drawn as one picture across both pages (drawings/wall_map.py, 644 x 426 mm; inputs in
// drawings/wall_places.json; pictograms, key and border note in drawings/wall_icons.py). Pages 8 and 9 are one sheet of paper, so the drawing runs through the fold,
// at 38.94 E. An ink sea, the title on it; nineteen stories written beside their own places. The header of wall_map.py gives the source of every layer. Borders as in
// research_notes/I, section 2, and V2. Positions from GeoNames, but for the San Marco platform and Panga ya Saidi, which are approximate at this scale.
// Wa-ma-heu: Routledge, With a Prehistoric People (1910), pp. 225-226 [page images]. Not printed: where the first tea was planted; a count of "every story".
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'OF KENYA', sub: 'and the places where they happened' } },
    { add: { type: 'image', x: 0, y: 38, w: 322, h: 426, img: 'p09-map', fit: 'cover', treatment: 'none', fold: true, showCaption: false, caption: '',
      credit: 'MAP: THE WORLD POST · FRONTIERS, LAKES, RIVERS: NATURAL EARTH · PLACES AND HEIGHTS: GEONAMES (CC BY 4.0)' } },
  ],
};
