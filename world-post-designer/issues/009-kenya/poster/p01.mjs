import { flood, head, set, deck, note, pic, INK, CREAM } from '../../../scripts/poster-kit.mjs';
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 384.5),
  pic('n01-candles', 10, 178, 312, 262),
  head(['The police had clubs.', 'The mothers had a curse.'], 18, 59, 296, 74, { color: CREAM }),
  deck('Nairobi, 1992. Riot police closed in on mothers who wanted their sons back. Then some of them did the most terrible thing they knew.', 19, 134, 192, 40, 23, { color: CREAM, leading: 1.17 }),
  note(['The story starts on page 2.', 'Fifty-two candles, one for each name on the list the mothers carried.'], 255, 136, 58, 22, { color: CREAM, align: 'left' }),
  set('They broke out of prison to climb a mountain. Then they broke back in. [red]10[/]', 10, 443, 110, 22, 19.5, { leading: 1 }),
  set('Someone tucked this child in 78,000 years ago. [red]5[/]', 127, 443, 92, 22, 19.5, { leading: 1 }),
  set('Two men went to an empty island. A hat came back. [red]6[/]', 226, 443, 96, 22, 19.5, { leading: 1 }),
];
