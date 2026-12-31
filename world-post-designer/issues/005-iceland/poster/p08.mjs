import { fol, flood, set, text, note, pic, INK, WHITE } from '../../../scripts/poster-kit.mjs';
import { side, nums, towns } from './n08-voices.mjs';
export default [
  fol('Iceland, with nine stops'),
  pic('n08-left', 10, 18, 322, 447, { fold: true }), pic('n08-road', 10, 18, 322, 447, { fold: true }),
  set(['The neighbour lived', 'thirty kilometres away.'], 18, 26, 302, 60, 78, { color: WHITE, leading: 1.02 }),
  ...side(8), ...nums(8), ...towns(8),
  pic('n08-brattholt', 18, 454 - 131, 131, 131),
  note(['Family at Brattholt, near Gullfoss, about 1900. Photograph by Frederick Howell'], 18, 455.8, 131, 5, { size: 9.2, color: WHITE }),
];
