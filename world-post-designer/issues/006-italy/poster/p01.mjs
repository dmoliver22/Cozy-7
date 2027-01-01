import { set, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
// Angela Casella, June 1989. l'Unità, 13 June 1989, p. 7 (the interview) and 15 June 1989, pp. 1 and 7 (the chain and the padlock). Notes: research_notes/new-look/A, story 1. The chain is drawn for this issue: art/n01_chain.py.
// Not to say: that her protest freed him; any size of the chain.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45, left: 'Issue 6. True stories you will not have heard, from one country at a time', right: '' }],
  pic('n01-chain', 10, 55.5, 312, 342), rule(10, 54.6, 312, { thickness: 2.2 }),
  set(['She hoped her', 'kidnapped son', 'hated her.'], 51, 84, 230, 112, 93, { align: 'center', leading: 1.05 }),
  set(['It might keep him alive.'], 61, 194, 210, 18, 42, { align: 'center', color: RED }),
  set(['Page 2'], 61, 214, 210, 9, 21, { align: 'center' }),
  rule(10, 401, 312, { thickness: 1.2 }),
  set(['He did not say', 'who he was.', 'Two wives did. [red]4[/]'], 10, 406, 77, 50, 24.8, { leading: 1.12 }),
  set(['No soldier could', 'beat her. The poet', 'Petrarch watched,', 'and was ashamed. [red]7[/]'], 88.5, 406, 77, 50, 24.8, { leading: 1.12 }),
  set(['Girls as young as', 'eight went on strike,', 'led by a girl of', 'fourteen. [red]10[/]'], 166.5, 406, 77, 50, 24.8, { leading: 1.12 }),
  set(['She had run out of', 'paper. So she wrote', 'her whole life on', 'a bed sheet. [red]11[/]'], 244, 406, 78, 50, 24.8, { leading: 1.12 }),
  note(['The chain is ours, drawn from what the newspaper l’Unità reported in June 1989.'], 10, 457.2, 312, 7, { size: 12.4 }),
];
