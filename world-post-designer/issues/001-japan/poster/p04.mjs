import { fol, set, text, note, pic, INK } from '../../../scripts/poster-kit.mjs';
// Source: research_notes/new-look/A, story 2 (Musashi abumi, 1661, read from the page images). Hours, numbers and speeches are that book's own.
// Do not say that all came back, that the guards shut the gate, or that sentences were cut by one degree. 23,000 is the author's figure alone.
export default [
  fol('Three minutes. Hold on to the last man.'),
  pic('n04-gate-L', 10, 18, 322, 306.1, { fold: true }),
  set(['The gaoler let his prisoners', 'run, if they would come back.'], 10, 328, 312, 62, 73, { leading: 1.14 }),
  pic('n04-governor', 10, 394, 66, 62.6),
  text(['On 2 March 1657 the fire was coming for the prison of Edo, the city we call Tokyo. No rain had fallen for more than eighty days. The wind was a gale. Several hundred prisoners stood behind the bars.',
    '“There is no doubt that you will be burned to death,” said the governor, Ishide Tatewaki. “To let you die here would be cruel. So I will set you free for a while.”',
    'Run, he told them. Save your lives. When the fire is out, come to the temple in Shitaya, every one of you. “Keep faith, and I will plead for your lives, even in exchange for my own.” And if they did not come? He would hunt them “to the plains of the clouds”, and kill their families too.',
    'He opened the doors. They pressed their palms together, and wept, and ran.'], 84, 393, 238, 69, 3, { size: 14.4, leading: 1.29, gap: 7 }),
];
