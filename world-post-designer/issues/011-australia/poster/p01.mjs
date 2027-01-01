import { set, pic, head, note, RED } from '../../../scripts/poster-kit.mjs';
// Douglas Grant, Wünsdorf 1917-18. Photograph: Otto Stiehl (bpk 30029794), redrawn as dots by art/k01_grant.py. Notes: research_notes/A, story 2. The paper is folded at y 237.5: the headline, the cap and both eyes stand above the fold.
// "measured his head": Gordon 1962 ("Doctors measured and photographed his skull") and Kinghorne 1957. "read their books": Leonhard Adam, 1957, in Murray and Howes 2019.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45, left: 'Issue 11. True stories you will not have heard, from one country at a time', right: '' }],
  head(['They measured his head for science.', 'He had already read their books.'], 10, 55.5, 312, 49, { leading: 1.05 }),
  pic('k01-grant', 10, 104, 312, 354),
  set(['Private', 'Douglas', 'Grant, in', 'a German', 'prison camp.', '[red]Page 2[/]'], 10, 246, 44, 58, 23, { leading: 1.1 }),
  set(['He knocked', 'nine times.', 'Ten knocks', 'came back.', '[red]Page 6[/]'], 283, 292, 39, 50, 23, { leading: 1.1 }),
  set(['Why would', 'the old chief', 'allow no puns?', '[red]Page 12[/]'], 283, 350, 39, 46, 22, { leading: 1.1 }),
  note('Aboriginal and Torres Strait Islander readers are advised that this issue contains the names and pictures of people who have died.', 10, 458.8, 312, 6.1, { size: 10.6, align: 'center' }),
];
