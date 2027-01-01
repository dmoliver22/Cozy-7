import { fol, set, text, note, pic, RED, INK } from '../../../scripts/poster-kit.mjs';
// Pondicherry, 29 June 1748. The Private Diary of Ananda Ranga Pillai, vol. 5, Madras 1917, pp. 78-87 (p. 85 on the scan, the rest in the text layer), p. 91 (the wall); the portrait and its tale: vol. 1, 1904, frontispiece and introduction. Notes: research_notes/new-look/G, story 2.
// Not to say: that Madame lost the battle; that the guide was certainly a spy; that nobody was hurt; that the mirror tale is true; that he wrote every day.
const P = [
  '“Our people took Cuddalore last night,” said the governor. It was the morning of 29 June 1748, in Pondicherry, a French town on the coast of south India. France was at war with England, and Cuddalore, the next town along, was English. Governor Dupleix was overjoyed. His wife had arranged it all with her own spies. The king of France would honour her for this, he thought, and so would the Emperor in Delhi.',
  'Ananda Ranga Pillai, his chief agent, said whatever would please him. Then he went off to his own office, and there he heard the rest. The soldiers had climbed the town wall on ladders in the night. The English had been waiting for them. The army had fled.',
  'That evening the governor sent for him again. Yes, his men had been beaten last night. But this morning, in revenge, they had gone back and taken the town after all! A clerk had climbed onto the hospital roof and seen clouds of smoke through a telescope. Some thirty officers, clerks and councillors stood about. “Have you heard the news, Ranga Pillai?” Madame Dupleix called to him joyfully. She had not spoken to him for a year.',
  'He had heard it. But before he could tell her what, a horse-keeper called Antony came in from the army with a kettledrummer. Were our people in Cuddalore? asked the governor. No, they said. They did not know where our people were.',
  '“Liar! how dare you say such things?” said Madame, in Tamil, and went to her room. The governor wrung his hands. “What news! what cursed news!” he said, and went out by the south door. Ranga Pillai went out by the opposite one.',
  'Men had been killed that night and many were hurt. Many who got away had been robbed, and left with hardly a rag. But the two who came in had a comfort for the governor. “We have escaped,” they told him, “because God designs greater fortune for you.”',
  'Ranga Pillai kept a diary for some twenty-five years. That night he put down why he had only dropped hints. If he had contradicted the governor and been wrong, he would have suffered for it. “And, if I had proved right, I should have gained nothing.”',
];
export default [
  fol('Pondicherry, Saturday 29 June 1748'),
  set(['Two men came back from the battle', 'that the governor said they had won.'], 10, 19, 312, 46, 51, { leading: 1.08 }),
  text(P, 10, 72, 104, 393, 1, { size: 15.2, leading: 1.365, indent: true }),
  pic('n04-pillai', 124, 73, 198, 248.8),
  set(['“In half an hour there', 'would be a hundred', 'different reports.”'], 124, 330, 198, 70, 55, { color: RED, leading: 1.07 }),
  text(['Ananda Ranga Pillai, on how far to trust the news. His family told a story about this portrait. A French merchant, they said, painted it in secret and hung it where the bedroom mirror had been. Ranga Pillai, half undressed for the night, looked up and saw himself in quite different clothes.'], 124, 412, 198, 52, 1, { size: 16.6, leading: 1.36, indent: false, gap: 0 }),
];
