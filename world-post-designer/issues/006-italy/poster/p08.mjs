import { fol, flood, set, text, note, pic, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { voices, nums } from './n08-voices.mjs';
// Sources: see n08-voices.mjs. Papanti's own words: his preface, pp. vii-ix.
export default [
  fol('One lazy king, and how to wake him'),
  flood(10, 18, 322, 447, CREAM, { fold: true }), pic('n08-italy', 10, 18, 322, 447, { fold: true }),
  set(['Eleven places in Italy say the same thing.'], 18, 24, 303, 26, 49.5, { color: INK }),
  ...voices(8), ...nums(8),
  text(['It began in Livorno. Giovanni Papanti, who collected books, asked people all over the country. Professors, priests and lawyers answered him. Others refused. Their dialect, they thought, was “so ugly that it should not be sent round the world”.'], 18, 180, 172, 52, 1, { size: 17, leading: 1.31, indent: false, hyphens: false }),
];
