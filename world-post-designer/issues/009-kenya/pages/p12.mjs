// Issue 009 · page 12 · THE KEYS OF FORT JESUS · custom: the fort drawn three times, with a dot for each person left inside, right across the page; above it the story
// and the plan of 1635 in colour; below it, in a long box, the rice of 1729. (Rebuilt after the first review.)
// Sources (V5, Q3-Q4; the pages read again in the scan's text, 30 Dec 2026):
// - C. R. Boxer and Carlos de Azevedo, Fort Jesus and the Portuguese in Mombasa, 1593-1729 (London, 1960): 58-60 (seven ships from Muscat, 13 March 1696; 3,000 men;
//   orders to admit only Christians; fifty Portuguese soldiers; 2,500 armed men; "a Christian king they had never seen"); 61 (Prince Dau of Faza); 63-64 (the
//   survivors; brother and mother; "in short, dry, and resolute words"); 65 (the note at midnight; "a trick"; the keys refused); 68 ("a brutal and tactless man";
//   sailed 19 January 1698; the fleet left Goa 21 November with "the Prince of Faza"); 69-71 (the fifteen; the last night; white cloths; the general; the dates of the
//   fleet: 14 or 20 December).
// - The rice: the chronicle of Mombasa in W. F. W. Owen, Narrative of Voyages (New York, 1833) vol. 1 pp. 249-52 n. [OCR]; the same in Guillain, Documents (Paris, 1856)
//   vol. 1 pp. 614-18. Boxer 77-81: handed over 16 March 1728; an April day in 1729; surrender in October; sailed 26 November 1729; he does not mention the rice.
// - The plan: António Bocarro and Pedro Barreto de Resende, Livro das plantas de todas as fortalezas..., 1635, public library of Évora, seen in the library's own small copy
//   (1,024 px); the full-size copy is on the list for the user.
// Not printed: "two days" as a fact; 15 March; fifty women; every Portuguese dead; the feast as Easter; the blown-up treasure hunters; the first prince; the red coat.
const STORY = `One midnight in September 1697 a messenger came out of Fort Jesus, in Mombasa, to a Portuguese warship that had just fought its way in to save it. He carried a note from Prince Dau of Faza, a Swahili town up the coast. The governor was dead, it said. So were nearly all his men. The prince was holding the fort for the King of Portugal. Those left alive in it were seventeen Swahili, four other Africans, a few women and a Portuguese boy of eleven.
The officers thought that it was a trick.
It was true. Eighteen months before, seven ships had come from Oman, in Arabia, with 3,000 men to throw the Portuguese out. The governor had fifty soldiers. He had orders to let nobody but Christians inside the walls, and he let the townspeople in all the same. Nearly all of them were Swahili Muslims, and they held the walls for a Christian king whom none of them had ever seen. Then fever and hunger did what the guns had not.
Prince Dau had better reasons than most to give up. His brother was in the enemy’s camp. His mother was the enemy’s hostage. He was offered good terms, more than once, and refused them “in short, dry, and resolute words”.
When the rescuers came ashore he held out the keys. Their commander would not take them. The prince had saved the fort, he said, and must stay its governor. And so he did, until a new one was sent: “a brutal and tactless man”, in the words of the historian C. R. Boxer. The prince left in disgust, and most of the Swahili went with him.
By 12 December 1698 there were fifteen people in the fort. The governor, who was ill, told an enslaved boy to go out for herbs. The boy said that he would be caught. “If they take you, tell them that I am waiting for them,” said the governor. “If they are coming tomorrow, they may as well come today.”
They came that night.
A fleet was on its way with 1,200 men, and Prince Dau was on board. It was too late by a day, or by a week: the records disagree. The victors had hung white cloths over the broken walls, and from out at sea the fort looked as good as new. The general decided that it must have fallen long ago. The prince urged him to go in, or at least to find out. The fleet turned round.`;
const RICE = `The Portuguese got the fort back in 1728, and before long the town wished that they had not. Mombasa’s own chronicle lists the wrongs. The soldiers made the leading people wait on them. They threw stones at people at prayer. They turned men out of their houses and kept the wives.
So some of the townspeople went to the fort with a friendly warning. An army was coming from Oman again, they said. Would it not be wise to have all the rice ready? The garrison’s store was still in the husk. Share it out, they said, and we will pound it for you.
The Portuguese shared it out. “Every one who had received any paddy to beat out,” says the chronicle, “kept the rice.”
Then came a Portuguese feast day, and most of the garrison went out to it. The town rose and killed them. By the end of the year the rest had given up the fort and sailed away. “Then the people,” says the chronicle, “seized the keys of the fort, and every tribe placed a man of their own in it, that nothing of what was in it should be lost.”
Portuguese papers tell of the rising and the surrender. They do not mention the rice.`;
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE KEYS OF FORT JESUS', sub: 'Mombasa, 1696 to 1729' } },
    { add: { type: 'headline', x: 10, y: 36, w: 312, h: 32, size: 75, leading: 1, text: 'The prince who held the keys' } },
    { add: { type: 'body', x: 10, y: 71, w: 154, h: 171, columns: 3, gutter: 4, size: 11, leading: 1.38, justify: false, dropcap: true, text: STORY } },
    { add: { type: 'image', x: 168, y: 71, w: 154, h: 107, img: 'p12-map', fit: 'cover',
      caption: 'Mombasa in 1635, sixty years before the siege: the fort, the town beside it, and palm trees behind.',
      credit: 'ANTÓNIO BOCARRO AND PEDRO BARRETO DE RESENDE · PUBLIC LIBRARY OF ÉVORA · PUBLIC DOMAIN' } },
    { add: { type: 'headline', x: 168, y: 186, w: 154, h: 48, size: 42, leading: 1.04, color: '#B5121B', text: '“If they are coming tomorrow, they may as well come today.”' } },
    { add: { type: 'body', x: 168, y: 235, w: 154, h: 7, columns: 1, size: 11, leading: 1.3, justify: false, dropcap: false, text: 'The last governor of Fort Jesus, on his last evening, 12 December 1698' } },
    { add: { type: 'kicker', x: 10, y: 246, w: 312, h: 5, color: '#B5121B', text: 'HOW MANY WERE LEFT INSIDE · ONE DOT IS ONE PERSON, THE RED ONES ARE PORTUGUESE' } },
    { add: { type: 'image', x: 10, y: 254.5, w: 312, h: 104, img: 'p12-inside', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'box', x: 10, y: 363, w: 312, h: 82, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 16, y: 367, w: 92, h: 5, color: '#B5121B', text: 'THIRTY YEARS LATER' } },
    { add: { type: 'headline', x: 16, y: 373.5, w: 94, h: 22, size: 47, leading: 1.0, text: 'The rice trick' } },
    { add: { type: 'image', x: 16, y: 399, w: 93.33, h: 40, img: 'p12-mortar', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 115.33, y: 367.5, w: 200.67, h: 74, columns: 3, gutter: 5, size: 11, leading: 1.38, justify: false, dropcap: false, text: RICE } },
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p12-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
