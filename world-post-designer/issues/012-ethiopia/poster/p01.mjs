import { flood, set, pic, head, note, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// The captured demon of MS Ethiopian 23, Wellcome Collection (Public Domain Mark). Notes: research_notes/G, 3. The catalogue's words: "The captured demon"; the scroll asks protection for suckling babies and their mothers.
// The paper is folded at y 237.5: the headline and the upper pair of eyes stand above the fold, the face below it.
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45, left: 'Issue 12. True stories you will not have heard, from one country at a time', right: '' }],
  flood(10, 55.5, 312, 78, INK),
  head(['This demon was caught', 'to keep babies alive.'], 18, 55, 296, 78, { color: CREAM, leading: 1.0 }),
  pic('e01-demon', 10, 132, 312, 296),
  set(['The king searched the', 'whole kingdom for a', 'woman. She was sitting', 'beside him. [red]Page 4[/]'], 10, 431, 100, 34, 21.5, { leading: 1.08 }),
  set(['He chose her by', 'telegram. She said yes.', 'They never met.', '[red]Page 6[/]'], 117, 431, 100, 34, 21.5, { leading: 1.08 }),
  set(['She went down to hell', 'to make peace with', 'the devil. [red]Page 8[/]'], 224, 431, 98, 34, 21.5, { leading: 1.08 }),
];
