import { fol, flood, set, text, note, pic, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { voices, nums } from './n08-voices.mjs';
export default [
  fol('Read them aloud. Somebody in the house will ask.'),
  flood(0, 18, 322, 447, CREAM, { fold: true }), pic('n09-italy', 0, 18, 322, 447, { fold: true }),
  set(['Not one of them says it in Italian.'], 10, 24, 306, 26, 49.5, { color: INK }),
  ...voices(9), ...nums(9),
  pic('n09-gressoney', 10, 117, 97, 97 * 2210 / 2972),
  note('Number 1: Gressoney, and the ice at the end of its valley. Photograph by F. Casanova, printed in Turin about 1897.', 10, 191, 95, 15.5, { size: 10.6 }),
  pic('n09-crown', 146, 330, 172, 172 * 104 / 150),
];
