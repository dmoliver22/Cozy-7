import { fol, flood, head, set, text, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { side, nums } from './n08-voices.mjs';
export default [
  fol('Follow the footprints'),
  pic('m08-map-L', 10, 18, 322, 447, { fold: true }),
  set(['Why were Mexico’s', 'people dying? One', 'town told the king', 'it was the shirts.'], 140, 25, 182, 104, 62, { leading: 1.04 }),
  set(['From here we know of no answer.'], 196, 160, 126, 10, 20, { color: RED }),
  ...side(8), ...nums(8),
];
