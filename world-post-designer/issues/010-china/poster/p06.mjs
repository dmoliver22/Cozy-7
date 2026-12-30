import { fol, head, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/Q, story 3 with its SECOND ROUND. One witness for the evening: Li Songshou (1921-2010), told to Hei Tao, text of 9 May 2006 (Wenhui Daily, 24 September 2018; The Paper, extract from the book of 2018).
// The 183 metres are a calculation: five minutes at 24 inches a second, the usual speed of such machines. Do not write that the wire ran out. The make of the machine and the length to the second are not known. No melody is printed.
export default [
  fol('Three minutes. Then go and find the tune.'),
  pic('n06-wire', 10, 18, 312, 264),
  note('This picture is one line. It never breaks. It is 183 metres long: about as much steel wire as ran through such a machine in five minutes. The man is nobody’s likeness. Drawn by The World Post.', 10, 284, 312, 6),
  head('A blind fiddler heard himself on a recorder, and hugged it.', 10, 291, 312, 22),
  head('“That’s me playing!”', 10, 311, 312, 50, { color: RED }),
  text(['At half past seven in the evening on 2 September 1950, in a room in the town of Wuxi, a professor was waiting to record a blind man on a steel wire. The man came in washed and neatly dressed, with a lute on his back. He did not own a fiddle. The one he was going to play came from a shop.',
    'His name was Hua Yanjun, but the town called him A Bing. He played in its streets at night, walking. There was one tune that Li Songshou, the boy next door, had learned just by listening. What was it called? Nothing, said A Bing. He was only scraping about.',
    'Li went away to study. One day in Nanjing he was warming up his fingers with the tune, and his teacher stopped him. That was a masterpiece, he said. Somebody had bled for it.',
    'Then Professor Yang Yinliu walked in. When he was eleven years old, the blind man had taught him the lute. Now, said Li, A Bing was spitting blood. Write it all down, said Yang, or it may be too late.',
    '“I’ll count one, two, three,” he told A Bing that evening. “Play it as you always do, and don’t speak.” The wire turned for about five minutes. And what was the tune called? A Bing thought for a long time, and found it a name. Then they ran the wire back.',
    'A Bing heard a fiddle. He felt his way along the table and put both arms round the machine. “Not one mistake!” he shouted. “That’s me playing, that’s me!” It must have the breath of the immortals in it, he said. Turn it up. No, louder still. And what did such a thing cost? He would like to buy one, to play with.',
    'They recorded six pieces in two days. In November the music school invited him to give a concert. He was in bed. “I’m afraid I can’t go now,” he said. He died on 4 December, ninety-three days after he had heard himself play.',
    'Li, who was in the room, told the story fifty-six years later. The tune still has the name that it was given that night, The Moon Reflected in the Second Spring. It is one of the best-loved in China.'], 10, 362, 312, 100, 4, { size: 13, leading: 1.32, gap: 7 }),
];
