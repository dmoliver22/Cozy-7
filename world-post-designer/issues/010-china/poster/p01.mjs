import { flood, head, set, deck, note, pic, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 384.5, RED),
  pic('n01-name', 180, 65, 132, 366),
  set(['This', 'is not', 'his', 'name.'], 18, 58, 164, 250, 178, { color: CREAM, leading: 0.88 }),
  deck('China, 1881. They were tying him up to cut off his head under it. Then he shouted his own.', 19, 330, 146, 70, 26, { color: CREAM, leading: 1.15 }),
  note(['The story starts on page 2.', 'The name reads Hu Ti’an.'], 19, 424, 120, 12, { color: CREAM, align: 'left' }),
];
