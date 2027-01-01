import { fol, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
import { place } from './map-stops.mjs';
export default [
  fol('The map. Ten answers, in the order you would sail past them'),
  pic('k08-map', 10, 18, 322, 447, { fold: true }),
  text([
    'Twenty thousand years ago so much of the world’s water was ice that the sea stood more than a hundred metres lower. You could walk from Tasmania to New Guinea.',
    'Then the ice melted, and the sea took most of what is red on this map.',
    'Ask the peoples who live round the coast, and some of them will tell you whose fault it was.',
  ], 10, 22, 158, 92, 1, { size: 17, leading: 1.38 }),
  set(['Who let', 'the sea in?'], 148, 154, 174, 92, 117, { color: CREAM, leading: .98 }),
  ...place(8),
  note('Can a story last 7,000 years?', 10, 372, 120, 9, { size: 15, weight: 700, color: INK }),
  text('The geographer Patrick Nunn and the linguist Nicholas Reid think so. They have collected stories like these from 21 places, and believe that people saw the sea come and never stopped telling it. Other scholars say that nobody can prove it.', 10, 382, 172, 60, 1, { size: 15, leading: 1.36, gap: 0, indent: false }),
  note('Red: sea that is less than 200 metres deep today. Map data: Natural Earth. The stories belong to the peoples named beside them. Most were printed between 1842 and 1914 by white writers who did not say who had told them; number 8 is from an official’s notes of the 1830s.', 10, 446, 200, 16, { size: 11, color: INK }),
];
