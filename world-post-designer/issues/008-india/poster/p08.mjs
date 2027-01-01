import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
import { story, names, V } from './n08-voices.mjs';
// The map of India: art/n08_map.py, the frontier as India draws it, the two lines dashed. Sources: n08-voices.mjs.
export default [
  fol('The map. Nine messages and how they arrived'),
  pic('n08-map', 10, 18, 322, 447, { fold: true }),
  set(['Add [red]one dot[/], and', '“let him study” becomes', '“let him be blinded”.'], 10, 20, 250, 78, 66, { leading: 1.04 }),
  set(['Nine messages,', 'by rocket, leaf', 'and pigeon.'], 186, 107, 56, 34, 25, { leading: 1.1 }),
  note('Without the dot, adhiyau. With it, amdhiyau.', 10, 155.6, 184, 7, { size: 12.6, color: RED, weight: 700 }),
  ...story(0, 10, 164, 184, 64, 15, { columns: 2, gutter: 8 }),
  set(['[red]2[/]  Naigaon, 1868: a letter about two lovers'], 10, 249, 184, 9, 21),
  set(['“Now I am sending both of them to you.', 'What else to write?”'], 10, 257.5, 190, 28, 33, { color: RED, leading: 1.08 }),
  text(V[1][2], 10, 284, 184, 86, 2, { size: 15, leading: 1.32, gap: 0, gutter: 8 }),
  set('“That which I ask of you in exchange is gold, silver, corals and scarlet cloth.”', 27, 377, 194, 9, 17, { align: 'center' }),
  ...story(2, 10, 391, 232, 32, 15, { columns: 2, gutter: 8 }),
  note('Held by Pakistan, its north-eastern edge by China; claimed by India', 224, 24, 40, 24, { size: 12, color: INK, align: 'right' }), note('Line of Control', 288, 56, 33, 7, { size: 12, color: INK }),
  note('Arabian Sea', 206, 318, 50, 8, { size: 13, color: INK, align: 'center' }),
  note('The outer frontier is drawn as India claims it.', 206, 328, 50, 14, { size: 11, color: INK, align: 'center' }),
  note('Lakshadweep', 257, 390, 32, 7, { size: 12, color: INK }),
  ...names(8),
];
