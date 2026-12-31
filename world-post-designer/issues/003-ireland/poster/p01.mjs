import { flood, head, set, deck, pic, RED, INK, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 350.5, INK),
  ...(process.env.MASK ? [] : [pic('n01-wall', 10, 106, 312, 300)]),
  ...(process.env.MASK ? [] : [set(['If this means nothing to you, you know how', 'an innocent man felt for most of his murder trial.'], 18, 60, 296, 36, 42.5, { color: WHITE, leading: 1.06 }), set(['What he was saying: page 2'], 18, 95.5, 200, 10, 21, { color: CREAM })]),
  head(['Arrah', 'thawmay', 'glimmacht'], 18, 107, 296, 290, { color: CREAM, leading: .92, maxSize: 330 }),
  ...(process.env.MASK ? [] : [
  set(['The ship was full,', 'but men in the sea', 'were still calling', '“Comrade!” [red]12[/]'], 10, 413, 72, 50, 25.5, { leading: 1.06 }),
  set(['Every spring one', 'Irish city shamed', 'its single people', 'in print. [red]13[/]'], 90, 413, 72, 50, 25.5, { leading: 1.06 }),
  set(['She built herself an', 'aeroplane. Only the', 'grass told her that', 'it had flown. [red]6[/]'], 167, 413, 74, 50, 25.5, { leading: 1.06 }),
  set(['An anchor came out', 'of a cloud. Then a', 'sailor came down', 'after it. [red]7[/]'], 248, 413, 74, 50, 25.5, { leading: 1.06 }),
  ]),
];
