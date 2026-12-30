import { fol, head, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/Q, story 3 with its SECOND ROUND. One witness for the evening: Li Songshou (1921-2010), told to Hei Tao, text of 9 May 2006 (Wenhui Daily, 24 September 2018; The Paper, extract from the book of 2018).
// The 91 metres are a calculation: half of five minutes at 24 inches a second, the usual speed of such machines. Do not write that the wire ran out. The make of the machine and the length to the second are not known. No melody is printed. The Second Spring is a real spring in Huishan, Wuxi, where he often played (Wikipedia, Erquan Yingyue, read).
// The bow lies along the neck because the hair of an erhu's bow runs between its two strings.
export default [
  fol('Three minutes. Then go and find the tune.'),
  pic('n06-wire', 10, 18, 312, 206),
  note('This picture is one line. It never breaks. It is ninety-one metres long: about half as much as the steel wire that ran through such a machine in five minutes. Drawn by The World Post.', 10, 226, 312, 6),
  head('A blind fiddler heard his own recording, and hugged the machine.', 10, 233, 312, 22),
  head('“That’s me playing!”', 10, 253, 312, 50, { color: RED }),
  text(['“Not one mistake!” he shouted. “That’s me playing, that’s me!” It must have the breath of the immortals in it, he said. Turn it up. No, louder still. And what did such a thing cost? He would like to buy one, to play with.',
    'His name was Hua Yanjun, but everybody in the town of Wuxi called him A Bing. He was blind. At night he walked the streets and played for money, and you could hear him from a long way off. There was one tune that a neighbour’s boy, Li Songshou, had learned just by listening. He had often asked what it was called. Nothing, said A Bing. He was only scraping about.',
    'The boy grew up, went to Nanjing, and took lessons on the fiddle. One cold day he was warming his fingers with the blind man’s tune when his teacher stopped him. That was a masterpiece, he said. Somebody had bled for it.',
    'Just then another professor, Yang Yinliu, walked in. He knew A Bing. When he was eleven years old, A Bing had taught him the lute. And now, said Li, his old teacher was at home in Wuxi, spitting blood. Write it all down, said Yang, or it may be too late.',
    'It nearly was. On 2 September 1950 Yang came with a machine that recorded on a steel wire. A Bing no longer had anything to play, so his friends had borrowed a fiddle from a shop. He came in at half past seven in the evening, washed and neatly dressed. “I’ll count one, two, three,” said Yang. “Play it as you always do, and don’t speak.”',
    'The wire turned for about five minutes. What was the tune called? It still had no name. It must have one, said the professor. A Bing thought for a long time, and found it a name. By now the wire had run back, and out of the machine came a fiddle. He felt his way along the table, and put both arms round it.',
    'They recorded six pieces in two days. In November the music school invited him to give a concert. He was in bed. “I’m afraid I can’t go now,” he said. He died on 4 December, ninety-three days after he had heard himself play.',
    'Li, who was in the room, told the story when he was an old man. The tune is one of the best-known in China, and it still has the name that it was given that night: The Moon Reflected in the Second Spring. The Second Spring is not a season. It is a spring of water in Wuxi, and he often used to play beside it. A blind man had named his tune after the moon on the water.'], 10, 308, 312, 155, 4, { size: 14.6, leading: 1.34, gap: 7 }),
];
