import { fol, set, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
import { story, names } from './n08-voices.mjs';
export default [
  fol('By arrow, rocket, pigeon and on foot'),
  pic('n09-map', 0, 18, 322, 447, { fold: true }),
  ...story(6, 60, 21, 73, 78), ...story(7, 168, 21, 73, 72), ...story(8, 249, 21, 73, 84),
  ...story(9, 234, 150, 88, 86), ...story(10, 112, 256, 88, 66), ...story(11, 234, 330, 88, 60),
  note('Held by China, claimed by India', 24, 44, 36, 14, { size: 12, color: INK }), note('Line of Actual Control', 23, 62, 30, 14, { size: 12, color: INK }),
  rule(18.8, 121.4, 11.8, { thickness: .5, color: RED }),
  note('Bay of Bengal', 82, 350, 50, 8, { size: 13, color: INK, align: 'center' }),
  ...names(9),
];
