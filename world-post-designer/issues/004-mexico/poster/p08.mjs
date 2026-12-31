import { fol, flood, head, set, text, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { side, nums } from './n08-voices.mjs';
export default [
  fol('Follow the footprints'),
  pic('m08-map-L', 10, 18, 322, 447, { fold: true }),
  head(['The king asked why', '=they were dying.', '=One town blamed', '=the shirts.'], 134, 25, 188, 120, { leading: 1.04 }),
  set(['From here we know of no answer.'], 196, 160, 126, 10, 20, { color: RED }),
  ...side(8), ...nums(8),
];
