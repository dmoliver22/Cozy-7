import { flood, head, set, deck, note, pic, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// The cream at the lower right is kept free for the price and the barcode. Sources: as page 2. The bottle's shape is ours; nobody wrote down what the two bottles looked like. He had already looked at them, so never "he risked his life on the poison".
export default [
  ['masthead', { x: 10, y: 10, w: 312, h: 45 }],
  flood(10, 55.5, 312, 384.5, CREAM),
  pic('n01-bottle', 10, 55.5, 312, 384.5),
  set(['They', 'said', 'it was'], 18, 62, 116, 146, 122, { leading: 1.05 }),
  head(['POISON.'], 82, 322, 176, 58, { color: CREAM }),
  head(['So he drank it.'], 82, 384, 176, 46, { color: CREAM }),
  deck('Japan, 1923. A crowd marched four men to the police, with two bottles. This is what they put in our well, people said. So the police chief climbed up where everybody could see him.', 212, 66, 102, 100, 25, { leading: 1.16 }),
  deck('The story is on page 2.', 212, 151, 102, 12, 25, { color: RED }),
  set('With the fire coming, the jailer let his prisoners out on trust. [red]4[/]', 10, 443, 100, 22, 19.5, { leading: 1.07 }),
  set('A blind man read with his tongue. They say the page turned red. [red]7[/]', 118, 443, 100, 22, 19.5, { leading: 1.07 }),
  set('Inside: a board game haunted by twenty-four ghosts. [red]8[/]', 226, 443, 96, 22, 19.5, { leading: 1.07 }),
];
