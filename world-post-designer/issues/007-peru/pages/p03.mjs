// Issue 007 · page 3 · STRANGE BUT TRUE, hung on a khipu: a main cord across the page (drawings/p03_cords.py) and nine pendant cords,
// each ending beside its story in a knot that gives the number (Locke 1912: one single knot is 1; a long knot of n turns is n).
// ROWS below must match ROWS in drawings/p03_cords.py.
// Sources (research_notes/regulars-strange-table-prices-games.md part A; verify-V4 Q4, Q5; K-picture-followups "Page 3 checks"):
// 1 Prescott 1847 bk IV ch. 5 (PD); Andina 11 Oct 2008 and 13 Dec 2016 (read). 2 Garcilaso tr. Markham 1871 bk VI chs XXX–XXXI.
// 3 Skeat 1910; Haggis 1941 (Bado 1663; the Italian "Cinchon"); Linnaeus 1742. 4 Darwin, Journal, Callao July 1835.
// 5 Manuel A. Fuentes, Lima, or Sketches of the Capital of Peru (1866) pp. 98–101 (only the quoted lines). 6 Skeat 1910.
// 7 Garcilaso bk VI ch. VI; FAO c. 2009 ("Chakus"). 8 Coker, Proc. USNM 56 (1919) p. 475; George W. Peck 1854 pp. 206–215.
// 9 Andina 11 April 2019 (read): Marcos Zapata's Last Supper, roast cuy, papayas and rocotos.

const T = {
  pizarroA: `Francisco Pizarro, the Spaniard who conquered Peru, was murdered in his house in Lima on 26 June 1541. Wounded in the throat, wrote the historian William Prescott in 1847, he traced a cross on the bloody floor and “bent down his head to kiss it, when a stroke, more friendly than the rest, put an end to his existence.”`,
  pizarroB: `He was buried at night, in a hurry, and moved more than once. For many years Lima Cathedral showed visitors a body in a glass case as his. Then in 1977, during repairs to a crypt, workers found the bones of a woman, two children and a man. The man, Peru’s state news agency reports, was later proved to be Pizarro, and his wounds bear out the accounts of how he died.`,
  rimac: `According to the Inca historian Garcilaso de la Vega, writing in 1609, Lima is the river Rimac’s name, said the Spanish way. Rimac, he wrote, “signifies ‘He who speaks’”. The valley had an idol “in the shape of a man, which spoke and gave answers to questions, like the oracle of the Delphic Apollo”.
The great god Pachacamac would talk only to kings and lords, so he ordered Rimac, “who was his slave, to speak to the common people, and to answer all their inquiries”. And so the name stuck: “as he was obliged to answer all, he had to talk a great deal.”
Cusco, Garcilaso adds, had a great ward called Rimac-pampa, “the square that speaks”, where the laws were proclaimed.`,
  countess: `For three hundred years the story went that the Countess of Chinchón, wife of the Spanish viceroy, lay dying of fever in Lima in 1638 until she was given a powder of Peruvian bark, and got better. In 1742 the Swedish botanist Linnaeus named the bark tree Cinchona in her honour.
The bark was real: it gives quinine, the old medicine against malaria. But a history published in 1941 showed that the cure of the countess was a fable, first told in a book of 1663, a quarter of a century later. That book spelt her title the Italian way, “Cinchon”, and Linnaeus copied it. So the name, the word historian Walter Skeat noted in 1910, “should have been Chinchona.”`,
  dew: `Charles Darwin reached Lima in July 1835, with the Beagle, and was told that it never rains there. “Yet this can hardly be considered correct,” he wrote, “for during almost every day of our visit there was a thick drizzling mist, which was sufficient to make the streets muddy and one’s clothes damp: this the people are pleased to call Peruvian dew.”
In sixteen days a “dull heavy bank of clouds” let him see the mountains once. All the same, he admitted, “much rain does not fall”: the houses had flat roofs “made of hardened mud”, and shiploads of wheat sat piled on the quay “for weeks together without any shelter”.`,
  tapadaA: `In old Lima, fashionable women went out in the saya, a tight plaited skirt, and the manto, a hood “drawn up to cover the head” until only one eye showed. “The manto so disguised the wearer that even intimate friends could not recognize each other,” wrote Manuel A. Fuentes in 1866.`,
  tapadaB: `A man who spoke to one “must have no little self-confidence to endure the sly repartees and biting sarcasms” that came back. On bullfight days the promenade filled with hundreds of these tapadas, and many a dandy “has been obliged to abandon the field ashamed”.
It could go wrong for him in other ways. “An elegant figure, a white and well-turned arm, a tiny little foot, the corner of an expressive black eye” might belong, Fuentes warned, “to a toothless old hag whose other eye was wanting.”`,
  jerky: `Beef jerky is a word from Quechua, the language of the Incas. Dried meat was ch’arki, the Spanish wrote charqui, and English made it “jerkin beef”, then jerky.
Quechua gave English a whole shelf of words: condor (cuntur), puma, llama, pampa, coca and guano (huanu, dung). Garcilaso grumbled that the Spaniards said “bamba” for pampa. Alpaca is the Quechua paco with the Arabic al-, “the”, stuck on the front in Spain. But potato is not one of them. It came from batata, a Caribbean word for the sweet potato. The Quechua word is papa, and Peruvians still say it.`,
  vicunaA: `The wool of the wild vicuña, the finest of all, “was all reserved for the Ynca”, wrote Garcilaso. “No one else was allowed to wear it on pain of death.”`,
  vicunaB: `Hunting was banned, “for the Ynca said that he wanted the game for the people, and not the people for the game”. Instead, every three years in each district, he “ordered out 20,000 or 30,000 Indians” to make “a great circle of twenty or thirty leagues in circumference” and drive the animals in. The hunt was called chacu. “All the game was taken by hand”; the vicuñas were sheared, counted on knotted cords, and “let go”. Three years was how long the fleece took to grow back. Andean villages still hold chacus, to shear the wild vicuñas and set them free. Around 2009 the United Nations’ food agency reported 140,000 vicuñas in Peru, and their fibre fetched the highest price of any fine animal fibre.`,
  guano: `In the middle of the 1800s Peru grew rich on bird droppings. On small islands off the coast, ages of seabird guano had piled up into hills, and farmers abroad wanted it to feed their fields. “Between 1850 and 1872 nearly 11,000,000 tons of guano are said to have been exported” from the Chincha Islands alone, wrote the American scientist Robert Coker in 1919, though all the islands put together were no bigger “than a small-sized farm”.
It was dug by hand. The American George Peck, there in 1853, found Chinese labourers, brought “by English ships from the free ports of China”, and wrote that each one, “strong and weak alike”, had to dig and wheel “five tons of guano per day”.`,
  cuy: `The most famous painting in Cusco Cathedral, says Peru’s state news agency, is a Last Supper by the Cusco painter Marcos Zapata. Christ and his apostles sit at the table as they do in churches everywhere. But the dish in the middle is a roast cuy, a guinea pig, on a platter, with papayas and rocotos, the hot peppers of the Andes, beside it. Zapata painted the supper he knew.`,
  key: `Each story on this page hangs from the cord at the top by its own string, and its number is tied in red. A single knot is one. A long knot, wound round as many times as the number, is two to nine. That is how the Incas tied the ones on their khipus, as Leland Locke showed in 1912.`
};

const KEY_Y = 406.5;
const COLX = [10, 115.33, 220.67];
const ROWS = [[47, 193, 298], [47, 143, 312], [47, 208, 383]];   // must match drawings/p03_cords.py
const TX = 9.5, TW = 101.33 - TX;   // text sits right of the cords
const SIZE = 9.8, LEAD = 1.4, HH = 15;

const L = [];
const item = (c, r, kick, head, hsize = 19, hh = HH) => {
  const x = COLX[c] + TX, y = ROWS[c][r];
  if (r > 0) L.push({ add: { type: 'rule', x, y: y - 4, w: TW, h: 1, thickness: 0.2, color: 'ink' } });
  L.push({ add: { type: 'kicker', x, y, w: TW, h: 6, color: 'red', text: kick } });
  L.push({ add: { type: 'headline', x, y: y + 6.5, w: TW, h: hh, size: hsize, leading: 1.0, text: head } });
  return { x, y: y + 6.5 + hh + 1.5 };
};
const MEASURE = typeof process !== 'undefined' && process.env.P3MEASURE;   // measuring pass: every body 200 mm tall
const body = (x, y, w, h, text, columns = 2, extra = {}) =>
  L.push({ add: { type: 'body', x, y, w, h: MEASURE && h !== 73 && h !== 76 && h !== 54 ? 200 : h, columns, size: SIZE, leading: LEAD, dropcap: false, ...extra, text } });
const end = (c, r) => (r < 2 ? ROWS[c][r + 1] - 6 : 465);
const pic = (x, y, w, h, img, caption, credit) => L.push({ add: { type: 'image', x, y, w, h, img, fit: 'cover', caption, credit } });

// the cords
L.push({ add: { type: 'image', x: 10, y: 38, w: 312, h: 7, img: 'p03-cord-top', fit: 'fill', showCaption: false, caption: 'The main cord.', credit: 'DRAWING: THE WORLD POST' } });
COLX.forEach((x, c) => L.push({ add: { type: 'image', x, y: 45, w: 8, h: 420, img: `p03-cord-${c + 1}`, fit: 'fill', showCaption: false, caption: 'Pendant cords.', credit: 'DRAWING: THE WORLD POST' } }));

// column 1
{ const p = item(0, 0, '1 · LIMA, 1541 AND 1977', 'The conqueror in the glass case was someone else');
  pic(p.x, p.y, 46, 73, 'p03-pizarro', 'Pizarro, engraved for Prescott’s history from a painting in the viceroys’ palace in Lima.', 'ENGRAVING: COOK · 1847 · PUBLIC DOMAIN');
  body(p.x + 49, p.y, TW - 49, 73, T.pizarroA, 1, { justify: false });
  body(p.x, p.y + 75, TW, end(0, 0) - (p.y + 75), T.pizarroB); }
{ const p = item(0, 1, '2 · THE VALLEY OF THE RIMAC', 'Lima is named after an idol that would not stop talking');
  body(p.x, p.y, TW, end(0, 1) - p.y, T.rimac); }
{ const p = item(0, 2, '3 · LIMA, 1638, OR NOT', 'The cure that never was, and a tree spelt wrong');
  pic(p.x, p.y, TW, 68, 'p03-bark', 'Gathering and drying cinchona bark in a Peruvian forest, about 1867.', 'WOOD ENGRAVING: C. LAPLANTE AFTER FAGUET · WELLCOME COLLECTION · PUBLIC DOMAIN');
  body(p.x, p.y + 70, TW, end(0, 2) - (p.y + 70), T.countess); }

// column 2
{ const p = item(1, 0, '4 · LIMA, JULY 1835', 'It never rains in Lima. It just drips');
  body(p.x, p.y, TW, end(1, 0) - p.y, T.dew); }
{ const p = item(1, 1, '5 · LIMA, BEFORE 1866', 'The ladies who showed the town one eye');
  pic(p.x, p.y, 48, 76, 'p03-tapada', '“Veiled lady going to Mass”, from Fuentes’s book of 1866.', 'ENGRAVING · 1866 · PUBLIC DOMAIN');
  body(p.x + 51, p.y, TW - 51, 76, T.tapadaA, 1, { justify: false });
  body(p.x, p.y + 78, TW, end(1, 1) - (p.y + 78), T.tapadaB); }
{ const p = item(1, 2, '6 · IN YOUR LUNCHBOX', 'You have been speaking Quechua without knowing it');
  body(p.x, p.y, TW, KEY_Y - 6 - p.y, T.jerky); }
L.push({ add: { type: 'box', x: COLX[1] + TX, y: KEY_Y, w: TW, h: 465 - KEY_Y, border: 0.4, borderColor: 'ink', fill: '#f3eee2' } });
L.push({ add: { type: 'kicker', x: COLX[1] + TX + 3, y: KEY_Y + 2.5, w: TW - 6, h: 6, color: 'red', text: 'HOW TO READ THIS PAGE' } });
L.push({ add: { type: 'image', x: COLX[1] + TX + 3.9, y: KEY_Y + 10, w: 84, h: 17, img: 'p03-knotkey', fit: 'fill', showCaption: false, caption: 'Knots for one to nine.', credit: 'DRAWING: THE WORLD POST' } });
L.push({ add: { type: 'body', x: COLX[1] + TX + 3, y: KEY_Y + 29, w: TW - 6, h: 465 - KEY_Y - 30, columns: 2, size: 9, leading: 1.34, dropcap: false, justify: false, text: T.key } });

// column 3
{ const p = item(2, 0, '7 · THE INCA’S WOOL', 'Death for wearing the wrong wool');
  pic(p.x, p.y, 46, 54, 'p03-vicuna', 'A vicuña, as an English engraver imagined it, with a dog’s hooked claws. Real vicuñas walk on soft padded toes.', 'ETCHING: P. MAZELL, LATE 1700s · WELLCOME COLLECTION · PUBLIC DOMAIN');
  body(p.x + 49, p.y, TW - 49, 54, T.vicunaA, 1, { justify: false });
  body(p.x, p.y + 56, TW, end(2, 0) - (p.y + 56), T.vicunaB); }
{ const p = item(2, 1, '8 · THE CHINCHA ISLANDS, 1850–1872', 'A country that ran on bird droppings');
  pic(p.x, p.y, TW, 68, 'p03-guano', 'Digging guano on the Chincha Islands in the 1860s or 70s. The men at the foot of the cliff give the scale.', 'PHOTOGRAPH: JOSÉ NEGRETTI · THE METROPOLITAN MUSEUM OF ART · CC0');
  body(p.x, p.y + 70, TW, end(2, 1) - (p.y + 70), T.guano); }
{ const p = item(2, 2, '9 · CUSCO CATHEDRAL', 'The Last Supper, with guinea pig', 27, 20);
  body(p.x, p.y, TW, 465 - p.y, T.cuy); }

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'STRANGE BUT TRUE', sub: 'Nine true things about Peru, hung on a cord the Inca way' } },
    ...L
  ]
};
