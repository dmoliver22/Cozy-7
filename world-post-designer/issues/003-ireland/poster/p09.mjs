import { fol, flood, set, text, pic, CREAM } from '../../../scripts/poster-kit.mjs';
import { E, SM, side } from './n08-map.mjs';
// See p08.mjs for the sources. The pension: Shields and Fitzgerald 1989; the priest and the schoolboy: Tomás Laighleis, quoted there. The Kiltartan line: Lady Gregory, The Kiltartan History Book (1909), pp. 33-34.
const [x, y, w, h] = E.pension;
export default [
  fol('Read it in any order. The wind did.'),
  flood(0, 18, 322, 447, undefined, { fold: true }),
  pic('n08-wind-R', 0, 18, 322, 447, { fold: true }),
  ...side(9),
  set(['How it proved you were seventy'], x - 332, y + 18, w, 11, 25, { color: '#ffffff' }),
  text(['In January 1909, almost exactly seventy years later, the state began to pay a pension to poor people over seventy: five shillings a week. Many had no paper to show how old they were. So the committees that gave out the money found a convenient question. Do you remember the Big Wind? In County Galway a priest took a boy out of school, and sent him round the parish to fetch the old people. The boy was delighted.'], x - 332, y + 30, w, h - 12, 2, SM),
];
