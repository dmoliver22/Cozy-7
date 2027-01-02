import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
import { T } from './p06.mjs';
// Second page of the long story. Pictures: his face from Heruy's book, 1932, scan 163; hers from a newspaper of 1934, as reproduced by Costantino, fig. 3; names after Costantino, fig. 1.
export default [
  fol('The long story'),
  pic('e07-wire-right', 0, 18, 322, 165, { fold: true }),
  set(['So who kept these', 'two apart?'], 10, 186, 214, 54, 66, { color: RED, leading: 1.03 }),
  note(['Across the fold, their faces are 15 centimetres apart. His is drawn from the photograph below, hers from a newspaper of 1934.'], 232, 196, 90, 26, { size: 13.4, weight: 700 }),
  text(T.slice(9, 11), 10, 243, 98, 222, 1, { size: 17, leading: 1.375 }),
  pic('e07-supper', 117, 243, 205, 139.2),
  note('The supper in Tokyo, December 1931. Kneeling, from the left: Daba Birru, Teferi Gebre Mariam, Heruy and Araya Abebe. Behind them, Choko Sumioka, in a white shawl, and her husband, the lawyer.', 117, 384, 205, 12, { size: 11.4 }),
  text(T.slice(11), 117, 400, 205, 65, 2, { size: 17, leading: 1.375 }),
];
