import { flood, set, deck, note, pic, rule, RED, INK, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
// The cannon in the coffin. Notes: research_notes/new-look/A, story 1 (Caceres, Memorias, p. 130; Mendoza I, pp. 128-129). Page 2 prints the gun behind the coffin, back to front: coffin box x 18, y 84, 296 x 96 here; x 18 there too (332 - 314). Art: art/n01_coffin.py.
// Not to say: that it was certainly her idea; streets, day, bearers, sentries; the size of the gun.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45, left: 'Issue 7. True stories you will not have heard, from one country at a time', right: '' }],
  flood(10, 55.5, 312, 345, INK),
  pic('n01-coffin', 18, 66, 296, 112),
  set(['They carried', 'the coffin past', 'the enemy. Inside', 'it was a cannon.'], 18, 184, 296, 190, 118, { align: 'center', color: CREAM, leading: 1.04 }),
  set(['Hold this page up to the light. Then turn to page 2.'], 18, 380, 296, 12, 27, { align: 'center', color: CREAM }),
  rule(10, 404, 312, { thickness: 1.2 }),
  set(['Marcos begged the ship’s', 'captain to save his', 'dying friend. He got', 'one egg.', '[red]Page 6[/]'], 10, 409, 101, 56, 27.5, { leading: 1.08 }),
  set(['Who shut the hatch of', 'the sunken submarine?', 'The navy says the sea.', 'One man says a nun.', '[red]Page 10[/]'], 115, 409, 103, 56, 27.5, { leading: 1.08 }),
  set(['She gave the orders.', 'The president was only', 'her husband.', '[red]Page 12[/]'], 221, 409, 101, 56, 27.5, { leading: 1.08 }),
];
