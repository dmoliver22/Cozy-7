import { fol, head, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Next month: Olafur Egilsson's own account, printed in Reykjavik in 1852 from old copies (free; English ours): notes in issues/005-iceland/research_notes/front-heimaey-1973-1627.md, B11. The exchange in the cave is reported speech ("it is said"). Three ships, 16 July 1627.
// The rebuilt Issue 005 must carry all three: the priest in the cave, the nine-year-old at the market, the baby and the two shirts. Not to say: Turks; "half the island"; no insult to anybody's faith.
const HK = [
  ['1, 2', 'The trial papers of the Inquisition, as printed by Vicente Riva Palacio, 1870, and Alfonso Toro, 1944, and quoted by Elena Grosz, UNAM, 1973. No fruit stone survived that we know of. The pin-pricked hand is ours.'],
  ['3', 'Peralta: the register of Mazatlán, 1883, her album, 1875, Federico Gamboa’s diary, 1902. Butterflies: the Urquharts, 1976. Ants: the captains’ letter of 1848, and Leandro Poot, as told to Edward Thompson, 1932. Rosas: Rubén M. Campos. Muñoz: Olympedia. The book: Manuel Suárez Rivera in Historia Mexicana, 2023, and Wikipedia.'],
  ['4, 5', 'María Guadalupe Vázquez Meza’s thesis on Las Patronas, UNAM, 2010; Wikipedia; the Mexican press, 2025 and 2026.'],
  ['6', 'Bernardino de Sahagún, General History, book 6, printed in 1829. Our English is from his Spanish, not from the Nahuatl.'],
  ['7', 'Francisco Cervantes de Salazar, who heard it from Montaño; Cortés to the King, 1524; Montaño’s own claim, printed in 1923.'],
  ['8, 9', 'The answers themselves, printed in Madrid in 1898, 1900 and 1905, and in Mexico in 1897, 1958 and 1988. Land: Natural Earth.'],
  ['10', 'Andrew Grant Wood’s work on the tenants, which quotes the newspaper El Dictamen, 1922 to 1926. The dead: Octavio García Mundo, 1976.'],
  ['11', 'Irma Yolanda Pérez Cárdenas, 2011, and Ana Ortiz Angulo, 1970 and 1980, all UNAM; the stories go back to Dr Pascual Aceves Barajas, 1956.'],
  ['12', 'The Harkness Collection, Library of Congress, 1974, in its English; the paper: Haude and Villafana, 2023. The two men appealed; how that ended is not known.'],
  ['13', 'Patricia Galeana’s edition of the letters, 2014; the papers of January 1871.'],
  ['14', 'Thomas Gage, 1648, in his own English; Gil González Dávila, 1649. The shadows: our own sum.'],
  ['15', 'Sahagún again, book 6, chapter 42.'],
  ['16', 'Ólafur Egilsson, who was taken with the others, as printed in Reykjavík in 1852.'],
];
const S = 12.6, LD = 1.29, L = S * .3528 * LD, W = 98, IN = 13, X0 = 10, Y0 = 345, YB = 463, n = t => lines(t, W - IN, S);
const list = () => { const o = []; let c = 0, y = Y0; const X = () => X0 + c * 107; for (const [p, t] of HK) { const h = n(t) * L; if (y + h > YB) { c++; y = Y0; } o.push(text([p], X(), y, IN, L + 2, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }), text([t], X() + IN, y, W - IN, h + 2, 1, { size: S, leading: LD, gap: 0, indent: false, hyphens: false })); y += h + 2; } console.log('p16 list ends', c, y.toFixed(1)); return o; };
const LIST = list(); let YP = Y0; for (const [, b] of LIST) if (b.x > 220) YP = Math.max(YP, b.y + b.h + 1.5);
export default [
  fol('Next month: Iceland'),
  pic('m16-shore', 10, 18, 312, 236),
  set(['Iceland, 1627. A raider finds a priest in a cave.'], 18, 24, 290, 12, 27, {}),
  set(['“Shouldn’t you be', 'in your church?”'], 18, 36, 290, 46, 61, { color: RED, leading: .98 }),
  set(['“I was there this morning.”'], 18, 81, 300, 26, 61, {}),
  set(['“You will not be there', 'tomorrow.”'], 18, 103.5, 290, 46, 61, { color: RED, leading: .98 }),
  text(['Three ships had come to the Westman Islands. In July a priest, Jón Þorsteinsson, hid his household in a cave at the edge of the sea, and read to them from God’s word. That was where the raiders found him.',
    'They took 242 people off that one island to be sold in Algiers. One of the prisoners was sent home, and wrote it all down. This is the talk in the cave as he heard it. The rest is in Issue 5.'], 18, 220, 296, 32, 2, { size: 14.8, leading: 1.33, gap: 0, color: WHITE }),
  head('Iceland', 10, 257, 96, 36, {}),
  set('Issue 5', 10, 291, 60, 11, 25, { color: RED }),
  set(['What a boy of nine said', 'to his father in the', 'slave market of Algiers.'], 117, 260, 98, 32, 23.6, { leading: 1.07 }),
  text(['“They must do with my body as they will, but my soul I will keep for my good God.”'], 117, 288, 98, 13, 1, { size: 12.6, leading: 1.27, gap: 0, indent: false }),
  set(['A baby was born on the', 'raiders’ ship. Two of the', 'raiders gave it old shirts.'], 224, 260, 98, 32, 23.6, { leading: 1.07 }),
  text(['At sea, 30 July 1627. He was named after the priest, whom they had killed.'], 224, 288, 98, 13, 1, { size: 12.6, leading: 1.27, gap: 0, indent: false }),
  text(['Then Italy, Peru, India, Kenya, China, Australia and Ethiopia. Ask where you found this one.'], 117, 304, 205, 7, 1, { size: 13, leading: 1.31, gap: 0, indent: false }),
  rule(10, 315, 312, { thickness: .8 }),
  set(['How we know'], 10, 319, 98, 14, 32, { leading: 1.0 }),
  text(['Every story comes from a record that you can look up. Where a record gives only one side, or was written down long afterwards, we say so. The English is ours, except on pages 12 and 14, and “I am going” on page 3.'], 117, 320.5, 205, 24, 1, { size: 14, leading: 1.3, gap: 0, indent: false }),
  ...LIST,
  text(['Pictures'], 224, YP, 98, 7, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }),
  text(['3: Gaylord Music Library, Washington University in St. Louis; Carlos Domínguez-Rodríguez, 2018, CC BY 4.0. 12: Library of Congress. 13: Ramón Casas, in Justo Sierra’s Juárez, 1905. The drawings are ours.'], 224, YP + 6, 98, 465 - YP - 6, 1, { size: S, leading: LD, gap: .3, indent: false, hyphens: false }),
];
