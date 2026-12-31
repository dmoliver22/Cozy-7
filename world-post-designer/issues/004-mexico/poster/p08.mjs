import { fol, flood, head, set, text, note, pic, INK } from '../../../scripts/poster-kit.mjs';
import { side, nums } from './n08-voices.mjs';
export default [
  fol('Follow the footprints from hill to hill'),
  pic('m08-map-L', 10, 18, 322, 447, { fold: true }),
  set(['Why were Mexico’s', 'people dying? One', 'town told the king', 'it was the shirts.'], 140, 25, 182, 104, 62, { leading: 1.04 }),
  set(['From the north we', 'know of no answer.'], 172, 124, 100, 24, 25, { color: INK, leading: 1.08 }),
  note(['This shape', 'is a hill'], 262, 232, 27, 10, { size: 10.4, leading: 1.3, align: 'right' }),
  ...side(8), ...nums(8),
];
