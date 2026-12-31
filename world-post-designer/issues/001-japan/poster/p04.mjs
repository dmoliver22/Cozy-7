import { fol, set, text, note, pic, INK } from '../../../scripts/poster-kit.mjs';
// Source: research_notes/new-look/A, story 2 (Musashi abumi, 1661, read from the page images). Hours, numbers and speeches are that book's own.
// Do not say that all came back, that the guards shut the gate, or that sentences were cut by one degree. 23,000 is the author's figure alone.
export default [
  fol('Three minutes. Hold on to the last man.'),
  pic('n04-gate-L', 10, 18, 322, 306.1, { fold: true }),
  note('The Asakusa gate, in a book of 1661. These are not the prisoners. They are the people who were shut in.', 10, 325.4, 312, 5.5, { size: 11 }),
  set(['With the fire coming, the jailer', 'let his prisoners out on trust.'], 10, 331, 312, 60, 69, { leading: 1.16 }),
  pic('n04-governor', 10, 395, 88.43, 66),
  note('From the same book. The man with the staff is not named. He is probably Ishide.', 106, 459, 216, 5),
  text(['Several hundred prisoners stood behind the bars and watched the fire come. It was 2 March 1657 in Edo, the city we call Tokyo. No rain had fallen for more than eighty days, and the wind was a gale.',
    '“There is no doubt that you will be burned to death,” said the governor, Ishide Tatewaki. “To let you die here would be cruel. So I will set you free for a while.”',
    'Run, he told them. Save your lives. When the fire is out, come to the temple in Shitaya, every one of you. “Keep faith, and I will plead for your lives, even in exchange for my own.” And if they did not come? He would hunt them “to the plains of the clouds”, and kill their families too.',
    'He opened the doors. They pressed their palms together, and wept, and ran.'], 106, 394.5, 216, 63, 3, { size: 14, leading: 1.27, gap: 7 }),
];
