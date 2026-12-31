import { fol, flood, head, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Next month, all four read at source (issues/003-ireland/research_notes): Thomas Ryan, witness statement 783, Bureau of Military History, signed 20 January 1953, pp. 34-38: his two sentences whole. The rebuilt Issue 003 must carry: Ryan, the jewels (Birrell, Commons, 12 December 1912, vol. 45, cols. 747-8), the pension and the Big Wind (Shields and Fitzgerald, 1989), Captain Wynne's letter of Christmas Eve 1846 (O'Rourke, ch. VIII).
// Not said: "the government made the Big Wind the official test". The clothes (art/n16_kit.py) carry no badge and no team colours: we do not know them.
const HK = [
  ['1, 2', 'Muhammad Naguib’s memoir, 1984, with facsimiles of the letters. We saw the letters only in his book.'],
  ['3', 'The Cairo drug police report for 1939; Quatremère, 1845; al-Jabarti, who lived then; British Museum papyrus EA 5634; Hansard, 1968.'],
  ['4, 5', 'Ahmed Idris’s own words to the newspaper Youm7; Maher Habbob, in Dotawo, 2026.'],
  ['6', 'Nabawiyya Musa’s memoir, written for her own magazine.'],
  ['7', 'The twins’ petitions, now in London and Paris, in Kenyon, Milligan and Brunet de Presle.'],
  ['8, 9', 'Grenfell and Hunt; Milligan; Griffith; Crum; Karabacek; letters from the Cairo Geniza in Cambridge.'],
  ['10', 'Hafiz Najib’s Confessions, 1946; al-Mahrusa, 9 April 1916.'],
  ['11', 'Griffith, 1909. The papyrus is in Manchester.'],
  ['12', 'Khaled Fahmy’s work in the state archives, 1998; Wilde; Clot Bey; Lane.'],
  ['13', 'Her will and two more papers from the Geniza, through Princeton. Our translation.'],
  ['14', 'Lane; Grenfell and Hunt.'],
  ['15', 'Hercher’s edition of the book, 1863, and the scrap found by Grenfell and Hunt, 1916.'],
  ['16', 'Ireland’s Bureau of Military History, statement 783.'],
];
const S = 12, L = S * .3528 * 1.29, X = 10, W = 74, IN = 13, n = t => lines(t, W - IN, S);
const list = () => { const o = []; let y = 83; for (const [p, t] of HK) { const h = n(t) * L; o.push(text([p], X, y, IN, L + 2, 1, { size: S, leading: 1.29, gap: 0, indent: false, weight: 700, color: RED }), text([t], X + IN, y, W - IN, h + 2, 1, { size: S, leading: 1.29, gap: 0, indent: false, hyphens: false })); y += h + 3.2; } return o; };
export default [
  fol('Next month: Ireland'),
  // the ledger of sources, the whole height of the page
  set(['How', 'we know'], X, 18, W, 32, 41, { leading: 1.0 }),
  text(['Every story comes from a record that you can look up. Where a record gives only one side, we say so.'], X, 51, W, 26, 1, { size: 12, leading: 1.29, gap: 0, indent: false, hyphens: false }),
  rule(X, 78.5, W, { weight: .6 }), ...list(),
  text(['The lake on pages 4 and 5: NASA, from the space station, 16 June 2020. The map: Natural Earth. The photographs on pages 1 and 2 are from Naguib’s memoir. The drawings are ours.'], X, 429, W, 36, 1, { size: 11, leading: 1.29, gap: 0, indent: false, hyphens: false }),
  // Ireland
  flood(94, 18, 228, 316, RED),
  set(['“The newspapers', 'the following day made', 'reference to a naked player.'], 102, 25, 214, 64, 52, { leading: 1.05, color: INK }),
  head(['I was the one', 'they referred to.”'], 102, 93, 212, 84, { color: WHITE, leading: .98 }),
  pic('n16-kit', 98, 178, 220, 125.7),
  text(['Dublin, 21 November 1920. The match was about ten minutes old, and Thomas Ryan was going to take a free kick, when the shooting began. He told it in his own words thirty-two years later.'], 102, 308, 212, 22, 2, { size: 14, leading: 1.3, gap: 0, indent: false, color: WHITE, gutter: 8, hyphens: false }),
head('Ireland', 94, 338, 118, 48, {}),
  set('Issue 3', 94, 383, 118, 12, 27, { color: RED }),
  text(['Sixteen big pages of true stories, with a map to pin up. After Ireland come Mexico, Iceland, Italy, Peru, India, Kenya and China. Every issue is made to be kept. Ask for the next one where you found this one.'], 94, 397, 112, 40, 1, { size: 14, leading: 1.31, indent: false }),
  note('ALSO NEXT MONTH', 222, 341, 100, 6, { color: RED, size: 10 }),
  set('“I have no knowledge whatever where these jewels are. I only wish I knew.”', 222, 347, 100, 34, 22.5, { leading: 1.07 }),
  note('The minister for Ireland, 1912', 222, 376, 100, 6, { size: 10.6 }),
  set('How do you prove that you are seventy? You remember a storm.', 222, 390, 100, 28, 22.5, { leading: 1.07, color: RED }),
  set('“I am a match for anything else I may meet with here, but this I cannot stand.”', 222, 424, 100, 34, 22.5, { leading: 1.07 }),
  note('An inspector in a hungry year, Christmas Eve 1846', 222, 453, 100, 6, { size: 10.6 }),
];
