import { fol, head, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Next month: notes in research_notes/new-look/H-italy-teaser.md, all read at source. The man of Collegno: The Western Champion, 26 March 1927; Giornale di Udine, 2 May 1931 (no. 44170). Maria of Pozzuoli: Petrarch, Familiares V, 4. The window: Manzoni, Storia della colonna infame, 1843, pp. 27-32.
// The rebuilt Issue 006 must carry all three. Not to say here: who the courts said he was; "impostor"; that Petrarch's Maria was a captain; how the window story ends.
const HK = [
  ['1, 2', 'Sölvi Helgason’s papers in the National Library of Iceland; his pass, as printed in the yearbook Ný félagsrit, 1849; the Danish laws of the time.'],
  ['3', 'Fiske: his letters, printed in 1920, and the signs on Grímsey. Sigurður: Bishop Jón Helgason, 1916. Telephone: the Prime Minister’s Office. Visitors: the Reykjavík Grapevine, 2014. Oath: Finnur Jónsson, 1775. Twelve years: Hallgrímur Sveinsson, Vísindavefurinn.'],
  ['4, 5', 'Ólafur Egilsson’s own book, as printed in Reykjavík in 1852, against the Danish print of 1741; the historian Þorsteinn Helgason. The talk in the cave he had by hearsay.'],
  ['6', 'The journals of the French expedition, printed in Paris, 1850 and 1852; Bishop Jón Helgason; the notes to the letters of Jónas Hallgrímsson.'],
  ['7', 'Brynjúlfur Jónsson, who knew her, 1893 to 1897; Ida Pfeiffer, who met her in 1845.'],
  ['8, 9', 'Ebenezer Henderson, 1819, and Frederick Oswald, 1882, in their own words; the farm papers of Kvísker; heimaslod.is; RÚV; the road office’s own paper. Land: Natural Earth.'],
  ['10', 'Haukur Snorrason, 1951, with two of the rescuers; Vísir, 2022; TIME, 1970.'],
  ['11', 'S. B. Sigurjónsdóttir’s thesis, Lund, 2013; Vísir and the Grapevine.'],
  ['12', 'The music history site Glatkistan; RÚV; the newspapers they quote.'],
  ['13', 'The book of 1942; the National Library of Iceland; Helga’s son, in Vísir, 2023.'],
  ['14', 'Njáls saga, in the English of G. W. Dasent, 1861; Egil’s saga, W. C. Green, 1893. The nights: our own sum.'],
  ['15', 'Vísindavefurinn, the University of Iceland’s question box; the Grapevine. The family is invented.'],
  ['16', 'The Western Champion, 1927; Giornale di Udine, 1931; Petrarch’s letters; the trial of 1630, as quoted by Manzoni.'],
];
const S = 12.6, LD = 1.29, L = S * .3528 * LD, W = 98, IN = 13, X0 = 10, Y0 = 345, YB = 463, n = t => lines(t, W - IN, S);
const list = () => { const o = []; let c = 0, y = Y0; const X = () => X0 + c * 107; for (const [p, t] of HK) { const h = n(t) * L; if (y + h > YB) { c++; y = Y0; } o.push(text([p], X(), y, IN, L + 2, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }), text([t], X() + IN, y, W - IN, h + 2, 1, { size: S, leading: LD, gap: 0, indent: false, hyphens: false })); y += h + 2; } console.log('p16 list ends', c, y.toFixed(1)); return o; };
const LIST = list(); let YP = Y0; for (const [, b] of LIST) if (b.x > 220) YP = Math.max(YP, b.y + b.h + 1.5);
export default [
  fol('Next month: Italy'),
  pic('n16-man', 10, 18, 312, 226),
  note(['No. 44170'], 104, 178.6, 124, 12, { size: 21, align: 'center' }),
  set(['He is my', 'husband,', 'said the', 'professor’s', 'wife.'], 18, 36, 86, 118, 52, { color: WHITE, leading: 1.04 }),
  set(['He is my', 'husband,', 'said the', 'printer’s', 'wife.'], 234, 36, 86, 118, 52, { color: WHITE, leading: 1.04 }),
  text(['Turin, 1926. A man is taken to an asylum. He has forgotten who he is, and is entered as a number. Then a family knows him again: wife, children, brother, cousins, and a parish priest. He goes home with them. Soon there is a second wife. “The police”, writes a newspaper, “are hopelessly confused.”'], 18, 199, 296, 42, 2, { size: 17.6, leading: 1.32, gap: 0, color: WHITE, indent: false, gutter: 8 }),
  head('Italy', 10, 251, 72, 40, {}),
  set('Issue 6', 10, 291, 60, 11, 25, { color: RED }),
  set(['She fought with bow and', 'spear. The soldiers wanted', 'to see it for themselves.'], 117, 254, 98, 32, 23.6, { leading: 1.07 }),
  text(['Near Naples, 1343. They climbed to her fortress. The poet Petrarch went with them.'], 117, 282, 98, 13, 1, { size: 12.6, leading: 1.27, gap: 0, indent: false }),
  set(['From her window she saw', 'a stranger touch the wall.', 'She told the neighbours.'], 224, 254, 98, 32, 23.6, { leading: 1.07 }),
  text(['Milan, half past four in the morning, 21 June 1630. The plague was in the city.'], 224, 282, 98, 13, 1, { size: 12.6, leading: 1.27, gap: 0, indent: false }),
  text(['Then Peru, India, Kenya and China. Ask for the next one where you found this one.'], 117, 301, 205, 7, 1, { size: 13, leading: 1.31, gap: 0, indent: false }),
  rule(10, 314, 312, { thickness: .8 }),
  set(['How we know'], 10, 318, 98, 14, 32, { leading: 1.0 }),
  text(['Every story comes from a record that you can look up. Where a record gives only one side, or was written down long afterwards, we say so. The English is ours, except in the words of travellers on the map and of the sagas.'], 117, 319.5, 205, 24, 1, { size: 14, leading: 1.3, gap: 0, indent: false }),
  ...LIST,
  text(['Pictures'], 224, YP, 98, 7, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }),
  text(['1: after a paper cut by Sölvi Helgason, National Gallery of Iceland. 2: National Library of Iceland. 3: from Fiske’s Chess in Iceland, 1905. 6: Auguste Mayer. 8, 9: NASA EOSDIS GIBS, 28 January 2004. 13: Muggur’s book, 1942; runeberg.org. The other drawings are ours.'], 224, YP + 6, 98, 465 - YP - 6, 1, { size: S, leading: LD, gap: .3, indent: false, hyphens: false }),
];
