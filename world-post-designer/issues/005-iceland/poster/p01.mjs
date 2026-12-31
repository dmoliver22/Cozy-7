import { flood, set, pic, INK, CREAM } from '../../../scripts/poster-kit.mjs';
// The cut paper is Sölvi Helgason's own (National Gallery of Iceland, LÍ-9424), traced and opened along its middle line. The passport: Ný félagsrit 1849, p. 153. Notes: research_notes/new-look/C, story 1.
const W = 290, x = 10 + (312 - W) / 2, a = W / (1272 / 386), b = W / (1272 / 406);
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 351, INK),
  pic('n01-top', x, 64, W, a),
  set(['He wrote his own', 'passport. It said he', 'had outrun horses,', 'turning cartwheels.'], 14, 156, 304, 140, 97, { color: CREAM, align: 'center', leading: .98 }),
  set(['[red]It also said it was safe to lend him money.[/] Page 2'], 18, 294.8, 296, 10, 20, { color: CREAM, align: 'center' }),
  pic('n01-bottom', x, 398 - b, W, b),
  set(['They turned him', 'away at twenty doors.', 'Then a voice spoke', 'his language. [red]4[/]'], 10, 413, 78, 50, 24.5, { leading: 1.06 }),
  set(['Two of the robbers', 'were rowing in the', 'captain’s own boat.', 'She found out. [red]7[/]'], 89, 413, 78, 50, 24.5, { leading: 1.06 }),
  set(['The rescue aeroplane', 'was stuck in the ice.', 'So a poor airline', 'bought it. [red]10[/]'], 166, 413, 78, 50, 24.5, { leading: 1.06 }),
  set(['Who blew up the dam?', 'A hundred and', 'thirteen people said', 'they had. [red]11[/]'], 243.5, 413, 78.5, 50, 24.5, { leading: 1.06 }),
];
