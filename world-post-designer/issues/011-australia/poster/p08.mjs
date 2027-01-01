import { fol, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
import { place } from './map-stops.mjs';
export default [
  fol('The map. Nine stories, in the order you would sail past them'),
  pic('k08-map', 10, 18, 322, 447, { fold: true }),
  text([
    'Twenty thousand years ago so much of the world’s water was ice that the sea stood more than a hundred metres lower. You could walk from Tasmania to New Guinea.',
    'Then the ice melted, and the sea took most of what is red on this map. By about 7,000 years ago it stood more or less where it stands now.',
    'Ask the peoples who live round the coast, and some of them will tell you whose fault it was.',
  ], 10, 22, 158, 100, 1, { size: 17, leading: 1.38 }),
  set(['Who let', 'the sea in?'], 156, 151, 166, 90, 111, { color: CREAM, leading: .98 }),
  set(['Nine stories from the first peoples of the coast.', 'Five of them know the answer.', 'In another a woman sends the sea back.'], 157.5, 233, 164, 30, 22, { color: CREAM, leading: 1.14 }),
  ...place(8),
  set(['Can a story last', '7,000 years?'], 10, 357.5, 170, 44, 55, { color: RED, leading: 1.04 }),
  text('The geographer Patrick Nunn and the linguist Nicholas Reid think so. They have collected stories like these from 21 places, and believe that people saw the sea come and never stopped telling it. Other scholars say that nobody can prove it.', 10, 403, 172, 42, 1, { size: 15, leading: 1.36, gap: 0, indent: false }),
  note('Red: sea that is less than 200 metres deep today. Map data: Natural Earth. The stories belong to the peoples named beside them. Most were printed between 1842 and 1914 by white writers who did not say who had told them; number 7 is from an official’s notes of the 1830s.', 10, 447, 200, 16, { size: 11, color: INK }),
];
