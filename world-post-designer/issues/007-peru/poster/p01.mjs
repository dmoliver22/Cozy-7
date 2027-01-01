import { flood, set, deck, note, pic, rule, RED, INK, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
// The cannon in the coffin. Notes: research_notes/new-look/A, story 1 (Caceres, Memorias, p. 130; Mendoza I, pp. 128-129). Page 2 prints the gun behind the coffin, back to front: coffin box x 18, y 156, 296 x 112 here; x 18, y 156 there too (332 - 314). Art: art/n01_coffin.py. The paper is folded at y 237.5: the whole headline stands above the fold.
// Not to say: that it was certainly her idea; streets, day, bearers, sentries; the size of the gun.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45, left: 'Issue 7. True stories you will not have heard, from one country at a time', right: '' }],
  flood(10, 55.5, 312, 345, INK),
  set(['They carried the coffin', 'past the enemy. There', 'was no body in it.'], 18, 60, 296, 94, 86, { align: 'center', color: CREAM, leading: 1.03 }),
  pic('n01-coffin', 18, 156, 296, 112),
  set(['Hold this sheet', 'up to the light.'], 18, 275, 296, 98, 122, { align: 'center', color: CREAM, leading: 1.0 }),
  set(['You will see what was in it. Page 2 tells you why.'], 18, 381, 296, 14, 30, { align: 'center', color: CREAM }),
  rule(10, 404, 312, { thickness: 1.2 }),
  set(['A friar begged a ship’s', 'captain to save his dying', 'friend, and was given', 'one egg. [red]Page 7[/]'], 10, 409, 101, 56, 27.5, { leading: 1.08 }),
  set(['Who shut the sunken', 'submarine’s hatch?', 'Doctors say the sea. One', 'man says a nun. [red]Page 10[/]'], 115, 409, 103, 56, 27.5, { leading: 1.08 }),
  set(['Peru had a president,', 'but it was his wife who', 'gave the orders. [red]Page 12[/]'], 221, 409, 101, 56, 27.5, { leading: 1.08 }),
];
