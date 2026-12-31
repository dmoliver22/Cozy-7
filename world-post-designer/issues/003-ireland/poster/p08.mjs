import { fol, flood, head, set, text, pic, CREAM } from '../../../scripts/poster-kit.mjs';
import { E, SM, side } from './n08-map.mjs';
// The Night of the Big Wind, 6-7 January 1839. Source for most entries: L. Shields and D. Fitzgerald, "The Night of the Big Wind in Ireland", Irish Geography 22 (1989), read as page images, and the papers it quotes; Espy, Philosophy of Storms (1841), pp. 519-532; Thompson 1839 p. 184; Spectator, 12 January 1839; Oulahan, Donahoe's Magazine 1888. Notes: research_notes/new-look/E, story 2. The wind is drawn, not measured.
// Not to say: 400 dead; the storm was an official pension test; Ventry's curse; 918 hPa as a fact.
const b = (k) => { const [x, y, w, h] = E[k]; return [x, y + 18, w, h]; };
export default [
  fol('No coast is drawn on this map. Only the wind.'),
  flood(10, 18, 322, 447, undefined, { fold: true }),
  pic('n08-wind-L', 10, 18, 322, 447, { fold: true }),
  head(['One night’s wind emptied a canal,', 'moved a bog and, seventy years', 'later, got you a pension.'], ...b('head'), { color: '#ffffff', leading: 1.05 }),
  text(['In Dublin, Sunday 6 January 1839 began cold and still. In the afternoon it grew strangely warm. By nine at night a gale was blowing from the west, and still it rose. About ninety deaths are documented. One newspaper said more than 300. Those who lived through it called it the Night of the Big Wind.'], ...b('intro'), 2, SM),
  set(['“But what was that to the bitter time', 'of the Famine that came after?”'], E.famine[0], E.famine[1] + 18, 196, 27, 31, { color: '#ffffff', leading: 1.07 }),
  text(['An old neighbour of Lady Gregory’s, in County Galway, remembering the Big Wind.'], E.famine[0], E.famine[1] + 45, 196, 8, 1, SM),
  ...side(8),
];
