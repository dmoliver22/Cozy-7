import { flood, head, set, deck, note, pic, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 384.5, RED),
  pic('n01-name', 180, 65, 132, 366),
  set(['This', 'is not', 'his', 'name.'], 18, 58, 164, 250, 178, { color: CREAM, leading: 0.88 }),
  deck('China, 1881. They had tied him up to be beheaded as a famous robber. Then he began to shout.', 19, 318, 146, 80, 29, { color: CREAM, leading: 1.15 }),
  deck(['It says', 'Hu Ti’an.'].join('\n'), 132, 82, 46, 24, 24, { color: CREAM, align: 'right', leading: 1.1 }),
  note('The story is on page 2.', 19, 428, 120, 6, { color: CREAM, align: 'left' }),
  set('People ran to the ambulance with their wounded. It did not stop for them. [red]10[/]', 10, 443, 112, 22, 19.5, { leading: 1.07 }),
  set('His cart ran over two children. He had fifty days to keep them alive. [red]13[/]', 130, 443, 98, 22, 19.5, { leading: 1.07 }),
  set('A contract that tells the cat what it must never steal. [red]5[/]', 236, 443, 86, 22, 19.5, { leading: 1.07 }),
];
