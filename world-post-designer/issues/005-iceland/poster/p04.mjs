import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Ólafur Egilsson. Everything told from his own book: Lítil saga umm herhlaup Tyrkjans á Íslandi 1627, Reykjavík 1852, pp. 10-53 (read in the scan and its text), against the Danish print of 1741 (the date in Marseille, "over twenty" doors, the boy's age). The ransom: Þorsteinn Helgason, Vísindavefurinn 5743; Ásta: Sigfús M. Johnsen, Saga Vestmannaeyja I; the letter of 1633: Már Jónsson, Vísindavefurinn 86353. Notes: research_notes/new-look/E, story 1. English ours.
// Not to say: that he asked the king and was refused; that the boy became a Muslim by choice; that the small ones forgot; "Turks". The cave talk is hearsay. The captain's offer (Heimaey) and the sending home (Algiers) are two moments.
export const T = { size: 17.15, leading: 1.32, gutter: 7, hyphens: false };
export default [
  fol('The long story · five minutes'),
  pic('n04-left', 10, 18, 322, 172, { fold: true }),
  set(['He knocked at more', 'than twenty doors.', 'Nobody let him in.'], 18, 21.5, 300, 88, 72, { color: CREAM, leading: 1.045 }),
  text([
    'It is evening in Marseille, on 7 November 1627, and an old man is going from door to door. He is over sixty. He has almost no money, and he has not taken off his clothes for sixteen weeks. At each house he asks for a bed, and cries. He has tried more than twenty.',
    'His name is Ólafur Egilsson, and in July he was a parish priest on Heimaey, an island off the south coast of Iceland. What follows he wrote down himself.',
    'On 17 July raiders from Algiers landed on the island. They had come for people. They took some 240 of them away to sell, and killed more than thirty. Ólafur fought, and they beat him, and thrust at him with their spears. “What has surprised me most since,” he wrote, “is that they let me live.” They took him with his wife, Ásta, who was expecting a child, their two children and two maids.',
    'The island had a second priest, Jón Þorsteinsson. They found him in a cave by the sea with his household. It is said that he and one of the raiders had these few words.',
  ], 10, 196, 99.4, 266, 1, T),
  set(['“Shouldn’t you be at home in your church?”', '“I was there this morning.”', '“You will not be there tomorrow.”'], 116.3, 195.5, 205.7, 46, 33.4, { color: RED, leading: 1.2 }),
  text([
    'And they killed him.',
    'The captain looked at Ólafur and saw an old man. He could go. But Ásta heard it, and begged him in tears not to leave her. “I promised it gladly,” he wrote, “as you may imagine.” He had been free for as long as that took to say.',
    'On board, the raiders hung old sails round the family to make them a room. Ólafur had time to look. People had told him about such men, so he put it right. They have, he wrote, “hands and feet like human beings”. They have nails, not claws. No knives stick out of their elbows, no fire burns in their eyes, and they do not spit poison. They drank only water. They made much of the small children. The ones who had done most of the killing were Europeans who had joined them.',
    'On 30 July the baby came. Ólafur baptised him himself, half in secret. When the raiders heard a child cry they came crowding in to see, and two of them gave him old shirts. His father called him Jón, after the priest in the cave.',
    'In Algiers they were walked to the market. The captain might pick any two. Then the ruler took every eighth. He chose Ólafur’s son, a boy of nine. “Father,” the boy said, “they must do with my body what they like. But my soul I shall keep for my good God.” “I shall remember it as long as I live,” his father wrote.',
    'Ásta and the two small ones went to another house. The baby was given a cradle. Then a price was named: twelve hundred silver dollars. Somebody would have to ask the King of Denmark for it, and they chose the old man.',
    '“On 20 September I was called,” he wrote. “When we came to the house where my wife was, I was barely allowed, for all my humbling myself, to say goodbye to her and the children, who were deathly ill by then. I might not speak ten words more with her. Then I was torn from her, with a tyrant’s harshness.”',
  ], 116.3, 244, 205.7, 218, 2, T),
];
