import { fol, flood, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Not to say: that the child was ill for a day and a night (she fell ill in the morning and died that night).
// Pragyasundari Devi, Amish o Niramish Ahar, vol. 2, no. 606, p. 623 (the whole recipe, our translation); publisher's preface to vol. 2, signed Kshirod Chandra Ray Chaudhuri; the menu card, vol. 2 p. 683; weights, vol. 1 pp. 24-27; her daughter: Lakshminath Bezbaroa, Mor Jivan Sowaran, pp. 46-48. Notes: research_notes/new-look/E, section 2. Month ahead: H, section 3.
// Not to say: which recipe bears the daughter's name; that the mother wrote of her; "the first Bengali cookbook". Printed as a document, not cooked.
const D = [['Sun 15 August', 'Independence Day. Parsi New Year. Milad, the Prophet’s birthday, if the moon allows'], ['Tue 17 August', 'Raksha Bandhan: sisters tie brothers a thread. Full moon'], ['Wed 18 August', 'Chennai, no shadow at 12.12'], ['Thu 19 August', 'Bengaluru, no shadow at 12.23'], ['Tue 24 August', 'Kozhikode, no shadow at 12.29'], ['Wed 25 August', 'Janmashtami, Krishna’s birthday'], ['Thu 2 Sept', 'Kanyakumari, at the southern tip, no shadow at 12.19'], ['Sat 4 Sept', 'Ganesh Chaturthi, the birthday of Ganesha'], ['Sun 12 Sept', 'Onam, Kerala’s harvest feast']];
const N = [3, 2, 1, 1, 1, 2, 2, 2, 1], Y = (i) => 348 + N.slice(0, i).reduce((q, n) => q + n * 4.87 + 3.5, 0);
export default [
  flood(10, 18, 312, 274, INK),
  fol('The table. Calcutta, about 1902'),
  set(['It is hard to go wrong with', 'a pudding called “Any Old How”.'], 18, 24, 296, 54, 62, { color: CREAM, leading: 1.1 }),
  pic('n14-sweets', 18, 79, 296, 208),
  note('No. 606. Jemon temon, “Any Old How”', 10, 299, 98, 8, { size: 14, color: RED, weight: 700 }),
  pic('n14-name', 10, 307.5, 72, 10.3),
  text([
    'Rabri, one ser (930 grams). Curd, half a ser (465). Twenty rosogollas. Four Lady Cannings. Raisins, one chhatak (60 grams). Almonds and pistachios, half a chhatak each (30). Rosewater, one chhatak (60).',
    'Pick over the raisins and wash them. Soak the almonds and pistachios, take off the skins and cut them into long slivers. In a deep dish mix the curd with the rabri. Half break the rosogollas and the Lady Cannings and mix them in. Mix in the slivers and the raisins too. Sprinkle over the rosewater.',
    'This will be about enough for twelve.',
  ], 10, 321, 98, 108, 1, { size: 14.2, leading: 1.36, gap: 0 }),
  note('Rabri is milk boiled down until it is thick. Rosogollas are soft white balls of fresh cheese in syrup. Lady Cannings, the four dark ones, are fried. The grams are worked out from her own table.', 10, 433, 98, 31, { size: 12, color: INK, leading: 1.36 }),
  text(['Pragyasundari Devi, a niece of the poet Tagore, cooked every dish before she wrote it down. Her cookbook came out from 1900 to 1907, in three volumes. She wanted printed menus at the feasts of Bengal, and gave them a Bengali name: kramani.'], 117, 299, 98, 54, 1, { size: 14.9, leading: 1.36, gap: 0 }),
  set(['One of the recipes', 'is named after a girl', 'who died at five.'], 117, 357, 98, 36, 30, { leading: 1.09 }),
  text([
    'Surabhi was Pragyasundari’s first child. She was not afraid of the dark. At three or four she could say “tunikol, tunikol, litol star” right through to the end. At five she died, of diphtheria, in a single day. It was the year of the first volume.',
    'Only a preface, by another hand, says that one recipe bears her name, and that she had asked for it. It does not say which.',
  ], 117, 394, 98, 71, 1, { size: 14.3, leading: 1.34, gap: 0 }),
  note('The month ahead: no shadow', 224, 299, 98, 9, { size: 17, color: RED, weight: 700 }),
  text(['Stand a bottle on the ground. Twice a year, in the southern half of India, the noon sun is straight overhead, and for a minute the bottle throws no shadow. In August that minute walks down the country, town by town.'], 224, 309, 98, 42, 1, { size: 13.6, leading: 1.34, gap: 0 }),
  ...D.flatMap(([a, b], i) => [rule(224, Y(i), 98, { thickness: .25 }), note(a, 224, Y(i) + 1.6, 36, 7.6, { size: 11.5, color: INK, weight: 700, leading: 1.2 }), note(b, 261, Y(i) + 1.6, 61, N[i] * 4.87 + 2.6, { size: 11.5, color: /shadow/.test(b) ? RED : INK, weight: /shadow/.test(b) ? 700 : 400, leading: 1.2 })]),
  note('2027, Indian time. The sun by our own reckoning.', 224, 455.5, 98, 9.4, { size: 11, color: INK, leading: 1.2 }),
];
