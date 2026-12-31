import { fol, flood, head, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Next month, all read at source: the twenty slaves: Warren's translation of the 1531 testimony in The Harkness Collection in the Library of Congress: Manuscripts concerning Mexico (Library of Congress, 1974): Guzman asked for "an image of Saint Mary, made of gold, to take with him to the war"; "they sold twenty slaves - eight men and twelve women"; Cline's key to Painting V, K, M, N. Another witness says the overseer suggested the gift: "a witness said".
// The volcano: Prescott, Conquest of Mexico, Book III, ch. VIII (he prints "a basket", four hundred feet; Humboldt doubted it). The butterflies: Urquhart and Urquhart, 1976 (3,800 g of stones). The rebuilt Issue 004 must carry all three.
// Not to say: that the twenty were free townspeople; that the banner was the first Madonna; what the king decided (not read yet). The picture: sheet 1 of the Huexotzinco Codex, ink only, its colours and paper left out (art/n16_twenty.py): the key says so.
const HK = [
  ['1, 2', 'The trial: the Freeman’s Journal, November 1882, in Harrington’s book, 1884; the Irish Times, December 1882. We have the words on our front page from Margaret Kelleher’s work, not from the Galway Express itself.'],
  ['3', 'Skinnider’s book, 1917; her pension file, in the Irish Times, 2014; Mullen, 1682; Hansard, 1912; Madden, 1847 and 1851; Wynne’s letter, in O’Rourke, 1875; RTÉ, 2024, for the pirate.'],
  ['4, 5', 'Thomas Ryan’s statement 783, Bureau of Military History, 1953. We have not found the newspaper report that he speaks of. Conway: Seán Ua Cearnaigh, 1987. The dead: the GAA and Century Ireland. The plan: the Labour Commission, 1921.'],
  ['6', 'Lilian Bland’s own letters to the magazine Flight, 1910.'],
  ['7', 'The Irish annals; the Irish book of wonders, printed by Kuno Meyer, 1910; Gervase of Tilbury; “The King’s Mirror”, in Larson’s English, 1917.'],
  ['8, 9', 'Shields and Fitzgerald, “The Night of the Big Wind”, 1989, and through them the newspapers of 1839; the Spectator and Thompson, 1839; Espy, 1841; Oulahan, 1888; Lady Gregory, 1909; the folklore archive in Dublin.'],
  ['10', 'Hansard, 1909 and 1910; the National Archives of Ireland.'],
  ['11', 'The lament in Irish, as printed by Mrs O’Connell, 1892. The English is ours. The Dictionary of Irish Biography.'],
  ['12', 'The Irish Examiner, 2013 and 2023; Dermot Bolger, Irish Times, 2016; the National Maritime Museum. Where most of the men stood is our guess.'],
  ['13', 'The sheet itself, at Harvard. Clodagh Tait, RTÉ, 2026.'],
  ['14', 'Sir Henry Piers, 1682. Speckled cake: P. W. Joyce, 1910. The recipe is after May Byron, 1915; the amounts are ours.'],
  ['15', 'Rudolf Thurneysen’s edition of Caratnia, 1925, in our English; the “Ancient Laws of Ireland”, volumes 3 and 4, with their old commentaries.'],
  ['16', 'The witnesses of 1531, in the Library of Congress guide of 1974; Prescott, 1843; Fred and Norah Urquhart, 1976.'],
];
const S = 10.4, LD = 1.25, L = S * .3528 * LD, W = 74, IN = 13, X0 = 10, Y0 = 361, YB = 465, n = t => lines(t, W - IN, S);
const list = () => { const o = []; let c = 0, y = Y0; const X = () => X0 + c * 79.33; for (const [p, t] of HK) { const h = n(t) * L; if (y + h > YB) { c++; y = Y0; } o.push(text([p], X(), y, IN, L + 2, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }), text([t], X() + IN, y, W - IN, h + 2, 1, { size: S, leading: LD, gap: 0, indent: false, hyphens: false })); y += h + 2; } console.log('p16 list ends', c, y.toFixed(1)); return o; };
export default [
  fol('Next month: Mexico'),
  flood(10, 18, 312, 271, CREAM),
  head(['The commander got a Virgin Mary', 'made of gold. The town sold these', 'twenty people to pay for her.'], 16, 23, 300, 78, { leading: 1.04 }),
  pic('n16-men', 16, 100, 300, 75.2),
  pic('n16-women', 16, 176, 300, 65),
  text(['Mexico, 1529. Nuño de Guzmán, the head of the Spanish government, was leaving for a war. A witness said that he asked the town of Huejotzingo for an image of Saint Mary, made of gold, to carry with him.', 'The town did not have the gold. “They sold twenty slaves,” said another, “eight men and twelve women.” Two years later Hernán Cortés took Guzmán to court. The town’s painters drew what he had been given, and left nobody out. Only Cortés’s witnesses are on record. The rest is in Issue 4.'], 16, 246, 300, 40, 2, { size: 14.6, leading: 1.34, gap: 0, gutter: 9 }),
  head('Mexico', 10, 293, 92, 36, {}),
  set('Issue 4', 10, 328, 60, 11, 25, { color: RED }),
  set('They drew lots to see who would be let down into the volcano in a basket.', 110, 296, 101, 30, 24, { leading: 1.07 }),
  note('An army out of gunpowder, about 1521', 110, 325, 101, 6, { size: 10.6 }),
  set('They picked every butterfly off one branch and hung stones there instead.', 221, 296, 101, 30, 24, { leading: 1.07 }),
  note('How to weigh a cloud of butterflies, 1976', 221, 325, 101, 6, { size: 10.6 }),
  text(['After Mexico come Iceland, Italy, Peru, India, Kenya and China. Every issue is made to be kept.'], 110, 332.5, 212, 7, 1, { size: 13, leading: 1.31, gap: 0, indent: false }),
  rule(10, 342, 312, { weight: .6 }),
  set(['How we know'], 10, 345, 74, 13, 29, { leading: 1.0 }),
  text(['Every story comes from a record that you can look up. Where a record gives only one side, we say so.'], 89.33, 347.5, 232.67, 8, 1, { size: 13, leading: 1.27, gap: 0, indent: false, hyphens: false }),
  ...list(),
  text(['Pictures'], 248, 361, 74, 7, 1, { size: 11, leading: 1.25, gap: 0, indent: false, weight: 700, color: RED }),
  text(['Pages 1 and 2: print from Harrington’s book, 1884. Page 3: Margaret Skinnider, from her book, 1917, and the title page of Mullen’s, 1682. Page 5: plan by the Labour Commission, 1921. Page 6: from Flight, 16 July 1910. Pages 8 and 9: the shape of the land is from Natural Earth. Page 11: Irish type from Mrs O’Connell’s book, 1892. Page 13: the title of the sheet, Houghton Library, Harvard. The other drawings are ours.', 'This page: the Huexotzinco Codex, 1531, in the Library of Congress in Washington. We show the painters’ black lines and leave out their colours. The town’s name is now spelt Huejotzingo.'], 248, 366, 74, 78, 1, { size: 10.4, leading: 1.25, gap: .4, indent: false, hyphens: false }),
];
