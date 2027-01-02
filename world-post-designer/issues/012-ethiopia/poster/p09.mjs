import { fol, set, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { place } from './map-stops.mjs';
export default [
  fol('As it is told'),
  pic('e09-map', 0, 18, 322, 447, { fold: true }),
  set(['They went up by serpent,', 'home by angel and', 'away by cloud'], 90, 21, 224, 80, 63, { color: CREAM, leading: 1.05, align: 'right' }),
  set(['Seven stories from seven places, as Christians, Muslims and the Anywaa tell them. The Anywaa live on both sides of the border.'], 172, 100, 142, 34, 20, { color: CREAM, leading: 1.14, align: 'right' }),
  ...place(9),
  note(['Borders are drawn as they are commonly shown. The dashed lines were never finally settled, and parts of the others are argued over too. This map takes no side. Map data: Natural Earth.'], 194, 426, 120, 32, { size: 11, color: CREAM }),
];
