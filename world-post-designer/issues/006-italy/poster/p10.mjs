import { fol, set, text, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
// L'Illustrazione Italiana, 6 July 1902, pp. 8-10 (date, "none over 14", ribbon, sermon, "con grande successo", photographs "fot. Treves"); Ersilia Bronzini Majno, Unione Femminile, July-August 1902, pp. 97-100 (the quotation, the 75, 50 places); Robert Michels, "Ein Kinderstreik", Die Frau X, pp. 16-19 (bench, chair, demands, age 16); La Domenica del Corriere, 29 June 1902 (cover by Achille Beltrame, "dal vero"); Il Nuovo Fanfulla, June 1902 (the pawnshop box); Unione Femminile 1909 n. 5 (the society). Notes: research_notes/new-look/E, story 1.
// Not to say: 50 centesimi or a ten-hour day for all; a name for the leader; that the girl in the photograph was the leader; one sure number.
const P = [
  'One day a tired girl sat down on a bench in the cathedral of Milan. “I suddenly felt the injustice of our position,” she said later: “all the running about and being pushed about, and the bad pay for all this trouble. And so I decided for myself: this must change.” She told a second girl, and a third.',
  'They were called the piscinine, the little ones. They were eight to fourteen years old, and they ran errands for the city’s dressmakers. They carried the dresses through the streets in a big box, for ten hours a day or more, and got about thirty centesimi. They also had to fetch breakfast, and carry the love letters of the older women.',
  'On Monday 23 June 1902 they marched to the house of the trade unions. “What do you want?” “We are here to go on strike!” They wanted fifty centesimi, double pay for overtime, and no more box, no more breakfasts, no more love letters. They all spoke at once, climbed on the chairs and romped on the stairs. Some of the speakers were so small that they had to be lifted onto a chair to be seen.',
  'Their leader, a girl of fourteen, wore a red ribbon on her arm, and they held a meeting on the steps of the cathedral. The newspapers were amused. A magazine printed photographs of two of the girls, and called them “the General” and “the Corporal”.',
  'They were no angels. They pulled the hair of girls who went on working, and a paper that disliked them told how three of them saw a girl with a box, jumped on her and trampled it. But she was no strike-breaker. She was taking her family’s linen to the pawnshop, for her mother.',
  '“So many looked as if they were making fun of us,” one of them said. “But we are serious.” And: “Are we not children too, like those others who do nothing and enjoy themselves?”',
  'Most went back on better terms; how much better, the witnesses do not agree. Seventy-five had no work to go back to. A women’s association wrote down what each of these had earned in a day, and only one had been paid more than fifty centesimi. Then it found new places for most of them.',
  'The unions could not let them join, because the rules said sixteen. So the girls got a society of their own, and seven years later it still had a library, a drawing school, and singing on Sundays.',
];
export default [
  fol('Milan, June 1902. The little ones.'),
  pic('n10-strike', 10, 18, 312, 312 * 2390 / 3000),
  set(['She was so small, they lifted her', 'onto a chair for her strike speech.'], 10, 268.5, 312, 48, 61.5, { leading: 1.06 }),
  text(P, 10, 321.5, 231, 143.5, 3, { size: 13.1, leading: 1.315, indent: true, gutter: 6 }),
  pic('n10-general', 250, 323, 72, 72 * 466 / 329),
  note('“The General”, photographed in 1902. Above, a detail: Achille Beltrame drew the strikers from life for the front page of a Milan weekly.', 250, 428, 72, 25, { size: 10.6 }),
];
