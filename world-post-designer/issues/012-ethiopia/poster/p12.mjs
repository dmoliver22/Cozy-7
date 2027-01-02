import { fol, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: US Senate, hearing "No Safe Haven", 14 November 2007: Senator Durbin, p. 2; written answer, p. 47; US Department of Justice, pp. 116-117 (public record); Wikipedia, "Kelbessa Negewo" (the hotel's name, his jobs there, the sum, the bankruptcy, the dates, his denial); BBC and others on Hirut's archive, through a search only. Notes: research_notes/E, 2.
// Not to say: a day or year for the meeting; "extradited"; how she knew him; anything of what was done to the women; that she alone did it.
export default [
  fol('Addis Ababa and Atlanta, 1977 to 2007'),
  pic('e12-lift', 10, 18, 312, 447),
  ...['G', '2', '3', '4', '5', '6', '7'].map((t, i) => note(t, 100 + i * 20, 31.6, 12, 7, { size: 13, weight: 700, color: CREAM, align: 'center' })),
  set(['When the', 'lift opened,', 'she knew', 'the porter’s', 'face from', 'the prison'], 109, 66, 114, 132, 57, { color: CREAM, leading: 1.06, align: 'center' }),
  text([
    'A waitress walked out of a lift in an Atlanta hotel, and there was one of the porters. Edgegayehu Taye had been tortured in a jail in Ethiopia. He was the man who had been in charge of it.',
    'His name was Kelbessa Negewo. In 1977 soldiers ruled Ethiopia, and they called what they did the Red Terror. He ran a district of Addis Ababa for them. Ten years later he went to America. At the Colony Square Hotel he washed dishes first. Then he carried the bags.',
    'She was not the only one. Elizabeth Demissie had been in his jail too, and so had Hirut Abebe-Jiri, who was living in Canada. In 1990 the three women sued him in Atlanta. They used a law from 1789.',
    'He denied that he had taken part in any torture. In 1993 a judge found that he had “both supervised and directly participated in the torture of the women”.',
  ], 24, 62, 74, 394, 1, { size: 18.4, leading: 1.38, hyphens: false }),
  text([
    'They were to get one and a half million dollars. He went bankrupt. And while the court was still hearing his appeal, America made him a citizen.',
    'It took nine years to undo that. By then there was a new law: whoever has tortured people can be thrown out. He was the first to be charged under it. In October 2006 he was put out of the country and sent back to Ethiopia.',
    'A court there had already sentenced him to prison for life, without him. Was that fair, a senator asked. The answer was that he could have a new trial. We could not find out if he ever got one.',
    'Hirut was a teenager when she was jailed. She has made an archive of the files that the soldiers left behind, so that people can read what was done, and by whom.',
    'The whole case began because a waitress took the lift.',
  ], 234, 62, 74, 394, 1, { size: 18.4, leading: 1.38, hyphens: false }),
];
