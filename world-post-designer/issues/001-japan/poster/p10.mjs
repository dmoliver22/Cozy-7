import { fol, flood, head, set, text, note, pic, CREAM, INK, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/B, story 1 and its second round. Kōda Shigetomo, 大塩平八郎 (1910, NDL 991732), read; Mori Ōgai's appendix (1914). Map: Kōda's own, frame 158.
// Kōda doubts that the gift was pure charity (pp. 214–217): hence the message. One carver, strips of five or six characters. He got into the hiding place by a threat. Smoke, not an explosion. Not "the fire caused the hunger".
const L = { font: 'label', size: 10.5, leading: 1.3, color: CREAM }, plate = (s, x, y, w) => [flood(x, y, w, 8.4, INK), note(s, x, y + 1.9, w, 6, { ...L, size: 11.5, align: 'center' })];
export default [
  fol('The governor who hunted him is on the page beside, catching snow.'),
  flood(10, 18, 312, 447, INK),
  pic('n10-burnt', 110, 103, 212, 281.43),
  head(['He sold his books to feed the hungry.', 'Then he set fire to the city.'], 18, 25, 296, 76, { color: CREAM, leading: .98 }),
  text(['Ōshio Heihachirō is selling every book he owns. He is a retired police inspector, and he keeps a school in Osaka. It is 1837. Rice costs more than five times what it used to, and the officials go on shipping it to the shogun in Edo.',
    'He gives the money to ten thousand households. With the money comes a message: if there is a fire in Tenma, run to Master Ōshio.',
    'He means to light that fire himself. “If you come late,” he writes to the villages, “all the rich men’s rice and gold will be ash in the fire.” He has already had the letter cut in strips, so that the carver cannot tell what he is carving. Two pupils, 16 and 18, printed it by night.',
    'On 25 March, at four in the morning, the same two pupils give him away.',
    'He can wait no longer. One of his best pupils is killed at the school that morning, on his orders. At seven he sets fire to his own house and marches on the rich merchants. By four in the afternoon it is over. He has lost three men and the battle. Nobody on the other side is even wounded.',
    'But the fire burns until the next night. On the open ground before the castle, women in childbirth crouch in washtubs.',
    'Ōshio runs, and then he comes back into the city that is hunting him. A cloth-printer and his wife take him in, because otherwise, he says, he will burn the house down with everybody in it.',
    'Their maid goes home and talks. Every day they carry off rice for the gods, she says, and not one grain comes back. Her town belongs to the governor of Osaka castle.',
    'On 1 May the governor’s men stand round the house. “A man called Heihachirō,” one shouts, “and a coward!” “I am coming out now,” says Ōshio. Powder smoke blows through the cracks. They break in. The room is burning, and he is dead by his own blade.',
    'The two pupils were paid fifty pieces of silver each.'], 18, 104, 84, 358, 1, { size: 13.9, leading: 1.32, color: CREAM, weight: 500 }),
  ...plate('Tenma, where he lived', 204, 175, 52), ...plate('The rich merchants', 123, 298.5, 46), ...plate('Rice shops he burned', 189, 308, 50),
  note('The river', 289, 186.5, 26, 7, { ...L, size: 11.5 }), note('The castle', 299, 339, 22.8, 7, { ...L, size: 11.5 }),
  set('10,000', 112, 392, 104, 38, 104, { color: CREAM }), note('households he had helped.', 113, 430, 100, 8, { ...L, size: 14 }),
  set('12,578', 216, 392, 104, 38, 104, { color: RED }), note('households he burned out.', 217, 430, 100, 8, { ...L, size: 14 }),
  note('Everything red on the map had burned by the night of 26 March 1837. Map: Kōda Shigetomo, 1910, National Diet Library, Japan. The red is ours, inside his line.', 113, 444, 200, 12, { ...L, size: 10 }),
];
