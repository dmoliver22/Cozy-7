import { fol, flood, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// James Dawson, Australian Aborigines, Melbourne 1881, preface pp. iii-iv and pp. 72-74 (read in the scan's text). Notes: research_notes/P, 2.2.
// How people died: Dawson, pp. 60-61 (the epidemics "resembling small-pox" of about 1830 and 1847, a Hopkins River man marked by it about 1844, "a considerable slaughter of the natives ... by the white men"); Ian Clark, Scars in the Landscape, 1995, through Wikipedia, Girai wurrung ("Dispossession from their land led to starvation"; killings at Tampirr, 1839, and by Bolden, October 1841).
// Framlingham: the land handed over on 1 July 1971 (Wikipedia). Not to say: why the chief was strict (Dawson does not say); that a thousand were counted (it is Dawson's reckoning); that the stick was the original (a copy the chief made); how any one of the thousand died; the other survivors' names as white people gave them.
const T = [
  'Nobody was allowed to make puns when Kaawirn Kuunawarn was in the room.',
  'This was in the west of Victoria, in the years before 1881. James Dawson and his daughter were making a book of the languages of that country, and a group of Aboriginal people had agreed to help. Every word had to be approved by all of them before it was written down. Some of them knew four languages, besides English.',
  'They also liked a joke. Somebody would hear a word and could not resist a pun on it. Then “the sedate old chief, Kaawirn Kuunawarn, at once reproved the wag”, and the work went on.',
  'Dawson does not say why he was so strict. But in another place in the book he describes a piece of wood.',
  'Long ago, when he was a very young chief, Kaawirn Kuunawarn wanted three other peoples to meet his own at a swamp by the Hopkins River. So he sent them an invitation, cut into a spear-thrower. A circle was the camp. A small hand meant a meeting, because in his language one word, munya, was both. And each notch was a person. Dawson saw the copy that the chief had made for him, and reckoned that there must have been a thousand.',
  'Now the chief was over sixty. Epidemics had passed through that country, settlers had taken it, and there had been “a considerable slaughter of the natives” by white men. Of all who had come to his meeting, Dawson wrote, “there are only four individuals now alive”. He was one of them.',
  'The book came out with his photograph in the front. It does not say what the puns were.',
];
export default [
  fol('Western Victoria, about 1835 to 1881'),
  flood(10, 18, 312, 447, INK),
  set('1,000', 15, 14, 168, 88, 226, { color: CREAM, leading: 1 }),
  set(['people came when', 'the chief called.', 'He lived to see', 'only 4 remain.'], 184, 24, 134, 84, 49.5, { color: CREAM, leading: 1.1 }),
  pic('k12-chief', 18, 112, 155, 196),
  note(['Kaawirn Kuunawarn, chief of the Kirrae Wuurong. His name means Hissing Swan. From James Dawson’s book, Australian Aborigines, 1881. We have kept Dawson’s spelling.'], 18, 311, 155, 20, { size: 11.6, color: CREAM }),
  text(T, 181, 110, 133, 226, 1, { size: 15.1, leading: 1.35, color: CREAM }),
  pic('k12-notches', 18, 341, 296, 98),
  note(['Our drawing: one mark for each person, by Dawson’s reckoning. The four in white were alive when the book was made.', 'In 1971 land at Framlingham, on the same river, went back to its Aboriginal community, which is still there.'], 18, 445, 296, 16, { size: 11.6, color: CREAM }),
];
