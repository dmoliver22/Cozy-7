// Issue 003 · page 9 · THE ILLUSTRATED MAP, right half (the east and north: Dublin and its plan, the Boyne, Armagh, Ulster, the border).

const key = `Heavy line: the border between the Republic of Ireland and Northern Ireland (United Kingdom)
Dashed line: county boundary
Hachured peak: mountain, with its height in metres
Single line: railway in use in 2026
Number in a red circle: where a story in this issue happened
Small dot: other place named in this issue
Dotted track: a crossing described in this issue (lower panel, facing page)
Scale bar and compass at the foot of the fold`;

const keyShort = `Heavy line: the border (Northern Ireland is in the UK)
Dashed line: county boundary
Hachured peak: mountain, height in metres
Single line: railway in use in 2026
Number in a red circle: a story in this issue
Small dot: other place named in this issue
Scale bar and compass at the foot of the fold`;

const geography = `How far. The island of Ireland covers about 84,400 square kilometres, some 465 kilometres from Malin Head in the north to Mizen Head in the south and 275 across at the widest; about seven million people lived on it at the censuses of 2021 and 2022, five million in the Republic and nearly two million in Northern Ireland. The border between them, drawn in 1921, runs 499 kilometres from Carlingford Lough to Lough Foyle. The Shannon, at about 360 kilometres, is the longest river in Ireland or Britain, and Lough Neagh, at some 390 square kilometres, is the largest lake. Skellig Michael is 12 kilometres out from Kerry (page 11), the Great Blasket about five by boat from Dunquin, and the telegraph cable laid in 1866 from Valentia to Heart's Content in Newfoundland, the first to work for good, crossed some 3,000 kilometres of ocean (lower panel, facing page).
How high. The highest point is Carrauntoohil in the MacGillycuddy's Reeks of Kerry, 1,038 metres. Skellig Michael's south peak is 218 metres and its monastery about 180 above the sea (page 11); the mound at Newgrange is 12 metres high and 85 across (page 7). Croghan Hill, at whose foot Old Croghan Man was found, is 234 metres (page 1). The Burren's limestone is about 325 million years old (page 5).
How old. The giant deer died out in Ireland about twelve and a half thousand years ago (page 5). Newgrange was built about 3200 BC (page 7). The ogham stones of Cork and Kerry were cut between the fourth and sixth centuries (page 15); the monks reached Skellig Michael some time after, and the Vikings in 823 (page 11). The Ardagh Chalice was made in the eighth century and buried about 900 (page 12). The weather has been written down at Armagh every day since 14 July 1795 (page 13), and the first telegraphed weather observation left Valentia on 8 October 1860.`;

const image = {
  img: 'p09-map', treatment: 'none',
  caption: 'Eastern half: Dublin and the Irish Sea coast from Wexford to the Boyne, the midlands with Birr, Croghan Hill and the bogs, Armagh and the six counties of Northern Ireland beyond the border, and Donegal in the north-west. A plan of central Dublin is inset at the top right. The numbered places are listed on the facing page.',
  credit: 'MAP: THE WORLD POST · COASTLINES AND RIVERS: NATURAL EARTH, PUBLIC DOMAIN'
};

export default {
  template: 'map',
  image: [image],
  body: [key, geography],
  map: { wallmap: { image: [{ img: 'p09-map-tall', treatment: image.treatment, caption: image.caption, credit: image.credit }], body: [keyShort],
    // Headline only: the drawing carries its own key and footer, so the template's key box and statistic come off
    _layout: [
      { remove: { type: 'stat', nth: 0 } },
      { remove: { type: 'body', nth: 0 } },
      { remove: { type: 'kicker', nth: 1 } },
      { remove: { type: 'box', nth: 0 } }
    ] } }
};
