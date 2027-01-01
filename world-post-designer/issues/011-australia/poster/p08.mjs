import { fol, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
import { place } from './map-stops.mjs';
export default [
  fol('The map. Ten answers, in order as you sail round'),
  pic('k08-map', 10, 18, 322, 447, { fold: true }),
  text([
    'Twenty thousand years ago so much of the world’s water was ice that the sea stood more than a hundred metres lower. You could walk from Tasmania to New Guinea.',
    'Then the ice melted, and the sea took all the land that is red on this map.',
    'Ask the peoples who live round the coast how it happened, and they will tell you whose fault it was.',
  ], 10, 22, 158, 92, 1, { size: 17, leading: 1.38 }),
  set(['Who let', 'the sea in?'], 148, 154, 174, 92, 117, { color: CREAM, leading: .98 }),
  ...place(8),
  note('Can a story last that long?', 10, 372, 120, 9, { size: 15, weight: 700, color: INK }),
  text('The geographer Patrick Nunn and the linguist Nicholas Reid think so. They have collected stories like these from 21 places, and believe that people saw the sea come and never stopped telling it. Other scholars answer that nobody can prove it.', 10, 382, 172, 60, 1, { size: 15, leading: 1.36, gap: 0, indent: false }),
  note('Red: sea that is less than 200 metres deep today. Map data: Natural Earth. The stories belong to the peoples named beside them.', 10, 446, 200, 16, { size: 11, color: INK }),
];
