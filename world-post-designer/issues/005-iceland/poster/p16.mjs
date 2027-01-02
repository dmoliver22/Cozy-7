import { fol, head, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Next month: notes in research_notes/new-look/H-italy-teaser.md, all read at source. The man of Collegno: The Western Champion, 26 March 1927; Giornale di Udine, 2 May 1931 (no. 44170). Maria of Pozzuoli: Petrarch, Familiares V, 4. The window: Manzoni, Storia della colonna infame, 1843, pp. 27-32.
// The rebuilt Issue 006 must carry all three. Not to say here: who the courts said he was; "impostor"; that Petrarch's Maria was a captain; how the window story ends.
const HK = [
  ['1, 2', 'Sölvi Helgason’s papers in the National Library of Iceland; his pass, as printed in the yearbook Ný félagsrit, 1849; a letter of the Danish treasury, 1845.'],
  ['3', 'Fiske: his letters, printed in 1920, and the signs on Grímsey. Hatter: Bishop Jón Helgason, 1916. Visitors: the Reykjavík Grapevine, 2014. Oath: Finnur Jónsson, 1775. Twelve years: Hallgrímur Sveinsson, on Vísindavefurinn, the University’s question box. Howell: Lemúrinn, 2012.'],
  ['4, 5', 'Ólafur Egilsson’s own book, as printed in Reykjavík in 1852, against the Danish print of 1741; the historians Þorsteinn Helgason, Már Jónsson and Sigfús M. Johnsen. The talk in the cave he had by hearsay. The son is nine in the one print, eleven in the other; the ransom 1,200 for each of them, or for all.'],
  ['6', 'The journals of the French expedition, printed in Paris, 1850 and 1852; Bishop Jón Helgason; the notes to the letters of Jónas Hallgrímsson.'],
  ['7', 'Brynjúlfur Jónsson, who had known her; his book was printed from 1893 to 1897. Ida Pfeiffer, who met her in 1845.'],
  ['8, 9', 'Ebenezer Henderson, 1819, and E. J. Oswald, 1882; heimaslod.is; nat.is; Vísindavefurinn; RÚV; the road office’s own paper. Brattholt: Vísir, 2013, and the Government Offices. Hans Jónatan: Vísir, 2018, and the Grapevine, 2020; that he was Henderson’s Jonathan is our reading. The 1,370 km: our own sum.'],
  ['10', 'S. B. Sigurjónsdóttir’s thesis, Lund, 2013; Vísir and the Grapevine.'],
  ['11', 'Haukur Snorrason and Edvard Sigurgeirsson, 1951; Vísir, 2022; TIME, 1970; Vísindavefurinn.'],
  ['12', 'The music history site Glatkistan; RÚV; the newspapers they quote.'],
  ['13', 'The book of 1942; the National Library of Iceland; Helga’s son, in Vísir, 2023; the votes of 1980, on Vísindavefurinn.'],
  ['14', 'Njáls saga, from the Icelandic of 1894, in our English. Egil’s saga, W. C. Green, 1893; what he leaves out, from the Icelandic of 1910. The nights: our own sum.'],
  ['15', 'The Government Offices; Vísindavefurinn; the Grapevine. The family is invented.'],
  ['16', 'The Western Champion, 1927; Giornale di Udine, 1931; Petrarch’s letters; the papers of 1630, as quoted by Manzoni.'],
];
const S = 12, LD = 1.29, L = S * .3528 * LD, W = 98, IN = 13, X0 = 10, Y0 = 331.5, YB = 464, n = t => lines(t, W - IN, S);
const list = () => { const o = []; let c = 0, y = Y0; const X = () => X0 + c * 107; for (const [p, t] of HK) { const h = n(t) * L; if (y + h > YB) { c++; y = Y0; } o.push(text([p], X(), y, IN, L + 2, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }), text([t], X() + IN, y, W - IN, h + 2, 1, { size: S, leading: LD, gap: 0, indent: false, hyphens: false })); y += h + 2; } console.log('p16 list ends', c, y.toFixed(1)); return o; };
const LIST = list(); let YP = Y0; for (const [, b] of LIST) if (b.x > 220) YP = Math.max(YP, b.y + b.h + 1.5);
export default [
  fol('Next month: Italy'),
  pic('n16-man', 10, 18, 312, 226),
  note(['No. 44170'], 104, 178.6, 124, 12, { size: 21, align: 'center' }),
  set(['He is my', 'husband,', 'said the', 'professor’s', 'wife.'], 18, 37, 86, 118, 49.5, { color: WHITE, leading: 1.04 }),
  set(['He is my', 'husband,', 'said the', 'printer’s', 'wife.'], 235, 37, 86, 118, 49.5, { color: WHITE, leading: 1.04 }),
  ...[['Turin, 1926. A man is taken to an asylum. He has forgotten who he is, and is entered as a number. Then a family says that he is theirs: wife, children, brother, cousins, and a parish priest.', 18], ['He goes home with them. Soon a second wife comes to claim him. “The police,” writes a newspaper, “are hopelessly confused.”', 170]].map(([t, x]) => text([t], x, 199, 144, 42, 1, { size: 17.6, leading: 1.32, gap: 0, color: WHITE, indent: false })),
  head('Italy', 10, 246.5, 72, 40, {}),
  set('Issue 6', 10, 286, 60, 11, 25, { color: RED }),
  set(['Soldiers climbed a hill', 'to test the strength', 'of one woman.'], 117, 249, 98, 32, 23.6, { leading: 1.07 }),
  text(['Near Naples, 1343. The poet Petrarch went with them, and wrote it down.'], 117, 279, 98, 13, 1, { size: 12.6, leading: 1.27, gap: 0, indent: false }),
  set(['In a plague year, a woman at', 'her window saw a stranger', 'touch a wall.'], 224, 249, 98, 32, 23.6, { leading: 1.07 }),
  text(['Milan, about half past four in the morning, 21 June 1630. She told the neighbours.'], 224, 279, 98, 13, 1, { size: 12.6, leading: 1.27, gap: 0, indent: false }),
  text(['Then Peru, India, Kenya, China, Australia and Ethiopia. Ask where you found this one.'], 117, 295, 205, 7, 1, { size: 13, leading: 1.31, gap: 0, indent: false }),
  rule(10, 305, 312, { thickness: .8 }),
  set(['How we know'], 10, 308.5, 98, 14, 32, { leading: 1.0 }),
  text(['Every story comes from a record that you can look up. Where a record gives only one side, or was written down long afterwards, we say so. The English is ours, except in Egil’s saga and where the record was in English already.'], 117, 309.5, 205, 21, 1, { size: 14, leading: 1.3, gap: 0, indent: false }),
  ...LIST,
  text(['Pictures'], 224, YP, 98, 7, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }),
  text(['1, 2: Sölvi Helgason; National Library of Iceland. Page 1 and the lettering on page 2 are traced in our own colours. 3: Fiske’s Chess in Iceland, 1905. 3, 8, 9: F. W. W. Howell, courtesy of Cornell University Library. 5: Ólafur’s book, 1852. 6: the atlas of Paul Gaimard’s Voyage en Islande et au Groënland. 8, 9: NASA EOSDIS GIBS; Natural Earth. 13: Muggur’s book, 1942; runeberg.org; his photographer is not named there. The other drawings are ours.'], 224, YP + 5.6, 98, 465 - YP - 5.6, 1, { size: S, leading: LD, gap: .3, indent: false, hyphens: false }),
];
