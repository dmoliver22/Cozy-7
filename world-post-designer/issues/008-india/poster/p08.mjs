import { fol, set, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
import { story, names } from './n08-voices.mjs';
// The map of India: art/n08_map.py, the frontier as India draws it, the two lines dashed. Sources: n08-voices.mjs.
export default [
  fol('The map. Twelve messages and how they arrived'),
  pic('n08-map', 10, 18, 322, 447, { fold: true }),
  set(['Add [red]one dot[/], and', '“let him study” becomes', '“let him be blinded”.'], 10, 20, 250, 78, 66, { leading: 1.04 }),
  set(['Twelve', 'messages, by', 'rocket, leaf', 'and pigeon.'], 186, 107, 46, 44, 24, { leading: 1.1 }),
  ...story(0, 10, 158, 88, 130), ...story(1, 10, 309, 88, 70),
  ...story(2, 106, 158, 88, 58), ...story(3, 106, 235, 88, 65), ...story(4, 106, 318, 88, 58),
  set('“That which I ask of you in exchange is gold, silver, corals and scarlet cloth.”', 25, 400.5, 194, 9, 17, { align: 'center' }),
  ...story(5, 10, 415, 232, 31, 15, { columns: 2, gutter: 8 }),
  note('Held by Pakistan, its north-eastern edge by China; claimed by India', 224, 24, 40, 24, { size: 12, color: INK, align: 'right' }), note('Line of Control', 288, 56, 33, 7, { size: 12, color: INK }),
  note('Arabian Sea', 206, 330, 50, 8, { size: 13, color: INK, align: 'center' }),
  note('The outer frontier is drawn as India claims it.', 206, 340, 50, 14, { size: 11, color: INK, align: 'center' }),
  ...names(8),
];
