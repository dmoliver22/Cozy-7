import { fol, flood, set, text, note, pic, INK, WHITE } from '../../../scripts/poster-kit.mjs';
import { side, nums, towns, T } from './n08-voices.mjs';
import AT from './n08-places.mjs';
// The gap: RÚV 14 July 2024; Vísir 2024, 2026; Grapevine 7 July 2025; Framkvæmdafréttir 727 (1996) and 740 (hot dogs). Never "until 1974 they drove 1,370 km": the detour existed 1967-74 only.
export default [
  fol('The road that did not meet'),
  pic('n09-right', 0, 18, 322, 447, { fold: true }), pic('n09-road', 0, 18, 322, 447, { fold: true }),
  set(['To visit, you drove', 'round the whole country.'], 14, 26, 308, 60, 78, { color: WHITE, leading: 1.02 }),
  note(['Núpsstaður'], AT.nups[0] - 332 - 28, AT.nups[1] - 8.5, 26, 5, { size: 10.4, align: 'right', color: INK }), note(['Skaftafell'], AT.skaf[0] - 332 - 6, AT.skaf[1] - 10.5, 26, 5, { size: 10.4, color: INK }),
  set(['30 km'], 50, 366, 62, 22, 58, { color: WHITE }), note(['straight across the sand'], 51, 386.5, 60, 6, { size: 10.6, color: WHITE }),
  set(['1,370 km'], 113, 366, 100, 22, 58, { color: WHITE }), note(['by the only road there was'], 114, 386.5, 98, 6, { size: 10.6, color: WHITE }),
  text(['From Núpsstaður to Skaftafell is sand and glacier rivers, and no road had ever crossed it. In 1967 a bridge farther east joined Skaftafell to the road, from the other side. So for seven years you could drive to the neighbour: by Reykjavík, Akureyri and Egilsstaðir, round the whole country.', 'On 14 July 1974 a bridge 904 metres long closed the ring. Everybody went to look. One Sunday that August the shop at Skaftafell sold 1,300 hot dogs, nearly two a minute. In 1996 a flood from the glacier broke the road open again. Seventeen days later cars were crossing again, on a bridge of steel and timber.'], 14, 396, 192, 67, 2, { ...T, size: 14.6, gap: 0, indent: true, gutter: 7 }),
  ...side(9), ...nums(9), ...towns(9),
];
