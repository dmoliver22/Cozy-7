// Issue 009 · page 10 · TWO FLAGS ON ONE MOUNTAIN · custom: a triptych. The mountain itself in the middle, in colour, with a white line from each
// flag to its own peak and a headline on either side; beneath it the prisoners' story at the left, Munyao's at the right, and between them
// Melhuish's photograph and the man who joins the two. The photograph: Franco Pecchio, 31 December 2008, CC BY 2.0; the peaks named by him, left to right.
// Sources (V3, Q1-Q2, and B, story 1):
// - Felice Benuzzi, No Picnic on Mount Kenya (Readers Union / Kimber, 1953), pp. 19-22, 34-35, 46, 48-50, 62-63, 150, 157-159, 172-174, 187-197, 203-211;
//   footnote p. 137 and p. 169 for Firmin [page images for 34, 48-50, 62-63, 137, 169, 173, 189, 209, 210; the rest in the scan's text]. In copyright: short quotations.
// - Peter Fullerton, "Through 'The Gate of the Mists' with Kisoi Munyao on Mount Kenya", Daily Nation, 12 December 2007 [read]: Munyao was Firmin's
//   cook, Firmin taught him to climb, the T-shirt, Machakos, the arena. The Standard, 17 December 2015 [read]: the radio words, the Cointreau.
//   KTN, 20 October 2016 [caption read]: Teddy and the constitution.
// The join of Firmin's two halves is ours; no source found makes it.
// Not printed: ages; hospital bills; snowstorms; fireworks; which twin summit; "midnight"; that Firmin himself took the flag down; the state funeral; the two friends' names (Robert Chambers and Denis Rutovitz); the argument about the summits.
const OUT = `At five past twelve on Sunday 24 January 1943 a man who was dressed like a British officer walked up to the garden gate of a prison camp at Nanyuki. He unlocked it. “Come on! Quick!” he shouted, in English, at three prisoners with shovels. The three walked out. The man locked the gate behind them and strolled away. He was a prisoner too.
The camp held Italians, and from between the huts, on a clear morning, you could see Mount Kenya. Felice Benuzzi had been looking at it for eight months. He was not trying to get home. He wanted to climb the mountain and come back.
Everything had to be made. The key was copied from a print in a lump of tar, and would not turn until somebody thought of oiling it. The spikes for their boots were cut from the mudguards of a scrapped car. Giovanni Balletto, a doctor, could climb. Enzo Barsotti could not, and he had a fever on the day. “It’s all right,” he said. “I have left my will in my barrack.”
They left a letter as well. They would be back within fourteen days, it said. “We regret causing you this bother.”
A blizzard turned them back from the highest peak. Two days later, on 6 February, they stood on the third peak, Point Lenana, with an Italian flag that had come up in three pieces, one of them in a hat. They put their names in a bottle and left it there.
On the way down the food ran out. Benuzzi had hidden one biscuit. They cut it in three, and each piece was the size of a fingernail. “It tasted heavenly.” Lower down, two Kenyans gave them a drink that smelled of honey. Benuzzi was sure that they were after the reward for escaped prisoners. They asked for soap and razor blades, and said goodbye.
Before dawn on 10 February the three crept back into the camp under the sentry towers. They slept, ate, had their hair cut, put on ironed clothes and went to see the British officer. “Good morning!” they said.
The punishment was twenty-eight days in the cells. The commandant let them out after seven. He had, he told them, “appreciated our sporting effort”. From the window of the cell you could see the mountain.`;
const UP = `The flag was just an old T-shirt. The flagpole was a piece of bamboo that they had found on the top. It was early in 1959, and Kisoi Munyao was standing on Batian, the highest point in Kenya. No African is known to have stood there before him, and nobody had thought of bringing a flag.
He had never climbed on ice until that day. The leader cut steps, and Munyao put his feet in them. It took a quarter of an hour. From the top he could see Machakos, his home district, with all its hills and valleys ironed flat by the distance. “Tumeshinda!” they shouted. We have won.
Nearly five years later Kenya became independent, and this time there was a real flag. On that night in December 1963 Munyao took it up the mountain with two friends. The Standard of Nairobi says that he spoke to the prime minister by radio. “Hello all citizens and our visitors,” he said. “I am Kisoi Munyao, speaking to you from the peak of Mt Kenya.” One of his friends felt in his rucksack and brought out a bottle of Cointreau.
Down in Nairobi an arena was full of people. A loudspeaker told them that Munyao had been on the top of the mountain, and that he was being flown in to meet Jomo Kenyatta. Peter Fullerton was in the crowd. He had stood on Batian with Munyao, next to the shirt. He could not get to his friend that day. But he wrote, forty-four years later, that he still remembered “the roar of congratulation from the crowd”.
In 2010 Munyao’s son Teddy climbed the mountain. He was carrying his country’s new constitution.`;
const MID = `About a week after the Italians left it there, some climbers from Nairobi saw a flag on Point Lenana. Four of them brought it down. One was Arthur Firmin.
Firmin taught his cook to climb. The cook was Kisoi Munyao. When Munyao stood on the highest point in 1959 it was on a climb in memory of Firmin, who had died after an accident in the Himalaya.`;
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'TWO FLAGS ON ONE MOUNTAIN', sub: 'Mount Kenya, 1943 to 2010' } },
    { add: { type: 'headline', x: 10, y: 37, w: 76, h: 72, size: 37, leading: 1.02, text: 'They broke\nout of prison\nto climb it.\nThen they\nbroke back in' } },
    { add: { type: 'deck', x: 10, y: 113, w: 74, h: 32, size: 13, text: 'In 1943 three Italian prisoners of war let themselves out of a British camp. They had a flag in three pieces.' } },
    { add: { type: 'image', x: 89, y: 37, w: 154, h: 117, img: 'p10-peaks', fit: 'cover',
      caption: 'Mount Kenya. Point Lenana, 4,985 metres, is on the left. The twin summits on the right are Nelion and, just beyond it, Batian, the highest: 5,199 metres.', credit: 'FRANCO PECCHIO, 2008 · CC BY 2.0' } },
    { add: { type: 'rule', x: 113.6, y: 58, w: 1, h: 15.5, orientation: 'v', thickness: 0.5, color: '#ffffff' } },
    { add: { type: 'kicker', x: 94, y: 43, w: 60, h: 5, style: 'plain', size: 10, color: '#ffffff', text: '6 FEBRUARY 1943' } },
    { add: { type: 'body', x: 94, y: 48.5, w: 62, h: 10, columns: 1, size: 11, leading: 1.25, justify: false, dropcap: false, color: '#ffffff', text: 'The Italian flag, in three pieces' } },
    { add: { type: 'rule', x: 190.4, y: 57, w: 1, h: 8, orientation: 'v', thickness: 0.5, color: '#ffffff' } },
    { add: { type: 'kicker', x: 171, y: 41, w: 70, h: 5, style: 'plain', size: 10, color: '#ffffff', text: 'EARLY 1959' } },
    { add: { type: 'body', x: 171, y: 46.5, w: 70, h: 10, columns: 1, size: 11, leading: 1.25, justify: false, dropcap: false, color: '#ffffff', text: 'An old T-shirt on a bamboo pole' } },
    { add: { type: 'headline', x: 247, y: 37, w: 75, h: 72, size: 37, leading: 1.02, text: 'The cook\nwho carried\nup his\ncountry’s\nflag' } },
    { add: { type: 'deck', x: 247, y: 113, w: 74, h: 32, size: 13, text: 'Kisoi Munyao climbed it in 1959 with an old shirt. In 1963 he went back with the real thing.' } },
    { add: { type: 'body', x: 10, y: 160, w: 101.33, h: 285, columns: 2, gutter: 4, size: 11.6, leading: 1.38, justify: false, dropcap: true, text: OUT } },
    { add: { type: 'image', x: 115.33, y: 160, w: 101.33, h: 184, img: 'p10-face', fit: 'cover',
      caption: 'The eastern face of Mount Kenya. J. D. Melhuish took the photograph. Benuzzi thanks him in his book.', credit: 'GREGORY, 1921 · PUBLIC DOMAIN' } },
    { add: { type: 'box', x: 115.33, y: 348, w: 101.33, h: 97, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 119.33, y: 351, w: 93.33, h: 5, color: '#B5121B', text: 'THE MAN IN THE MIDDLE' } },
    { add: { type: 'headline', x: 119.33, y: 357.5, w: 93.33, h: 20, size: 18.4, leading: 1.04, text: 'He helped bring one flag down, and\ntaught the man with the other' } },
    { add: { type: 'body', x: 119.33, y: 380, w: 93.33, h: 63, columns: 2, gutter: 4, size: 11.6, leading: 1.37, justify: false, dropcap: false, text: MID } },
    { add: { type: 'body', x: 220.67, y: 160, w: 101.33, h: 212, columns: 2, gutter: 4, size: 11.6, leading: 1.38, justify: false, dropcap: true, text: UP } },
    { add: { type: 'headline', x: 220.67, y: 375, w: 101.33, h: 62, size: 50, leading: 1.02, color: '#B5121B', text: '“Kenya,\nKenyatta, the\nflag is flying.”' } },
    { add: { type: 'body', x: 220.67, y: 438.5, w: 101.33, h: 7, columns: 1, size: 11, leading: 1.3, justify: false, dropcap: false, text: 'Kisoi Munyao, from the top, in December 1963' } },
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p10-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
