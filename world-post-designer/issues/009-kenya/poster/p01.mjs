import { flood, head, set, deck, note, pic, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: as page 2. The picture draws a scene that the newspapers of March 1992 reported; it is nobody's likeness.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 384.5),
  pic('n01-mothers', 10, 158, 312, 282),
  head(['The police had clubs.', 'The mothers had a curse.'], 18, 62, 296, 72, { color: CREAM, maxSize: 86, leading: 1.04 }),
  deck('Nairobi, 1992. Riot police closed in on mothers who wanted their sons back. Then some of the mothers made the police cover their faces.', 19, 137, 236, 24, 23, { color: CREAM, leading: 1.17 }),
  note(['The story is on page 2.', 'Drawn by The World Post.'], 262, 139.5, 52, 12, { color: CREAM, align: 'left' }),
  set('They broke out of prison to climb a mountain. Then they broke back in. [red]10[/]', 10, 443, 110, 22, 19.5, { leading: 1.07 }),
  set('Someone tucked this child in, 78,000 years ago. [red]5[/]', 127, 443, 92, 22, 19.5, { leading: 1.07 }),
  set('Two men set out for an island. A hat came back. [red]6[/]', 226, 443, 96, 22, 19.5, { leading: 1.07 }),
];
