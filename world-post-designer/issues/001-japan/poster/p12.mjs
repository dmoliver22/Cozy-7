import { fol, head, set, text, note, pic } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/B, story 3 and R6. 明和続後神異記, in 大神宮叢書 vol. 4 (NDL 1239779, frame 244), read. Late May 1771. "He crossed the river", not "swam". Silver, not gold. Not "it prayed".
// The doubt and "about a hundred years": Nishina Kunio, 犬の伊勢参り (2013), through the library answer cited in the notes.
export default [
  fol('Two minutes. For anybody who has ever been thrown out.'),
  head(['A dog went on a pilgrimage, alone.', 'He came home rich.'], 10, 18, 312, 98, { leading: .98 }),
  pic('n12-collar', 10, 82, 312, 280),
  text(['At noon, late in May 1771, word ran through the town beside the great shrine of Ise. A dog had come on pilgrimage.',
    'He was small, white with red patches, and nobody was with him. Round his neck hung a wooden tag with a man’s name on it. At a tea house by the bridge they were giving rice balls to pilgrims, so they gave him one. He ate it with the rest. Then he ran straight to the Outer Shrine. He drank where the pilgrims wash, walked up to the main hall and lay down flat before it.',
    'Dogs were strictly forbidden there. But this was no common dog, says a book of the time. The shrine men picked him up gently, tied a charm to his neck and let him go.',
    'At the Inner Shrine they thought that some children were playing a joke. They drove him out with sticks. So he went round by the south, crossed the river, and lay down in front of that hall too. This time they let him be.',
    'He spent the night at an inn. Before dawn he barked until they opened the door, and was off.',
    'All along the road people had given him coppers. When there were several hundred, somebody thought of the weight on his neck, and changed them for small balls of silver. Nobody robbed him. No other dog bit him. He got home, they say.',
    'Lone dogs were seen on that road for about a hundred years. Did they know where they were going? They did not need to. People saw a dog walking by himself, decided that he was a pilgrim, and fed him as far as the next village.'], 37, 90, 258, 132, 3, { size: 14.6, leading: 1.33, gap: 7 }),
  set(['Takada', 'Zenbei'], 68, 270, 58, 26, 30, { leading: 1.02 }), note('His owner, of a village near Kyoto.', 68, 293, 44, 12, { size: 10.4 }),
  set(['Outer', 'Shrine'], 168, 270, 50, 26, 30, { leading: 1.02 }), note('The charm they tied to his neck there.', 168, 293, 42, 12, { size: 10.4 }),
  set(['Small', 'silver'], 271, 270, 50, 26, 30, { leading: 1.02 }), note('His coppers, changed to save his neck.', 271, 293, 46, 12, { size: 10.4 }),
  pic('n12-legs', 10, 364, 312, 89.72),
  note('The road to Ise from a dog’s height. These pilgrims are walking through a guidebook of 1797. Of the dog himself we have found no picture.', 10, 456, 312, 5, { size: 9.6 }),
  note('Print: Ise sangū meisho zue, National Diet Library, Japan. The collar is drawn by The World Post from the words of the old book.', 10, 460.8, 312, 4.2, {}),
];
