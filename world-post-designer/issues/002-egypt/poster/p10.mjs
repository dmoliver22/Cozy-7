import { fol, head, deck, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Source: Hafiz Najib, I'tirafat (Confessions, 1946), ed. Mamduh al-Shaykh, pp. 333-338, 351, 391-406, read on the page; our translation, quotations short. The rest from research_notes/new-look/E, story 1. Notice: al-Mahrusa, 9 April 1916 (p. 402-403): the words that make the face.
// The monastery rests on his own account: said early. Nothing about religions, his ugly general remarks are not quoted. The monks and the Patriarch come out well. Not "nearly a bishop". People lost money. The scar: upper lip, his right side, so on the left as we see it.
const T = { size: 16, leading: 1.29, gap: 5 };
const L = (t, x, y, w, h, o = {}) => head([t], x, y, w, h, { color: CREAM, align: 'center', leading: 1.0, ...o });
const n = (t, x, y, w, s, o = {}) => note([t], x, y, w, s * .55, { size: s, align: 'center', color: CREAM, leading: 1.2, ...o });
export default [
  fol('He would like you to believe every word.'),
  head(['A wanted', 'man hid as', 'a monk. They', 'made him', 'preach to the', 'prosecutor.'], 10, 19, 128, 196, { leading: 1.02 }),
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
  n('a healed scar', 170, 200, 40, 14, { color: RED, weight: 700 }),
  L('wide mouth', 182, 213, 104, 34),
  n('beard, shaved', 189, 248, 90, 15.5),
  n('Age: 33. Work: teacher.', 154, 280, 160, 13),
  n('Height and build: middling.', 154, 287.5, 160, 13),
  deck('This is how the Cairo police described him in 1916. We have found no photograph. By then he had already been a monk, a rich gentleman and a holy man.', 10, 224, 126, 80, 22, { leading: 1.22 }),
  text(['Oil lamps lit the old church, mats covered the floor, and the monks all stood in the same black. Some judges from the city were staying the night. In their honour the abbot wanted his most learned monk, young Brother Philotheos, to preach. Philotheos looked the guests over. Beside the judges sat the chief prosecutor, and he had known him since he was a boy.',
    'He said that his kidneys hurt. The abbot said that Christ had hurt more.',
    'Brother Philotheos was Hafiz Najib, a swindler with several convictions and several escapes. The story is his own. He printed it in 1946, and we have found no other record of that night.',
    'He climbed the pulpit slowly, among many candles. He preached that Christianity and the French Revolution wanted the same things: liberty, equality, brotherhood. The prosecutor stood up. He listened, leaning on the back of his chair, said a few low words to his party and went out. “It is certain that the man recognised me.”',
    'He finished the sermon and waited for the police. He was given dinner instead. The prosecutor had gone to bed tired, he heard, and did not want to be woken. In the morning the guests were gone. He never learned why.',
    'He had come to the monks early in 1908, worn out with running. He cut wood, cooked lentils and taught the novices. One man saw through him, the Patriarch. “You talk too much,” he said. “Off with you, monsieur. Out of my sight.”',
    'So he posted his habit back and took rooms in a Cairo hotel as a rich gentleman, until a drunken friend gave him away. In 1912 he was the pious, bearded Sheikh Abdallah. Two books on moderation and the aim of life came out under his wife’s name, from the French, and were much praised. There was no French original. Had he written them himself? “Yes, because I wrote what I believe.”',
    'People lost money to him, and he says so. When the police printed his face in words, the newspapers laughed. Nothing was easier for Hafiz Najib than to change it.'], 10, 311, 312, 153, 4, T),
];
