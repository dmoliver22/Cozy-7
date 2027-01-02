import { fol, set, text, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
// Wellcome Collection, MS Ethiopian 3 (b23978090), Public Domain Mark: 1,195 x 72 mm, two consecutive owners, "Prayer for protecting suckling infants and their mothers, containing the legend of St. Susenyos". Notes: research_notes/H, 3.
// The tale: this scroll holds it in a short form (Strelcyn 1972, p. 30); wife, son, horse, spear, old woman, garden, devils and oath are our own reading of the photographs (not checked by a reader of Ge'ez). The sister, the tree and the spear through her side from another copy, Budge 1930, pp. 182-185.
// The places where the names stand were read by us on the photographs; no Ge'ez reader has checked them. Not to say: that either woman was a mother; magic; looted; how tall she was; that the demon at the end is Werzelya.
const T = [
  'Saint Susenyos found his wife crying. A demon had come and killed their little son.',
  'The demon was called Werzelya. Some said she was the saint’s own sister. He got on his horse and took his spear. An old woman told him which way she had gone. He found her in a garden, under a tree, with a crowd of devils round her. He got down and prayed with his face to the ground. Then he got up on his horse again, and drove the spear through her side.',
  'Dying, she swore an oath. She would never again go to any place, or to any person, where his name was found.',
  'This is such a prayer. It was written on a strip of skin in the 1700s or 1800s, for babies at the breast and for their mothers. It has the story in it.',
  'The black figure at the foot is a demon too. “Captured demon”, says the catalogue. So is the face on our front page, which comes from a longer scroll.',
  'Two women had this one, first one and then the other. Walatta means “daughter of”. The prayer was made for Walatta Hanna Tekku. The next was Walatta Mikael, so only half of the name had to change. Somebody dipped a pen in black ink and wrote “Mikael” on top of the red. Further down, the first name still stands.',
  'Such a prayer was often made as long as its owner was tall, to protect all of her. This one is only 1.2 metres long. It is printed here at its real size. Lay your arm along it.',
  'Nobody wrote down if it worked. But somebody else wanted it.',
];
export default [
  fol('Ethiopia, 1700s or 1800s'),
  set(['How to', 'catch', 'a demon'], 10, 17, 84, 76, 66, { leading: 1.0 }),
  text(T.slice(0, 3), 10, 96, 82, 133, 1, { size: 15, leading: 1.375 }),
  set(['So people had his', 'name written down,', 'and wore it.'], 10, 230.5, 82, 30, 25, { color: RED, leading: 1.07 }),
  text(T.slice(3), 10, 261, 82, 204, 1, { size: 15, leading: 1.375 }),
  pic('e02-1', 97, 18, 75.8, 374.6),
  pic('e02-2', 174.4, 35.6, 75.46, 412.4),
  pic('e02-3', 251.65, 53.8, 70.35, 411.2),
  rule(173.1, 250.6, 4.2, { thickness: 2.6, color: RED }),
  rule(173.1, 334.2, 5.6, { thickness: 2.6, color: RED }),
  note(['This is one long scroll. To get it onto the page we cut it twice. Read down, then go on at the top of the next piece.'], 255, 18, 67, 30, { size: 11.4 }),
  note(['The two red marks, on the middle piece, show where these stand. Here they are twice as large.'], 97, 394, 75, 17, { size: 11.4, weight: 700 }),
  pic('e02-name', 97, 412, 75, 15),
  note(['Walatta Mikael, new ink over old'], 97, 428, 75, 7, { size: 11.4 }),
  pic('e02-first', 97, 438, 75, 15),
  note(['Walatta Hanna Tekku, still there'], 97, 454, 75, 7, { size: 11.4 }),
];
