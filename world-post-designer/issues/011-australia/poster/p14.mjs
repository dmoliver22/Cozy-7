import { fol, flood, head, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Louisa Anne Meredith, My Home in Tasmania, London 1852, vol. I, ch. IV, pp. 53-55 (read in full; machine text, checked for sense). One cut marked: "and for the benefit of all who 'go a-gipsying'".
// Month ahead: Moon, Venus and the overhead Sun computed for this issue (research_notes/P, part 5). Crabs of Christmas Island left out: no source could be opened.
// Not to say: that we have cooked it; that they forgot the kangaroo.
const day = (y, d, t) => [set(d, 28, y, 50, 11, 24, { color: RED, leading: 1 }), text(t, 68, y + 1.4, 152, 15, 1, { size: 13.4, leading: 1.34, gap: 0, indent: false, hyphens: false })];
export default [
  fol('The table. A recipe from 1852, and the month ahead'),
  flood(10, 18, 312, 447, RED),
  flood(10, 438, 312, 27, INK),
  pic('k14-stick', 228, 24, 92, 434),
  head(['This recipe needs a stick,', 'a fire and a kangaroo.'], 20, 24, 212, 74, { color: CREAM, leading: 1.02 }),
  text(['In the 1840s Louisa Anne Meredith was crossing Tasmania with her baby. A lonely inn on the road was full of “rather riotous guests”. So they lit a fire on the next hill, and there she learned to cook a sticker-up.'], 20, 82, 212, 34, 1, { size: 18.5, leading: 1.34, color: CREAM, gap: 0, indent: false, hyphens: false }),
  note('In her own words', 20, 116, 212, 7, { size: 12, weight: 700, color: CREAM }),
  text(['“The orthodox material here is of course kangaroo, a piece of which is divided nicely into cutlets two or three inches broad and a third of an inch thick. The next requisite is a straight clean stick, about four feet long, sharpened at both ends. On the narrow part of this, for the space of a foot or more, the cutlets are spitted at intervals, and on the end is placed a piece of delicately rosy fat bacon. The strong end of the stick-spit is now stuck fast and erect in the ground, close by the fire, to leeward; care being taken that it does not burn. Then the bacon on the summit of the spit, speedily softening in the genial blaze, drops a lubricating shower of rich and savoury tears on the leaner kangaroo cutlets below, which forthwith frizzle and steam and sputter with as much ado as if they were illustrious Christmas beef grilling in some London chop-house …”'], 20, 123, 212, 120, 1, { size: 18.5, leading: 1.38, color: CREAM, gap: 0, indent: false, hyphens: false }),
  set('On that day, however, “as our basket was town-packed, our ‘sticker-up’ consisted only of ham”.', 20, 246, 212, 30, 29.5, { color: CREAM, leading: 1.1 }),
  note('We have not cooked this ourselves. Thin slices of beef or lamb should do as well as kangaroo. Cook the bacon right through. Use a metal skewer, or wood that you know: some garden shrubs, such as oleander, are poisonous. Never light a fire on a day when fires are banned.', 20, 279, 212, 24, { size: 12.4, color: CREAM }),
  flood(20, 308, 206, 124, CREAM),
  set('Look up this month', 28, 311, 190, 16, 38, { leading: 1 }),
  note('14 November to 14 December 2027, by the clock in Sydney', 28, 328, 190, 7, { size: 11, weight: 700 }),
  ...day(338, '14 Nov', 'Full Moon. In the nights that follow, many corals of the Great Barrier Reef may release their eggs together.'),
  ...day(353.5, '18 Nov', 'At midday in Townsville the Sun is straight overhead, today and tomorrow. Your shadow is under your feet.'),
  ...day(369, '28 Nov', 'New Moon. Before dawn in Sydney the star on page 10 is high in the south-east. Take binoculars.'),
  ...day(384.5, '30 Nov', 'Just after sunset, look west. The thin new Moon is right beside Venus.'),
  ...day(395.5, '1 Dec', 'Summer begins, by the Australian calendar.'),
  ...day(405.5, '14 Dec', 'Full Moon. It will drown the year’s best shooting stars, the Geminids, in its light.'),
];
