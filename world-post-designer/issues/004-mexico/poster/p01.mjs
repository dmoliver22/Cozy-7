import { flood, head, set, deck, pic, RED, INK, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
// The words on the stone are every readable word of the first stone, 13 May 1595, as the jailer's statement of 17 May gives them (Riva Palacio, El libro rojo, 1870, ed. 1905, pp. 296-297). The hand is ours: no stone is known to survive. Notes: research_notes/new-look/A, story 1.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 351, RED),
  pic('m01-stone', 24, 59, 284, 296.7),
  set(['He wrote to', 'his sister on an', 'avocado stone.'], 66, 83, 200, 82, 67, { align: 'center', leading: 1.02 }),
  head(['The jailer brought him paper.'], 18, 361, 296, 42, { color: CREAM, align: 'center' }),
  set(['Two men on a train', 'asked for her bread.', 'Her village has fed', 'the trains since. [red]4[/]'], 10, 413, 78, 50, 24.5, { leading: 1.06 }),
  set(['They had run out of', 'gunpowder. One man', 'would have to go', 'down the volcano. [red]7[/]'], 89, 413, 78, 50, 24.5, { leading: 1.06 }),
  set(['A stolen Aztec book', 'was missing in Paris.', 'It turned up at home,', 'in Mexico. [red]3[/]'], 168, 413, 78, 50, 24.5, { leading: 1.06 }),
  set(['The bishop is dead.', 'The doctors say', 'poison. The town', 'says chocolate. [red]14[/]'], 246, 413, 76, 50, 24.5, { leading: 1.06 }),
];
