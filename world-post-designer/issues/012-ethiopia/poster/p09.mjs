import { fol, set, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { place } from './map-stops.mjs';
export default [
  fol('As their own people tell it'),
  pic('e09-map', 0, 18, 322, 447, { fold: true }),
  set(['Nine journeys', 'by serpent,', 'by cloud,', 'by angel,', 'and not one', 'by road'], 104, 21, 214, 164, 72, { color: CREAM, leading: 1.06 }),
  set(['As they are told at nine places, by Christians, by Muslims and by the Anywaa, who live on both sides of the border.'], 112, 188, 202, 34, 22, { color: CREAM, leading: 1.14 }),
  ...place(9),
  note(['Borders are drawn as they are commonly shown. Dashed: not finally settled. This map takes no side. Map data: Natural Earth.', 'We looked in the Somali country, in Afar and in the far south too, and found no journey there that we could check.'], 196, 424, 118, 36, { size: 11, color: CREAM }),
];
