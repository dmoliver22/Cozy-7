// Sources: research_notes/V3, Q1: Peter Fullerton, Daily Nation, 12 December 2007 (at beyondforest.org), who was on the rope; The Standard, 17 December 2015, for 1963. For 1963 the page does not name the peak.
// Firmin and the Italians' flag: Benuzzi, No Picnic on Mount Kenya (1953), p. 137 n. That the two stories meet in him is our own join.
import { fol, head, set, text, note, pic, RED, WHITE } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Two minutes. Best read standing up.'),
  pic('n13-shirt', 10, 18, 312, 447),
  head(['A cook climbed Kenya’s highest peak.', 'This was the flag he flew.'], 62, 280, 252, 60, { color: WHITE, leading: 1.03 }),
  text([
    'There was a rule for the last fifty yards. If one man slipped, the next man on the rope had to jump off the other side.',
    'Early in 1959 Kisoi Munyao stood on Mount Kenya and listened to this. He was a cook, and he had never climbed on ice in his life. Nor had Peter Fullerton, beside him. In front of them a wall of ice fell away on both sides. Beyond it was Batian, the highest point in the country. John Howard went first and cut the steps. Munyao put his feet in them. It took a quarter of an hour.',
    'No African is known to have stood there before him. Nobody had thought of bringing a flag. But somebody had left an old T-shirt on the top, and a piece of bamboo. Up it went. “Tumeshinda!” they shouted. We have won.',
    'They had climbed in memory of Arthur Firmin of Nairobi. Munyao had been his cook, and Firmin had taught him to climb. In 1943 Firmin was one of four men who went up and fetched down the Italians’ flag from page 10.',
    'Nearly five years later Kenya became independent, and this time there was a real flag. On that night in December 1963 Munyao took it up the mountain. One of his friends felt in his rucksack and brought out a bottle of Cointreau.',
    'In Nairobi a loudspeaker told a crowded arena that he had done it. Fullerton was in the crowd. He never forgot the roar. And Munyao, says The Standard of Nairobi, spoke into his radio.',
  ], 62, 352, 260, 84, 3, { size: 13, leading: 1.31, gutter: 7 }),
  head('“Hello all citizens and our visitors. I am Kisoi Munyao.”', 62, 440, 260, 18, { color: RED }),
  note('What he said from the mountain in December 1963, as The Standard of Nairobi gives it', 62, 459.5, 260, 5),
];
