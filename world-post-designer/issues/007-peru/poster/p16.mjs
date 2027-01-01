import { fol, flood, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Next month: notes in research_notes/new-look/N-india-teaser.md.
// The cave: T. Bloch, Archaeological Survey of India, Annual Report 1903-04, Calcutta 1906, pp. 123-131 and plate XLIII b. The theatre: Binodini Dasi, Amar katha, 1912, pp. 37-45 of the edition of 1969. The tax: the letters of the acting magistrate and the Collector of Benares, 1810-1812, in Dharampal, 1971.
// The rebuilt Issue 008 must carry all three. Not to say here: that he loved her; that they are a couple; a date; what the theatre was called; who won.
const HK = [
  ['1, 2', 'The memoirs of General Cáceres; Eduardo Mendoza, 1993; the essays on Antonia Moreno, Lima, 2023; the report of the Chilean commander, Patricio Lynch.'],
  ['3', 'Leguía: a student’s account, 1925; Jorge Basadre. The hostage: Luis Giampietri on RPP radio; the Inter-American Court, 2015. Carranza: her trial. The bride: Garcilaso, 1617. Dora Mayer: her own book, Zulen y yo, 1925; El Peruano, 2018. The dice: Frank Salomon, 2002.'],
  ['4', 'The papers of the church court, printed by M. J. Bustamante de la Fuente; a pamphlet of 1832; Flora Tristan, 1838.'],
  ['5', 'Cárdenas in his own words, printed by Ricardo Palma, 1894; Cosme Bueno; El Comercio, 2018 and 2019; the Ministry of Culture, 2023.'],
  ['6, 7', 'The old man’s memoir, Buenos Aires, about 1825; the papers of his trial and his voyage, and those of the rising at Huánuco, printed by the state of Peru.'],
  ['8, 9', 'In order: Andina, 2026; Humboldt, 1814; Daniel O’Leary; Yoshio Onuki, 1999; Bernabé Cobo; Jean-Pierre Tardieu, 2018; Pablo José de Arriaga, 1621; Tschudi; Erauso’s own story; El Comercio, 2015; Clements Markham, 1862; the Ministry of Culture, 2026.'],
  ['10', 'The United States Navy’s report of 1989; Franz Gómez and Roger Cotrina in El Comercio and La República; the Vatican.'],
  ['11', 'Garcilaso, Lisbon, 1609, and Córdoba, 1617.'],
  ['12', 'Clorinda Matto de Turner, 1876, in her book of 1884; Flora Tristan, 1838, who met her; Nemesio Vargas; Clements Markham, 1892.'],
  ['13', 'El Comercio, 1970 and 2020; the players in Andina and El Peruano, 2015 to 2020.'],
  ['14', 'Cocina ecléctica, Buenos Aires, 1890; Sara Beatriz Guardia, 2023. The feasts: Andina. The sky: our own sum. Nobody here has cooked the soup.'],
  ['15', 'Mariano Felipe Paz Soldán, 1868; Manuel de Mendiburu, 1876. The song: the bishop’s book, now in Madrid; E. W. Middendorf, 1894; Luis Andrade, 1999.'],
  ['16', 'The Archaeological Survey of India, 1906; Binodini Dasi’s own story, 1912; the officials’ letters.'],
];
const S = 12.1, LD = 1.27, L = S * .3528 * LD, W = 98, IN = 12, Y0 = 279, YB = 464.5, n = t => lines(t, W - IN + .8, S);
const list = () => { const o = []; let c = 0, y = Y0; const X = () => 10 + c * 107; for (const [p, t] of HK) { const h = n(t) * L; if (y + h > YB) { c++; y = Y0; } o.push(text([p], X(), y, IN, L + 2, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }), text([t], X() + IN, y, W - IN, h + .6, 1, { size: S, leading: LD, gap: 0, indent: false, hyphens: false })); y += h + 1.5; } console.log('p16 list ends', c, y.toFixed(1)); return o; };
const LIST = list(); let YP = Y0; for (const [, b] of LIST) if (b.x > 110) YP = Math.max(YP, b.y + b.h + 1.2);
const T = { size: 15, leading: 1.33, gap: 0, color: CREAM, indent: false, hyphens: false };
const ANS = [
  'Who goes with what: 1B, 2D, 3F, 4E, 5C, 6G, 7A. Beads: pages 2, 3, 4, 5, 6, 7, 10, 12, 13 and 14.',
  'The letter: 1 Rodil, an officer of the king. 2 Los papeles, the papers. 3 Queme todo: burn everything. 4 Still shut, for us. In full:',
  '“To be read at once; answer me at three. Dearest of my life, 180: talking to Rodil about Portocarrero, I was told that he is held for disloyalty and is going to die, unless he names a gentleman who has the task of winning over and helping the patriots. This man has at his disposal, says Rodil, 60,000 pesos for the commissions of San Martín. For God’s sake, my dear, burn everything. Be ready to deny it firmly, whatever happens. Make yourself safe, be careful, be firm; for God’s sake look what you are doing; find somewhere for us to hide in any case. I will tell you all that happens. For God’s sake, for God’s sake, careful with the papers. Through that man’s brother, warn him to deny everything. Do not make light of this warning, and count on 288.”',
];
const BOQUI = [
  'Number 180 was José Boqui, a silversmith, San Martín’s secret agent in Lima. Number 288 was a colonel inside the king’s own fortress. Their plot failed. When the money for the prisoners ran out, Boqui’s daughter Josefa took off her diamond earrings and gave them to be sold.',
  'In July San Martín entered Lima, and the silversmith was made director of the mint. Two years later the king’s army came back. The government gave Boqui its silver, to save it from the Spaniards. He put it on a ship and sailed with it to Europe. It was saved from their hands, wrote the historian Mendiburu, and lost in Boqui’s.',
];
const AT = { size: 12, leading: 1.25, gap: 0, indent: true }, YA = 271 + ANS.reduce((s, t) => s + lines(t, 97.5, 12), 0) * 12 * .3528 * 1.25;
export default [
  fol('What comes next, and how we know'),
  flood(10, 18, 312, 238, INK),
  pic('n16-cave', 10, 18, 312, 118), pic('n16-names', 10, 18, 312, 118),
  set(['Two names, cut in rock two', 'thousand years ago. What', 'were they to each other?'], 18, 141, 210, 58, 40, { color: CREAM, leading: 1.06 }),
  text(['A cave in the forests of central India. Her name, Sutanuka, is underlined above; his, Devadinna, below. Scholars have argued about one word in the middle.'], 229, 142.5, 86, 50, 1, T),
  flood(18, 196, 296, .35, CREAM),
  set(['They promised to name the theatre after', 'her. Then she asked what it was called.'], 18, 200, 150, 22, 23.4, { color: CREAM, leading: 1.08 }),
  text(['Calcutta, 1883. The actress Binodini had turned down fifty thousand rupees to get it built.'], 18, 223, 142, 16, 1, T),
  set(['When their houses were taxed, 20,000', 'people walked out and sat on the ground.'], 172, 200, 146, 22, 23.4, { color: CREAM, leading: 1.08 }),
  text(['Benares, 1810. They came trade by trade, smiths, weavers and barbers, with firewood and oil, and would not get up.'], 172, 223, 142, 16, 1, T),
  flood(10, 241, 312, 15.5, RED), set(['Next month: India'], 18, 242.6, 296, 13, 30, { color: CREAM, align: 'center' }),
  set(['How we know'], 10, 260.5, 80, 14, 30, { leading: 1.0 }),
  text(['Every story comes from a record you can look up. Some were written down long afterwards; some give only one side. Translations are ours.'], 74, 261.5, 142, 15, 1, { size: 12.6, leading: 1.3, gap: 0, indent: false }),
  ...LIST,
  text(['Pictures'], 117, YP, 98, 7, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }),
  text(['2: M. R. Wright, The Old and the New Peru, 1908; E. G. Squier, Peru, 1877. 3: a booklet of 1925, University of North Carolina. 4: M. A. Fuentes, Lima, 1866. 5: Cárdenas, traced. 7: E. E. Vidal, 1820, Getty. 8, 9: borders from Natural Earth, places from GeoNames (CC BY 4.0). 14: El Perú Ilustrado, 1887; Gorriti, Veladas literarias, 1892 (T. del Castillo, P. Ross). 15: Paz Soldán. 16: the Survey. The other drawings are ours.'], 117, YP + 5.2, 98, 465 - YP - 5.2, 1, { size: S, leading: LD, gap: .3, indent: false, hyphens: false }),
  set(['Answers to page 15'], 224, 260.5, 98, 12, 26, { leading: 1.0 }),
  text(ANS, 224, 271, 98, YA - 271 + .8, 1, AT),
  set(['“Dearest of my life”, the letter began.', 'It was one spy warning another.'], 224, YA + 3, 98, 14, 16.6, { leading: 1.1 }),
  text(BOQUI, 224, YA + 17.2, 98, 465 - YA - 17.2, 1, AT),
];
