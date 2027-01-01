import { set, pic, head, note, RED } from '../../../scripts/poster-kit.mjs';
// Douglas Grant, Wünsdorf 1917-18. Photograph: Otto Stiehl (bpk 30029794), redrawn as dots by art/k01_grant.py. Notes: research_notes/A, story 2. The paper is folded at y 237.5: the headline, the cap and both eyes stand above the fold.
// "measured his head": Gordon 1962 ("Doctors measured and photographed his skull") and Kinghorne 1957. "the same books" (Spencer and Gillen): Leonhard Adam, 1957, in Murray and Howes 2019.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45, left: 'Issue 11. True stories you will not have heard, from one country at a time', right: '' }],
  head(['Scholars measured his skull for science.', 'He had read the same books they had.'], 10, 55.5, 312, 49, { leading: 1.05 }),
  pic('k01-grant', 10, 105, 312, 353),
  set(['Douglas', 'Grant, an', 'Aboriginal', 'soldier in', 'a German', 'prison', 'camp.', '[red]Page 2[/]'], 10, 238, 46, 84, 26, { leading: 1.1 }),
  set(['A man', 'knocked', 'nine times', 'on a rock.', 'Ten knocks', 'came back.', '[red]Page 6[/]'], 282, 292, 40, 67, 24, { leading: 1.1 }),
  set(['Why did a', 'town shoot', 'at a cloud?', '[red]Page 3[/]'], 282, 362, 40, 42, 24, { leading: 1.1 }),
  note('Aboriginal and Torres Strait Islander readers are advised that this issue contains the names and pictures of people who have died.', 10, 458.8, 312, 6.1, { size: 10.6, align: 'center' }),
];
