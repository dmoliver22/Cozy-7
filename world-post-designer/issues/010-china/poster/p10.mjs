import { fol, head, deck, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/Q, story 1 with its SECOND ROUND (Y, D, B, W, S, T as listed there). Nearly all of it is Li Yulin's own telling, so the deck says so.
// Do not say that they set out for Beijing, that Cui knew, that the two were alive as he passed, that Li was nearly shot, or that the cranes would have saved a number.
export default [
  fol('Two minutes. It will stay with you.'),
  pic('n10-beam', 10, 18, 312, 447),
  head(['The ambulance left the wounded behind,', 'and passed the driver’s own front door.'], 18, 24, 296, 72, { color: INK, leading: .98 }),
  deck('The night Tangshan fell, 28 July 1976, as it was told by the man in the next seat.', 18, 90, 296, 14, 22, { align: 'center' }),
  text(['At 03:42 the city fell down. Li Yulin, of the miners’ union, got out of his house alive, and ran for the mine in his underpants. At one place the way divided. Two hundred metres to the right was his parents’ house, and his eldest son was staying there. Li went left.',
    'The mine was flat too. There was no light and no telephone. Then a red ambulance came in at the gate. The driver, Cui Zhiliang, was about twenty-eight. He had been out on the night shift. Turn round, said Li, and come with me. They had to find a telephone that worked. Two more men got in.',
    'The road took them past Cui’s own house. A wife and a baby not yet eight months old lived there. He drove on, said Li, “without a moment’s hesitation”.'], 32, 110, 268, 56, 3, { size: 14.6, leading: 1.32, gap: 8 }),
  text(['Every office in the city was down. “Uncle Li,” said Cui, “wherever you tell me to go, I’ll go.” West, said Li. In the villages people saw an ambulance, and ran to it with their wounded. It did not take them. “This car is carrying a message!” shouted Li. There was no hospital left to take them to.',
    'At last they saw a telephone, at a factory gate, and asked for a line to Beijing. “You’re in Beijing already,” said the old gatekeeper.',
    'It was after eight when they found the right door. Li went in to the leaders of China in the torn coat kept for mending the car. “Tangshan is flat!” he said. “Quick, save Tangshan!”'], 70, 171, 192, 66, 3, { size: 14.6, leading: 1.32, gap: 8 }),
  text(['He asked for soldiers, doctors and mine rescuers. One of the leaders asked after his family. He had come straight out, he said, and straight here.',
    'His parents were dead, and his son. More than 240,000 people were dead. So were Cui’s wife and the baby. He learned it, said Li, twenty days later. “Nothing can bring back my wife and child,” Cui told a reporter in 2006. “But I have no regrets.”'], 105, 244, 122, 66, 2, { size: 14.6, leading: 1.32, gap: 8 }),
  note('The mine’s ambulance was a red Yuejin with a siren that was cranked by hand. The ruins are drawn, and are no real street. Drawn by The World Post.', 18, 447, 96, 14, { color: CREAM }),
];
