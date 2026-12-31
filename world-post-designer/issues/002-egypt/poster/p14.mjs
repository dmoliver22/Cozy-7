import { fol, flood, head, set, deck, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// The drummer: E. W. Lane, An Account of the Manners and Customs of the Modern Egyptians (seen in Cairo in the 1820s and 1830s), pp. 333-334, 438-442, read. The fast was broken with sugar and water and a few dried fruits (p. 438); khushaf ended the dinners of the rich (p. 134): boiled raisins, sugar, rose water. The quantities and the apricots are ours, and not cooked yet.
// Invitations: P. Oxy. I 110, I 111, VI 926, in Grenfell and Hunt's words, at their real sizes, width x height: 63 x 44, 80 x 40, 49 x 29 mm, and P. Fay. 132, 53 x 50 mm. "Heratheon was about thirteen": the editors on the examination.
// Dates: checks/before-press.md. "Expected" stays before Ramadan. Women: Lane p. 441, 'at many houses of the middle classes the women often'. Not to say: that the god himself was the host. No political dates.
const slip = (x, y, w, h, t, size) => [flood(x, y, w, h, '#e6dfcf'), text([t], x + 3, y + 2.4, w - 6, h - 4, 1, { size, leading: 1.24, hyphens: false })];
const T = { size: 13.4, leading: 1.3, gap: .4, indent: false };
export default [
  fol('The drum, the glass and the invitations are printed at their real size.'),
  pic('n14-night', 10, 18, 112, 447),
  head(['In Ramadan', 'women threw', 'burning', 'money from', 'their windows', 'to the man', 'who woke', 'Cairo.'], 18, 24, 84, 158, { color: WHITE, leading: 1.05, maxSize: 58 }),
  text(['Every night in Ramadan, two hours after sunset, he set out with a small drum. A boy walked beside him with lamps. Every little district of Cairo had its own man, and he had found out the names of everyone in it.',
    'He stopped, beat the drum, and greeted the master of the house by name, and then his brothers, his sons and his unmarried daughters. “The most happy of nights to thee!” The other women he did not name.',
    'But behind many windows the women were waiting. They wrapped a small coin in paper, set fire to the paper, and threw it down, so that he could see in the dark where it fell. Then he told them a story. Some of his stories were very rude. Before dawn he came again, and woke them to eat.',
    'Edward Lane, an Englishman in Cairo in the 1830s, wrote it all down. The man with the drum did not stop at the houses of the poor, Lane saw. There was one more kind of house that he passed by. It was a house where somebody had died.'], 18, 184, 84, 200, 1, { size: 14.4, leading: 1.31, gap: 5, color: WHITE }),
  // the glass
  head(['This drink', 'needs a', 'spoon.'], 132, 19, 96, 92, { color: RED, leading: 1.03, maxSize: 78 }),
  pic('n14-glass', 230, 18, 92, 212),
  text(['This is khushaf, for four. Simmer 200 grams of raisins, or half raisins and half chopped dried apricots, for ten minutes in a litre of water, with two tablespoons of sugar.',
    'Let it cool, then chill it. Stir in a teaspoon of rose water. Drink the juice, and eat the fruit with a spoon.',
    'In the Cairo of the 1830s the fast was broken with a glass of sugar and water, and a few nuts and dried fruits, before the meal. Khushaf ended the dinners of the rich.'], 132, 116, 92, 112, 1, { size: 16, leading: 1.31, gap: 5 }),
  rule(132, 236, 190, { weight: 1.2 }),
  head(['You are invited to dinner tomorrow,', 'at the table of a god.'], 132, 240, 190, 33, { leading: 1.04, maxSize: 37 }),
  ...slip(132, 276, 63, 44, 'Chaeremon requests your company at dinner at the table of the lord Sarapis in the Serapaeum tomorrow, the 15th, at 9 o’clock.', 12.8),
  ...slip(203, 276, 80, 40, 'Herais requests your company at dinner in celebration of the marriage of her children at her house tomorrow, the 5th, at 9 o’clock.', 12.8),
  ...slip(132, 328, 53, 50, 'Isidorus invites you to dine with him on the occasion of his daughter’s wedding at the house of Titus the centurion at 9 o’clock.', 12.8),
  ...slip(193, 328, 49, 29, 'Heratheon invites you to dine with him, on the occasion of his examination, at his house tomorrow, the 5th, at the 9th hour.', 9.2),
  note(['Heratheon was probably', 'about thirteen.'], 193, 359, 49, 10, { size: 10.4, leading: 1.34 }),
  text(['Four real invitations, about 1,800 years old, from the ruins and rubbish heaps of Egyptian towns. Not one names the guest in its text. The lord Sarapis is the Serapis of page 7, a god, and people dined at his table in his temple. Nine o’clock was the ninth hour of daylight. Come at about three.'], 250, 324, 72, 56, 1, { ...T, size: 12.8 }),
  rule(132, 387, 190, { weight: 1.2 }),
  note('FEBRUARY 2027', 132, 390, 80, 6, { color: RED, size: 10 }), set('On 22 February the sun lights the gods, all but one.', 132, 396.5, 190, 13, 25.5, {}),
  text(['Monday 8. Ramadan is expected to begin, if the moon is seen. On the same day the Coptic month of Amshir begins, known for its winds.', 'Monday 22. At sunrise the light goes right through the great temple at Abu Simbel, and falls on the gods at the back for about twenty minutes. One of them, Ptah, stays in the dark.', 'Monday 22 to Wednesday 24. Copts fast for three days, as Nineveh did when Jonah warned it.'], 132, 411.5, 190, 53, 2, { ...T, gutter: 7 }),
];
