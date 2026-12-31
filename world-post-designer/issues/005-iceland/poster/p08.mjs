import { fol, flood, set, text, note, pic, INK, WHITE } from '../../../scripts/poster-kit.mjs';
import { side, nums, towns } from './n08-voices.mjs';
export default [
  fol('One road, with nine stops'),
  pic('n08-left', 10, 18, 322, 447, { fold: true }), pic('n08-road', 10, 18, 322, 447, { fold: true }),
  set(['The neighbour lived', 'thirty kilometres away.'], 18, 26, 302, 60, 78, { color: WHITE, leading: 1.02 }),
  text(['Between the farms of Núpsstaður and Skaftafell lay thirty kilometres of sand and glacier rivers, and until 1974 no road across. But from 1967 you could drive there the other way, round the whole island. Start at Núpsstaður, turn west, and follow the red road. Nine stops, and you are there.'], 18, 87.5, 300, 37, 1, { size: 19, leading: 1.32, color: WHITE, indent: false, hyphens: false }),
  ...side(8), ...nums(8), ...towns(8),
  pic('n08-brattholt', 18, 454 - 131, 131, 131),
  note(['Family at Brattholt, near Gullfoss, about 1900. Photograph by Frederick Howell'], 18, 455.8, 131, 5, { size: 9.2, color: WHITE }),
];
