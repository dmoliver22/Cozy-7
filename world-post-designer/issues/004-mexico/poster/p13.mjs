import { lines } from './read-widths.mjs';
import { fol, head, set, text, note, pic, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Source: Patricia Galeana, La correspondencia entre Benito Juarez y Margarita Maza, 2014, pp. 38-78 (letters of 1865-67, free; read in the archive.org text; every line below found there by the editor); the landing, La Concordia, 16 July 1867 (pp. 81-83); the funeral, the booklet of newspaper articles, January 1871. Our English. Notes: research_notes/new-look/C, section 4.
// Not to say: "very ugly but very good" (no source); "foundling"; that the boys lie in her garden. "Carbajal's" boys: the envoy's sons.
const INTRO = 'Mexico, 1865. A French army has put an emperor in the capital, and President Benito Juárez is governing from the far north. His wife, Margarita Maza, is in New York with the children. Two of the boys have died, eight months apart.';
const LAST = 'In July 1867 the French were gone, and an American steamer brought her into the harbour of Veracruz by moonlight. They had three and a half years together. When she died, on 2 January 1871, the president himself, the papers said, laid her in the coffin.';
const ITEMS = [
  ['10 November 1865', '“The want of my children is killing me. From the moment I get up I have them before me.”'],
  ['29 November', '“I should like you to tell me what size your shirts are. It is on the collar. Tell me, so that when somebody goes from here I can send you some, even if it is only six, because I think you can have no clothes left . . . Receive the heart of the young lady who is about to turn forty.”'],
  ['He answers, 5 January 1866', '“My shirts have no numbers, because they were taken off when I sent the collars to be mended. Do not worry. I still have clothes.”', 1],
  ['8 March', '“Beno [their son] wants you to send him some postage stamps, because all the children here have their collections, and they have asked him for one of Mexico.”'],
  ['16 March', '“Since my children died I dream of them every night, some nights of one and some nights of the other, so that not even asleep do I rest . . . Sometimes, when I am alone, I call them. I say their names.”'],
  ['He writes the same day', '“Only one grave illness is attacking me, and there is no cure for it: the sixty that I shall turn in a week.”', 1],
  ['28 March, after a party at the White House', '“You will see in the Herald that I was elegantly dressed, with many diamonds. It is not true. All my elegance was a dress that you bought me in Monterrey . . . Try to send a person who can think.” (In place of his two envoys. One was paying for his sons’ hotels.) “The boys too, I think, are not even related to the people who invented gunpowder . . . I have taken up enough of your time with my foolishness, which will go in at one ear and out at the other.”'],
  ['13 April', '“Do not trouble about the illness that threatens you . . . I too have turned forty, and well and truly turned, for it shows on me everywhere.”'],
  ['11 July', '“You know that I am not afraid of the road or of anything, and what I want is to be with you.”'],
  ['11 January 1867', '“Every day that passes seems to me a century.”'],
];
const S = 15.1, LD = 1.31, L = S * .3528 * LD, CW = 98.6, X = [10, 116.7, 223.4], TOP = 264, BREAK = ['16 March', '13 April'], GAP = 2.3, DH = 5.4;
const out = []; let c = 0, y = TOP + lines(INTRO, CW, S) * L + GAP;
for (const [d, q, his] of ITEMS) { const h = lines(q, CW, S) * L; if (BREAK.includes(d)) { console.log('p13 column', c, 'ends', y.toFixed(1)); c++; y = TOP; }
  out.push(note([d], X[c], y, CW, 6, { size: 10.2, color: his ? RED : INK, weight: 700 }), text([q], X[c], y + DH, CW, h + 2, 1, { size: S, leading: LD, indent: false, gap: 0, color: his ? RED : INK })); y += DH + h + GAP; }
console.log('p13 last column', c, 'ends', y.toFixed(1));
export default [
  fol('The president’s wife, in her own words'),
  pic('m13-juarez', 10, 18, 312, 240),
  set(['In the middle', 'of a war, the', 'president’s', 'wife asked for', 'his shirt size.'], 20, 26, 160, 150, 77, { color: WHITE, leading: 1.0 }),
  set(['“My shirts have', 'no numbers.”'], 20, 219, 110, 24, 27, { color: WHITE, leading: 1.08 }),
  note(['Benito Juárez by Ramón Casas, in charcoal, for a book of 1905. The red is ours.'], 20, 247, 84, 9, { size: 9.4, color: CREAM }),
  text([INTRO], X[0], TOP, CW, lines(INTRO, CW, S) * L + 2, 1, { size: S, leading: LD, indent: false, gap: 0 }),
  text([LAST], X[2], y + 6, CW, 463 - y - 6, 1, { size: 20, leading: 1.36, indent: false, gap: 0 }),
  ...out,
];
