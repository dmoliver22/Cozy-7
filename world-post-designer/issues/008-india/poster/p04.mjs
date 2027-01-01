import { fol, set, text, note, pic, rule, RED, INK } from '../../../scripts/poster-kit.mjs';
// Pondicherry, 29 June 1748. The Private Diary of Ananda Ranga Pillai, vol. 5, Madras 1917, pp. 78-87 (p. 85 on the scan, the rest in the text layer), p. 91 (the wall); the portrait and its tale: vol. 1, 1904, frontispiece and introduction. Notes: research_notes/new-look/G, story 2.
// Not to say: that Madame lost the battle; that the guide was certainly a spy; that nobody was hurt; that the mirror tale is true; that he wrote every day.
const P = [
  'It was evening in Pondicherry, a French town on the coast of south India, and some thirty officers, clerks and councillors were standing round Governor Dupleix. France was at war with England. And the next town along the coast, English Cuddalore, was his, he told them.',
  '“Have you heard the news, Ranga Pillai?” the governor’s wife called out joyfully to his chief agent. She had not spoken to him for a year.',
  'Ananda Ranga Pillai had heard two kinds of news. In the morning the governor had told him that the town was taken. Madame had arranged it all with her own spies. Then, three times that day, people who came in by road had told him another story. The soldiers had climbed the wall on ladders in the night, and the English had been waiting for them. The army had thrown away its arms and run. One had shot himself rather than be caught. Many were hurt, and many had been robbed, and left with hardly a rag.',
  'Now the governor had a new report. Yes, his men had been beaten last night. But this morning, in revenge, they had gone back and taken the town after all! A clerk had climbed onto the hospital roof and seen clouds of smoke through a telescope.',
  'He was still talking joyfully about his wife’s cleverness when two men came in from the army: Antony, who kept the horses, and a kettledrummer. Were our people in Cuddalore? the governor asked them. No, they said. They did not know where our people were.',
];
const Q = [
  'So said Madame, in Tamil, and went to her room. The governor wrung his hands. “What news! what cursed news!” he said, and went out by the south door. Ranga Pillai went out by the opposite one.',
  'That night he wrote in his diary why he had said so little. If he had contradicted the governor and been wrong, he would have suffered for it. “And, if I had proved right, I should have gained nothing.”',
];
export default [
  fol('Pondicherry, Saturday 29 June 1748'),
  set(['The governor was still enjoying his victory', 'when the drummer came home without the army.'], 10, 19, 312, 44, 44, { leading: 1.14 }),
  text(P, 10, 65, 104, 288, 1, { size: 15.5, leading: 1.38, indent: true }),
  set(['“Liar! how dare you', 'say such things?”'], 10, 355, 104, 26, 32, { color: RED, leading: 1.07 }),
  text(Q, 10, 384, 104, 81, 1, { size: 15.5, leading: 1.38, indent: true }),
  pic('n04-pillai', 124, 66, 198, 248.8),
  set(['“In half an hour there', 'would be a hundred', 'different reports.”'], 124, 321, 198, 62, 50, { color: RED, leading: 1.07 }),
  note('Ananda Ranga Pillai, on how far to trust the news', 124, 382, 198, 8, { size: 13, color: INK, weight: 700 }),
  rule(124, 395, 198, { thickness: .5 }),
  set(['This man looked in the mirror and saw a painting.'], 124, 400.5, 198, 13, 28),
  text(['Or so his family told it. A French merchant painted this portrait in secret, and hung it where the bedroom mirror had been. Ranga Pillai, half undressed for the night, looked up and saw himself in quite different clothes.'], 124, 416, 198, 48, 1, { size: 17.4, leading: 1.37, indent: false, gap: 0 }),
];
