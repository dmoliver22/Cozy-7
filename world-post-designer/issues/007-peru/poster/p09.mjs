import { fol, set, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
import { story, names } from './n08-voices.mjs';
export default [
  fol('Eleven have a dot. One does not'),
  pic('n09-peru', 0, 18, 322, 447, { fold: true }),
  ...[6, 7, 8, 9, 10, 11].flatMap((i, k) => story(i, 184, 19 + 74.5 * k, 138, 54, i === 11 ? 15.6 : 14.6)),
  ...names(9), set(['José Carlos', 'Müller'], 88, 389.5, 44, 18, 20, { align: 'center', leading: 1.05 }),
  note('Colombia', 92, 52, 40, 8, { size: 13, color: INK }), note('Brazil', 104, 212, 40, 8, { size: 13, color: INK }), note('Bolivia', 160, 424, 22, 8, { size: 13, color: INK }), note('Chile', 138, 456, 26, 8, { size: 13, color: INK }),
];
