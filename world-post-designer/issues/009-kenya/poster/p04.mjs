// Sources: research_notes/M, story 2: ILAM TR164-15 to 17 (H. Tracey's notes); NPR, 28 June 2015 (R. Kailath). Rodgers died on 26 May 1933 (en.wikipedia.org, read).
// "Half antelope" is Tracey's reading of a funny song, through an interpreter: always "by his account". What became of Chemutoi Ketienya was not found.
import { fol, head, set, deck, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Three minutes. Somebody should sing it.'),
  pic('n04-record', 10, 18, 312, 447),
  head(['They only knew him from a record.', 'So they gave him hooves.'], 18, 19, 296, 74, { color: CREAM, leading: .96 }),
  deck('The singer Jimmie Rodgers had died in New York in 1933. In 1950 these girls in the west of Kenya were still begging him to come and dance.', 18, 73, 296, 24, 19.5, { color: CREAM }),
  set('Chemirocha', 121, 187, 90, 16, 39, { color: RED, align: 'center' }),
  set('Chemutoi Ketienya and Kipsigis girls', 121, 204.5, 90, 8, 14, { align: 'center' }),
  set(['15 September 1950', '1 minute 23 seconds'], 121, 235, 90, 14, 14, { align: 'center', leading: 1.12 }),
  text([
    'The young men had finished their song for the man with the recording machine. Then they owned up. It was really their sisters’ song, but their sisters were too shy to sing it.',
    'It was 15 September 1950, in a village of the Kipsigis people. Hugh Tracey, whose machine it was, did not pack up. “Eventually,” he noted, “the girls were persuaded to sing.”',
    'Chemutoi Ketienya led them. The song was about a man called Chemirocha. That was how the district said Jimmie Rodgers, the American country singer, whose records had been the first ever heard there.',
    'They knew the voice and had never seen the man, so the girls filled in the rest. By Tracey’s account they gave him the feet of an antelope. Then they begged him to dance, and to go on dancing until he would “jump clear out of his clothes”.',
    'He never came. He had been dead for seventeen years.',
    'More than sixty years later people from the archive, in South Africa, brought the song home. They gave a disc to Cheriyot Arap Kuri, who was 88. He turned it over in his hands and asked how you played it. Nobody there had a CD player. Could they not, the village asked, send the songs to people’s phones?',
    'Elizabeth Betts had been a little girl on the day of the recording. She still knew every song by heart. She had wondered, she said, where they had gone.',
  ], 20, 316, 292, 108, 3, { size: 14.4, leading: 1.31, gutter: 8 }),
  head('It came home 60 years later on a CD. Nobody there had a CD player.', 20, 427, 292, 26, { color: RED }),
  note('A ten-inch record at actual size. The groove goes round 108 times: one minute and 23 seconds at 78 turns a minute. Drawn by The World Post.', 20, 456, 292, 5),
];
