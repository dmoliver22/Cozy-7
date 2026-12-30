// Issue 009 · page 12 · THE KEYS OF FORT JESUS · custom: the story over a calendar of thirty-three squares, and the island of Mombasa
// in 1636, the full width, at the foot of the page, with the prince's words on the black water. Right: the rice of 1729 in a tall box.
// Sources (V5, Q3-Q4; the pages read again in the scan's text, 30 Dec 2026):
// - C. R. Boxer and Carlos de Azevedo, Fort Jesus and the Portuguese in Mombasa, 1593-1729 (London, 1960): 58-60 (the ships from
//   Muscat sighted 11 March 1696, in on the 13th; orders to admit only Christians; fifty Portuguese soldiers; 2,500 armed men;
//   3,000 "alleged" in the moat; "a Christian king they had never seen"); 61 (Prince of Faza, seventeen; Prince Dau his cousin; the
//   governor dies 23 October); 63-64 (June 1697; 20 July; 28 August; the survivors; brother and mother; "in short, dry, and
//   resolute words"); 65 (the note at midnight; "a trick"; the keys refused; the letter of 18 November 1698, tr. Boxer);
//   68 ("a brutal and tactless man"; sailed 19 January 1698; the fleet left Goa 21 November with "the Prince of Faza"); 69-71 (the last
//   night; white cloths; the general; the dates of the fleet: 14 or 20 December).
// - The rice: the chronicle of Mombasa in W. F. W. Owen, Narrative of Voyages (New York, 1833) vol. 1 pp. 249-52 n. [OCR]; the same in
//   Guillain, Documents (Paris, 1856) vol. 1 pp. 614-18. Boxer 77-81: handed over 16 March 1728; an April day in 1729; surrender in October;
//   sailed 26 November 1729; he does not mention the rice.
// - The map: Bocarro and Rezende, Livro do Estado da India, 1636 (British Museum in 1960; now the British Library [from memory: the
//   credit names the book only]), from Boxer's plate; the book's fold closed by us.
// Not printed: "two days" as a fact; 15 March; fifty women; every Portuguese dead; the feast as Easter; the blown-up treasure hunters.
const STORY = `One midnight in September 1697 a messenger came out of Fort Jesus, in Mombasa, to a Portuguese warship that had just fought its way in to save it. He carried a note from Prince Dau of Faza. The governor was dead. So were nearly all his men. The prince was holding the fort for the King of Portugal, with seventeen Swahili, four other Africans, a few women and a Portuguese boy of eleven. The officers thought it was a trick.
It was true. The Portuguese had built the fort a century before, to hold the coast. In March 1696 seven ships from Oman, in Arabia, arrived with 3,000 men to throw them out. The governor had fifty soldiers, and orders to let nobody but Christians inside the walls. He let the townspeople in all the same: 2,500 who could carry arms, nearly all of them Swahili Muslims. They held the walls for a Christian king whom none of them had ever seen.
The first Prince of Faza was seventeen. He stood wherever the danger was greatest until he was killed. His cousin Dau took his place. Then fever and hunger did what the guns had not. By June 1697 four Portuguese men were alive. In July the besiegers rushed the walls before dawn and lost eighty men; women helped to beat them back. In August the last commander died, asking those who were left to be faithful to the end.
Prince Dau had better reasons than most to give up. His brother was in the enemy’s camp, and his mother was the enemy’s hostage. He was offered good terms, more than once, and refused them “in short, dry, and resolute words”.
When the rescuers did come ashore, in the dark, Dau held out the keys. Their commander would not take them. The prince had saved the fort, he said, and must stay its governor.
The siege went on, with some spirit. One Portuguese officer wore a red coat by day and a white one by night, to give the enemy a better target. When the besiegers captured a boat with the government’s letters in it, they stood below the walls and read them out in good Portuguese, making fun of the orders. They had a point, the fort’s chronicler admitted: some of the orders “were indeed laughable”.
It did not last. In January 1698 a new governor was named, “a brutal and tactless man”, in the words of the historian C. R. Boxer. The prince and most of the Swahili left in disgust. The fort held out for eleven months more. By 12 December there were fifteen people in it. The governor, who was ill, told an enslaved boy to go out for herbs. The boy said that he would be caught. “If they take you, tell them that I am waiting for them,” said the governor. “If they are coming tomorrow, they may as well come today.” They came that night, and by the next morning it was over.
A fleet was on its way, with 1,200 men, and Prince Dau was on board. It came too late: by a day, says one record; by a week, says another. The victors had hung white cloths over the broken walls. From out at sea the general thought that they looked as good as new, so he decided that the fort must have fallen long ago, and turned round. The prince urged him to go in, or at least to find out what had happened. He would not.`;
const RICE = `The Portuguese got the fort back in 1728, and before long the town wished that they had not. Mombasa’s own chronicle lists the wrongs. The soldiers made the leading people wait on them. They threw stones at people at prayer. They turned men out of their houses and kept the wives.
So some of the townspeople went to the fort with a friendly warning. An army was coming from Oman, they said. Would it not be wise to have all the rice ready? The garrison’s store was still in the husk. Share it out, they said, and we will pound it for you.
The Portuguese shared it out. “Every one who had received any paddy to beat out,” says the chronicle, “kept the rice.”
Then came a Portuguese feast day, and most of the garrison went out to it. The town rose and killed them. By the end of the year the rest had given up the fort and sailed away. “Then the people,” says the chronicle, “seized the keys of the fort, and every tribe placed a man of their own in it, that nothing of what was in it should be lost.”
Portuguese papers tell of the rising and the surrender. They do not mention the rice.`;
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE KEYS OF FORT JESUS', sub: 'Mombasa, 1696 to 1729' } },
    { add: { type: 'headline', x: 10, y: 36.5, w: 206.67, h: 17, size: 46, leading: 1, text: 'The prince who held the keys' } },
    { add: { type: 'deck', x: 10, y: 55, w: 206.67, h: 12, size: 13, text: 'A Portuguese fort on the coast of Kenya, with hardly a Portuguese alive in it, was saved by a Swahili prince. A year later he came back to save it again, and was too late.' } },
    { add: { type: 'body', x: 10, y: 70, w: 206.67, h: 145, columns: 4, gutter: 4, size: 9.8, leading: 1.38, justify: false, dropcap: true, text: STORY } },
    { add: { type: 'box', x: 220.67, y: 37, w: 101.33, h: 177, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 224.67, y: 40, w: 93.33, h: 5, color: '#B5121B', text: 'THIRTY YEARS LATER' } },
    { add: { type: 'headline', x: 224.67, y: 46.5, w: 93.33, h: 22, size: 26, leading: 1.02, text: 'And how the town got them back' } },
    { add: { type: 'image', x: 224.67, y: 68.5, w: 93.33, h: 40, img: 'p12-mortar', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 224.67, y: 110.5, w: 93.33, h: 102.5, columns: 2, gutter: 4, size: 9.4, leading: 1.38, justify: false, dropcap: false, text: RICE } },
    { add: { type: 'kicker', x: 10, y: 217, w: 312, h: 5, color: '#B5121B', text: 'THIRTY-THREE MONTHS · HOW MANY WERE LEFT INSIDE · IN RED, THE MONTHS WHEN PRINCE DAU WAS GOVERNOR' } },
    { add: { type: 'image', x: 10, y: 225, w: 312, h: 33, img: 'p12-months', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'image', x: 10, y: 261, w: 312, h: 184, img: 'p12-map', fit: 'cover',
      caption: 'Mombasa in 1636, sixty years before the siege: an island in a ring of water, with Fort Jesus at its left-hand end, the town beside it, and trees behind.',
      credit: 'BOCARRO AND REZENDE, LIVRO DO ESTADO DA INDIA, 1636 · PUBLIC DOMAIN' } },
    { add: { type: 'headline', x: 16, y: 407.5, w: 108, h: 18, size: 19.5, leading: 1.1, color: '#ffffff', text: '“Loyalty counted for more with me than ambition or maternal love.”' } },
    { add: { type: 'body', x: 16, y: 426.5, w: 100, h: 5, columns: 1, size: 9.4, leading: 1.3, justify: false, dropcap: false, color: '#ffffff', text: 'Prince Dau to the King of Portugal, 18 November 1698' } },
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p12-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
