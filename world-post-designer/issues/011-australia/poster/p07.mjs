import { fol, set, text, pic, note, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// See p06.mjs for the sources and for what may not be said. The five men, from the left: John Curtis, Tom Hearne, Inspector Crabbe, Frank Hughes, his assistant (State Library of WA record).
const T = [
  'Hughes had brought a slate. It promised to rescue him “in a few hours”. It took six more days.',
  'They could not bring him out in a diving suit. If he fainted in the water he would drown. So they bailed, and Hughes went back to him with food and light, and with a letter from his brother. He brought a list of knocks in Italian: I want food, I want candles, I am well. On Sunday night the men above knocked three times. Are you all right? Three quick knocks came back.',
  'The buried man wrote letters too. “Dear mates, have pity on myself,” said one, as it was put into English in 1907. “I send you my greetings, farewell. I am your miserable friend, farewell.” Then he asked for a big hammer and some tobacco. He slept a little. Mostly he watched the water and waited for the diver.',
  'By Thursday 28 March the water in the tunnel was so low that a man could walk with his eyes above it. Hughes went in without a diving suit. Now, for the first time, Varischetti saw the face of the man whose hand he had shaken.',
  'They had to wait for the water to fall a little more. They smoked cigarettes. Hughes felt his pulse, and it was only five beats a minute slower than his own. He asked, for a joke, if there was any gold lying about. Varischetti got up and went to show him some.',
  '“Well, what about it, Charley?” said Hughes at last. They called him Charley at the mine. “Shall we try it?”',
  '“Yes.”',
  'Hughes tied a rope round both their waists and told him to lean on his shoulder. After twenty yards the cold water reached Varischetti’s waist, and his strength went. Hughes lifted him up and walked on. At the end of the tunnel Hearne pulled and Hughes pushed.',
  'He came up at about six in the evening, after nine days and two hours, in dark glasses and a soft hat. The crowd had been told not to cheer. It cheered. “However, he’s up,” said Hughes, “and now I am satisfied.”',
  'On the day after the rescue Hughes had to make a speech in the town hall. “I would rather go down that mine half-a-dozen times than face this audience,” he said. The Italians of the goldfields gave him a gold medal. When Varischetti came out of a theatre in Perth, the Italian consul wrote, he was hugged and kissed by everybody, men and women, small and great.',
  'He had his own plans. “I intend to go to work in the mine again.”',
];
export default [
  fol('Bonnievale, Western Australia, March 1907'),
  pic('k07-five', 10, 18, 230, 184),
  set(['“Give me', 'a big hammer,', 'and tobacco –', 'in a bottle,', 'because', 'otherwise it', 'would be', 'all wet.”'], 246, 17, 76, 112, 36.5, { leading: 1.07 }),
  note(['Modesto Varischetti, in a letter from the flooded mine'], 246, 130, 76, 13, { size: 11.6, weight: 700, color: INK }),
  pic('k07-section', 246, 144.5, 76, 31),
  note('Level 9', 248, 147.5, 30, 6, { size: 11, weight: 700 }),
  note('He was here', 265, 158.8, 40, 6, { size: 11, weight: 700, color: CREAM }),
  note('Level 10', 248, 167.4, 30, 6, { size: 11, weight: 700, color: CREAM }),
  note(['Red is water. Not to scale. In the photograph, from the left: the divers John Curtis and Tom Hearne; the inspector of mines; the diver Frank Hughes; his helper. State Library of Western Australia, 1907.'], 246, 177, 76, 27, { size: 10.6, color: INK }),
  set('Knock knock knock knock knock knock knock knock knock knock', 10, 212, 312, 17, 33.4, { color: RED }),
  set(['“I shook hands with him …', 'but could not see his face.”'], 10, 229, 312, 64, 77, { color: RED, leading: 1.08 }),
  note('Varischetti, on the diver who found him', 10, 287.8, 200, 6.6, { size: 11.6, weight: 700 }),
  text(T, 10, 295, 312, 170, 4, { size: 15.25, leading: 1.355, gutter: 6 }),
];
