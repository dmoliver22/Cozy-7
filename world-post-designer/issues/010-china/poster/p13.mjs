import { fol, head, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Sources: Li Renyuan (Academia Sinica), guavanthropology.tw/article/6480, read: the text of the contract, how it is laid out, the rules for bringing a cat home, his last line. The Paper, 26314821, read: the same contract.
// The almanac: Xinkan yinyang baojian keze tongshu, of the Yuan dynasty (1271-1368). The rules for the bucket are from a later one, of the end of the Ming. It is a charm in the form of a contract: nobody took a cat to court.
export default [
  fol('Two minutes. For anyone who works for a cat.'),
  head(['This is a contract for a cat.', 'Two gods are the witnesses.'], 18, 20, 296, 56, { color: INK, leading: 1.0 }),
  pic('n13-cat', 22, 75, 288, 276.92),
  pic('n13-west', 12, 360, 12, 98),
  pic('n13-east', 308, 360, 12, 98),
  head('The cat did not sign.', 34, 356, 176, 23, { color: RED }),
  text(['“One cat, black and spotted. It used to live in the West, in front of the buddhas. The monk Tripitaka brought it home and raised it, to guard the holy books. It is sold by So-and-so to a neighbour, and the money has been paid.',
    'From now on the cat shall patrol the grain and never tire. It shall catch the thieving rats and never rest. It shall not hurt the hens or the other animals. It shall not steal food of any kind. It shall stay at home day and night and look after things. It shall not wander off to the east side or the west. If for any reason it runs away, it shall own up in front of the hall and be whipped.”',
    'This was printed in a Chinese almanac about seven hundred years ago. There were contracts for buying other animals too. Only the cat’s had a portrait, a list of rules and two gods: the King Father of the East, to see that it did not go south, and the Queen Mother of the West, to see that it did not stray north. That shut the last two sides.',
    'A later almanac explains how to get the cat home. Carry it in a bucket or a bag, and let nobody see. Have it bow to the hall and to the stove. Plant a chopstick in a heap of earth, so that it will not dirty the house. Then put it to bed.',
    'A few hundred years later the contract is hardly to be found in the almanacs. Perhaps, says the historian Li Renyuan, people had failed for so long that they gave up, and became the cat’s slaves.'], 34, 381, 264, 74, 4, { size: 13, leading: 1.29, gutter: 6 }),
  note('The words begin at the dash to the left of the cat and run round it against the clock, as they do in the almanac. The cat is traced from the old woodcut. The characters were set again by The World Post.', 34, 456, 264, 8.6),
];
