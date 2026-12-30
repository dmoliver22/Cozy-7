// Issue 009 · page 13 · EIGHT DAYS IN MEXICO · custom: a 400-metre running track to scale, with the story of the first day in the infield,
// the words of the page in its left-hand curve and the week's count in its right; beneath, the eight days as bars, and the rest of the week.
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
const FIRST = `Kipchoge Keino lay on the grass beside the track, and two men held an oxygen cylinder to his face. It was Sunday 13 October 1968, the first day of running at the Olympic Games in Mexico City.
The evening was beautiful. “The setting sun reddened the clouds and the top of the stands,” wrote Bruno Perucca, a reporter from Turin, and the floodlights “gave the track glints of gold”. Thirty-seven men had set off to run 10,000 metres, twenty-five times round, more than two kilometres above the sea, where the air is thin. Keino, a policeman from Kenya, was one of the great favourites. Near the end he lost touch with the leaders and rolled to the ground.
Then he got up and ran on. The race was already won. The winner was another Kenyan, Naftali Temu, and when Keino came to him he stopped, put his arms round him, and ran on.
No Kenyan had ever won an Olympic gold medal before Temu. In the confusion his team’s bus left without him, so the new champion started walking to the athletes’ village, with the medal round his neck. Some Soviet athletes saw him and gave him a lift. At the gate at least a thousand people were waiting. They carried him in on their shoulders, and he wept with joy.`;
const WEEK = `Two days later Keino ran again. He won his heat of the 5,000 metres on the Tuesday. On the Thursday he lost the final by two-tenths of a second and had a silver medal. At eleven on the Friday morning he was back for the 1,500 metres. On the Saturday he came second in his semi-final, behind Jim Ryun of the United States. Nobody had ever run the distance faster than Ryun. The final was on the Sunday afternoon.
Later accounts say that Keino was ill all that week with gallbladder trouble. No newspaper we have read from that week mentions it. The story told ever since is that his bus was stuck in traffic on the way to the final, and that he got off and ran to the stadium. The marathon had set off through the city half an hour before his race.
They started at half past three. Keino’s team-mate Ben Jipcho tore round the first lap in 56 seconds, with Keino at his shoulder. Jipcho paid for it and came tenth. After two laps Keino was in front, and Ryun was thirty metres behind. Ryun came through the field from ninth place to second, but he could not catch the man in front. Keino won by almost three seconds, in the fastest time ever run at the Olympics.
The Standard of Nairobi has reported that his daughter was born that same day. They called her Olympia.
Four years later, in Munich, he won another gold medal, for the steeplechase, and told the reporters that he was a terrible hurdler. The real runner in the family was his father, he said. He used to chase zebras across the savannah, and now and then he caught one by the tail.
When his racing days were over, he and his wife, Phyllis, gave a home to orphaned children on a farm in western Kenya. In 2016, at the opening of the Games in Rio, he was given the first Olympic Laurel.
But look up the 10,000 metres of 1968. The official result still says that he did not finish.`;
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'EIGHT DAYS IN MEXICO', sub: 'the Olympic Games, October 1968' } },
    { add: { type: 'headline', x: 10, y: 36.5, w: 150, h: 30, size: 72, leading: 1, text: 'He got up' } },
    { add: { type: 'deck', x: 168, y: 43, w: 154, h: 18, size: 13.5, text: 'On the first Sunday he was flat on the grass with an oxygen cylinder. On the second he ran his sixth race of the week, and nobody caught him.' } },
    { add: { type: 'image', x: 10, y: 67, w: 312, h: 163.2, img: 'p13-track', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 95, y: 90, w: 142, h: 118, columns: 3, gutter: 4.5, size: 9.9, leading: 1.38, justify: false, dropcap: true, text: FIRST } },
    { add: { type: 'headline', x: 32, y: 122, w: 58, h: 44, size: 18.5, leading: 1.14, text: '“He stopped once more, to embrace Temu, then set off again; he still had a lap to run.”' } },
    { add: { type: 'body', x: 32, y: 167, w: 58, h: 9, columns: 1, size: 9, leading: 1.3, justify: false, dropcap: false, text: 'Bruno Perucca, Stampa Sera, Turin, 14 October 1968' } },
    { add: { type: 'headline', x: 245, y: 113, w: 56, h: 13, size: 30, leading: 1, color: '#B5121B', text: '6 races' } },
    { add: { type: 'body', x: 245, y: 125.6, w: 56, h: 6, columns: 1, size: 10.5, leading: 1.3, justify: false, dropcap: false, text: 'in eight days' } },
    { add: { type: 'headline', x: 245, y: 136, w: 56, h: 13, size: 30, leading: 1, color: '#B5121B', text: '2 medals' } },
    { add: { type: 'body', x: 245, y: 148.6, w: 56, h: 6, columns: 1, size: 10.5, leading: 1.3, justify: false, dropcap: false, text: 'one silver, one gold' } },
    { add: { type: 'headline', x: 245, y: 159, w: 56, h: 13, size: 30, leading: 1, color: '#B5121B', text: '1 embrace' } },
    { add: { type: 'body', x: 245, y: 171.6, w: 56, h: 6, columns: 1, size: 10.5, leading: 1.3, justify: false, dropcap: false, text: 'with a lap still to run' } },
    { add: { type: 'body', x: 10, y: 231.5, w: 312, h: 5, columns: 1, size: 8.4, leading: 1.3, justify: false, dropcap: false, color: '#6b665c', text: 'A running track of today’s standard size, to scale. At the finish: how far Keino was ahead of Jim Ryun on the second Sunday, at Ryun’s average speed (our calculation).' } },
    { add: { type: 'kicker', x: 10, y: 240, w: 312, h: 5, color: '#B5121B', text: 'KEINO’S WEEK · EACH RED BAR IS A RACE, DRAWN TO ITS LENGTH; EACH DIVISION IS ONE LAP' } },
    { add: { type: 'image', x: 10, y: 248, w: 312, h: 42, img: 'p13-week', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 10, y: 297, w: 206.67, h: 105, columns: 4, gutter: 4, size: 10.2, leading: 1.38, justify: false, dropcap: false, text: WEEK } },
    { add: { type: 'pullquote', x: 10, y: 396, w: 206.67, h: 48, size: 26, color: '#B5121B', style: 'rules', text: 'He is the fastest man I have ever seen.', attribution: 'Keino on his father, who chased zebras' } },
    { add: { type: 'image', x: 220.67, y: 297, w: 101.33, h: 148, img: 'p13-keino', fit: 'cover', caption: 'Kipchoge Keino in 2014.', credit: 'RALF ROLETSCHEK · CC BY 3.0' } },
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p13-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
