import { fol, flood, head, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// James Dawson, Australian Aborigines, Melbourne 1881, preface pp. iii-iv and pp. 72-74 (read in the scan's text). Notes: research_notes/P, 2.2.
// Not to say: why the chief was strict (Dawson does not say); that a thousand were counted (it is Dawson's reckoning); that the stick was the original (a copy the chief made); the other survivors' names as white people gave them.
const T = [
  'Nobody was allowed to make puns when Kaawirn Kuunawarn was in the room.',
  'This was in the west of Victoria, in the years before 1881. James Dawson and his daughter were making a book of the languages of that country, and a group of Aboriginal people had agreed to help. They shared out the questions fairly. Every word had to be approved by all of them before it was written down. It took years. Some of them knew four languages, besides English.',
  'They also liked a joke. Somebody would hear a word and could not resist a pun on it. Then “the sedate old chief, Kaawirn Kuunawarn, at once reproved the wag”, and the work went on.',
  'Dawson does not say why he was so strict. But in another place in the book he describes a piece of wood.',
  'Long ago, when he was a very young chief, Kaawirn Kuunawarn wanted three other peoples to meet his own at a swamp by the Hopkins River. So he sent them an invitation, cut into a spear-thrower. A circle was the camp. A small hand meant a meeting, because in his language one word, munya, was both. And each notch was a person. Dawson saw the copy that the chief had made for him, and reckoned that there must have been a thousand.',
  'That was just before white settlers took the country. Now the chief was over sixty. Of all the people who had come to his meeting, Dawson wrote, “there are only four individuals now alive”. Kaawirn Kuunawarn was one of them.',
  'In 1971 land at Framlingham, on the same river, was handed over to its Aboriginal residents. People live there still.',
  'The book came out in 1881, with his photograph in the front. It does not say what the puns were.',
];
export default [
  fol('Western Victoria, about 1835 to 1881'),
  flood(10, 18, 312, 447, INK),
  head(['The chief called a thousand people together,', 'and lived to see only four left.'], 18, 24, 296, 66, { color: CREAM, leading: 1.04 }),
  pic('k12-chief', 18, 88, 155, 222.5),
  text(T, 181, 87, 133, 246, 1, { size: 15.1, leading: 1.35, color: CREAM }),
  pic('k12-notches', 18, 337, 296, 98),
  note(['Our drawing: one mark for each person. The four in white were alive when the book was made.', 'Above: Kaawirn Kuunawarn, chief of the Kirrae Wuurong. His name means Hissing Swan. Photograph from James Dawson, Australian Aborigines, 1881. We have kept Dawson’s spelling.'], 18, 441, 296, 20, { size: 11.6, color: CREAM }),
];
