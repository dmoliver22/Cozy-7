import { flood, head, set, deck, pic, RED, INK, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 350.5, INK),
  ...(process.env.MASK ? [] : [pic('n01-wall', 10, 55.5, 312, 292.5)]),
  head(['Arrah', 'thawmay', 'glimmacht'], 18, 57, 296, 290, { color: CREAM, leading: .92, maxSize: 330 }),
  ...(process.env.MASK ? [] : [
  set(['If this means nothing to you, you know how', 'an innocent man felt for most of his murder trial.'], 18, 357.5, 296, 44, 42.5, { color: WHITE, leading: 1.08 }),
  set(['A crew of ten pulled', '168 Germans out of', 'the sea. Now where', 'to put them? [red]12[/]'], 10, 413, 80, 50, 27, { leading: 1.06 }),
  set(['Every spring one', 'Irish city shamed', 'its single people', 'in print. [red]13[/]'], 97, 413, 78, 50, 27, { leading: 1.06 }),
  set(['She fed petrol to', 'her aeroplane by', 'way of her aunt’s', 'ear trumpet. [red]6[/]'], 180, 413, 78, 50, 27, { leading: 1.06 }),
  ]),
];
