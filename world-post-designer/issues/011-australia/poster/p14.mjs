import { fol, flood, head, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Louisa Anne Meredith, My Home in Tasmania, London 1852, vol. I, ch. IV, pp. 53-55 (read in full; machine text, checked for sense). Every cut is marked. The ham: "as our basket was town-packed, our 'sticker-up' consisted only of ham".
// Month ahead: Moon, Venus and the overhead Sun computed for this issue (research_notes/P, part 5). Crabs of Christmas Island left out: no source could be opened.
// 28 Nov, 4:00 to 4:30 in Sydney (ephem): the Cross stands at 34 to 42 degrees in the south-east, Eta Carinae at 49 to 53, 11 degrees above its highest star; a fist at arm's length is about 10.
// Not to say: that we have cooked it; that they forgot the kangaroo.
const day = (y, d, t, h = 15) => [set(d, 28, y, 50, 11, 24, { color: RED, leading: 1 }), text(t, 68, y + 1.4, 152, h, 1, { size: 13.4, leading: 1.34, gap: 0, indent: false, hyphens: false })];
export default [
  fol('The table. A recipe from 1852, and the month ahead'),
  flood(10, 18, 312, 447, RED),
  flood(10, 438, 312, 27, INK),
  pic('k14-stick', 228, 24, 92, 434),
  head(['This recipe needs a stick,', 'a fire and a kangaroo.'], 20, 24, 212, 74, { color: CREAM, leading: 1.02 }),
  text(['In the 1840s Louisa Anne Meredith was crossing Tasmania with her baby. A lonely inn on the road was full of “rather riotous guests”. So they lit a fire on the next hill, and there she learned to cook a sticker-up.'], 20, 82, 212, 34, 1, { size: 18.5, leading: 1.34, color: CREAM, gap: 0, indent: false, hyphens: false }),
  note('In her own words', 20, 116, 212, 7, { size: 12, weight: 700, color: CREAM }),
  text(['“The orthodox material here is of course kangaroo … The next requisite is a straight clean stick, about four feet long, sharpened at both ends. On the narrow part of this … the cutlets are spitted at intervals, and on the end is placed a piece of delicately rosy fat bacon … Then the bacon on the summit of the spit, speedily softening in the genial blaze, drops a lubricating shower of rich and savoury tears on the leaner kangaroo cutlets below …”'], 20, 124, 212, 72, 1, { size: 20, leading: 1.38, color: CREAM, gap: 0, indent: false, hyphens: false }),
  set(['Mrs Meredith had no', 'kangaroo. Her sticker-up', '“consisted only of ham”.'], 20, 205, 212, 72, 50, { color: CREAM, leading: 1.08 }),
  note('Her words, shortened. We have not cooked it. No kangaroo? Beef or lamb should do. The other end of the stick goes into the ground by the fire. Cook the meat right through. Use a metal skewer: some wood is poisonous. Light no fire when fires are banned.', 20, 281, 212, 22, { size: 12.4, color: CREAM }),
  flood(20, 308, 206, 124, CREAM),
  set('Look up', 28, 311, 190, 16, 38, { leading: 1 }),
  note('1 November to 14 December 2027, by the clock in Sydney', 28, 328, 190, 7, { size: 11, weight: 700 }),
  ...day(337, '1 Nov', 'Just after sunset, look west. The brightest point of light is Venus, with the thin young Moon above her.'),
  ...day(351.8, '14 Nov', 'Full Moon. In the nights that follow, many corals of the Great Barrier Reef may release their eggs together.'),
  ...day(366.6, '18 Nov', 'At midday in Townsville the Sun is straight overhead, today and tomorrow. Your shadow is under your feet.'),
  ...day(381.4, '28 Nov', 'New Moon. Before dawn in Sydney, find the Southern Cross in the south-east. The crow’s wife, the star on page 10, is a little more than a fist above it, at arm’s length. Take binoculars.', 21),
  ...day(402.4, '30 Nov', 'Just after sunset, look west. The thin new Moon is right beside Venus.'),
  ...day(413.2, '14 Dec', 'The year’s best shooting stars, the Geminids. But the Moon is full, and only the brightest will show.'),
];
