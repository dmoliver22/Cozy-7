import { fol, flood, head, set, text, note, pic, CREAM, INK, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/B, story 1 and its second round. Kōda Shigetomo, 大塩平八郎 (1910, NDL 991732), read; Mori Ōgai's appendix (1914). Map: Kōda's own, frame 158.
// Kōda doubts that the gift was pure charity (pp. 214–217): hence the message. One carver, strips of five or six characters. He got into the hiding place by a threat. Smoke, not an explosion. Not "the fire caused the hunger".
const L = { font: 'label', size: 10.5, leading: 1.3, color: CREAM };
export default [
  fol('Three minutes. The page beside it will calm you down.'),
  flood(10, 18, 312, 447, INK),
  pic('n10-burnt', 104, 100, 218, 289.4),
  head(['He sold his books to feed the hungry.', 'Then he set the city on fire.'], 18, 25, 296, 76, { color: CREAM, leading: .98 }),
  text(['Ōshio Heihachirō is selling every book he owns. He is a retired police inspector, and he keeps a school in Osaka. It is 1837. Rice costs more than five times what it used to, and the officials go on shipping it to the shogun in Edo.',
    'He gives the money to ten thousand households. Each gets enough for about four litres of rice. With it comes a message: if there is a fire in Tenma, run to Master Ōshio.',
    'He means to light that fire himself. “If you come late,” he writes to the villages, “all the rich men’s rice and gold will be ash in the fire.” He has the letter cut in strips, five or six characters wide, so that the carver cannot tell what he is carving. Two pupils, 16 and 18, print it by night.',
    'On 25 March, at four in the morning, the same two pupils give him away.'], 18, 104, 86, 150, 1, { size: 14.2, leading: 1.36, color: CREAM, weight: 500 }),
  set('10,000', 18, 266, 92, 26, 74, { color: CREAM }), note('households he had helped.', 18.6, 293, 80, 8, { ...L, size: 13 }),
  set('12,578', 18, 305, 92, 26, 74, { color: RED }), note('households he burned out.', 18.6, 332, 80, 8, { ...L, size: 13 }),
  note('Everything red on the map had burned by the night of 26 March 1837.', 18.6, 348, 74, 14, L),
  note('Map: Kōda Shigetomo, 1910, National Diet Library, Japan. The red is ours, inside his line.', 18.6, 364, 74, 10, { ...L, size: 8.4 }),
  note('The castle', 299.5, 336, 22, 7, { ...L, size: 11.5 }),
  text(['He can wait no longer. At seven he sets fire to his own house and marches on the rich merchants. By four in the afternoon it is over. He has lost three men and the battle. Nobody on the other side is even wounded.',
    'But the fire burns until the next night. On the open ground before the castle, women in childbirth crouch in washtubs.',
    'Ōshio runs, and then he comes back into the city that is hunting him. A cloth-printer and his wife take him in, because otherwise, he says, he will burn the house down with everybody in it.',
    'Their maid goes home and talks. Every day they carry off rice for the gods, she says, and not one grain comes back. Her town belongs to the governor of Osaka castle.',
    'On 1 May the governor’s men stand round the house. “A man called Heihachirō,” one shouts, “and a coward!” “I am coming out now,” says Ōshio. Powder smoke blows through the cracks. They break in. The room is burning, and he is dead by his own blade.',
    'The two pupils were paid fifty pieces of silver each.'], 18, 392, 296, 70, 3, { size: 13.8, leading: 1.34, gap: 8, color: CREAM, weight: 500 }),
];
