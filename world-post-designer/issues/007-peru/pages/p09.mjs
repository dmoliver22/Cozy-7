// Issue 007 · page 9 · THE MAP, right half: Peru at 1:5,000,000 on one page, every place in this issue numbered, the
// section of page 8 as a red line, and Cusco's surroundings enlarged.
// The drawing is drawings/p09_map.py, 312 x 420 mm. Its header gives the source of every layer: the coast from the
// OSM-derived land polygons (ODbL), borders, rivers and Lake Titicaca from Natural Earth (public domain, unaltered, no
// lines at sea), height bands and every position from GeoNames (CC BY 4.0). The numbers must match page 8's list.

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'Peru at 1:5,000,000, with every place in this issue numbered in the order of the pages' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 426, img: 'p09-map', fit: 'contain', treatment: 'none',
      caption: 'The numbers match the list on page 8. The red dashed line is the section drawn across page 8.',
      credit: 'MAP: THE WORLD POST · LAND © OPENSTREETMAP CONTRIBUTORS (ODBL) · BORDERS, RIVERS, LAKES: NATURAL EARTH · PLACES AND HEIGHTS: GEONAMES (CC BY 4.0)' } }
  ]
};
