import { fol, set, text, pic, note, INK, RED } from '../../../scripts/poster-kit.mjs';
// See p06.mjs for the sources and for what may not be said. The five men, from the left: John Curtis, Tom Hearne, Inspector Crabbe, Frank Hughes, his assistant (State Library of WA record).
const T = [
  'Hughes had brought a slate. It promised to rescue him “in a few hours”. It took six more days.',
  'They could not bring him out in a diving suit. If he fainted in the water he would drown. So they bailed, and Hughes went back to him with food and light, and with a letter from his brother. He brought a list of knocks in Italian: I want food, I want candles, I am well. On Sunday night the men above knocked three times. Are you all right? Three quick knocks came back.',
  'The buried man wrote letters too. “Dear mates, have pity on myself,” said one, in the English of 1907. “I send you my greetings, farewell. I am your miserable friend, farewell.” Then he asked for a big hammer and some tobacco. He slept a little. Mostly he watched the water and waited for the diver.',
  'By Thursday 28 March the water in the tunnel was so low that a man could walk with his eyes above it. Hughes went in without a diving suit. Now, for the first time, Varischetti saw the face of the man whose hand he had shaken.',
  'They had to wait for the water to fall a little more. They smoked cigarettes. Hughes felt his pulse, and it was only five beats a minute slower than his own. He asked, for a joke, if there was any gold lying about. Varischetti got up and went to show him some.',
  '“Well, what about it, Charley?” said Hughes at last. They called him Charley at the mine. “Shall we try it?”',
  '“Yes.”',
  'Hughes tied a rope round both their waists and told him to lean on his shoulder. After twenty yards the cold water reached Varischetti’s waist, and his strength went. Hughes lifted him up and walked on. At the end of the tunnel Hearne pulled and Hughes pushed.',
  'He came up at about six in the evening, after nine days and two hours, in dark glasses and a soft hat. The crowd had been told not to cheer. It cheered. “However, he’s up,” said Hughes, “and now I am satisfied.”',
  'The Italians of the goldfields gave Hughes a gold medal. But on the day after the rescue he had to make a speech in the town hall. “I would rather go down that mine half-a-dozen times than face this audience,” he said. And Varischetti? “I intend to go to work in the mine again.”',
];
export default [
  fol('Bonnievale, Western Australia, March 1907'),
  pic('k07-five', 10, 18, 230, 192),
  set(['“Give me a', 'big hammer,', 'and', 'tobacco—in', 'a bottle,', 'because', 'otherwise', 'it would be', 'all wet.”'], 246, 17, 76, 133, 38, { color: RED, leading: 1.05 }),
  note(['Modesto Varischetti, in a letter from the flooded mine.'], 246, 152, 76, 13, { size: 11.6, weight: 700, color: INK }),
  note(['The divers Tom Hearne (second from left) and Frank Hughes (with the round plate on his chest), with the diver John Curtis (left), a helper and the inspector of mines. Left page: candles at 900 feet, by F. Martyn. Photographs, 1907: State Library of Western Australia.'], 246, 173, 76, 37, { size: 11, color: INK }),
  set('Knock knock knock knock knock knock knock knock knock knock', 10, 212, 312, 17, 33.4, { color: RED }),
  set(['to shake a buried', 'man’s hand.'], 10, 227, 312, 66, 86, { leading: 1.02 }),
  text(T, 10, 295, 312, 170, 4, { size: 15.25, leading: 1.355, gutter: 6 }),
];
