import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
import { story, names, V } from './n08-voices.mjs';
export default [
  fol('By arrow, rocket, pigeon and telegraph'),
  pic('n09-map', 0, 18, 322, 447, { fold: true }),
  set(['[red]5[/]  Gangtok: letters by rocket'], 66, 21, 140, 9, 21),
  set(['He sent up a snake,', 'with an apple', 'in case it got hungry.'], 66, 29.5, 142, 56, 44, { color: RED, leading: 1.08 }),
  text(V[4][2], 66, 82.5, 140, 32, 2, { size: 15, leading: 1.32, gap: 0, gutter: 7, hyphens: false }),
  ...story(3, 12, 158, 82, 68), ...story(5, 249, 21, 73, 106),
  ...story(6, 240, 191, 82, 106), ...story(7, 112, 256, 88, 62), ...story(8, 234, 330, 88, 66),
  note('Held by China, claimed by India', 24, 42, 36, 14, { size: 12, color: INK }), note('Line of Actual Control', 23, 62, 30, 14, { size: 12, color: INK }),
  note('Bay of Bengal', 82, 350, 50, 8, { size: 13, color: INK, align: 'center' }),
  ...names(9),
];
