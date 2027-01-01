import { fol, set, text, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
// L'Illustrazione Italiana, 6 July 1902, pp. 8-10 (date, "none over 14", ribbon, sermon, "con grande successo", photographs "fot. Treves"); Ersilia Bronzini Majno, Unione Femminile, July-August 1902, pp. 97-100 (the quotation, the 75, 50 places); Robert Michels, "Ein Kinderstreik", Die Frau X, pp. 16-19 (bench, chair, demands, age 16); La Domenica del Corriere, 29 June 1902 (cover by Achille Beltrame, "dal vero"); Il Nuovo Fanfulla, June 1902 (the pawnshop box); Unione Femminile 1909 n. 5 (the society). Notes: research_notes/new-look/E, story 1.
// Not to say: 50 centesimi or a ten-hour day for all; a name for the leader; that the girl in the photograph was the leader; one sure number.
const P = [
  'One day a tired girl sat down on a bench in the cathedral of Milan. “I suddenly felt the injustice of our position,” she said later: “all the running about and being pushed about, and the bad pay for all this trouble. And so I decided for myself: this must change.” She told a second girl, and a third.',
  'They were called the piscinine, the little ones. They were eight to fourteen years old, and they ran errands for the city’s dressmakers. They carried the dresses through the streets in a big box, for ten hours a day or more, and got about thirty centesimi. Later a women’s association wrote down what seventy-five of them had earned: just one had been paid more than fifty. They also had to fetch breakfast, and carry the love letters of the older women.',
  'On Monday 23 June 1902 they marched to the house of the trade unions. “What do you want?” “We are here to go on strike!” They wanted fifty centesimi, double pay for overtime, and no more box, no more breakfasts, no more love letters. They all spoke at once, climbed on the chairs and romped on the stairs. Some of the speakers were so small that they had to be lifted onto a chair to be seen.',
  'The newspapers were amused. The leader was fourteen, with a red ribbon on her arm. They held a meeting on the steps of the cathedral.',
  'They were no angels. They pulled the hair of girls who went on working. A paper that disliked them told how three of them saw a girl with a box, jumped on her and trampled it. But she was no strike-breaker. She was taking her family’s linen to the pawnshop, for her mother.',
  '“So many looked as if they were making fun of us,” one of them said. “But we are serious.” And: “Are we not children too, like those others who do nothing and enjoy themselves?”',
  'Even the magazine that had smiled at them wrote that they had struck “with great success”. Most went back on better terms; how much better, the witnesses do not agree. Seventy-five had no work to go back to.',
  'The unions could not let them join. The rules said sixteen. So the girls got a society of their own, and seven years later it still had a library, a drawing school, and singing on Sundays.',
];
export default [
  fol('Milan, June 1902. The little ones.'),
  pic('n10-strike', 10, 18, 312, 312 * 2390 / 3000),
  set(['The strikers were so small', 'that some had to be lifted', 'onto a chair to speak.'], 10, 271, 238, 53, 46, { leading: 1.05 }),
  text(P, 10, 324, 231, 141, 3, { size: 13.1, leading: 1.315, indent: true, gutter: 6 }),
  pic('n10-general', 250, 296, 72, 72 * 1500 / 790),
  note('“The General”: one of the strikers, photographed in 1902. Above, a detail: Achille Beltrame drew them from life for the front page of a Milan weekly.', 250, 435.5, 72, 25, { size: 10.6 }),
];
