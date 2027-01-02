import { fol, head, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Wellcome Collection, MS Ethiopian 3 (b23978090), Public Domain Mark: 1,195 x 72 mm, two consecutive owners, "Prayer for protecting suckling infants and their mothers, containing the legend of St. Susenyos". Notes: research_notes/H, 3. The tale's ending: Budge 1930, pp. 182-185.
// The three places where the names stand were read by us on the photographs; no Ge'ez reader has checked them. Not to say: that either woman was a mother; magic; looted; how tall she was; that the demon at the end is Werzelya.
const T = [
  'Somebody dipped a pen in black ink and wrote “Mikael” on top of a name that stood there in red.',
  'In Ethiopia, Walatta means “daughter of”. This prayer was made for Walatta Hanna Tekku. The next woman who had it was Walatta Mikael, so only half of the name had to change. Further up, the new half is squeezed in underneath. Further down, the first name was left as it was.',
  'That is all we know about the two women. The Wellcome Collection in London has the scroll now. It was written in the 1700s or 1800s.',
  'What it is for, it says itself. Its first two prayers bind devils. The last and longest is for babies at the breast, and for their mothers.',
  'It tells a story. Saint Susenyos had a little son, and the demon Werzelya came and killed him. The saint asked his wife why she was crying. Then he got on his horse and took his spear. In another copy the dying demon swears never to go where his name is found. So people had his name written down, and wore it.',
  'The black figure at the very end is a demon too. “Captured demon”, says the catalogue. So is the face on our front page, from another scroll.',
  'Such a prayer was often made as long as its owner was tall, to protect all of her. This one is only 1.2 metres long, and the catalogue does not say why. We have printed it at its real size. Lay your arm along it.',
  'Nobody wrote down if it worked. But somebody else wanted it.',
];
export default [
  fol('Ethiopia, 1700s or 1800s'),
  set(['One woman’s', 'name is', 'written over', 'another', 'woman’s on', 'this prayer'], 10, 15, 90, 116, 45, { leading: 1.03 }),
  text(T, 10, 134, 82, 331, 1, { size: 14.6, leading: 1.375 }),
  pic('e02-1', 97, 18, 75.8, 374.6),
  pic('e02-2', 174.4, 35.6, 75.46, 412.4),
  pic('e02-3', 251.65, 53.8, 70.35, 411.2),
  note(['This is one long strip. To get it onto the page we cut it twice. Read down, then go on at the top of the next piece.'], 255, 18, 67, 30, { size: 11.4 }),
  note(['Look for these two. Here they are twice as large.'], 97, 397, 75, 11, { size: 11.4, weight: 700 }),
  pic('e02-name', 97, 409, 75, 15),
  note(['Walatta Mikael, new ink over old'], 97, 425, 75, 7, { size: 11.4 }),
  pic('e02-first', 97, 436, 75, 15),
  note(['Walatta Hanna Tekku, still there'], 97, 452, 75, 7, { size: 11.4 }),
];
