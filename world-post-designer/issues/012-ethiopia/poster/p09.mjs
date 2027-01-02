import { fol, set, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { place } from './map-stops.mjs';
export default [
  fol('As their own people tell it'),
  pic('e09-map', 0, 18, 322, 447, { fold: true }),
  set(['By serpent,', 'by flying rug,', 'on six wings:', 'nobody on this', 'map came by road'], 100, 25, 220, 146, 76, { color: CREAM, leading: 1.02 }),
  set(['So people tell it, at nine places in Ethiopia: Christians, Muslims, and the Anywaa of the river.'], 120, 176, 194, 34, 22, { color: CREAM, leading: 1.14 }),
  ...place(9),
  note(['Borders are drawn as they are commonly shown. Dashed: not finally settled. This map takes no side. Map data: Natural Earth.', 'We looked in the Somali country, in Afar and in the far south too, and found no journey there that we could check.'], 196, 424, 118, 36, { size: 11, color: CREAM }),
];
