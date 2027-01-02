import { fol, flood, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Next month: notes in research_notes/new-look/P-peru-teaser.md; the passages below read by us in the machine text of the books.
// Santiago de Cardenas: his own words in R. Palma, Tradiciones peruanas, Barcelona 1894, pp. 117-120 ("o vuelas o te matamos a pedradas"); Cosme Bueno, the 20 varas, in Odriozola, Documentos literarios del Peru III, Lima 1872. A vara is about 0.836 m: 16.7 m.
// The nun: Relacion del pleyto, Arequipa 1832, p. 4 ("medio quemado"; "con toda la pompa y aparato"). The general's wife: Clorinda Matto de Turner ("con la mayor sangre fria").
// The rebuilt Issue 007 must carry all three. Not to say here: that the nun was alive; who the priest was; that Cardenas flew, jumped or built the wings; that a stone was thrown.
const HK = [
  ['1, 2', 'L’Unità, the Communist daily, 1989 and 1990; A. Barbieri and V. Mete in the journal Modern Italy, 2021; Cesare Casella in Il Giorno, 2020.'],
  ['3', 'Spallanzani, in the English of 1784. The raid: Captain W. H. Smyth, 1828. The girl: the Encyclopaedia of Islam, and the decree of 1846. The vote: Il Post, 2016. The glacier: S. W. King, 1858. The bell: Landucci’s diary. The cyclist: Il Foglio and Il Giorno; the well is a story that people tell.'],
  ['4', 'La Stampa, 1927, whose reporter was there; Il Piccolo of Trieste, 1927 to 1933; Mundo Argentino, 1934; Epoca and Correio da Manhã, 1960; Stampa Sera, 1978; l’Unità, 2009; Il Post, 2026.'],
  ['5', 'The tale as printed in Florence in 1820; the historian Katalin Prajda, 2016.'],
  ['6', 'The record of the trial, printed in Milan in 1839; Manzoni’s book about it, 1840.'],
  ['7', 'Petrarch’s letter, from the Latin; Foresti’s book of famous women, 1497.'],
  ['8, 9', 'Giovanni Papanti, 1875, compared with the printed page. The king: Boccaccio, Decameron I, 9. The towns and their languages: Treccani; the Friulian language agency; a study from Perpignan on Calimera; S. W. King, 1858.'],
  ['10', 'Two illustrated weeklies and a Rome daily of 1902; the women’s association, 1909; Ersilia Bronzini Majno and Robert Michels, who wrote about the strike at the time. They do not agree on the numbers.'],
  ['11', 'Il Post, 2019; the diary archive at Pieve Santo Stefano; l’Unità, 1986 and 2013; Martyn Lyons, 2013; Natalia Cangi, 2015.'],
  ['12', 'The words on the paintings, and the Wellcome’s records; Henry Alford, 1865.'],
  ['13', 'Primorski dnevnik, the Slovene daily of Trieste, quoting its own report of 1950; the border towns’ joint site, euro-go.eu; the girl who moved house: Alessandro Cattunar in Storicamente, 2009.'],
  ['14', 'The notebook, shortened, as printed by F. M. Clapp in 1916; Vasari; Scappi, 1570; on the omelette’s name, Finestre sull’Arte. The feasts of June: Treccani and Il Post. The daylight: our own sum.'],
  ['15', 'Straparola, in the English of W. G. Waters, 1894. The board and the finger puzzle are ours.'],
  ['16', 'Ricardo Palma, 1894, who quotes Cárdenas; Cosme Bueno; a pamphlet printed in Arequipa in 1832; Clorinda Matto de Turner’s life of Zubiaga.'],
];
const S = 13, LD = 1.28, L = S * .3528 * LD, W = 98, IN = 12, Y0 = 309, YB = 464.5, n = t => lines(t, W - IN + .8, S);
const list = () => { const o = []; let c = 0, y = Y0; const X = () => 10 + c * 107; for (const [p, t] of HK) { const h = n(t) * L; if (y + h > YB) { c++; y = Y0; } o.push(text([p], X(), y, IN, L + 2, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }), text([t], X() + IN, y, W - IN, h + .6, 1, { size: S, leading: LD, gap: 0, indent: false, hyphens: false })); y += h + 1.5; } console.log('p16 list ends', c, y.toFixed(1)); return o; };
const LIST = list(); let YP = Y0; for (const [, b] of LIST) if (b.x > 220) YP = Math.max(YP, b.y + b.h + 1.2);
const T = { size: 15, leading: 1.31, gap: 0, color: WHITE, indent: false, hyphens: false };
export default [
  fol('What comes next, and how we know'),
  flood(10, 18, 312, 262, INK),
  flood(10, 18, 312, 17, RED), set(['Next month: Peru'], 18, 20, 296, 14.5, 33, { color: CREAM, align: 'center' }),
  pic('n16-wings', 10, 66, 312, 122),
  set(['“Fly,” they told him,', '“or we kill you with stones.”'], 18, 38, 296, 50, 56, { color: WHITE, leading: 1.06, align: 'center' }),
  text(['Lima, 1761. Somebody has put it about that at four in the afternoon Santiago de Cárdenas will fly from the hill to the main square. All Lima is up on its roofs. He had promised it to nobody.'], 118, 190, 97, 42, 1, T),
  note('A professor did the sum for the viceroy: a man would need wings of twenty varas, almost seventeen metres. This is the man, and these are the wings, to one scale.', 118, 228, 97, 24, { size: 11.4, color: CREAM }),
  set(['Who was', 'in the nun’s', 'grave?'], 18, 189.5, 92, 44, 36, { color: WHITE, leading: 1.08 }),
  text(['Arequipa, 1831. In the bed of Dominga Gutiérrez, a young Carmelite, they have found a body, half burned. They bury it with the full honours of a nun.'], 18, 234, 90, 31, 1, { ...T, size: 14.2 }),
  set(['They searched the house', 'for the general’s wife.', 'Someone in a priest’s', 'hat watched.'], 224, 191, 92, 46, 24.6, { color: WHITE, leading: 1.08 }),
  text(['Arequipa, 1834. A mob is hunting Francisca Zubiaga. The one under the hat looks on, with the greatest coolness.'], 224, 235, 88, 28, 1, { ...T, size: 14.2 }),
  flood(113, 192, .35, 71, CREAM), flood(219.5, 192, .35, 71, CREAM),
  text(['Peru is Issue 7. Then come India, Kenya, China, Australia and Ethiopia. Ask for the next one where you found this one.'], 18, 267, 296, 8, 1, { ...T, size: 15, align: 'center' }),
  set(['How we know'], 10, 284, 98, 14, 32, { leading: 1.0 }),
  text(['Every story comes from a record that you can look up. Some records give only one side, and some were written down long afterwards. The English is ours, except where the record itself, or the edition that we name, is in English.'], 117, 285, 205, 20, 1, { size: 14, leading: 1.3, gap: 0, indent: false }),
  ...LIST,
  text(['Pictures'], 224, YP, 98, 7, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }),
  text(['4: Mundo Argentino, 1934. 5: the book of 1820, Getty Research Institute. 6 (CC BY 4.0, cropped, in one colour) and 12: Wellcome Collection, London. 10: La Domenica del Corriere and L’Illustrazione Italiana, 1902. 8, 9: the coast from Natural Earth; Gressoney from F. Casanova’s guide, Turin. The chains, the card, the trousers, the bell, the smear, the stone, the crowns, Maria, the sheet, the brooms, the plates, the riddles and the wings are ours.'], 224, YP + 5.4, 98, 465 - YP - 5.4, 1, { size: S, leading: LD, gap: .3, indent: false, hyphens: false }),
];
