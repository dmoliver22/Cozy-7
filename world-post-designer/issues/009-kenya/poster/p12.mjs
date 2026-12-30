import { fol, flood, head, set, text, note, pic, INK, RED, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Four minutes. One siege, one practical joke.'),
  head(['The Portuguese lost this fort twice.', 'The second time, it was the rice.'], 10, 17, 312, 66),
  flood(92, 84, 230, 246),
  pic('n12-rice', 92, 84, 230, 246),
  set('“If they are coming tomorrow, they may as well come today.”', 163, 139, 92, 88, 40, { color: CREAM, leading: 0.96 }),
  note('The last governor, on his last evening, 12 December 1698', 162, 231, 92, 6, { color: CREAM }),
  note('Rice at actual size, laid out on the plan of the fort by The World Post', 96, 323, 150, 5, { color: CREAM }),
  head(['[red]The first time[/]', 'it was hunger'], 10, 84, 60, 30),
  text([
    'One midnight in September 1697 a messenger came out of Fort Jesus, in Mombasa, to a Portuguese warship that had just fought its way in to save it. He carried a note from Prince Dau of Faza, a Swahili town up the coast. The governor was dead, it said, and so were nearly all his men. The prince was holding the fort for the King of Portugal, with sixteen other Swahili, four other Africans, a few women and a Portuguese boy of eleven.',
    'The officers thought that it was a trick.',
    'It was true. Eighteen months before, seven ships had come from Oman, in Arabia, with 3,000 men. The governor had fifty soldiers. He had orders to let nobody but Christians inside the walls, and he let the townspeople in all the same. Nearly all of them were Muslims, and they held the walls for a Christian king whom none of them had ever seen. Then fever and hunger did what the guns had not.',
    'The prince had better reasons than most to give up. His brother was in the enemy’s camp. His mother was the enemy’s hostage. He refused every offer “in short, dry, and resolute words”.',
    'When the rescuers came ashore he held out the keys. Their commander would not take them. The prince had saved the fort, he said, and must stay its governor. So he did, until a new one was sent: “a brutal and tactless man”, says the historian C. R. Boxer. The prince left in disgust, and most of the Swahili went with him.',
    'By 12 December 1698 there were fifteen people inside. The governor, who was ill, told a boy to go out for herbs. The boy said that he would be caught. Then tell them that I am waiting, said the governor. They came that night.',
  ], 10, 111, 76, 278, 1, { size: 12.4, leading: 1.3 }),
  pic('p12-map', 10, 398, 76, 49.86),
  note('Mombasa in 1635, with the fort at the lower left. António Bocarro and Pedro Barreto de Resende, for the King of Portugal. Public Library of Évora.', 10, 449.5, 76, 15),
  head('[red]The second time[/] it was rice', 92, 335, 230, 34),
  text([
    'The Portuguese got the fort back in 1728, and before long the town wished that they had not. Mombasa’s own chronicle lists the wrongs. The soldiers made the leading people wait on them. They threw stones at people at prayer. They turned men out of their houses and kept the wives.',
    'So some of the townspeople went to the fort with a friendly warning. An army was coming from Oman again, they said. Would it not be wise to have all the rice ready? The garrison’s store was still in the husk. Share it out, they said, and we will pound it for you.',
    'The Portuguese shared it out. “Every one who had received any paddy to beat out,” says the chronicle, “kept the rice.”',
    'Then came a Portuguese feast day, and most of the garrison went out to it. The town rose and killed them. By the end of the year the rest had given up the fort and sailed away. The people “seized the keys”, and every tribe put a man of its own inside, “that nothing of what was in it should be lost”.',
    'Portuguese papers tell of the rising and the surrender. They do not mention the rice.',
  ], 92, 372, 230, 92, 3, { size: 14.2, leading: 1.31, gutter: 7 }),
];
