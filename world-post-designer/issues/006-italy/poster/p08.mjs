import { fol, flood, set, text, note, pic, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { voices, nums } from './n08-voices.mjs';
// Sources: see n08-voices.mjs. Papanti's own words: his preface, pp. vii-ix.
export default [
  fol('The map. One lazy king, and how to wake him'),
  flood(10, 18, 322, 447, CREAM, { fold: true }), pic('n08-italy', 10, 18, 322, 447, { fold: true }),
  set(['Eleven places in Italy say the same thing.'], 18, 24, 303, 26, 49.5, { color: INK }),
  ...voices(8), ...nums(8),
  text(['Boccaccio tells of a king so lazy that he punishes nobody, not even the people who insult him. One day a wronged lady comes to him in tears. She does not want justice, she says. She only wants to learn how he puts up with so much shame. And the King begins to do his work …'], 18, 52, 150, 37.6, 1, { size: 15, leading: 1.3, gap: 0, indent: false, hyphens: false }),
  set(['“… as if he had woken from sleep.”'], 18, 90, 128, 11.5, 24.4, { color: INK }),
  note('In Boccaccio’s Italian, about 1350: quasi dal sonno si risvegliasse', 18, 101, 122, 7, { size: 11, color: INK }),
  text(['For a book of 1875 Giovanni Papanti of Livorno asked people all over Italy to put that page into the speech of their own town. About seven hundred did. Others refused: their dialect, they thought, was “so ugly that it should not be sent round the world”. Here are eleven. The red words are always that moment: the King wakes.'], 18, 109.5, 113, 56, 1, { size: 15, leading: 1.3, indent: false, hyphens: false }),
];
