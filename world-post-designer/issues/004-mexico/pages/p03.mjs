// Issue 004 · page 3 · STRANGE BUT TRUE: seven true stories and three that are not.
// Sources: Calderón de la Barca, Life in Mexico (1843), letters 5, 47 (and its footnote quoting a Havana paper of Sept 1842) and 50;
// Susan Hale, Mexico (1891) on the Pastry War and Cholula; W. H. Prescott, Conquest of Mexico (1843) vol. 2 on Montaño;
// E. B. Tylor, Anahuac (1861) on the sulphur windlass; Bernal Díaz (Lockhart tr. 1844) chs. LVIII–LIX on the ships.
// Checks for the rest: research_notes/verify-p3-setA.md and verify-p3-setB.md.
// Layout: the 1847 cartoon and the lead short across the top; three columns of shorts below, with two photographs and the myths box.

const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W3 = 154;

const santaAnna = `Antonio López de Santa Anna lost his leg because of a pastry cook. Not directly. In 1838 France sent a fleet to Veracruz to collect damages it said Mexico owed French citizens for property wrecked in years of revolution. Among the claims was one for sixty thousand dollars from a French cook whose pastries had been carried off by rioting soldiers, and Mexicans named the whole quarrel la reclamación de los pasteles, the claim for pastries. History calls it the Pastry War. On 5 December, as the French took the port, the general rode out, drove them back to their ships and was wounded in the leg, which had to be cut off below the knee. In the end Mexico paid, and the French fleet sailed away.
He never let anyone forget the leg. Frances Calderón de la Barca, the Scottish-born wife of Spain’s first ambassador to independent Mexico, met him a year later and noticed that he spoke of it often, with a look of bitterness whenever the French came up. In November 1841, back in power, he sent his best artificial leg, the one with the handsome boot, to a shoemaker in Mexico City for alterations. Calderón was in the shop when the general’s messenger came with his complaints, and heard the Spanish shoemaker mutter as the man left: “He shall either wear it as it is, or review the troops next Sunday without his leg!”
On 27 September 1842 the real leg was buried “with pomp and solemnity” in the cemetery of Santa Paula, in a monument built for it, after a funeral speech. Two years later Santa Anna fell from power, and a crowd dug it up.
He came back, of course. In April 1847, routed by the American army at Cerro Gordo, he got away, but soldiers from Illinois captured his carriage, his lunch and a spare cork leg, and took the leg home with them. It is in the Illinois State Military Museum in Springfield.`;

const montano = `In 1520 or 1521, as Cortés prepared to besiege the Aztec capital, his army had saltpetre for gunpowder but no sulphur. There was sulphur in the crater of Popocatépetl, the smoking mountain, more than 5,000 metres up. Cortés sent five men under Francisco Montaño. At the rim they drew lots for who would go down, and the lot fell on Montaño himself. His companions lowered him into the crater in a basket, four hundred feet by the historian William Prescott’s account, again and again until he had scraped up enough. Cortés reported the feat to the emperor, adding, Prescott says, that on the whole it would be less trouble to send for powder from Spain.
It sounds like a tall tale, and the great naturalist Alexander von Humboldt doubted it. But when the English anthropologist Edward Tylor climbed the volcano in 1856 he found the remains of a windlass and “a rope of hide, descending into the bottom of the crater”. Local workers had been lowered in baskets to cut out sulphur for years, and some had been caught down there by sudden snowstorms and “buried in the snow”.`;

const cholula = `TODO`;
const catrina = `TODO`;
const dollar = `TODO`;
const axolotl = `TODO`;

const poinsettia = `In Uruapan, in Michoacán, in 1841, Frances Calderón de la Barca noticed “some very brilliant large scarlet flowers” outside the church, which people there called flor del pastor, the shepherd’s flower, and in other places flor de noche buena, the flower of Christmas Eve. TODO`;

const myths = `TODO`;

const short = (x, y, w, place, date, head, hh, text, bodyH, cols = 2) => [
  { add: { type: 'dateline', x, y, w, h: 7, place, date } },
  { add: { type: 'headline', x, y: y + 8, w, h: hh, size: 19, leading: 1.02, text: head } },
  { add: { type: 'body', x, y: y + 9 + hh, w, h: bodyH, columns: cols, size: 9.5, dropcap: false, text } }
];

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'STRANGE BUT TRUE', sub: 'Seven true stories that sound made up, and three famous ones that are not true' } },

    // top band: the cartoon and the lead short
    { add: { type: 'image', x: 10, y: 38, w: W3, h: 124, img: 'p03-santaanna',
      caption: '“Santa Anna declining a hasty plate of soup at Cerro Gordo”: an American cartoon of 1847. The general gallops off, leaving his carriage, his dinner, his money and his fighting cock; a soldier by the carriage cries, “By the holy Moses if here isn’t Santa Anna’s cork leg!”',
      credit: 'LITHOGRAPH: EDWARD WILLIAMS CLAY, 1847 · LIBRARY OF CONGRESS · PUBLIC DOMAIN' } },
    { add: { type: 'dateline', x: X[3], y: 38, w: W3, h: 7, place: 'VERACRUZ, MEXICO CITY AND CERRO GORDO', date: '1838–1847' } },
    { add: { type: 'headline', x: X[3], y: 47, w: W3, h: 24, size: 30, leading: 0.98, text: 'The general who gave his leg a funeral' } },
    { add: { type: 'body', x: X[3], y: 73, w: W3, h: 89, columns: 2, size: 9.5, dropcap: true, text: santaAnna } },
    { add: { type: 'rule', x: 10, y: 166, w: 312, h: 1, thickness: 0.6 } },

    // column A: Montaño (with the crater) and the axolotl
    ...short(X[0], 171, W2, 'POPOCATÉPETL', '1520s', 'Lowered into a volcano for gunpowder', 16, montano, 70),
    { add: { type: 'image', x: X[0], y: 268, w: W2, h: 68, img: 'p03-crater',
      caption: 'Inside the crater of Popocatépetl, photographed by William Henry Jackson between 1880 and 1897.',
      credit: 'PHOTOGRAPH: W. H. JACKSON, DETROIT PUBLISHING CO. · LIBRARY OF CONGRESS' } },
    ...short(X[0], 340, W2, 'PARIS', '1860s', 'TODO axolotl', 16, axolotl, 99),

    // column B: Cholula (with the photograph) and the poinsettia
    { add: { type: 'image', x: X[2], y: 171, w: W2, h: 54, img: 'p03-cholula',
      caption: 'The great pyramid of Cholula, with its church on top, seen across fields of agave between 1880 and 1897.',
      credit: 'PHOTOGRAPH: W. H. JACKSON, DETROIT PUBLISHING CO. · LIBRARY OF CONGRESS' } },
    ...short(X[2], 229, W2, 'CHOLULA, PUEBLA', '', 'The biggest pyramid on earth looks like a hill', 16, cholula, 100),
    ...short(X[2], 357, W2, 'URUAPAN, MICHOACÁN', '1841', 'The Christmas flower named after a diplomat', 16, poinsettia, 82),

    // column C: the Catrina, the dollar sign, the myths box
    ...short(X[4], 171, W2, 'MEXICO CITY', '1910s–1947', 'TODO catrina', 16, catrina, 82),
    ...short(X[4], 280, W2, 'MEXICO CITY MINT', '1536', 'TODO dollar', 16, dollar, 82),
    { add: { type: 'box', x: X[4], y: 388, w: W2, h: 77, border: 0.3, borderColor: 'ink', fill: '#f3eee2' } },
    { add: { type: 'kicker', x: X[4] + 3, y: 391, w: W2 - 6, h: 7, color: 'ink', size: 8.5, text: 'THREE STORIES THAT ARE NOT TRUE' } },
    { add: { type: 'body', x: X[4] + 3, y: 399, w: W2 - 6, h: 63, columns: 1, size: 9, dropcap: false, text: myths } },

    // column rules
    { add: { type: 'rule', x: X[2] - 2.5, y: 171, w: 1, h: 294, orientation: 'v', thickness: 0.3 } },
    { add: { type: 'rule', x: X[4] - 2.5, y: 171, w: 1, h: 294, orientation: 'v', thickness: 0.3 } }
  ]
};
