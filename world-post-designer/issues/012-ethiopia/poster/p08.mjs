import { fol, pic } from '../../../scripts/poster-kit.mjs';
import { place } from './map-stops.mjs';
export default [ fol('The map. Nine ways of getting there'), pic('e08-map', 10, 18, 322, 447, { fold: true }), ...place(8) ];
