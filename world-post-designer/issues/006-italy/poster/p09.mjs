import { fol, flood, set, text, note, pic, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { voices, nums } from './n08-voices.mjs';
export default [
  fol('The map. Start at number 1, on the left page'),
  flood(0, 18, 322, 447, CREAM, { fold: true }), pic('n09-italy', 0, 18, 322, 447, { fold: true }),
  set(['Not one of them says it in Italian.'], 10, 24, 306, 26, 49.5, { color: INK }),
  text(['In a story by Boccaccio there is a king so lazy that he punishes nobody, not even the people who insult him. One day a lady who has been badly wronged comes to him in tears. She does not want justice, she says. She only wants to learn from him how one puts up with so much shame.', 'And the King, “as if he had woken from sleep”, begins to do his work. For a book of 1875 people all over Italy were asked to put that page into the speech of their own town. About seven hundred versions came. Here are eleven. The red words are always that moment: the King wakes. Read them aloud, and follow the numbers from 1.'], 10, 54, 302, 48, 2, { size: 15, leading: 1.3, indent: false, gap: 0, hyphens: false, gutter: 8 }),
  ...voices(9), ...nums(9),
  pic('n09-crown', 110, 318, 202, 146.9),
];
