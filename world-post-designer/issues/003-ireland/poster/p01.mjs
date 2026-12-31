import { flood, head, set, deck, pic, RED, INK, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 350.5, INK),
  ...(process.env.MASK ? [] : [pic('n01-wall', 10, 55.5, 312, 292.5)]),
  head(['Arrah', 'thawmay', 'glimmacht'], 18, 57, 296, 290, { color: CREAM, leading: .92, maxSize: 330 }),
  ...(process.env.MASK ? [] : [
  set(['If this means nothing to you, you know how', 'an innocent man felt at his trial for murder.'], 18, 356, 296, 44, 47, { color: WHITE, leading: 1.08 }),
  set(['A crew of ten pulled', '168 Germans out of', 'the sea. Now where', 'to put them? [red]12[/]'], 10, 413, 80, 50, 27, { leading: 1.06 }),
  set(['Every spring Cork', 'printed the names', 'of everybody who', 'was single. [red]13[/]'], 97, 413, 78, 50, 27, { leading: 1.06 }),
  set(['She was offered', '£500 for one', 'address. She', 'washed clothes. [red]3[/]'], 180, 413, 78, 50, 27, { leading: 1.06 }),
  ]),
];
