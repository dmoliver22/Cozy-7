import { fol, set, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
import { story, names } from './n08-voices.mjs';
// The map of Peru: art/n08_map.py. Sources: n08-voices.mjs.
export default [
  fol('The map. Look again'),
  pic('n08-peru', 10, 18, 322, 447, { fold: true }),
  set(['Twelve things', 'hidden in Peru.', 'The twelfth we are', 'hiding from you.'], 10, 19, 200, 106, 68, { leading: 1.05 }),
  ...story(0, 10, 134, 86, 88), ...story(1, 102, 134, 86, 88), ...story(2, 10, 245, 86, 88), ...story(3, 102, 245, 86, 88), ...story(4, 10, 356, 86, 89), ...story(5, 102, 356, 86, 89.5),
  ...names(8),
  note('Pacific Ocean', 205, 420, 60, 8, { size: 13, color: INK, align: 'center' }), note('Ecuador', 236, 70, 40, 8, { size: 13, color: INK, align: 'center' }),
];
