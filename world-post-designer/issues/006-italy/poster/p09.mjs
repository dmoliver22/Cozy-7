import { fol, flood, set, text, note, pic, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { voices, nums } from './n08-voices.mjs';
export default [
  fol('Read them aloud. Somebody in the house will ask.'),
  flood(0, 18, 322, 447, CREAM, { fold: true }), pic('n09-italy', 0, 18, 322, 447, { fold: true }),
  set(['Not one of them says it in Italian.'], 10, 24, 306, 26, 49.5, { color: INK }),
  ...voices(9), ...nums(9),
  pic('n09-crown', 146, 330, 172, 172 * 104 / 150),
];
