import { fol, set, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
import { story, names } from './n08-voices.mjs';
// The map of Peru: art/n08_map.py. Sources: n08-voices.mjs.
export default [
  fol('The map. Look again'),
  pic('n08-peru', 10, 18, 322, 447, { fold: true }),
  set(['Peru has twelve', 'secrets. Here', 'are eleven.'], 10, 19, 205, 106, 86, { leading: 1.05 }),
  ...story(0, 10, 128, 86, 86, 16.2), ...story(1, 102, 128, 86, 86, 16.2), ...story(2, 10, 235, 86, 83, 16.2), ...story(3, 102, 235, 86, 83, 16.2), ...story(4, 10, 337, 86, 108, 16.2), ...story(5, 102, 337, 86, 108, 16.2),
  ...names(8),
  note('Pacific Ocean', 205, 420, 60, 8, { size: 13, color: INK, align: 'center' }), note('Ecuador', 236, 70, 40, 8, { size: 13, color: INK, align: 'center' }),
];
