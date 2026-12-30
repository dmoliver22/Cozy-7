import { flood, head, set, deck, note, pic, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 384.5, RED),
  pic('n01-name', 180, 65, 132, 366),
  set(['This', 'is not', 'his', 'name.'], 18, 58, 164, 250, 178, { color: CREAM, leading: 0.88 }),
  deck('China, 1881. They were tying him up to cut his head off under this name. Then he began to shout.', 19, 318, 146, 80, 29, { color: CREAM, leading: 1.15 }),
  note(['The story is on page 2.', 'The name reads Hu Ti’an.'], 19, 424, 120, 12, { color: CREAM, align: 'left' }),
  set('The guests had finished supper. Then they were asked to sign something. [red]14[/]', 10, 443, 96, 22, 19.5, { leading: 1.07 }),
  set('An ambulance drove past the wounded, and past the driver’s own front door. [red]10[/]', 114, 443, 112, 22, 19.5, { leading: 1.07 }),
  set('Somebody wrote a contract for a cat. Two gods are the witnesses. [red]13[/]', 236, 443, 86, 22, 19.5, { leading: 1.07 }),
];
