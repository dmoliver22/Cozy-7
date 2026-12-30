import { flood, head, set, deck, note, pic, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: as page 2. The bottle's shape is ours; nobody wrote down what the two bottles looked like. He had already looked at them, so never "he risked his life on the poison".
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 384.5, CREAM),
  pic('n01-bottle', 10, 55.5, 312, 384.5),
  set(['They', 'said', 'it was'], 18, 62, 116, 146, 122, { leading: 1.05 }),
  head(['POISON.'], 82, 322, 176, 58, { color: CREAM }),
  head(['So he drank it.'], 82, 384, 176, 46, { color: CREAM }),
  deck('Japan, 1923. A crowd marched four men to the police. Here, they said, are the people who poisoned our wells.', 212, 66, 102, 90, 25, { leading: 1.16 }),
  deck('The story is on page 2.', 212, 120, 102, 12, 25, { color: RED }),
  set('The gaoler let his prisoners run, if they would come back. [red]4[/]', 10, 443, 100, 22, 19.5, { leading: 1.07 }),
  set('A blind man read with his tongue until the page was red. [red]7[/]', 118, 443, 100, 22, 19.5, { leading: 1.07 }),
  set('Inside: a board game with twenty-four ghosts. One is a watermelon. [red]8[/]', 226, 443, 96, 22, 19.5, { leading: 1.07 }),
];
