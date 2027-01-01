import { fol, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
import { place } from './map-stops.mjs';
export default [
  fol('The map'),
  pic('k09-map', 0, 18, 322, 447, { fold: true }),
  set(['“Go back long way,', 'salt water.”'], 10, 205, 224, 66, 78, { color: CREAM, leading: 1.02 }),
  note('What the woman of story 2 said to the sea', 10, 268, 200, 8, { size: 12, weight: 700, color: CREAM }),
  ...place(9),
];
