import { flood, head, set, deck, pic, RED, INK, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
// The words on the stone are every readable word of the first stone, 13 May 1595, as the jailer's statement of 17 May gives them (Riva Palacio, El libro rojo, 1870, ed. 1905, pp. 296-297). The hand is ours: no stone is known to survive. Notes: research_notes/new-look/A, story 1.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 384.5, RED),
  pic('m01-stone', 10, 60, 312, 326),
  set(['He wrote to', 'his sister on an', 'avocado stone.'], 60, 88, 212, 88, 73, { align: 'center', leading: 1.02 }),
  head(['The jailer brought him paper.'], 18, 393, 296, 42, { color: CREAM, align: 'center' }),
];
