import { fol, set, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
import { story, names } from './n08-voices.mjs';
export default [
  fol('Eleven have a dot. One does not'),
  pic('n09-peru', 0, 18, 322, 447, { fold: true }),
  ...[6, 7, 8, 9, 10].flatMap((i, k) => story(i, 184, 19 + 71 * k, 138, 50.5)), rule(184, 374, 138, { thickness: 1.2 }), ...story(11, 184, 378, 138, 67.4, 17),
  ...names(9), set(['José Carlos', 'Müller'], 88, 389.5, 44, 18, 20, { align: 'center', leading: 1.05 }),
  note('Colombia', 92, 52, 40, 8, { size: 13, color: INK }), note('Brazil', 104, 212, 40, 8, { size: 13, color: INK }), note('Bolivia', 160, 424, 22, 8, { size: 13, color: INK }), note('Chile', 138, 456, 26, 8, { size: 13, color: INK }),
];
