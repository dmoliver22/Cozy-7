import { fol, flood, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Pragyasundari Devi, Amish o Niramish Ahar, vol. 2, no. 606, p. 623 (the whole recipe, our translation); publisher's preface to vol. 2, signed Kshirod Chandra Ray Chaudhuri; the menu card, vol. 2 p. 683; weights, vol. 1 pp. 24-27; her daughter: Lakshminath Bezbaroa, Mor Jivan Sowaran, pp. 46-48. Notes: research_notes/new-look/E, section 2. Month ahead: H, section 3.
// Not to say: which recipe bears the daughter's name; that the mother wrote of her; "the first Bengali cookbook". Printed as a document, not cooked.
const D = [['Sun 15 August', 'Independence Day. Parsi New Year. Milad, the Prophet’s birthday, if the moon allows'], ['Tue 17 August', 'Raksha Bandhan: sisters tie brothers a thread. Full moon'], ['Wed 18 August', 'Chennai, no shadow at 12.12'], ['Thu 19 August', 'Bengaluru, no shadow at 12.23'], ['Tue 24 August', 'Kozhikode, no shadow at 12.29'], ['Wed 25 August', 'Janmashtami, Krishna’s birthday'], ['Thu 2 Sept', 'Kanyakumari, at the southern tip, no shadow at 12.19'], ['Sat 4 Sept', 'Ganesh Chaturthi, the birthday of Ganesha'], ['Sun 12 Sept', 'Onam, Kerala’s harvest feast']];
const Y = (i) => 347.6 + i * 11.4 + (i ? 5 : 0);
export default [
  flood(10, 18, 312, 274, INK),
  fol('The table. Calcutta, about 1902'),
  set(['It is hard to go wrong with', 'a pudding called Any Old How.'], 18, 23, 296, 54, 66, { color: CREAM, leading: 1.05 }),
  pic('n14-sweets', 18, 79, 296, 208),
  note('No. 606. Any Old How', 10, 299, 98, 9, { size: 17, color: RED, weight: 700 }),
  text([
    'Rabri, one ser. Curd, half a ser. Twenty rosogollas. Four Lady Cannings. Raisins, one chhatak. Almonds and pistachios, half a chhatak each. Rosewater, one chhatak.',
    'Pick over the raisins and wash them. Soak the almonds and pistachios, take off the skins and cut them into long slivers. In a deep dish mix the curd with the rabri. Half break the rosogollas and the Lady Cannings and mix them in. Mix in the slivers and the raisins too. Sprinkle the rosewater over the top.',
    'This will be about enough for twelve people.',
  ], 10, 309, 98, 106, 1, { size: 14.2, leading: 1.36, gap: 0 }),
  note('By her own table a ser is about two pounds, or 930 grams, and a chhatak two ounces. Rabri is milk boiled down until it is thick. Rosogollas are soft white balls of fresh cheese in syrup. Lady Cannings, the four dark ones, are fried. The translation is ours, and we have not cooked it.', 10, 424, 98, 40, { size: 12, color: INK, leading: 1.36 }),
  text([
    'Pragyasundari Devi, a niece of the poet Tagore, cooked every dish before she wrote it down. Her cookbook came out from 1900 to 1907, in three volumes. She wanted feasts in Bengal to have a printed menu, like the ones in Europe. Bengali had no word for it. She made one.',
    'Her first child was called Surabhi. She was not afraid of the dark, and at three or four she could say “tunikol, tunikol, litol star” right through to the end. She died at exactly five, of diphtheria, within a single day. It was the year of the first volume.',
    'Her mother says nothing of it in the book. The preface to the second volume, by another hand, does: “One of the recipes bears the name of her daughter (…) That child, in her fifth year, (…) had asked that this recipe be tried.”',
  ], 117, 299, 98, 166, 1, { size: 14.9, leading: 1.36, gap: 0 }),
  note('The month ahead: no shadow', 224, 299, 98, 9, { size: 17, color: RED, weight: 700 }),
  text(['Twice a year, in the southern half of India, the noon sun stands straight overhead, and for a minute a bottle throws no shadow. In August that minute walks down the country, town by town.'], 224, 309, 98, 40, 1, { size: 14.2, leading: 1.36, gap: 0 }),
  ...D.flatMap(([a, b], i) => [rule(224, Y(i), 98, { thickness: .25 }), note(a, 224, Y(i) + 1.5, 36, 10, { size: 11.5, color: INK, weight: 700, leading: 1.2 }), note(b, 261, Y(i) + 1.5, 61, i ? 10 : 15, { size: 11.5, color: INK, leading: 1.2 })]),
  note('2027, Indian time. The sun by our own reckoning.', 224, 455.5, 98, 9.4, { size: 11, color: INK, leading: 1.2 }),
];
