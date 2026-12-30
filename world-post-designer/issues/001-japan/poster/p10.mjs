import { fol, flood, head, set, text, note, pic, CREAM, INK, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/B, story 1 and its second round. Kōda Shigetomo, 大塩平八郎 (1910, NDL 991732), read; Mori Ōgai's appendix (1914). Map: Kōda's own, frame 158.
// Kōda doubts that the gift was pure charity (pp. 214–217): hence the message. One carver, strips of five or six characters. He got into the hiding place by a threat. Smoke, not an explosion. Not "the fire caused the hunger".
const L = { font: 'label', size: 10.5, leading: 1.3, color: CREAM };
export default [
  fol('Three minutes. The page beside it will calm you down.'),
  flood(10, 18, 312, 447, INK),
  pic('n10-burnt', 104, 100, 218, 289.4),
  head(['He sold his books to feed the hungry.', 'Then he set the city on fire.'], 18, 25, 296, 76, { color: CREAM, leading: .98 }),
  text(['Osaka, March 1837. Rice costs more than five times what it used to, and the officials go on shipping it to the shogun in Edo.',
    'Ōshio Heihachirō is a retired police inspector who keeps a school. He sells his whole library and gives the money to ten thousand households. Each gets enough for about four litres of rice. With it comes a message: if there is a fire in Tenma, run to Master Ōshio.',
    'He means to light it. His call to arms is so dangerous that he has it cut in strips, five or six characters wide, so that nobody can see what is being carved. Two of his pupils print it at night. Eitarō is 16 and Yasojirō is 18.',
    'On 25 March, at four in the morning, the two pupils give him away.'], 18, 104, 88, 146, 1, { size: 14.2, leading: 1.34, color: CREAM }),
  set('10,000', 18, 262, 92, 26, 74, { color: CREAM }), note('households he had helped.', 18.6, 289, 80, 8, { ...L, size: 13 }),
  set('12,578', 18, 302, 92, 26, 74, { color: RED }), note('households he burned out.', 18.6, 329, 80, 8, { ...L, size: 13 }),
  note('Everything red on the map had burned by the night of 26 March 1837.', 18.6, 346, 74, 14, L),
  note('Map: Kōda Shigetomo, 1910, National Diet Library, Japan. The red is ours, inside his line.', 18.6, 362, 74, 10, { ...L, size: 8.4 }),
  note('The castle. Its governor is the man on the next page.', 291, 243, 28, 24, { ...L, size: 9.4 }),
  text(['At seven Ōshio has a favourite pupil killed, sets fire to his own house and marches. Some of his cannon are made of wood and were ordered as water pipes. By four in the afternoon he has lost three men and the battle. Nobody on the other side is even wounded.',
    'But the fire burns until the next night. On the open ground before the castle, women in childbirth crouch in washtubs.',
    'He flees, shaves his head like a monk, and comes back into the city that is hunting him. A cloth-printer and his wife take him in, because otherwise, he says, he will burn the house down with everybody in it.',
    'Their maid goes home and talks. Every day they carry off rice for the gods, she says, and not one grain comes back. Her town belongs to the governor of Osaka castle.',
    'On 1 May his men stand round the house. “A man called Heihachirō,” one shouts, “and a coward!” “I am coming out now,” says Ōshio. Powder smoke blows through the cracks. They break in. The room is burning, and he is dead by his own blade.',
    'The two pupils were paid fifty pieces of silver each.'], 18, 392, 296, 70, 3, { size: 13.8, leading: 1.32, gap: 8, color: CREAM }),
];
