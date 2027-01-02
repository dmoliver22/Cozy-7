import { fol, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: US Senate, hearing "No Safe Haven", 14 November 2007: Senator Durbin, p. 2; written answer, p. 47; US Department of Justice, pp. 116-117 (public record; the suit "under the Alien Tort Claims Act"); the 1789 statute, same volume, testimony on civil cases; Wikipedia, "Kelbessa Negewo" (the hotel's name, his jobs there, the sum, the bankruptcy, the dates, his denial); BBC and others on Hirut's archive, through a search only. Notes: research_notes/E, 2.
// Not to say: a day or year for the meeting; "extradited"; how she knew him; anything of what was done to the women; that she alone did it; what was said at the lift (not known).
export default [
  fol('Addis Ababa and Atlanta, 1977 to 2009'),
  pic('e12-lift', 10, 18, 312, 447),
  ...['G', '2', '3', '4', '5', '6', '7'].map((t, i) => note(t, 100 + i * 20, 31.6, 12, 7, { size: 13, weight: 700, color: CREAM, align: 'center' })),
  set(['The lift', 'doors', 'opened.', 'There', 'was her', 'torturer.'], 106, 66, 120, 180, 76, { color: CREAM, leading: 1.05, align: 'center' }),
  text([
    'Edgegayehu Taye was a waitress in a hotel in Atlanta, in America. She walked out of the lift, and there was one of the porters. She had been tortured in a jail in Ethiopia. This was the man who had been in charge of it.',
    'What they said or did in the next minute, we have not found written down.',
    'His name was Kelbessa Negewo. In 1977 soldiers ruled Ethiopia, and they called what they did the Red Terror. He ran a district of Addis Ababa for them. Ten years later he went to America. At the Colony Square Hotel he washed dishes first. Then he carried the bags.',
    'Elizabeth Demissie had been in his jail too, and so had Hirut Abebe-Jiri, who was living in Canada now. In 1990 the three women took him to court in Atlanta.',
  ], 24, 62, 74, 394, 1, { size: 20, leading: 1.38, hyphens: false }),
  text([
    'An American law from 1789 let them. Under it a foreigner can sue there for a wrong that breaks the law of nations.',
    'He denied that he had taken part in any torture. In 1993 the judge found against him. He was to pay the women one and a half million dollars, and went bankrupt.',
    'America had made him a citizen. It took that back, and in 2006 it put him out of the country. He was the first to be charged under a new law against torturers. A court in Ethiopia had already sentenced him to prison for life. In 2009 a senator said that he was serving it. He was entitled to a new trial. We could not find out if he ever got it.',
    'Hirut was a teenager when she was jailed. She has made an archive of the files that the soldiers left behind, so that anyone can read what was done, and by whom.',
  ], 234, 62, 74, 394, 1, { size: 20, leading: 1.38, hyphens: false }),
];
