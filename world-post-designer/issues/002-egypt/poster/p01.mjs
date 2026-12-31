import { flood, head, set, deck, pic, RED, INK, WHITE } from '../../../scripts/poster-kit.mjs';
// The photograph with the president cut out; page 2 prints him behind the hole, back to front. Art: art/n01_hole.py (source and rights there). The picture must stay at x 10, y 220.4, 312 x 215.6 on both pages.
// The question: Naguib's memoir, p. 359. The lower right is kept free for the price and the barcode.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 380.5, RED),
  head(['“Father, is it true', 'that you were', 'president?”'], 18, 61, 296, 158, { color: WHITE, leading: 1.03, maxSize: 134 }),
  deck('asked his son, with a schoolbook in his hand. Egypt, 1950s. The story is on page 2.', 246, 166, 70, 50, 20, { color: WHITE, leading: 1.18 }),
  pic('n01-cut', 10, 220.4, 312, 215.6),
  set(['Hold this page', 'up to the light.'], 100, 342, 92, 28, 32, { color: INK, leading: 1.12 }),
  set('Hired to mourn a bull, while their own father lay unburied. [red]7[/]', 10, 443, 100, 22, 19.5, { leading: 1.07 }),
  set('A wanted man hid as a monk. They made him preach to the prosecutor. [red]10[/]', 116, 443, 112, 22, 19.5, { leading: 1.07 }),
  set('“Why don’t you write to me?” A map of letters home. [red]8[/]', 236, 443, 86, 22, 19.5, { leading: 1.07 }),
];
