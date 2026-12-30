// Issue 009 · page 8 · THE MAP, left half of the spread. Kenya at 1:2,700,000 across both pages, drawn as one picture (drawings/wall_map.py, 624 x 426 mm; inputs in
// drawings/wall_places.json; pictograms, key and border note in drawings/wall_icons.py) and cut at the fold, 38.94 E. An ink sea; every story written
// beside its own place with its page. The header of wall_map.py gives the source of every layer. Borders as in research_notes/I, section 2, and V2.
// Positions from GeoNames, but for the San Marco platform and Panga ya Saidi, which are approximate at this scale (1 mm = 2.7 km).
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'Kenya at 1:2,700,000, across two pages' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 426, img: 'p08-map', fit: 'cover', treatment: 'none', showCaption: false,
      credit: 'MAP: THE WORLD POST · FRONTIERS, LAKES, RIVERS: NATURAL EARTH · PLACES AND HEIGHTS: GEONAMES (CC BY 4.0)' } },
  ],
};
