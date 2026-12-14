// Issue 003 · page 8 · THE ILLUSTRATED MAP, left half (the west and south: Kerry, Clare, Limerick, Cork, the Atlantic panel and the islands panel).

const places = `1. Dublin Castle, the Bedford Tower (plan) · 1, 2
2. Ballivor bog and Croghan Hill, the bog bodies · 1
3. Kilrush and Moyasta, County Clare · 6
4. Reerasta fort, Ardagh, County Limerick · 12
5. Newgrange, County Meath · 7
6. Skellig Michael · 11
7. The Great Blasket · 3, 11
8. Annascaul, County Kerry · 10
9. Cobh, once Queenstown · 10
10. Armagh Observatory · 13
11. The Burren, County Clare · 5
12. Ballybetagh Bog, County Dublin · 5
13. Birr Castle, County Offaly · 3
14. Lough Mask House, County Mayo · 3
15. Castlebridge, County Wexford · 3
16. Mount Leinster, County Carlow · 3
17. Liscannor, County Clare · 3
18. Thurles, Semple Stadium · 12
19. Midleton, County Cork · 4
20. Skibbereen, County Cork · 4
21. Ennis and Clare Abbey · 4
22. Valentia Observatory · 13
23. The Ha'penny Bridge, Dublin (plan) · 3
24. Dublin Zoo, Phoenix Park (plan) · 3
25. National Museum, Kildare Street (plan) · 1, 5, 12
26. Croke Park, Dublin (plan) · 12`;

const placesShort = `1. Dublin Castle · 1, 2
2. Ballivor and Croghan Hill · 1
3. Kilrush · 6
4. Ardagh · 12
5. Newgrange · 7
6. Skellig Michael · 11
7. The Great Blasket · 3, 11
8. Annascaul · 10
9. Cobh · 10
10. Armagh Observatory · 13
11. The Burren · 5
12. Ballybetagh Bog · 5
13. Birr Castle · 3
14. Lough Mask House · 3
15. Castlebridge · 3
16. Mount Leinster · 3
17. Liscannor · 3
18. Thurles · 12
19. Midleton · 4
20. Skibbereen · 4
21. Ennis · 4
22. Valentia · 13
23. Ha'penny Bridge · 3
24. Dublin Zoo · 3
25. National Museum · 1, 5, 12
26. Croke Park · 12`;

const note = `The whole island is drawn at one scale across both pages, with the fold running north to south through Tipperary and Offaly. The heavy line is the border: Northern Ireland, the six counties in the north-east, is part of the United Kingdom, and is shaded as every other state is on the maps in this series. County boundaries are dashed. Coastlines, lakes and rivers follow the public-domain Natural Earth data; the roads are left out, and the railways are the lines that run today. Place names are given in the forms used in this issue. The panel at the top left draws the two islands of page 11, and the panel at the foot of this page the Atlantic crossings in this issue. The map was drawn for the paper and the numbers refer to the list below.`;

const image = {
  img: 'p08-map', treatment: 'none',
  caption: 'The World Post map of Ireland, western half: Donegal, Mayo and Galway down to Kerry and Cork, with the Shannon, the Burren, the Dingle and Iveragh peninsulas and the islands off them. In the panel at the top, the Great Blasket and Skellig Michael drawn large; in the panel at the foot, the North Atlantic and the four crossings in this issue. The numbers refer to the list below; the drawing continues across the fold.',
  credit: 'MAP: THE WORLD POST · COASTLINES AND RIVERS: NATURAL EARTH, PUBLIC DOMAIN'
};

export default {
  template: 'map',
  image: [image],
  body: [places, note],
  stat: [{ number: '499', unit: 'km', label: 'of border between the Republic of Ireland and Northern Ireland, which is part of the United Kingdom. The map shows the whole island; the border is the heavy line.' }],
  map: { wallmap: { image: [{ img: 'p08-map-tall', treatment: image.treatment, caption: image.caption, credit: image.credit }], body: [{ text: placesShort, columns: 2, gutter: 4, size: 7.6, gap: 0.15 }],
    _layout: [
      { find: { type: 'box', nth: 0 }, set: { x: 14, y: 300, w: 140, h: 151 } },
      { find: { type: 'kicker', nth: 1 }, set: { x: 18, y: 305, w: 132 } },
      { find: { type: 'body', nth: 0 }, set: { x: 18, y: 314, w: 132, h: 134 } }
    ] } }
};
