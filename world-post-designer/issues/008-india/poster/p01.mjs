import { flood, set, pic, rule, RED, INK, CREAM } from '../../../scripts/poster-kit.mjs';
// The telephone call, New Delhi, 24 May 1971. Notes: research_notes/new-look/A, story 1. Art: art/n01_receiver.py (a general type of the time, no maker's mark). The paper is folded at y 237.5: the whole headline stands above the fold, inside the curve of the receiver.
// Not to say: that the Prime Minister telephoned; that it was her money; that the man who confessed did the voice.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45, left: 'Issue 8. True stories you will not have heard, from one country at a time', right: '' }],
  pic('n01-receiver', 10, 55.5, 312, 345),
  set(['A cashier', 'gave six', 'million rupees', 'to a voice on', 'the telephone.'], 135, 63, 185, 172, 87, { color: CREAM, leading: 1.06 }),
  set(['It said it was', 'the Prime Minister.'], 135, 254, 184, 46, 50, { color: CREAM, leading: 1.06 }),
  set(['Turn the page for', 'the next eleven hours.'], 135, 302, 184, 30, 32, { color: CREAM, leading: 1.12 }),
  rule(10, 404, 312, { thickness: 1.2 }),
  set(['There is a moon in here', 'almost as wide as this', 'page. [red]Page 5[/]'], 10, 409, 103, 56, 24, { leading: 1.1 }),
  set(['Why did one soldier', 'always eat alone?', '[red]Page 11[/]'], 119, 409, 92, 56, 24, { leading: 1.1 }),
  pic('n15-name', 217, 410.5, 84, 24),
  set(['Over 2,000 years old. You', 'will read it on [red]page 15[/].'], 217, 437, 105, 28, 24, { leading: 1.1 }),
];
