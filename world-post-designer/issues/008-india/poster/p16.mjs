import { fol, flood, set, text, note, pic, rule, RED, INK, CREAM } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Next month: Kenya, Issue 009. The telegram: its page 3; the doctor: page 11; the T-shirt: page 13. Lines checked against those pages. Not to say here: what became of the lion; the man's name; when the real flag went up.
const HK = [
  ['1, 2', 'The High Court of Delhi, 1971; the debates of the Lok Sabha, 1971 and 1972; the Reddy Commission, in Committees and Commissions in India, 1977; Saleem Kidwai and Sanjay Patra.'],
  ['3', 'Binodini Dasi’s own book, Amar katha. The water carrier: Jauhar, Gulbadan Begum and Abul Fazl. Banarasidas: his Ardhakathanak. The tax: the officials’ letters, in Dharampal, 1971; Bishop Heber. The voter: the Election Commission’s report on 1957. Kamini: Lata Mangeshkar to Nasreen Munni Kabir.'],
  ['4', 'The Private Diary of Ananda Ranga Pillai, volumes 1 and 5.'],
  ['5', 'J. C. Ray, introduction to Siddhanta-Darpana, 1899; Nature, 9 March 1899.'],
  ['6, 7', 'Lakshmibai Tilak, Smritichitre; I Follow After, its translation of 1950; J. C. Winslow, 1923; her son Devdatt Narayan Tilak.'],
  ['8, 9', 'In order: Hemachandra, 12th century; Savitribai Phule, translated by Sunil Sardar; the Supreme Court of India, 1979; Jadunath Sarkar, 1916; John Malcolm, 1824; the journal of Vasco da Gama’s voyage; the People’s Archive of Rural India, 2016; Jal Cooper, 1942; S. K. Bhuyan, 1947; the official papers on the women’s war at Imphal; Outlook, 1997; E. H. Man, 1895.'],
  ['10', 'B. C. Agrawal, Television Comes to Village, 1978; Howard Galloway’s reports to NASA, 1976.'],
  ['11', 'T. D. Broughton, Letters Written in a Mahratta Camp, 1813.'],
  ['12', 'Servant of Sahibs, Cambridge, 1923.'],
  ['13', 'P. Sainath, Everybody Loves a Good Drought, 1996; L. S. Saraswathi; Nitya Rao, 1998.'],
  ['14', 'Amish o Niramish Ahar, volumes 1 and 2; Lakshminath Bezbaroa’s own story. The feasts: the Government of India’s list for 2027.'],
  ['15', 'Theodor Bloch, 1906; Rudrata, Kavyalankara; H. J. R. Murray, 1913; Jean-Baptiste Tavernier.'],
  ['16', 'J. H. Patterson, 1907; a judgment of the High Court in London, 2012; Peter Fullerton; The Standard, Nairobi.'],
];
const S = 12.1, LD = 1.27, L = S * .3528 * LD, W = 98, IN = 12, Y0 = 279, YB = 464.5, n = t => lines(t, W - IN + .8, S);
const list = () => { const o = []; let c = 0, y = Y0; const X = () => 10 + c * 107; for (const [p, t] of HK) { const h = n(t) * L; if (y + h > YB) { c++; y = Y0; } o.push(text([p], X(), y, IN, L + 2, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }), text([t], X() + IN, y, W - IN, h + .6, 1, { size: S, leading: LD, gap: 0, indent: false, hyphens: false })); y += h + 1.5; } console.log('p16 list ends', c, y.toFixed(1)); return o; };
const LIST = list(); let YP = Y0; for (const [, b] of LIST) if (b.x > 110) YP = Math.max(YP, b.y + b.h + 1.2);
const T = { size: 15, leading: 1.33, gap: 0, color: CREAM, indent: false, hyphens: false }, AT = { size: 13, leading: 1.3, gap: 0, indent: false, hyphens: false };
const tape = (t, i) => set([t], i === 3 ? 48 : 40, 23.2 + i * 36, 240, 27, 73, { color: INK });
const SIGN = [['de', 6], ['va', 27], ['di', 37], ['ne', 52], ['na', 69], ['ma', 86]];
export default [
  fol('What comes next, and how we know'),
  flood(10, 18, 312, 238, RED),
  pic('n16-tape', 10, 20, 312, 148),
  tape('“Lion fighting', 0), tape('with station.', 1), tape('Send urgent', 2), tape('succour.”', 3),
  text(['A night on the new railway. The telegraph clerk was under the roof. The lion was on it. The red marks are his seven words, in Morse.'], 180, 134, 110, 28, 1, { ...T, color: INK, size: 14.4 }),
  flood(18, 176, 296, .35, CREAM),
  set(['A doctor was examining the dead.', 'One of them was alive.'], 18, 180, 150, 22, 24.6, { color: CREAM, leading: 1.08 }),
  text(['A prison camp, 1959. Fifty-three years later the man stood up in a court in London.'], 18, 203, 140, 22, 1, T),
  set(['Kenya’s highest flag', 'was an old T-shirt.'], 176, 180, 140, 22, 24.6, { color: CREAM, leading: 1.08 }),
  text(['The top of Mount Kenya, in the ice, 1959. Nobody had thought of bringing a flag.'], 176, 203, 140, 22, 1, T),
  flood(10, 233, 312, 23, INK), set(['Next month: Kenya'], 18, 236, 296, 18, 42, { color: CREAM, align: 'center' }),
  set(['How we know'], 10, 260.5, 80, 14, 30, { leading: 1.0 }),
  text(['Every story comes from a record you can look up. Some were written down long afterwards; some give only one side.'], 74, 261.5, 142, 15, 1, { size: 12.6, leading: 1.3, gap: 0, indent: false }),
  ...LIST,
  text(['Pictures'], 117, YP, 98, 7, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }),
  text(['3: Binodini, from her book of 1914. 4: Pillai, from his diary, 1904. 5: NASA. 8, 9: borders from Natural Earth, drawn as India claims them; the word in Rozha One. 10: NASA, Expedition 74. 11: J. A. Atkinson, in Broughton, 1813, Wellcome Collection. 12: from his book. 15, 16: the Archaeological Survey of India, 1906. The other drawings are ours.'], 117, YP + 5.2, 98, 465 - YP - 5.2, 1, { size: S, leading: LD, gap: .3, indent: false, hyphens: false }),
  set(['Answers to page 15'], 224, 259.6, 98, 12, 26, { leading: 1.0 }),
  note('The rock', 224, 274, 98, 7, { size: 13, color: RED, weight: 700 }),
  text(['His name begins the last long line, at the left: de-va-di-ne na-ma, “Devadinna by name”.'], 224, 280.5, 98, 14, 1, AT),
  pic('n16-his-name', 224, 296, 98, 36.2),
  ...SIGN.map(([s, x]) => note(s, 224 + x, 333, 12, 7, { size: 13, color: RED, weight: 700 })),
  note('The poem', 224, 345, 98, 7, { size: 13, color: RED, weight: 700 }),
  set(['I ride with night so wake my heart', 'the road to town and dawn will come', 'by stars and moon I sing long songs', 'the bells all cry the call my love'], 224, 352, 98, 33, 18.5, { leading: 1.22 }),
  note('The diamond', 224, 390, 98, 7, { size: 13, color: RED, weight: 700 }),
  text(['2,000 and 500 and 200 and 50 and 10. It costs 2,760.'], 224, 396.5, 98, 14, 1, AT),
  note('Rudrata’s verse', 224, 413, 98, 7, { size: 13, color: RED, weight: 700 }),
  text(['senā līlīlīnā nālī', 'līnānā nānālīlīlī', 'nālīnālīle nālīnā', 'līlīlī nānānānālī'], 224, 419.5, 98, 28, 1, { ...AT, size: 14.5 }),
  text(['Write the syllables on half a chessboard, four rows of eight, and ride the same road.'], 224, 448, 98, 16, 1, AT),
];
