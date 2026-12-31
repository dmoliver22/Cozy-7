import { fol, flood, set, text, note, pic, INK, WHITE } from '../../../scripts/poster-kit.mjs';
import { side, nums, towns, T } from './n08-voices.mjs';
import AT from './n08-places.mjs';
// The gap: RÚV 14 July 2024; Vísir 2024, 2026; Grapevine 7 July 2025; Framkvæmdafréttir 727 (1996) and 740 (hot dogs). Never "until 1974 they drove 1,370 km": the detour existed 1967-74 only.
export default [
  fol('The road that did not meet'),
  pic('n09-right', 0, 18, 322, 447, { fold: true }), pic('n09-road', 0, 18, 322, 447, { fold: true }),
  set(['To visit, you drove', 'round the whole country.'], 14, 26, 308, 60, 78, { color: WHITE, leading: 1.02 }),
  note(['Núpsstaður'], AT.nups[0] - 332 - 28, AT.nups[1] - 8.5, 26, 5, { size: 10.4, align: 'right', color: INK }), note(['Skaftafell'], AT.skaf[0] - 332 + 4.2, AT.skaf[1] - 8, 26, 5, { size: 10.4, color: INK }),
  flood(AT.nups[0] - 332 + 2, AT.nups[1] + 1.6, 19, 7.6, WHITE), set(['30 km'], AT.nups[0] - 332 + 1, AT.nups[1] + 1.9, 21, 8, 18, { color: INK, align: 'center' }),
  set(['1,370 km'], 86, 362, 120, 30, 76, { color: WHITE }), note(['from Núpsstaður to Skaftafell, by the only road there was'], 87, 388.5, 118, 6, { size: 10.6, color: WHITE }),
  text(['This is Skaftafell, and you are here. Núpsstaður, where you set out, is thirty kilometres away, across the sand. For seven years this was the only way to drive to the neighbour: by Reykjavík, Akureyri and Egilsstaðir.', 'On 14 July 1974 a bridge 904 metres long closed the ring. Everybody went to look. One Sunday that August the shop at Skaftafell sold 1,300 hot dogs, nearly two a minute. In 1996 a flood from the glacier broke the road open again. Seventeen days later cars were crossing again, on a bridge of steel and timber.'], 14, 396, 192, 58, 2, { ...T, size: 15.2, gap: 0, indent: true, gutter: 7 }),
  pic('n09-svinafell', 214, 398, 100, 56), note(['The next farm along: Svínafell, about 1900, by Frederick Howell'], 214, 455.8, 100, 5, { size: 9.2, color: WHITE }),
  ...side(9), ...nums(9), ...towns(9),
  note(['Iceland from space under snow, 28 January 2004. NASA'], 14, 455.8, 100, 5, { size: 9.2, color: WHITE }),
];
