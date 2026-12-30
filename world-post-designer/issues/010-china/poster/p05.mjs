import { fol, head, set, text, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
// Sources: Li Renyuan (Academia Sinica), guavanthropology.tw/article/6480, read: the text of the contract, how it is laid out, the rules for bringing a cat home, his last line. The Paper, 26314821, read: the same contract.
// The almanac: Xinkan yinyang baojian keze tongshu, of the Yuan dynasty (1271-1368). The rules for the bucket are from a later one, of the end of the Ming. It is a charm in the form of a contract: nobody took a cat to court.
// The contract's words are in the drawing: art/n05_spiral.py. In the almanac the names are blanks too.
export default [
  fol('Two minutes. Turn the paper. Bring a pen, and a cat.'),
  head(['This is a contract for a cat.', 'Two gods are the witnesses.'], 10, 18, 312, 64, { color: INK, leading: 1.0 }),
  pic('n05-spiral', 10, 80, 312, 300),
  set(['The cat', 'did not sign.'], 10, 385, 74, 34, 38, { color: RED, leading: 1.04 }),
  text('Yours may. Paw here:', 10, 422, 74, 9, 1, { size: 15 }),
  pic('n05-paw', 10, 431, 74, 34),
  text(['This was printed in a Chinese almanac about seven hundred years ago, for anybody to copy and fill in.',
    'The tall red words are the gods. On the right, the King Father of the East sees to it that the cat does not go south. On the left, the Queen Mother of the West sees to it that it does not stray north. That shut the last two sides.',
    'A later almanac explains how to bring the cat home. Carry it in a bucket or a bag, and let nobody see. Have it bow to the hall and to the stove. Plant a chopstick in a heap of earth, so that it will not dirty the house.',
    'A few hundred years later the contract is hardly to be found in the almanacs. Perhaps, says the historian Li Renyuan, people had failed for so long that they gave up, and became the cat’s slaves.'], 92, 387, 230, 66, 3, { size: 13, leading: 1.3, gutter: 6 }),
  note('The words run round the cat against the clock, as they do in the almanac. The cat is the almanac’s own, traced from the woodcut. English by The World Post.', 92, 457, 230, 8),
];
