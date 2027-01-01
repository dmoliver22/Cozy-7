import { fol, set, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
import { story, names } from './n08-voices.mjs';
export default [
  fol('By arrow, rocket, pigeon and telegraph'),
  pic('n09-map', 0, 18, 322, 447, { fold: true }),
  ...story(3, 66, 21, 70, 78), ...story(4, 177, 21, 68, 73), ...story(5, 249, 21, 73, 84),
  ...story(6, 240, 150, 82, 106), ...story(7, 112, 256, 88, 62), ...story(8, 234, 330, 88, 66),
  note('Held by China, claimed by India', 24, 42, 36, 14, { size: 12, color: INK }), note('Line of Actual Control', 23, 62, 30, 14, { size: 12, color: INK }),
  note('Bay of Bengal', 82, 350, 50, 8, { size: 13, color: INK, align: 'center' }),
  ...names(9),
];
