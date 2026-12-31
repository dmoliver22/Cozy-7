import { flood, head, set, deck, pic, RED, INK, WHITE } from '../../../scripts/poster-kit.mjs';
// The photograph with the president cut out; page 2 prints him behind the hole, back to front. Art: art/n01_hole.py (source and rights there). The picture must stay at x 10, y 190.4, 312 x 215.6 on both pages.
// The question: Naguib's memoir, p. 359. The lower right (x 262 to 322, y 412 to 465) is kept free for the price and the barcode.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 350.5, RED),
  head(['“Father, is it true', 'that you were', 'president?”'], 18, 59, 296, 128, { color: WHITE, leading: 1.02, maxSize: 113 }),
  deck('Egypt, 1950s: a boy asks his father. Unfold this page, and hold it up to the light. Page 2.', 226, 143, 88, 42, 21, { color: WHITE, leading: 1.18 }),
  pic('n01-cut', 10, 190.4, 312, 215.6),
  set(['Hold this page', 'up to the light.'], 100, 312, 92, 28, 32, { color: INK, leading: 1.12 }),
  set(['Twin girls got a job', 'weeping for a bull.', 'Nobody had buried', 'their father. [red]7[/]'], 10, 413, 80, 50, 27, { leading: 1.06 }),
  set(['Her lover might deny', 'the child, so she', 'asked the neighbours', 'upstairs. [red]13[/]'], 93, 413, 82, 50, 27, { leading: 1.06 }),
  set(['“Truly, none of us', 'has any trousers!”', 'Real letters, from', '245 BC to 1798. [red]8[/]'], 185, 413, 78, 50, 27, { leading: 1.06 }),
];
