import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
import { T } from './p06.mjs';
// Second page of the long story. Picture: Heruy's book, 1932, scan 163; names after Costantino, fig. 1.
export default [
  fol('The long story'),
  pic('e07-wire-right', 0, 18, 322, 165, { fold: true }),
  set(['He chose her by telegram,', 'and she said yes'], 10, 191, 214, 46, 52, { color: RED, leading: 1.06 }),
  note(['On these two pages their faces are 15 centimetres apart. They never got closer.'], 232, 196, 90, 26, { size: 14.6, weight: 700 }),
  text(T.slice(10, 13), 10, 243, 98, 222, 1, { size: 15.6, leading: 1.375 }),
  pic('e07-supper', 117, 243, 205, 139.2),
  note('The supper in Tokyo, 1931. Kneeling, from the left: Daba Birru, Teferi Gebre Mariam, Heruy and Araya Abebe. Behind them, Choko Sumioka, in a white shawl, and her husband, the lawyer.', 117, 384, 205, 12, { size: 11.4 }),
  text(T.slice(13), 117, 402, 205, 63, 2, { size: 15.6, leading: 1.375 }),
];
