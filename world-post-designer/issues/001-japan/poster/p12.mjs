import { fol, set, text, note, pic } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/B, story 3 and R6. 明和続後神異記, in 大神宮叢書 vol. 4 (NDL 1239779, frame 244), read. Late May 1771. "He crossed the river", not "swam". Silver, not gold. Not "it prayed".
// The doubt and "about a hundred years": Nishina Kunio, 犬の伊勢参り (2013), through the library answer cited in the notes. Why people sent dogs: Taniguchi Kengo, 犬の日本史 (2012), pp. 147-148, through the same answer; Bungei Shunju, bunshun.jp/articles/-/53484. Said of some owners, never of this one.
const L = { size: 10, leading: 1.3 };
export default [
  fol('For anybody who has ever been thrown out.'),
  set(['A dog went', 'on a pilgrimage,', 'alone. He came', 'home with silver.'], 10, 17.5, 206, 116, 80, { leading: 1.0 }),
  pic('n12-collar', 214, 18, 108, 222),
  set(['Takada', 'Zenbei'], 217, 238, 32, 18, 20, { leading: 1.02 }), note('His owner, of a village near Kyoto.', 217, 254.5, 31, 16, L),
  set(['Outer', 'Shrine'], 255, 238, 32, 18, 20, { leading: 1.02 }), note('The charm they tied to his neck there.', 255, 254.5, 29, 16, L),
  set(['Small', 'silver'], 291, 238, 31, 18, 20, { leading: 1.02 }), note('His coppers, changed to save his neck.', 291, 254.5, 31, 16, L),
  text(['At noon, late in May 1771, word ran through the town beside the great shrine of Ise. A dog had come on pilgrimage.',
    'He was small, with red and white patches, and nobody was with him. Round his neck hung a wooden tag with a man’s name on it. At a tea house by the bridge they were giving rice balls to pilgrims, so they gave him one. He ate it there among them. Then he ran straight to the Outer Shrine, drank where the pilgrims wash, walked up to the main hall and lay down flat.',
    'Dogs were strictly forbidden there. But this was no common dog, says a book of the time. The shrine men picked him up gently, tied a charm to his neck and let him go.',
    'At the Inner Shrine they thought that some children were playing a joke, and drove him out with sticks. So he went round by the south, crossed the river, and lay down in front of that hall too. This time they let him be.',
    'All along the road people had given him coppers. When there were several hundred, somebody thought of the weight on his neck, and changed them for small balls of silver. Nobody robbed him. No other dog bit him. And so he came home, they say.',
    'Lone dogs were seen on that road for about a hundred years. Some owners, too old or too frail to go, sent the dog instead. Some people have thought that the shrine’s agents made such stories up. But dogs like him are in the records of several places.',
    'They need not have known where they were going. People saw a dog walking by himself, decided that he was a pilgrim, and fed him as far as the next village.'], 10, 141, 196, 178, 2, { size: 15.6, leading: 1.35, gap: 8 }),
  pic('n12-legs', 10, 322, 312, 129.9),
  note('The road into Ise from a dog’s height. These people are walking through a guidebook of 1797. Of the dog himself we have found no picture.', 10, 454.5, 312, 5, { size: 9.6 }),
  note('Print: Ise sangū meisho zue, National Diet Library, Japan. The collar is drawn by The World Post from the words of the old book.', 10, 460, 312, 4.2, {}),
];
