import { flood, set, pic, head, note, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// The captured demon of MS Ethiopian 23, Wellcome Collection (Public Domain Mark). Notes: research_notes/G, 3. The catalogue's words: "The captured demon"; the scroll asks protection for suckling babies and their mothers.
// The paper is folded at y 237.5: the headline and the upper pair of eyes stand above the fold, the face below it.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45, left: 'Issue 12. True stories you will not have heard, from one country at a time', right: '' }],
  flood(10, 55.5, 312, 78, INK),
  head(['This demon was caught', 'to keep babies alive.'], 18, 55, 296, 78, { color: CREAM, leading: 1.0 }),
  pic('e01-demon', 10, 132, 312, 296),
  note('Painted on a prayer scroll in Ethiopia. The story is on page 2.', 112, 123.6, 201, 8, { size: 14.5, weight: 700, color: CREAM, align: 'right' }),
  set(['The king was dead,', 'and the town was glad.', 'Then he was back.', '[red]Page 4[/]'], 10, 429, 100, 36, 23.4, { leading: 1.07 }),
  set(['He chose his bride by', 'telegram. She said yes.', 'Then somebody stepped in.', '[red]Page 6[/]'], 117, 429, 100, 36, 23.4, { leading: 1.07 }),
  set(['She went down to hell,', 'they say, to offer the', 'devil peace.', '[red]Page 8[/]'], 224, 429, 98, 36, 23.4, { leading: 1.07 }),
];
