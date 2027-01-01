import { fol, flood, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Next month: notes in research_notes/new-look/N-india-teaser.md.
// The cave: T. Bloch, Archaeological Survey of India, Annual Report 1903-04, Calcutta 1906, pp. 123-131 and plate XLIII b. The theatre: Binodini Dasi, Amar katha, 1912, pp. 37-45 of the edition of 1969. The tax: the letters of the acting magistrate and the Collector of Benares, 1810-1812, in Dharampal, 1971.
// The rebuilt Issue 008 must carry all three. Not to say here: that he loved her; that they are a couple; a date; what the theatre was called; who won.
const HK = [
  ['1, 2', 'The memoirs of General Cáceres; Eduardo Mendoza, 1993, who quotes a comrade of Navarro; the essays on Antonia Moreno, Lima, 2023; the report of the Chilean commander, Patricio Lynch.'],
  ['3', 'Leguía: a student’s account, 1925, and Jorge Basadre. The hostage: Luis Giampietri on RPP radio and in the press; the Inter-American Court, 2015. Carranza: her trial. The bride: Garcilaso, 1617. The mine: J. J. von Tschudi, 1847. The dice: Frank Salomon, 2002.'],
  ['4', 'The papers of the church court, printed by M. J. Bustamante de la Fuente; a pamphlet of 1832; Flora Tristan, 1838.'],
  ['5', 'Cárdenas in his own words, printed by Ricardo Palma, 1894; Cosme Bueno; El Comercio, 2018 and 2019; the Ministry of Culture, 2023.'],
  ['6, 7', 'The old man’s memoir, Buenos Aires, about 1825; the papers of his trial and his voyage, and those of the rising at Huánuco, printed by the state of Peru.'],
  ['8, 9', 'In order: Andina, 2026; Humboldt, 1814; Daniel O’Leary; Yoshio Onuki, 1999; Bernabé Cobo; Jean-Pierre Tardieu, 2018; Pablo José de Arriaga, 1621; Tschudi; Erauso’s own story; El Comercio, 2015; Clements Markham, 1862; the Ministry of Culture, 2026.'],
  ['10', 'The United States Navy’s report of 1989; Franz Gómez and Roger Cotrina in El Comercio and La República; the Vatican, 2003.'],
  ['11', 'Garcilaso, Lisbon, 1609, and Córdoba, 1617.'],
  ['12', 'Clorinda Matto de Turner, 1884; Flora Tristan, 1838, who met her; Nemesio Vargas; Clements Markham, 1892.'],
  ['13', 'El Comercio, 3 June 1970; the players in Andina, El Peruano and El Comercio, 2015 to 2020.'],
  ['14', 'Cocina ecléctica, Buenos Aires, 1890; Sara Beatriz Guardia, 2023. The feasts: Andina and the law. The sky: our own sum. Nobody here has cooked the soup.'],
  ['15', 'Mariano Felipe Paz Soldán, 1868; Manuel de Mendiburu, 1876. The song: the bishop’s book, now in Madrid; E. W. Middendorf, 1894; Luis Andrade, 1999.'],
  ['16', 'The Archaeological Survey of India, 1906; Binodini Dasi’s own story, 1912; the letters of the magistrate of Benares.'],
];
const S = 13.1, LD = 1.28, L = S * .3528 * LD, W = 98, IN = 12, Y0 = 311, YB = 464.5, n = t => lines(t, W - IN + .8, S);
const list = () => { const o = []; let c = 0, y = Y0; const X = () => 10 + c * 107; for (const [p, t] of HK) { const h = n(t) * L; if (y + h > YB) { c++; y = Y0; } o.push(text([p], X(), y, IN, L + 2, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }), text([t], X() + IN, y, W - IN, h + .6, 1, { size: S, leading: LD, gap: 0, indent: false, hyphens: false })); y += h + 1.5; } console.log('p16 list ends', c, y.toFixed(1)); return o; };
const LIST = list(); let YP = Y0; for (const [, b] of LIST) if (b.x > 220) YP = Math.max(YP, b.y + b.h + 1.2);
const T = { size: 15, leading: 1.33, gap: 0, color: CREAM, indent: false, hyphens: false };
export default [
  fol('What comes next, and how we know'),
  flood(10, 18, 312, 264, INK),
  pic('n16-cave', 10, 18, 312, 138),
  set(['Two names, Sutanuka and', 'Devadinna, have shared this cave', 'for more than two thousand years.'], 18, 161, 210, 58, 40, { color: CREAM, leading: 1.06 }),
  text(['A hill in the forests of central India. Her name opens the first of the three large lines, his the last. A few words stand between them, and everything hangs on one.'], 231, 163, 84, 52, 1, T),
  flood(18, 216, 296, .35, CREAM),
  set(['They promised to name the theatre after', 'her. Then she asked what it was called.'], 18, 220, 150, 22, 23.4, { color: CREAM, leading: 1.08 }),
  text(['Calcutta, 1883. The actress Binodini had turned down fifty thousand rupees to get it built.'], 18, 243, 142, 16, 1, T),
  set(['To stop a tax on houses, twenty thousand', 'people left theirs and sat on the ground.'], 172, 220, 146, 22, 23.4, { color: CREAM, leading: 1.08 }),
  text(['Benares, 1810. They came trade by trade, smiths, weavers and barbers, with firewood and oil, and would not get up.'], 172, 243, 142, 16, 1, T),
  flood(10, 264, 312, 18, RED), set(['Next month: India'], 18, 266.5, 296, 14.5, 33, { color: CREAM, align: 'center' }),
  set(['How we know'], 10, 286, 98, 14, 32, { leading: 1.0 }),
  text(['Every story comes from a record that you can look up. Some records give only one side, and some were written down long afterwards. The English is ours, except where the record itself is in English.'], 117, 287, 205, 20, 1, { size: 14, leading: 1.3, gap: 0, indent: false }),
  ...LIST,
  text(['Pictures'], 224, YP, 98, 7, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }),
  text(['2, 4: E. G. Squier, Peru, 1877. 3: a booklet of 1925, University of North Carolina. 5: Cárdenas, traced. 7: E. E. Vidal, 1820, Getty Research Institute. 8, 9: borders from Natural Earth, places from GeoNames. 14: El Perú Ilustrado, 1887. 15: Paz Soldán, 1868. 16: Archaeological Survey of India, 1906. The other drawings are ours.'], 224, YP + 5.4, 98, 465 - YP - 5.4, 1, { size: S, leading: LD, gap: .3, indent: false, hyphens: false }),
];
