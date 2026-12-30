import { fol, head, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Sources: Li Renyuan (Academia Sinica), guavanthropology.tw/article/6480, read: the text of the contract, how it is laid out, the rules for bringing a cat home, his last line. The Paper, 26314821, read: the same contract.
// The almanac: Xinkan yinyang baojian keze tongshu, of the Yuan dynasty (1271-1368). The rules for the bucket are from a later one, of the end of the Ming. It is a charm in the form of a contract: nobody took a cat to court.
export default [
  fol('Two minutes. For anyone who works for a cat.'),
  head(['This is a contract for a cat.', 'Two gods are the witnesses.'], 18, 20, 296, 56, { color: INK, leading: 1.0 }),
  pic('n05-cat', 24, 72, 284, 273.08),
  pic('n05-west', 12, 356, 12, 98),
  pic('n05-east', 308, 356, 12, 98),
  head('The cat did not sign.', 34, 350, 176, 23, { color: RED }),
  text(['“(1) One cat, with black markings. It used to live in the West, in front of the buddhas. The monk Tripitaka brought it home to guard the holy books. It is sold by So-and-so to a neighbour, and the money has been paid. May the seller grow as rich as Shi Chong, and live as long as Peng Zu.',
    'From now on the cat shall patrol the grain and never tire. (2) It shall catch the thieving rats and never rest. It shall not hurt the hens or the other animals. (3) It shall not steal food of any kind. It shall stay at home day and night and look after things. It shall not wander off to the east side or the west. If it runs away, it shall own up in front of the hall and be whipped.”',
    'This was printed in a Chinese almanac about seven hundred years ago, for anybody to copy. The two gods are the red words at the sides of this page. On the right, the King Father of the East sees to it that the cat does not go south. On the left, the Queen Mother of the West sees to it that it does not stray north. That shut the last two sides.',
    'A later almanac explains how to bring the cat home. Carry it in a bucket or a bag, and let nobody see. Have it bow to the hall and to the stove. Plant a chopstick in a heap of earth, so that it will not dirty the house.',
    'A few hundred years later the contract is hardly to be found in the almanacs. Perhaps, says the historian Li Renyuan, people had failed for so long that they gave up, and became the cat’s slaves.'], 34, 377, 264, 78, 4, { size: 12.8, leading: 1.28, gutter: 6 }),
  note('The words begin at 1 and run round the cat against the clock, as they do in the almanac. The corners say: model contract for a cat. The cat is traced from the old woodcut. The characters were set again by The World Post.', 34, 456.4, 264, 8.6),
];
