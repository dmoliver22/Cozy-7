import { fol, flood, head, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Next month, all four read at source (issues/003-ireland/research_notes): Thomas Ryan, witness statement 783, Bureau of Military History, signed 20 January 1953, pp. 34-38: his two sentences, "the following day" cut. The rebuilt Issue 003 must carry: Ryan, the jewels (Birrell, Commons, 12 December 1912, vol. 45, cols. 747-8), the pension and the Big Wind (Shields and Fitzgerald, 1989), Captain Wynne's letter of Christmas Eve 1846 (O'Rourke, ch. VIII).
// Not said: "the government made the Big Wind the official test". The clothes (art/n16_kit.py) carry no badge and no team colours: we do not know them. The answers in mirror writing lie behind the frame on page 15 (art/n15_light.py): do not move them.
const HK = [
  ['1, 2', 'Muhammad Naguib, “I Was President of Egypt”, 1984; the newspaper Youm7, 2017.'],
  ['3', 'The Cairo drug police report for 1939; al-Jabarti, who saw the balloon; Quatremère, 1845; a slab of limestone in the British Museum, EA 5634; Hansard, 1968.', 6],
  ['4, 5', 'Ahmed Idris’s own words to Youm7; Maher Habbob, in the journal Dotawo, 2026.'],
  ['6', 'Nabawiyya Musa, “My History, by My Pen”.'],
  ['7', 'The twins’ petitions, now in London and Paris, as printed by Kenyon, Milligan and Brunet de Presle.'],
  ['8, 9', 'The papyri that Grenfell and Hunt dug up, most of them from the rubbish heaps of Oxyrhynchus. The letters that Nelson’s fleet took in 1798. The papers of a synagogue, the Cairo Geniza, in Cambridge. And letters printed by Milligan, Crum, Karabacek and Khan.'],
  ['10', 'Hafiz Najib, “Confessions”, 1946, and the newspaper al-Mahrusa, 9 April 1916, as quoted there.'],
  ['11', 'Griffith, 1909. The papyrus is in Manchester.'],
  ['12', 'Khaled Fahmy’s work in the state archives, 1998, and three men who were there: Wilde, Lane and the doctor Clot Bey.'],
  ['13', 'Her will and two more papers from the Geniza, through Princeton. Our translation.'],
  ['14', 'Edward Lane’s book on the Cairo of the 1830s; Grenfell and Hunt again. The amounts in the recipe are ours.'],
  ['15', 'Hercher’s edition of the book, 1863, and the scrap printed by Grenfell and Hunt, 1916. “Am I to be sold?” is our translation.'],
  ['16', 'Ireland’s Bureau of Military History, statement 783; Hansard, 12 December 1912; Captain Wynne’s letter, in O’Rourke, 1875; Shields and Fitzgerald on the storm, 1989.'],
];
const S = 11.4, LD = 1.25, L = S * .3528 * LD, X = 10, W = 74, IN = 13, n = t => lines(t, W - IN, S);
const list = () => { const o = []; let y = 63.5; for (const [p, t, k] of HK) { const h = (k || n(t)) * L; o.push(text([p], X, y, IN, L + 2, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }), text([t], X + IN, y, W - IN, h + 2, 1, { size: S, leading: LD, gap: 0, indent: false, hyphens: false })); y += h + 2.2; } console.log('p16 list ends', y.toFixed(1)); return o; };
export default [
  fol('Next month: Ireland'),
  // the ledger of sources, the whole height of the page
  set(['How we know'], X, 18, W, 16, 36, { leading: 1.0 }),
  text(['Every story comes from a record that you can look up. Where a record gives only one side, we say so.'], X, 34, W, 24, 1, { size: 12, leading: 1.27, gap: 0, indent: false, hyphens: false }),
  rule(X, 60, W, { weight: .6 }), ...list(),
  text(['Pictures. Pages 1, 2: Naguib’s memoir. 3: the drug police report. 4, 5: NASA, from the space station, 16 June 2020. 6: the cover of Musa’s memoir. 7: drawn after the Papyrus of Ani. 8, 9: Natural Earth. 11: Griffith’s plates. The other drawings are ours.'], X, 370, W, 38, 1, { size: 11, leading: 1.25, gap: 0, indent: false, hyphens: false }),
  rule(X, 410, W, { weight: .6 }),
  note('Page 15, seen from behind:', X, 412, W, 6, { size: 10.6 }), pic('n16-answers', X, 428, 74, 30),
  // Ireland
  flood(94, 18, 228, 316, RED),
  head(['The papers wrote of', 'a naked player.', '“I was the one', 'they referred to.”'], 102, 24, 212, 152, { color: WHITE, leading: 1.03, maxSize: 104 }),
  pic('n16-kit', 98, 180, 220, 125.7),
  text(['Dublin, 21 November 1920. The match was about ten minutes old, and Thomas Ryan was going to take a free kick, when the shooting began. He told it in his own words thirty-two years later. The rest is in Issue 3.'], 102, 308, 212, 22, 2, { size: 14.4, leading: 1.3, gap: 0, indent: false, color: WHITE, gutter: 8, hyphens: false }),
  head('Ireland', 94, 338, 108, 46, {}),
  set('Issue 3', 94, 379, 108, 12, 27, { color: RED }),
  text(['Sixteen big pages of true stories, with a map to pin up. After Ireland come Mexico, Iceland, Italy, Peru, India, Kenya, China, Australia and Ethiopia. Every issue is made to be kept. Ask for the next one where you found this one.'], 94, 393, 102, 46, 1, { size: 14, leading: 1.31, indent: false }),
  note('ALSO NEXT MONTH', 210, 341, 112, 6, { color: RED, size: 10 }),
  set(['How do you prove', 'that you are seventy?', 'You remember a storm.'], 210, 346, 112, 40, 33, { leading: 1.06, color: RED }),
  set('“I have no knowledge whatever where these jewels are. I only wish I knew.”', 210, 389, 112, 26, 22, { leading: 1.07 }),
  note('The minister for Ireland, 1912', 210, 415, 112, 6, { size: 10.6 }),
  set('“I am a match for anything else I may meet with here, but this I cannot stand.”', 210, 426, 112, 26, 22, { leading: 1.07 }),
  note('A captain watches hungry women in a turnip field, 1846', 210, 451.5, 112, 11.5, { size: 10.6, leading: 1.34 }),
];
