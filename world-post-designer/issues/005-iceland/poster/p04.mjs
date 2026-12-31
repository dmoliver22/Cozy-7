import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Ólafur Egilsson. Everything told from his own book: Lítil saga umm herhlaup Tyrkjans á Íslandi 1627, Reykjavík 1852, pp. 10-53 (read in the scan and its text), against the Danish print of 1741 (the date in Marseille, "over twenty" doors, the boy's age). The ransom: Þorsteinn Helgason, Vísindavefurinn 5743; Ásta: Sigfús M. Johnsen, Saga Vestmannaeyja I; the letter of 1633: Már Jónsson, Vísindavefurinn 86353. Notes: research_notes/new-look/E, story 1. English ours.
// Not to say: that he asked the king and was refused; that the boy became a Muslim by choice; that the small ones forgot; "Turks". The cave talk is hearsay. The captain's offer (Heimaey) and the sending home (Algiers) are two moments.
export const T = { size: 17, leading: 1.32, gutter: 7, hyphens: true };
export default [
  fol('The long story · ten minutes'),
  pic('n04-left', 10, 18, 322, 172, { fold: true }),
  set(['He knocked at more', 'than twenty doors.', 'Nobody let him in.'], 18, 21.5, 300, 88, 72, { color: CREAM, leading: 1.045 }),
  text([
    'It is evening in Marseille, on 7 November 1627, and an old man is going from door to door. He is over sixty. He has almost no money, and he has not taken off his clothes for sixteen weeks. At each house he asks for a bed, and cries. He has tried more than twenty.',
    'His name is Ólafur Egilsson, and in July he was a parish priest on Heimaey, an island off the south coast of Iceland. What follows he wrote down himself.',
    'On 17 July raiders from Algiers landed on the island. They had come for people. They took some 240 of them away to sell, and killed about 34. Ólafur fought, and they beat him, and thrust at him with their spears. “What has surprised me most since,” he wrote, “is that they let me live.” They took him with his wife, Ásta, who was about to have a child, his two others, and two maids.',
    'The island had a second priest, Jón Þorsteinsson. They found him in a cave by the sea with his household. It is said that one of them asked him, “Shouldn’t you be at home in your church?”',
    '“I was there this morning.”',
    '“You will not be there tomorrow.” And they killed him.',
    'The captain looked at Ólafur and saw an old man. He could go. But Ásta heard it, and begged him in tears not to leave her. “I promised it gladly,” he wrote, “as you may imagine.” He had been free for as long as that took to say.',
    'On board, the raiders hung old sails round the family to make them a room, and lamps burned in it night and day. Ólafur had time to look. People had told him about such men, so he put it right. They have “hands and feet like human beings”, he wrote. They have nails, not claws. No knives stick out of their elbows, no fire burns in their eyes, and they do not spit poison. They drank only water. They made much of the small children. The ones who had done most of the killing were Europeans who had joined them.',
    'On 30 July the baby came. Ólafur baptised him himself, half in secret. When the raiders heard a child cry they came crowding in to see, and two of them gave him old shirts. His father called him Jón, after the priest in the cave.',
    'In Algiers they were walked to the market. The captain might pick any two. Then the ruler took every eighth. He chose Ólafur’s eldest boy, who was nine in one printing of the book and eleven in another. “Father,” the boy said, “they must do with my body what they like. But my soul I shall keep for my good God.” “I shall remember it as long as I live,” his father wrote.',
    'Ásta and the two small ones went to another house. The baby was given a cradle. Then a price was named: twelve hundred dollars, for each of them in one printing, for all of them in the other. Somebody would have to ask the King of Denmark for it, and they chose the old man. On 20 September they sent the father home for the money. He begged, and was allowed to say goodbye. His wife and the children were deathly ill. He might not say ten words more to her.',
    'On the ship out of Algiers he was so thirsty that he stole the water put out for the lions and the apes. He landed at Livorno, in Italy, and set out on foot for Germany, until an old widow, who had given him a bed for the night, begged him to turn back: the soldiers ahead were killing every traveller. He walked back. In the town he asked for help. Let Luther help you, they said.',
  ], 10, 196, 312, 266, 3, T),
];
