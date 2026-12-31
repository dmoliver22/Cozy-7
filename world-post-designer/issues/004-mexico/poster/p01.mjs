import { flood, head, set, deck, pic, RED, INK, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
// The words on the stone are every readable word of the first stone, 13 May 1595, as the jailer's statement of 17 May gives them (Riva Palacio, El libro rojo, 1870, ed. 1905, pp. 296-297). The hand is ours: no stone is known to survive. Notes: research_notes/new-look/A, story 1.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 351, RED),
  pic('m01-stone', 24, 59, 284, 296.7),
  set(['He wrote to', 'his sister on an', 'avocado stone.'], 66, 83, 200, 82, 67, { align: 'center', leading: 1.02 }),
  head(['The jailer brought him paper.'], 18, 361, 296, 42, { color: CREAM, align: 'center' }),
  set(['The train will not', 'stop, so the women', 'learnt to throw', 'the bread. [red]4[/]'], 10, 413, 72, 50, 25.5, { leading: 1.06 }),
  set(['The army had no', 'gunpowder. They', 'drew lots to go down', 'the volcano. [red]7[/]'], 88, 413, 76, 50, 25.5, { leading: 1.06 }),
  set(['Two coffins stood', 'in the room where', 'he painted all his', 'neighbours. [red]11[/]'], 170, 413, 72, 50, 25.5, { leading: 1.06 }),
  set(['The bishop is dead.', 'The doctors say', 'poison. The town', 'says chocolate. [red]14[/]'], 246, 413, 76, 50, 25.5, { leading: 1.06 }),
];
