// Issue 009 · page 13 · EIGHT DAYS IN MEXICO · custom: a 400-metre running track to scale, with the headline and the story of the first day
// inside it; beneath, the eight days as bars; at the foot the last race at the left and the runner's portrait at the right. (Rebuilt after the first review.)
// Sources (V4 1.1-1.6; A-keino):
// - The fall, the oxygen, the embrace, the evening, Temu and the bus: Bruno Perucca, Stampa Sera (Turin), 14-15 October 1968, pp. 1, 3
//   [page images]; the translations are ours.
// - Every race, date, hour, place and time: Olympedia, results 60598, 60592, 60581, 60599 [read at source]. The 10,000 m: DNF.
// - 7,347 feet; Ryun's records; his places in the final (ninth at 800 m): AP and UPI, October 1968 [OCR].
// - Illness and bus: The Standard (Nairobi), 7 May 2015; Olympedia. Neither is in any 1968 paper read. Marathon start 15:00: Olympedia.
// - Olympia: The Standard, 25 February 2022 [headline and tag read; the text through search only: attributed].
// - The steeplechase, the terrible hurdler, the zebras: Carlo Moriondo, Stampa Sera, 5 September 1972, p. 11 [page image].
// - The home and the Laurel: Olympedia; Phyllis: V4 1.6.
// - The track: today's standard track (84.39 m straights, 36.50 m radius, eight lanes of 1.22 m); 20 metres is our calculation.
// Not printed: that he finished the 10,000 m; a distance for the run; a doctor; "because of the marathon"; numbers for the home.
import { have } from '../standby.mjs';
const FIRST = `Kipchoge Keino lay on the grass beside the track, and two men held an oxygen cylinder to his face. It was Sunday 13 October 1968, the first day of running at the Olympic Games in Mexico City.
The evening was beautiful. “The setting sun reddened the clouds and the top of the stands,” wrote Bruno Perucca, a reporter from Turin, and the floodlights “gave the track glints of gold”. Thirty-seven men had set off to run 10,000 metres, twenty-five times round, more than two kilometres above the sea, where the air is thin. Keino, a policeman from Kenya, was one of the great favourites. Near the end he lost touch with the leaders and rolled to the ground.
Then he got up and ran on. The race was already won. The winner was another Kenyan, Naftali Temu, and when Keino came to him he stopped, put his arms round him, and set off again. He still had a lap to run.
No Kenyan had ever won an Olympic gold medal before Temu. In the confusion his team’s bus left without him, so the new champion started walking to the athletes’ village, with the medal round his neck. Some Soviet athletes saw him and gave him a lift. At the gate at least a thousand people were waiting. They carried him in on their shoulders, and he wept with joy.`;
const WEEK = `By the second Sunday Keino had run five races and had a silver medal. The sixth was the final of the 1,500 metres, against Jim Ryun of the United States. Nobody had ever run the distance faster than Ryun.
Later accounts say that Keino was ill all that week with gallbladder trouble. They say that his bus was stuck in traffic on the way to the final, so he got off and ran to the stadium. The newspapers of that week, as far as we have read them, mention neither.
They started at half past three. Keino’s team-mate Ben Jipcho tore round the first lap in 56 seconds, with Keino at his shoulder. Jipcho paid for it and came tenth. After two laps Keino was in front, and Ryun was thirty metres behind. Ryun came through the field from ninth place to second, but he could not catch the man in front. Keino won by almost three seconds, in the fastest time ever run at the Olympics.
The Standard of Nairobi has reported that his daughter was born that same day. They called her Olympia.
When his racing days were over, he and his wife, Phyllis, gave a home to orphaned children on a farm in western Kenya.
But look up the 10,000 metres of 1968. The official result still says that he did not finish.
And he was not the runner in the family, he told reporters in 1972. That was his father, who used to chase zebras across the savannah. Now and then he caught one by the tail.`;
const PORTRAIT = [
    { add: { type: 'headline', x: 10, y: 408, w: 154, h: 31, size: 37, leading: 1.02, color: '#B5121B', text: '“He is the fastest man I have ever seen.”' } },
    { add: { type: 'body', x: 10, y: 438.5, w: 154, h: 7, columns: 1, size: 11, leading: 1.3, justify: false, dropcap: false, text: 'Kipchoge Keino, in 1972. He was not talking about a runner' } },
    { add: { type: 'image', x: 168, y: 267, w: 154, h: 178, img: 'p13-keino', fit: 'cover', caption: 'Kipchoge Keino in 2014.', credit: 'RALF ROLETSCHEK · CC BY 3.0' } },
];
// until the photograph comes: the stripes of his father's zebras, and his line about him, large; the story keeps the joke for its end
const STRIPES = [
    { add: { type: 'image', x: 115.33, y: 267, w: 206.67, h: 178, img: 'p13-zebra', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'box', x: 131, y: 305, w: 175.33, h: 102, fill: '#faf7ef', border: 1.2, borderColor: 'ink' } },
    { add: { type: 'headline', x: 141, y: 314, w: 160, h: 72, size: 61, leading: 1.02, color: '#B5121B', text: '“He is the fastest\nman I have\never seen.”' } },
    { add: { type: 'body', x: 141, y: 392, w: 156, h: 9, columns: 1, size: 12, leading: 1.3, justify: false, dropcap: false, text: 'Kipchoge Keino, in 1972. He was not talking about a runner' } },
];
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'EIGHT DAYS IN MEXICO', sub: 'the Olympic Games, October 1968' } },
    { add: { type: 'image', x: 10, y: 37, w: 312, h: 163.2, img: 'p13-track', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'headline', x: 66, y: 56, w: 200, h: 33, size: 84, leading: 1, align: 'center', text: 'He got up' } },
    { add: { type: 'body', x: 56, y: 91, w: 220, h: 86, columns: 4, gutter: 5, size: 11.6, leading: 1.38, justify: false, dropcap: true, text: FIRST } },
    { add: { type: 'body', x: 10, y: 201.5, w: 312, h: 5, columns: 1, size: 9.4, leading: 1.3, justify: false, dropcap: false, color: '#6b665c', text: 'A running track of today’s standard size, to scale. At the finish: how far Keino was ahead of Jim Ryun on the second Sunday, by our own sum.' } },
    { add: { type: 'kicker', x: 10, y: 211, w: 312, h: 5, color: '#B5121B', text: 'KEINO’S WEEK · EACH RED BAR IS A RACE, DRAWN TO ITS LENGTH; EACH DIVISION IS ONE LAP' } },
    { add: { type: 'image', x: 10, y: 219, w: 312, h: 42, img: 'p13-week', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 10, y: 267, w: have('p13-keino') ? 154 : 101.33, h: have('p13-keino') ? 138 : 179, columns: have('p13-keino') ? 3 : 2, gutter: 4, size: 11.6, leading: 1.38, justify: false, dropcap: false, text: WEEK } },
    ...(have('p13-keino') ? PORTRAIT : STRIPES),
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p13-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
