import { fol, head, deck, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Source: Hafiz Najib, I'tirafat (Confessions, 1946), ed. Mamduh al-Shaykh, pp. 333-338, 351, 391-406, read on the page; our translation, quotations short. The rest from research_notes/new-look/E, story 1. Notice: al-Mahrusa, 9 April 1916 (p. 402-403): the words that make the face.
// The monastery rests on his own account: said once. The order of that evening: pp. 330-335 (bed first, then the church). The Patriarch: p. 351. His own words on his faith: pp. 297-298 (chapter "The idea of the monastery"): "I am not a Christian", "a man without a creed and without a religion". Nothing else about religions, his ugly general remarks are not quoted. The monks and the Patriarch come out well. Not "nearly a bishop". People lost money. The scar: upper lip, his right side, so on the left as we see it.
const T = { size: 15.4, leading: 1.29, gap: 5 };
const L = (t, x, y, w, h, o = {}) => head([t], x, y, w, h, { color: CREAM, align: 'center', leading: 1.0, ...o });
const n = (t, x, y, w, s, o = {}) => note([t], x, y, w, s * .55, { size: s, align: 'center', color: CREAM, leading: 1.2, ...o });
export default [
  fol('He would like you to believe every word.'),
  head(['He hid from', 'the police', 'as a monk.', 'Then the', 'prosecutor', 'came to', 'church.'], 10, 19, 128, 226, { leading: 1.02, maxSize: 90 }),
  pic('n10-face', 146, 18, 176, 284),
  L('Black hair', 184, 44, 100, 34),
  n('middling forehead', 170, 82, 128, 19),
  L('Eyebrows', 162, 98, 56, 19), L('apart', 256, 98, 38, 21),
  L('honey', 164, 121, 52, 28), L('honey', 252, 121, 52, 28),
  n('one eye, sound', 162, 148, 56, 12.5), n('the other, sound', 250, 148, 56, 12.5),
  L('large', 216, 146, 36, 23), L('nose', 213, 166, 42, 27),
  n('wheat-', 163, 170, 44, 16), n('coloured skin', 162, 178.5, 46, 16),
  n('smallpox marks', 258, 189, 48, 13),
  n('thin moustache', 218, 199, 60, 14.5, { weight: 400 }),
  n('a healed', 168, 194, 44, 20, { weight: 700 }), n('scar', 168, 201.5, 44, 20, { weight: 700 }),
  L('wide mouth', 182, 213, 104, 34),
  n('beard, shaved', 189, 248, 90, 15.5),
  n('Age: 33. Work: teacher.', 154, 280, 160, 13),
  n('Height and build: middling.', 154, 287.5, 160, 13),
  deck('The face is part of how the police described him in 1916. We have found no photograph.', 10, 250, 126, 52, 27, { leading: 1.22 }),
  text(['Some judges from the city were staying the night in the monastery. In their honour the abbot wanted his most learned monk to preach, young Brother Philotheos. Philotheos stayed in bed and said that his kidneys hurt. The abbot said that Christ had hurt more, and handed him his habit.',
    'Oil lamps lit the old church. The monks sat on mats, all in the same black. Philotheos looked the guests over. Beside the judges sat the chief prosecutor, an old friend of his uncle’s, who had known him years before.',
    'Brother Philotheos was Hafiz Najib, a swindler with several convictions and several escapes. We have the story from him, and only from him.',
    'He climbed the pulpit slowly, among many candles. He preached that Christianity and the French Revolution wanted the same things: liberty, equality, brotherhood. The prosecutor stood up. He listened, leaning on the back of his chair, said a few low words to his party and went out. “It is certain that the man recognised me.”',
    'He finished the sermon and waited for the police. He was given dinner instead. The prosecutor had gone to bed tired, he heard, and did not want to be woken. In the morning the guests were gone. He does not say that he ever learned why.',
    'He had come to the monks early in 1908, worn out with running. The idea came from a novel, in which a girl loves the king of France and flees to a convent. There was one difficulty. He was not a Christian. “I am a man without a creed,” he told himself, and went. In one monastery he cut wood and cooked lentils. Then he came to this one, and taught the novices. The Patriarch did not care for learned monks. “You talk too much,” he said. “Off with you, monsieur. Out of my sight.”',
    'So he sent his habit back with a railway porter. In 1912 he was the pious, bearded Sheikh Abdallah. Two books on how to live came out, French ones, it was said, translated by his wife. The papers praised the first. Had he written them himself? “Yes,” he said, “because I wrote what I believe.”',
    'People lost money to him, and he says so. When the police printed his face in words, the newspapers objected: he was older than that, and had changed in everything. Nothing was easier for Hafiz Najib, one historian wrote, than to change it.'], 10, 311, 312, 153, 4, T),
];
