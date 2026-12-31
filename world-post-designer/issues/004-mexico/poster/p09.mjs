import { fol, text, pic } from '../../../scripts/poster-kit.mjs';
import { side, nums } from './n08-voices.mjs';
// The sheet of 1577: Papeles de Nueva Espana, IV (Madrid 1905), pp. 2-7. "Nearly 170 of the answers and about 70 of the maps survive": scholars' counts differ. The lost map: Mexicaltzingo, Domingo Bonifacio (PNE VI, p. 195 n.).
const K = { size: 14, leading: 1.3, indent: false, gap: .5 };
export default [
  fol('A king’s fifty questions, answered about 1580'),
  pic('m08-map-R', 0, 18, 322, 447, { fold: true }),
  text(['In 1577 Philip II of Spain had a sheet of fifty questions printed, and sent it to the lands that he ruled across the ocean. What does the town’s name mean? Which way do the winds blow? On what days does the sun throw no shadow? Number five: are there more people than there used to be, or fewer, and why? Number fifteen: were they healthier in the old days?',
    'He was asking the survivors. In sixty years epidemics had killed most of the people of Mexico. Nobody in 1580, neither Spaniard nor native, knew what brought them. In town after town the old people were called together, and asked.'], 10, 26, 302, 50, 3, { size: 16, leading: 1.33 }),
  text(['A hill is a town. Its number leads to what the town said.'], 34, 113.6, 62, 20, 1, K),
  text(['Footprints are a road. Follow them.'], 34, 133.4, 62, 20, 1, K),
  text(['Curls are water.'], 34, 152.4, 62, 12, 1, K),
  text(['The king also wanted maps, and native painters drew many of them. About seventy survive. These are their signs, in our drawing.',
    'Most people answered in Nahuatl, Maya or another language of the country, through an interpreter. The king’s clerks wrote “they” where we have written “we”.'], 10, 168, 75, 84, 1, K),
  ...side(9), ...nums(9),
];
