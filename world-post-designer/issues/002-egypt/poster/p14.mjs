import { fol, flood, head, set, deck, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// The drummer: E. W. Lane, An Account of the Manners and Customs of the Modern Egyptians (seen in Cairo in the 1820s and 1830s), pp. 333-334, 438-442, read. Khushaf: Lane pp. 134, 438; the quantities are ours. Invitations: P. Oxy. I 110, I 111, VI 926; P. Fay. 132, in Grenfell and Hunt's words, at their real sizes, width x height: 63 x 44, 80 x 40, 49 x 29, 53 x 50, and P. Oxy. XII 1485, 53 x 40 mm.
// Dates: checks/before-press.md. "Expected" stays before Ramadan. Women: Lane p. 441, 'at many houses of the middle classes the women often'. Not to say: that the god himself was the host. No political dates.
const slip = (x, y, w, h, t, size) => [flood(x, y, w, h, '#e6dfcf'), text([t], x + 3, y + 2.4, w - 6, h - 4, 1, { size, leading: 1.24, hyphens: false })];
const T = { size: 13.2, leading: 1.29, gap: .45, indent: false };
export default [
  fol('The drum is printed at its real size. Three beats, please.'),
  pic('n14-night', 10, 18, 312, 272),
  head(['On the nights of Ramadan', 'women threw burning money', 'to the man who woke Cairo.'], 18, 23, 262, 88, { color: WHITE, leading: 1.03, maxSize: 72 }),
  text(['Two hours after sunset he set out with a small drum. A boy walked beside him with two glass lamps on a frame of palm sticks. Every little district of Cairo had its own man, and he had found out the names of everyone in it.',
    'He stopped at every Muslim house except the poor ones, beat the drum, and greeted the people inside by name. “The most happy of nights to thee!” He did not call out the names of the wives. But a daughter who was not yet married heard hers. He called her “the chief lady among brides”.',
    'Behind many windows, women were waiting. They wrapped a small coin in paper, set fire to the paper, and threw it down, so that he could see in the dark where it fell. Then he told them a story. Some of his stories were very rude.',
    'Before dawn he came round again, so that people would wake and eat before the day’s fast began.',
    'Edward Lane, an Englishman living in Cairo in the 1830s, wrote all this down. There was one kind of house, he saw, that the man with the drum passed by. It was a house where somebody had died.'], 18, 113, 108, 172, 1, { size: 14.6, leading: 1.31, gap: 5, color: WHITE }),
  set(['You are invited to dinner tomorrow.', 'The table belongs to a god.'], 10, 294, 190, 28, 31, { leading: 1.04 }),
  ...slip(10, 325, 63, 44, 'Chaeremon requests your company at dinner at the table of the lord Sarapis in the Serapaeum tomorrow, the 15th, at 9 o’clock.', 12.8),
  ...slip(82, 325, 80, 40, 'Herais requests your company at dinner in celebration of the marriage of her children at her house tomorrow, the 5th, at 9 o’clock.', 12.8),
  ...slip(10, 377, 49, 29, 'Heratheon invites you to dine with him, on the occasion of his examination, at his house tomorrow, the 5th, at the 9th hour.', 8.8),
  note(['Heratheon was about thirteen.'], 10, 408, 56, 6, { size: 10.2 }),
  ...slip(67, 377, 53, 50, 'Isidorus invites you to dine with him on the occasion of his daughter’s wedding at the house of Titus the centurion at 9 o’clock.', 12.8),
  ...slip(129, 377, 53, 40, 'The exegetes requests you to dine at the temple of Demeter today, which is the 9th, at the 7th hour.', 12.8),
  note(['The exegetes was a high official.'], 129, 419, 60, 6, { size: 10.2 }),
  text(['Five real invitations, about 1,800 years old, from the ruins and rubbish heaps of Egyptian towns, at their real size. Not one of them says who the guest is. The lord Sarapis was a god, and people dined at his table in his temple.', 'Nine o’clock was the ninth hour of daylight. Come at about three.'], 10, 434, 186, 30, 2, { ...T, gutter: 6 }),
  set(['The first sweet glass', 'after sunset'], 212, 294, 110, 25, 28, { leading: 1.04, color: RED }),
  text(['In Lane’s Cairo the fast was broken with something sweet to drink, and a few nuts and dried fruits, before the meal. This is khushaf, for four.', 'Simmer 200 grams of raisins, or half raisins and half chopped dried apricots, for ten minutes in a litre of water with two spoons of sugar. Cool it, then chill it. Stir in a teaspoon of rose water.', 'Drink the juice, and eat the fruit with a spoon.'], 212, 321, 110, 60, 1, T),
  rule(212, 385, 110, { weight: 1.2 }),
  set('February 2027', 212, 388, 110, 12, 28, {}),
  text(['Monday 8. Ramadan is expected to begin, if the moon is seen. On the same day the Coptic month of Amshir begins, known for its winds.', 'Monday 22. At sunrise the light goes right through the great temple at Abu Simbel, and falls on the gods at the back for about twenty minutes. One of them, Ptah, stays in the dark.', 'Monday 22 to Wednesday 24. Copts fast for three days, as Nineveh did for Jonah.'], 212, 401, 110, 63, 1, T),
];
