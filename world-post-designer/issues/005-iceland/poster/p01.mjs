import { flood, set, note, pic, INK, CREAM } from '../../../scripts/poster-kit.mjs';
// The man is Sölvi Helgason's own (National Library of Iceland), traced from the library's picture: art/n01_man.py. The passport: Ný félagsrit 1849, p. 153. Notes: research_notes/new-look/C, story 1.
// Not to say: that the man is Sölvi; that Sölvi was mad.
const PH = 312 * 374 / 548;
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  pic('n01-man', 10, 55.5, 312, PH),
  flood(10, 55.4 + PH, 312, 400 - 55.4 - PH, INK),
  set(['He forged his own', 'passport. It said', 'everybody loved him.'], 11, 270, 310, 116, 101, { color: CREAM, align: 'center', leading: 1.03 }),
  set(['It also said that it was safe to lend him money. Page 2'], 18, 385, 296, 10, 23, { color: CREAM, align: 'center' }),
  set(['The slavers kept the', 'priest’s family, and', 'sent him home for', 'the money. [red]4[/]'], 10, 406, 77, 50, 24.8, { leading: 1.12 }),
  set(['She was asked to', 'help find four', 'robbers. She did not', 'have to look far. [red]7[/]'], 89, 406, 77, 50, 24.8, { leading: 1.12 }),
  set(['One aeroplane,', '700 dollars.', 'The buyers had to', 'dig it out. [red]10[/]'], 166, 406, 77, 50, 24.8, { leading: 1.12 }),
  set(['Somebody blew up', 'the dam. Then', 'everybody wanted', 'the blame. [red]11[/]'], 243.5, 406, 78.5, 50, 24.8, { leading: 1.12 }),
  note(['The man among flowers is by Sölvi Helgason himself, who wrote the passport. Who he drew, the library that keeps the picture does not say.'], 10, 457.5, 312, 6, { size: 9.6 }),
];
