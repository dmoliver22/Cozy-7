import { flood, head, set, deck, pic, RED, INK, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
// The words on the stone are every readable word of the first stone, 13 May 1595, as the jailer's statement of 17 May gives them (Riva Palacio, El libro rojo, 1870, ed. 1905, pp. 296-297). The hand is ours: no stone is known to survive. Notes: research_notes/new-look/A, story 1.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 351, RED),
  pic('m01-stone', 24, 59, 284, 296.7),
  set(['He wrote to', 'his sister on an', 'avocado stone.'], 66, 83, 200, 82, 67, { align: 'center', leading: 1.02 }),
  head(['Why did the jailer bring him paper?'], 18, 361, 296, 42, { color: CREAM, align: 'center' }),
  set(['What the stone says in English, and the answer: page 2'], 18, 392, 296, 10, 19, { color: CREAM, align: 'center' }),
  set(['The bishop is dead.', 'The doctors say', 'poison. The town', 'says chocolate. [red]14[/]'], 10, 413, 76, 50, 24.5, { leading: 1.06 }),
  set(['They drew lots.', 'The loser went first,', 'down the volcano', 'on a rope. [red]7[/]'], 87, 413, 78, 50, 24.5, { leading: 1.06 }),
  set(['Over seventy people', 'are on the train. The', 'family by the track', 'has 25 tacos. [red]4[/]'], 164, 413, 78, 50, 24.5, { leading: 1.06 }),
  set(['He asked to see an', 'ancient Mexican book.', 'He left with it under', 'his clothes. [red]3[/]'], 243.5, 413, 78.5, 50, 24.5, { leading: 1.06 }),
];
