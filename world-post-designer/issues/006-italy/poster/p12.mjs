import { fol, flood, set, text, note, pic, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Seven Italian votive paintings in the Wellcome Collection, London (Public Domain Mark). Every date and name is read from the paintings themselves; Agata Paladino's words as recorded by the Wellcome. Henry Alford, Letters from Abroad, London 1865, p. 102. Notes: research_notes/new-look/F, story 1.
// Not to say: that the Madonna saved them (they said so); that all of them come from Sant'Agostino; which king; that the boy of 1848 lived or died.
const R = (w, h, W) => W * h / w, f = (img, x, y, w, h) => [flood(x - 1.3, y - 1.3, w + 2.6, h + 2.6, INK), pic(img, x, y, w, h)];
const cap = (t, x, y, w, h, c = 1, s = 12.6) => text(Array.isArray(t) ? t : [t], x, y, w, h, c, { size: s, leading: 1.27, color: CREAM, hyphens: false, indent: true, gutter: 6 });
const LH = R(2000, 1443, 196);
export default [
  fol('Italy, 1843 to 1895. Thank-you letters, painted.'),
  flood(10, 18, 312, 447, RED),
  set(['Would you pay a painter to paint', 'the worst moment of your life?'], 18, 22, 296, 46, 57, { color: CREAM, leading: 1.06 }),
  text(['If you thought that heaven had saved you, this was how you said thank you. The picture hung in church, for everybody to see.'], 18, 69, 298, 9.5, 1, { size: 14.8, gap: 0, color: CREAM, indent: false, hyphens: false }),
  ...f('n12-latini', 19.3, 81, 196, LH),
  cap(['Rome, 28 August 1895. Clemente Latini, aged 35, is at work on a bridge over the Tiber. Under the bridge, on the right, he is still in the air. Nobody on the bridge seems to have noticed. Only the man in the boat has seen him, and throws up his arms.', 'Somebody has glued a letter to the painting. It says that he crashed on to the barges, broke a leg and a good deal else, and was carried off on a bier. “And now”, thanks to the Madonna, “he finds himself perfectly in health.”'], 18, 226, 198.6, 47, 2),
  ...f('n12-oxcart', 224.7, 81, 88, R(1000, 996, 88)),
  cap('8 January 1848. A boy lies between a gig and a hay cart in Via Tordinona. His hat has rolled under the gig.', 223.4, 171.5, 90.6, 17),
  ...f('n12-cart', 224.7, 193.5, 88, R(1000, 614, 88)),
  cap('No name, no date. One man throws up his hands. The other keeps hold of the reins.', 223.4, 250, 90.6, 17),
  ...f('n12-birth', 19.3, 267.5, 100.5, 74.3), ...f('n12-ernesto', 129.5, 267.5, 69.7, 74.3), ...f('n12-lucia', 208.9, 267.5, 96.8 + 7, 74.3),
  cap('24 November 1871. Her child has come too early, and she is dying. Under the picture they wrote: “A wonder worked by God”.', 18, 345, 103, 17),
  cap('27 October 1866. Ernesto Jacovacci is 23 months old.', 128.2, 345, 72, 17),
  cap('Lucia Manconi had a bad foot. It is all that we know about her. She too was grateful.', 207.6, 345, 106, 17),
  ...f('n12-king', 19.3, 369, 143, R(1300, 837, 143)),
  cap(['27 May 1843. Agata Paladino goes up to a carriage to beg a favour of the King. (Italy still had more than one.) The folding step strikes her. She falls under the carriage, and her daughter falls with her. In Italian a favour and a grace are one word: grazia. She had asked the King for one. She got it from somebody else.', 'In 1864 an English churchman saw a church in Rome with almost a whole side covered in such pictures, “from near the pavement to near the roof”. These seven are in London now, in the Wellcome Collection. On three of them you can find the letters P.G.R., per grazia ricevuta: for grace received.'], 169.5, 367.2, 144.5, 97, 2, 14.8),
];
