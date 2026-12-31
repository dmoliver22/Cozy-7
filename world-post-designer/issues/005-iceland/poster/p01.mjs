import { flood, set, pic, INK, CREAM } from '../../../scripts/poster-kit.mjs';
// The cut paper is Sölvi Helgason's own (National Gallery of Iceland, LÍ-9424), traced and opened along its middle line. The passport: Ný félagsrit 1849, p. 153. Notes: research_notes/new-look/C, story 1.
const W = 290, x = 10 + (312 - W) / 2, a = W / (1272 / 386), b = W / (1272 / 406);
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 351, INK),
  pic('n01-top', x, 64, W, a),
  set(['He wrote his own', 'passport. It said it', 'was safe to lend', 'him money.'], 14, 152.5, 304, 142, 95, { color: CREAM, align: 'center', leading: 1.03 }),
  set(['It also said he had outrun horses by turning cartwheels. Page 2'], 18, 298, 296, 10, 20, { color: CREAM, align: 'center' }),
  pic('n01-bottom', x, 402 - b, W, b),
  set(['A foreign town, one', 'evening, an old man.', 'He tried more than', 'twenty doors. [red]4[/]'], 10, 413, 77, 50, 23.8, { leading: 1.1 }),
  set(['She was asked to', 'help find four', 'robbers. She did not', 'have to look far. [red]7[/]'], 89, 413, 77, 50, 23.8, { leading: 1.1 }),
  set(['One aeroplane,', '700 dollars.', 'The buyers had to', 'dig it out. [red]10[/]'], 166, 413, 77, 50, 23.8, { leading: 1.1 }),
  set(['Who blew up the dam?', 'A hundred and', 'thirteen people said', 'they had. [red]11[/]'], 243.5, 413, 78.5, 50, 23.8, { leading: 1.1 }),
];
