// Sources: research_notes/M, story 2: ILAM TR164-15 to 17 (H. Tracey's notes); NPR, 28 June 2015 (R. Kailath). Rodgers died on 26 May 1933 (en.wikipedia.org, read).
// "Half antelope" is Tracey's reading of a funny song, through an interpreter: always "by his account". What became of Chemutoi Ketienya was not found.
import { fol, head, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Three minutes. Somebody should sing it.'),
  pic('n04-record', 10, 18, 312, 447),
  head(['The girls were too shy to sing.', 'Then they told a star to jump out of his clothes.'], 18, 19, 296, 74, { color: CREAM }),
  set('Chemirocha', 121, 187, 90, 16, 39, { color: RED, align: 'center' }),
  set('Chemutoi Ketienya and Kipsigis girls', 121, 204.5, 90, 8, 14, { align: 'center' }),
  set(['15 September 1950', '1 minute 23 seconds'], 121, 235, 90, 14, 14, { align: 'center', leading: 1.12 }),
  text([
    'On 15 September 1950, in the west of Kenya, the young men of a Kipsigis village finished their song for the man with the recording machine. Then they owned up. It was really their sisters’ song, but their sisters were too shy to sing it.',
    'Hugh Tracey, whose machine it was, did not go away. “Eventually,” he noted, “the girls were persuaded to sing.”',
    'Chemutoi Ketienya led them. The song was about a man called Chemirocha. That was how the district said Jimmie Rodgers, the American country singer, whose records had been the first ever heard there.',
    'They knew the voice and had never seen the man, so the girls filled in the rest. By Tracey’s account they gave him the feet of an antelope. Then they begged him to dance, and to go on dancing until he would “jump clear out of his clothes”. In the archive it is filed under humorous songs.',
    'He never came. He had died in New York in 1933, when some of the singers were small and some were not born.',
    'In 2014 people from the archive, in South Africa, brought the songs home. They gave a disc to Cheriyot Arap Kuri, who was 88. He turned it over in his hands and asked how you played it. Could they not send the songs to people’s phones?',
    'Elizabeth Betts had been a little girl on the day of the recording. She still knew every song by heart. She had wondered, she said, where they had gone.',
  ], 20, 316, 292, 108, 3, { size: 14.4, leading: 1.31, gutter: 8 }),
  head('It came home 64 years later on a CD. Nobody there had a CD player.', 20, 427, 292, 26, { color: RED }),
  note('A ten-inch record at actual size. The groove goes round 108 times: one minute and 23 seconds at 78 turns a minute. Drawn by The World Post.', 20, 456, 292, 5),
];
