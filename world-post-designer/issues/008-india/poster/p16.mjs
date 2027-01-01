import { fol, flood, set, text, note, pic, rule, RED, INK, CREAM } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Next month: Kenya, Issue 009. The telegram: its page 3; the doctor: page 11; the T-shirt: page 13. Lines checked against those pages. Not to say here: what became of the lion; the man's name; when the real flag went up.
const HK = [
  ['1, 2', 'The High Court of Delhi, 1971; Lok Sabha Debates, 1971 and 1972; the Reddy Commission, in Committees and Commissions in India, 1977; Rasheed Kidwai and Prakash Patra, 2024. We could not confirm the code word.'],
  ['3', 'Binodini Dasi, Amar katha; Banarasidas, Ardhakathanak; Jauhar, Gulbadan Begum and Abul Fazl; Dharampal, 1971, and Bishop Heber; the Election Commission on 1957; Lata Mangeshkar to Nasreen Munni Kabir.'],
  ['4', 'The Private Diary of Ananda Ranga Pillai, volumes 1 and 5.'],
  ['5', 'J. C. Ray, in Siddhanta-Darpana, 1899; Nature, 9 March 1899.'],
  ['6, 7', 'Lakshmibai Tilak, Smritichitre; I Follow After, 1950; J. C. Winslow, 1923; Devdatt Narayan Tilak.'],
  ['8, 9', 'Hemachandra, 12th century; Savitribai Phule, in A Forgotten Liberator; Vasco da Gama’s journal; the People’s Archive of Rural India; Jal Cooper, 1942; S. K. Bhuyan, 1947; the official papers from Imphal; Outlook, 1997; E. H. Man, 1895.'],
  ['10', 'B. C. Agrawal, Television Comes to Village, 1978; Howard Galloway, NASA, 1976.'],
  ['11', 'T. D. Broughton, Letters Written in a Mahratta Camp, 1813.'],
  ['12', 'Servant of Sahibs, 1923.'],
  ['13', 'P. Sainath, Everybody Loves a Good Drought, 1996; L. S. Saraswathi; Nitya Rao.'],
  ['14', 'Amish o Niramish Ahar; Lakshminath Bezbaroa’s own story; the Government of India’s list of feasts. We have translated the recipe, not made it. Its name is set in Tiro Bangla.'],
  ['15', 'Theodor Bloch, 1906; Rudrata, Kavyalankara; Jean-Baptiste Tavernier.'],
  ['16', 'J. H. Patterson, 1907; the High Court in London, 2012; Peter Fullerton.'],
];
const S = 12.1, LD = 1.27, L = S * .3528 * LD, W = 98, IN = 12, Y0 = 306, YB = 464.5, n = t => lines(t, W - IN + .8, S);
const list = () => { const o = []; let c = 0, y = Y0; const X = () => 10 + c * 107; for (const [p, t] of HK) { const h = n(t) * L; if (y + h > YB) { c++; y = Y0; } o.push(text([p], X(), y, IN, L + 2, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }), text([t], X() + IN, y, W - IN, h + .6, 1, { size: S, leading: LD, gap: 0, indent: false, hyphens: false })); y += h + 1.5; } console.log('p16 list ends', c, y.toFixed(1)); return o; };
const LIST = list(); let YP = Y0; for (const [, b] of LIST) if (b.x > 110) YP = Math.max(YP, b.y + b.h + 1.2);
const T = { size: 15, leading: 1.33, gap: 0, color: CREAM, indent: false, hyphens: false }, AT = { size: 13, leading: 1.3, gap: 0, indent: false, hyphens: false };
const tape = (t, i) => set([t], i === 3 ? 48 : 40, 23.2 + i * 36, 240, 27, 73, { color: INK });
const SIGN = [['de', 5], ['va', 21], ['di', 37], ['ne', 52], ['na', 69], ['ma', 86]];
export default [
  fol('What comes next, and how we know'),
  flood(10, 18, 312, 264, RED),
  pic('n16-tape', 10, 20, 312, 148),
  tape('“Lion fighting', 0), tape('with station.', 1), tape('Send urgent', 2), tape('succour.”', 3),
  text(['A night on the new railway. The telegraph clerk was under the roof. The lion was on it. The red marks are the clerk’s seven words, in Morse.'], 180, 134, 110, 28, 1, { ...T, color: INK, size: 14.4 }),
  flood(18, 176, 296, .35, CREAM),
  set(['A doctor was examining', 'the dead. One of them', 'was alive.'], 18, 181, 150, 42, 34, { color: CREAM, leading: 1.08 }),
  text(['A prison camp, 1959. Fifty-three years later the man stood up in a court in London.'], 18, 224, 140, 30, 1, { ...T, size: 17 }),
  set(['The highest flag', 'in Kenya was', 'an old T-shirt.'], 176, 181, 140, 42, 34, { color: CREAM, leading: 1.08 }),
  text(['The top of Mount Kenya, in the ice, 1959. Nobody had thought of bringing a flag.'], 176, 224, 138, 30, 1, { ...T, size: 17 }),
  flood(10, 257, 312, 25, INK), set(['Next month: Kenya'], 18, 261, 296, 18, 42, { color: CREAM, align: 'center' }),
  set(['How we know'], 10, 287.5, 80, 14, 30, { leading: 1.0 }),
  text(['Every story comes from a record you can look up. Some were written long afterwards; some give one side. If you read only one, make it number 12.'], 74, 287.5, 142, 16.5, 1, { size: 12.2, leading: 1.3, gap: 0, indent: false }),
  ...LIST,
  text(['Pictures'], 117, YP, 98, 7, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }),
  text(['1, 4: Pillai, from his diary, 1904. 3: Binodini, from her book of 1914. 5: NASA. 8, 9: borders from Natural Earth, drawn as India claims them; the word in Rozha One. 10: NASA, Expedition 74. 11: J. A. Atkinson, in Broughton, 1813, Wellcome Collection. 12: from his book. 15, 16: the Archaeological Survey of India, 1906. The other drawings are ours.'], 117, YP + 5.2, 98, 465 - YP - 5.2, 1, { size: S, leading: LD, gap: .3, indent: false, hyphens: false }),
  set(['Answers to page 15'], 224, 288.5, 98, 12, 26, { leading: 1.0 }),
  note('The rock', 224, 302, 98, 7, { size: 13, color: RED, weight: 700 }),
  text(['His name begins the last long line, at the left. The rock spells him Devadine. Read: de-va-di-ne na-ma, “Devadine by name”.'], 224, 308.5, 98, 19, 1, AT),
  pic('n16-his-name', 224, 328.5, 98, 45.3),
  ...SIGN.map(([s, x]) => note(s, 224 + x, 374.6, 12, 7, { size: 13, color: RED, weight: 700 })),
  note('The poem', 224, 386, 98, 7, { size: 13, color: RED, weight: 700 }),
  set(['I had no horse so I rode words', 'from white to black from square to square', 'and each one took me to the next', 'till I looked up and you were there'], 224, 392.5, 98, 36, 16.4, { leading: 1.22 }),
  note('The diamond', 224, 428, 98, 7, { size: 13, color: RED, weight: 700 }),
  text(['2,000, 500, 200, 50 and 10: 2,760 rupees.'], 224, 434, 98, 8, 1, AT),
  note('The lie', 224, 446.5, 98, 7, { size: 13, color: RED, weight: 700 }),
  text(['Number 5: 57 notes were missing that night.'], 224, 452.5, 98, 8, 1, AT),
];
