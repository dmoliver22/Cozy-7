// Issue 004 · page 3 · STRANGE BUT TRUE: seven true stories and three that are not.
// Sources: Calderón de la Barca, Life in Mexico (1843), letters 5, 47 (and its footnote quoting a Havana paper of Sept 1842) and 50;
// Susan Hale, Mexico (1891) on the Pastry War and Cholula; W. H. Prescott, Conquest of Mexico (1843) vol. 2 on Montaño;
// E. B. Tylor, Anahuac (1861) on the sulphur windlass; Bernal Díaz (Lockhart tr. 1844) chs. LVIII–LIX on the ships.
// Checks for the rest: research_notes/verify-p3-setA.md and verify-p3-setB.md.
// Layout: the 1847 cartoon and the lead short across the top; three columns of shorts below, with two photographs and the myths box.

const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W3 = 154;

const santaAnna = `Antonio López de Santa Anna lost his leg because of a pastry cook. Not directly. In 1838 France sent a fleet to Veracruz to collect damages it said Mexico owed French citizens for property wrecked in years of revolution. Among the claims was one for sixty thousand dollars from a French cook whose pastries had been stolen by revolutionaries, and Mexicans named the whole quarrel la reclamación de los pasteles, the claim for pastries. History calls it the Pastry War. On 5 December, as the French took the port, the general rode out, drove them back to their ships and was wounded in the leg, which had to be cut off below the knee. Mexico paid in the end.
He never let anyone forget the leg. Frances Calderón de la Barca, the Scottish-born wife of Spain’s first ambassador to independent Mexico, met him a year later and noticed that he spoke of it often, with a look of bitterness whenever the French came up. In November 1841, back in power, he sent his best artificial leg, the one with the handsome boot, to a shoemaker in Mexico City for alterations. Calderón was in the shop when the general’s messenger came with his complaints, and heard the Spanish shoemaker mutter as the man left: “He shall either wear it as it is, or review the troops next Sunday without his leg!”
On 27 September 1842 the real leg was buried “with pomp and solemnity” in the cemetery of Santa Paula, in a monument built for it, after a funeral speech. Two years later Santa Anna fell from power, and a crowd dug it up and dragged it through the streets.
He came back, of course. In April 1847, routed by the American army at Cerro Gordo, he got away, but soldiers from Illinois captured his carriage and, in it, a spare cork leg, and took the leg home with them. It is in the Illinois State Military Museum in Springfield.`;

const montano = `In 1520 or 1521, as Cortés prepared to besiege the Aztec capital, his army had saltpetre for gunpowder but no sulphur. There was sulphur in the crater of Popocatépetl, the smoking mountain, more than 5,000 metres up. Cortés sent five men under Francisco Montaño. At the rim they drew lots for who would go down, and the lot fell on Montaño himself. His companions lowered him into the crater in a basket, four hundred feet by the historian William Prescott’s account, again and again until he had scraped up enough. Cortés reported the feat to the emperor, adding, Prescott says, that on the whole it would be less trouble to send for powder from Spain.
It sounds like a tall tale, and the great naturalist Alexander von Humboldt doubted it. But when the English anthropologist Edward Tylor climbed the volcano in 1856 he found the remains of a windlass and “a rope of hide, descending into the bottom of the crater”. Local workers had been lowered in baskets to cut out sulphur for years, and some had been caught down there by sudden snowstorms and “buried in the snow”.`;

const cholula = `Ask where the biggest pyramid on earth is and most people say Egypt. By volume it is usually reckoned to be at Cholula, near Puebla, and you could drive past it without noticing. Its Nahuatl name, Tlachihualtepetl, means “the hill made by hand”. It was raised in stages from about the second century BC; its last enlargement, around AD 550 to 650, was never finished, and by about 800 it had been abandoned. It is only about 65 metres high, but each side of its base runs to 400 metres or more. Grass and trees covered it so completely that it looks like a natural hill, and on top stands a Spanish church, Nuestra Señora de los Remedios, begun in 1594. In 1891 the American writer Susan Hale noted that “examination proves the whole mound to be built by men”. Since 1931 archaeologists have dug about eight kilometres of tunnels through it.`;
const catrina = `The skeleton lady in the enormous hat, the Catrina, is on every Day of the Dead poster now, but she began as a joke at somebody else’s expense. The engraver José Guadalupe Posada made her about 1912, as a small zinc etching for the cheap broadsheets of the Mexico City printer Antonio Vanegas Arroyo, which sold calaveras, comic verses imagining the living as skeletons. Posada’s lady is just a skull in a fashionable plumed hat, and the verses printed with her mocked the garbanceras, poor women who put on European airs: under the powder and the feathers, everyone is bones. Posada died in January 1913 and was buried in a pauper’s grave.
The lady grew up later. In 1947 Diego Rivera painted her full length, in a long dress, standing between Posada himself and the painter as a boy, in his great mural of a Sunday afternoon in the Alameda park. That is the Catrina the world now knows.`;
const dollar = `For three centuries the big silver coin of eight reales, the peso, the “piece of eight”, the Spanish dollar, was money the whole world took. The mint in Mexico City, the first in the Americas, was founded by a royal decree of 1535 and struck its first coins the next year. When the United States set up its own money in 1792, Congress made the new dollar “of the value of a Spanish milled dollar as the same is now current”, and from 1793 the Spanish dollar itself was legal money in the United States. It stayed so until 1857.
Even the sign is probably Spanish-American. Merchants wrote pesos as “ps”, and as clerks wrote faster the s crept over the p until only an S with a stroke through it was left. The historian of mathematics Florian Cajori, who traced it through old account books and letters, concluded that this is where the $ comes from. The story that it began as a U laid over an S has no evidence behind it.`;
const axolotl = `In the 1860s a shipment of thirty-four live axolotls left Mexico for Paris, and six of them, five males and a female, went to the zoologist Auguste Duméril at the Muséum national d’Histoire naturelle. Everybody knew what an axolotl was: a plump, feathery-gilled creature of the lakes around Mexico City that spent its whole life in the water. Duméril’s six bred, and in 1865 he reported something nobody expected. Some of the young had lost their gills and fins and turned into land salamanders of quite a different look.
The axolotl, it turned out, is a salamander that normally never grows up: it keeps the gills of a larva all its life, and breeds in them. Between 1865 and 1870 twenty-nine transformed animals were obtained; they did not breed. Laboratories round the world keep axolotls now, but in the wild they survive only around Xochimilco and Chalco. Surveys there counted about 6,000 to the square kilometre in 1998, and about 36 in 2014.`;

const poinsettia = `In Uruapan in 1841, Frances Calderón de la Barca noticed “some very brilliant large scarlet flowers” beside the church, which people there called flor del pastor, the shepherd’s flower, and in other places flor de noche buena, the flower of Christmas Eve. In Nahuatl it is cuetlaxóchitl. The English-speaking world calls it the poinsettia, in honour of Joel Roberts Poinsett, the first United States minister to Mexico, in the 1820s. The first plants reached Philadelphia in 1828 and were shown at the first exhibition of the Pennsylvania Horticultural Society in June 1829.
The red “petals” are not petals at all but bracts, leaves that turn colour; the real flowers are the small yellow-green buttons in the middle. In the United States, 12 December, the day Poinsett died in 1851, is Poinsettia Day.`;

const myths = `Cortés burned his ships. He didn’t. Bernal Díaz, who was there in 1519, says they were stripped of anchors, sails and ropes and run aground, so that no one could sail back to Cuba; he suspected Cortés of letting the soldiers propose it, so that if anyone asked who would pay for the ships, the blame would fall on them.
Cinco de Mayo is Mexico’s independence day. It isn’t. The fifth of May remembers the Battle of Puebla in 1862, when a Mexican army beat an invading French one. Independence is celebrated on the night of 15 September and on the 16th, the day in 1810 when the priest Miguel Hidalgo called on his parishioners to rise.
The anthem’s poet was locked in a room until he finished. Perhaps. Francisco González Bocanegra won the competition for the words, Jaime Nunó wrote the music, and it was first sung on 15 September 1854. The locked room is a family story; no document has been found.`;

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
    { add: { type: 'headline', x: X[3], y: 47, w: W3, h: 13, size: 30, leading: 0.98, text: 'The general who buried his leg' } },
    { add: { type: 'body', x: X[3], y: 62, w: W3, h: 100, columns: 2, size: 9.5, dropcap: true, text: santaAnna } },
    { add: { type: 'rule', x: 10, y: 166, w: 312, h: 1, thickness: 0.6 } },

    // column A: Montaño (with the crater) and the axolotl
    ...short(X[0], 171, W2, 'POPOCATÉPETL', '1520s', 'Lowered into a volcano for gunpowder', 16, montano, 92),
    { add: { type: 'image', x: X[0], y: 292, w: W2, h: 56, img: 'p03-crater',
      caption: 'Inside the crater of Popocatépetl, about 1880–97.',
      credit: 'PHOTOGRAPH: W. H. JACKSON · LIBRARY OF CONGRESS' } },
    ...short(X[0], 352, W2, 'MEXICO CITY TO PARIS', '1860s', 'The salamander that grew up in Paris', 16, axolotl, 88),

    // column B: Cholula (with the photograph) and the poinsettia
    { add: { type: 'image', x: X[2], y: 171, w: W2, h: 51, img: 'p03-cholula',
      caption: 'The pyramid of Cholula, with its church on top, about 1880–97.',
      credit: 'PHOTOGRAPH: W. H. JACKSON · LIBRARY OF CONGRESS' } },
    ...short(X[2], 226, W2, 'CHOLULA, PUEBLA', 'FROM ABOUT 200 BC', 'The biggest pyramid on earth looks like a hill', 16, cholula, 72),
    { add: { type: 'image', x: X[2], y: 327, w: W2, h: 38.7, img: 'p03-cholula-giza', fit: 'contain',
      caption: 'Drawn to one scale: the hill at Cholula is half as high as the Great Pyramid of Giza, but nearly twice as wide.',
      credit: 'DRAWING: THE WORLD POST' } },
    ...short(X[2], 369, W2, 'URUAPAN, MICHOACÁN', '1841', 'The Christmas flower named after a diplomat', 16, poinsettia, 71),

    // column C: the Catrina, the dollar sign, the myths box
    ...short(X[4], 171, W2, 'MEXICO CITY', '1912–1947', 'The Day of the Dead’s grand lady began as a joke', 16, catrina, 74),
    ...short(X[4], 274, W2, 'MEXICO CITY', '1535–1857', 'The $ began life as a peso sign', 9, dollar, 74),
    { add: { type: 'box', x: X[4], y: 371, w: W2, h: 94, border: 0.3, borderColor: 'ink', fill: '#f3eee2' } },
    { add: { type: 'kicker', x: X[4] + 3, y: 374, w: W2 - 6, h: 7, color: 'ink', size: 8.5, text: 'THREE STORIES THAT ARE NOT TRUE' } },
    { add: { type: 'body', x: X[4] + 3, y: 382, w: W2 - 6, h: 80, columns: 1, size: 9.5, dropcap: false, text: myths } },

    // column rules
    { add: { type: 'rule', x: X[2] - 2.5, y: 171, w: 1, h: 294, orientation: 'v', thickness: 0.3 } },
    { add: { type: 'rule', x: X[4] - 2.5, y: 171, w: 1, h: 294, orientation: 'v', thickness: 0.3 } }
  ]
};
