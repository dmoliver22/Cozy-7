import { fol, flood, head, set, text, note, pic, WHITE, RED } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Two minutes. You will want to go outside.'),
  pic('n10-mountain', 10, 52, 312, 254.8),
  head('They broke out of prison', 10, 17, 312, 44),
  set(['to climb a', 'mountain.'], 150, 58, 171, 74, 101, { align: 'right', leading: 0.9 }),
  flood(10, 307, 312, 158, WHITE),
  note('Mount Kenya from the east. Engraved by The World Post from a photograph by J. D. Melhuish, 1921.', 10, 309.5, 312, 6),
  text([
    'At five past twelve on Sunday 24 January 1943 a man who was dressed like a British officer walked up to the garden gate of a prison camp at Nanyuki. He unlocked it. “Come on! Quick!” he shouted at three prisoners with shovels. The three walked out. The man locked the gate behind them and strolled away. He was a prisoner too.',
    'The camp held Italians, and from between the huts, on a clear morning, you could see Mount Kenya. Felice Benuzzi had been looking at it for eight months. He was not trying to get home. He wanted to climb the mountain and come back.',
    'Everything had to be made. The key was copied from a print in a lump of tar. The irons for their boots were cut from the mudguards of a scrapped car. Giovanni Balletto, a doctor, could climb. Enzo Barsotti could not, and he had a fever on the day. “It’s all right,” he said. “I have left my will in my barrack.”',
    'They left a letter as well. They would be back within fourteen days, it said. “We regret causing you this bother.”',
    'A blizzard turned Benuzzi and Balletto back from the highest peak. Two days later they stood on the third peak, Point Lenana, with an Italian flag that had come up in three pieces, one of them in a hat. They left it flying up there, and their names in a bottle.',
  ], 10, 318, 230, 86, 3, { size: 13, leading: 1.31, gutter: 7 }),
  pic('n10-biscuit', 168, 407, 11, 12),
  set(['One man’s share of the last', 'biscuit, at actual size'], 183, 407, 60, 13, 15.5, { leading: 1.06 }),
  text([
    'On the way down the food ran out. Benuzzi had hidden one biscuit. They cut it in three, and each part was “no bigger than a normal finger-nail”. “It tasted heavenly.” Later, two Kenyans gave them a drink that smelled of honey, and asked only for soap and razor blades.',
    'On 10 February, three days late, they slipped back in with a working party. Next morning, in clean clothes, they reported to the British officer. “Good morning!” they said.',
    'They got twenty-eight days in the cells. The commandant let them out after seven. He had “appreciated our sporting effort”.',
  ], 247, 318, 75, 104, 1, { size: 13, leading: 1.31 }),
  head('Then they broke back in.', 10, 423, 312, 42, { color: RED }),
];
