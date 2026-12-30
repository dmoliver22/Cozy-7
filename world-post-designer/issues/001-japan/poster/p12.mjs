import { fol, head, text, note, pic } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/B, story 3 and R6. 明和続後神異記, in 大神宮叢書 vol. 4 (NDL 1239779, frame 244), read. Late May 1771. "He crossed the river", not "swam". Silver, not gold. Not "it prayed".
// The doubt and "about a hundred years": Nishina Kunio, 犬の伊勢参り (2013), through the library answer cited in the notes.
export default [
  fol('Two minutes. For anybody who has ever been thrown out.'),
  head(['A dog went on a pilgrimage, alone.', 'He came home rich.'], 10, 18, 312, 98, { leading: .98 }),
  pic('n12-collar', 10, 82, 312, 383),
  text(['At noon, late in May 1771, word ran through the town beside the great shrine of Ise. A dog had come on pilgrimage.',
    'He was small, white with red patches, and nobody was with him. At a tea house by the bridge they were giving rice balls to pilgrims, so they gave him one. He ate it with everybody else. Then he ran, straight as a line, to the Outer Shrine. He drank where the pilgrims wash, walked up to the main hall and lay down flat in front of it.',
    'Dogs were strictly forbidden there. But this was no common dog, says a book of the time. The shrine men picked him up gently, tied a charm to his neck and let him go.',
    'At the Inner Shrine they thought that some children were playing a joke. They drove him out with sticks. So he went round by the south, crossed the river, and lay down in front of that hall too. This time they let him be.',
    'He spent the night at an inn. Before dawn he barked until they opened the door, and was off.',
    'All along the road people had given him coppers. When there were several hundred, somebody thought of the weight on his neck, and changed them for small balls of silver. Nobody robbed him. No other dog bit him. He got home, they say.',
    'Lone dogs were seen on that road for about a hundred years. Did they know where they were going? They did not need to. People saw a dog walking by himself, decided that he was a pilgrim, and fed him as far as the next village.'], 37, 90, 258, 132, 3, { size: 14.6, leading: 1.33, gap: 7 }),
  note(['His owner’s name:', 'Takada Zenbei, of a village near Kyoto.'], 99, 436, 28, 26, { size: 9.6 }),
  note(['A charm from the', 'Outer Shrine.'], 182, 426, 34, 12, { size: 9.6 }),
  note('His coppers, changed for silver.', 285, 270, 34, 14, { size: 9.6 }),
  pic('n12-ladles', 224, 334, 72, 100.3),
  note('The gate where he went in, in a book of 1830. So many pilgrims came that year that their ladles made a hill.', 224, 437, 96, 14, { size: 9.6 }),
  note('The collar is drawn by The World Post from the words of the old book. Print: National Diet Library, Japan.', 224, 453, 96, 10),
];
