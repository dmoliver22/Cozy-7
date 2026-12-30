import { fol, head, set, text, note, pic, RED, WHITE } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Three minutes. Best read standing up.'),
  pic('n13-shirt', 10, 18, 312, 447),
  head(['They reached the top of Kenya', 'with no flag. So they flew a T-shirt.'], 62, 283, 252, 56, { color: WHITE }),
  text([
    'It was early in 1959, and Kisoi Munyao was standing on Batian, the highest point in Kenya. No African is known to have stood there before him. He had come up with two friends, and nobody had thought of bringing a flag. But a piece of bamboo was lying on the top, and so was an old T-shirt. Up it went. “Tumeshinda!” they shouted. We have won.',
    'Munyao was a cook. Arthur Firmin of Nairobi, whom he cooked for, had taught him to climb. Now Firmin was dead, after an accident in the Himalaya, and this climb was in his memory. Munyao had never been on ice until that day. The leader cut steps, and he put his feet in them. From the top he could see Machakos, his home district, with all its hills and valleys ironed flat by the distance.',
    'Nearly five years later Kenya became independent, and this time there was a real flag. On that night in December 1963 Munyao took it up the mountain with two friends. The Standard of Nairobi says that he spoke to the prime minister by radio. One of his friends felt in his rucksack and brought out a bottle of Cointreau.',
    'Down in Nairobi an arena was full of people. A loudspeaker told them that Munyao had been on the top of the mountain, and that he was being flown in to meet Jomo Kenyatta. Peter Fullerton was in the crowd. He had stood on Batian with Munyao, next to the shirt, and he could not get through to his friend that day. But he wrote, forty-four years later, that he still remembered “the roar of congratulation from the crowd”.',
  ], 62, 352, 260, 82, 4, { size: 12.2, leading: 1.29, gutter: 6 }),
  head('“Hello all citizens and our visitors. I am Kisoi Munyao.”', 62, 440, 260, 18, { color: RED }),
  note('What he said from the mountain in December 1963, as The Standard of Nairobi gives it', 62, 459.5, 260, 5),
];
