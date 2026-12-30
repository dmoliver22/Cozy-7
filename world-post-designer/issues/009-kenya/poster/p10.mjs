import { fol, flood, head, set, text, note, pic, WHITE, RED } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Five minutes. You will want to go outside.'),
  pic('n10-mountain', 10, 52, 312, 266),
  head('They broke out of prison', 10, 17, 312, 44),
  set(['to climb a', 'mountain.'], 150, 58, 171, 74, 101, { align: 'right', leading: 0.9 }),
  flood(10, 318, 312, 147, WHITE),
  note('Mount Kenya from the east. Engraved by The World Post from a photograph by J. D. Melhuish, 1921.', 10, 321, 312, 6),
  pic('n10-biscuit', 277, 226, 11, 12),
  note('Actual size: one man’s share of the last biscuit', 291, 227, 31, 14),
  text([
    'At five past twelve on Sunday 24 January 1943 a man who was dressed like a British officer walked up to the garden gate of a prison camp at Nanyuki. He unlocked it. “Come on! Quick!” he shouted, in English, at three prisoners with shovels. The three walked out. The man locked the gate behind them and strolled away. He was a prisoner too.',
    'The camp held Italians, and from between the huts, on a clear morning, you could see Mount Kenya. Felice Benuzzi had been looking at it for eight months. He was not trying to get home. He wanted to climb the mountain and come back.',
    'Everything had to be made. The key was copied from a print in a lump of tar, and would not turn until somebody thought of oiling it. The spikes for their boots were cut from the mudguards of a scrapped car. Giovanni Balletto, a doctor, could climb. Enzo Barsotti could not, and he had a fever on the day. “It’s all right,” he said. “I have left my will in my barrack.”',
    'They left a letter as well. They would be back within fourteen days, it said. “We regret causing you this bother.”',
    'A blizzard turned them back from the highest peak. Two days later, on 6 February, they stood on the third peak, Point Lenana, with an Italian flag that had come up in three pieces, one of them in a hat. They put their names in a bottle and left it there.',
    'On the way down the food ran out. Benuzzi had hidden one biscuit. They cut it in three, and each piece was the size of a fingernail. “It tasted heavenly.” Lower down, two Kenyans gave them a drink that smelled of honey. Benuzzi was sure that they were after the reward for escaped prisoners. They asked for soap and razor blades, and said goodbye.',
    'Before dawn on 10 February the three crept back into the camp under the sentry towers. They slept, ate, had their hair cut, put on ironed clothes and went to see the British officer. “Good morning!” they said.',
    'The punishment was twenty-eight days in the cells. The commandant let them out after seven. He had, he told them, “appreciated our sporting effort”. From the window of the cell you could see the mountain.',
  ], 10, 329, 312, 93, 4, { size: 11.8, leading: 1.29 }),
  head('Then they broke back in.', 10, 423, 312, 42, { color: RED }),
];
