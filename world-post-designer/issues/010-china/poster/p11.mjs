import { fol, head, set, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/T, story 1 with its SECOND ROUND. L. Giles, Ch'iu Chin: a Chinese Heroine (London, 1917), pp. 9-18, read: the talk of 17 March 1907 and the knock at night as Ch'en Ch'u-p'ei, a friend of both, wrote them down.
// chinanews.com.cn, 19 May 2011, and chinawriter.com.cn, 4 July 2022, read: the gold, the daughter Meirong, the night of 27 November 1907, 25 January 1908, July 1927, Xu's grave. "To see the bracelets": our translation.
// Not said: lovers, "Joan of Arc", the size of the crowd, Wu Zhiying's share (she bought the land with Xu; there is no room to tell it). The hill was a charity's burying ground.
export default [
  fol('Two minutes. For somebody you would dig for.'),
  pic('n11-snow', 10, 18, 312, 447),
  head(['“If you die, I will', 'see to your funeral.”'], 18, 21, 296, 70, { color: CREAM, leading: 1.03, maxSize: 96 }),
  head('It began as a joke.', 18, 224, 206, 34, { color: RED }),
  text(['Two friends were walking round a hero’s tomb beside the lake at Hangzhou. It was 17 March 1907, and nearly dark. “I suppose you would like to be buried in this spot when you die?” said Xu Zihua. That would be too much happiness, said Qiu Jin. “If you die,” said Xu, “I will see to your funeral.” But what if she went first? Would Qiu do it for her?',
    'Qiu Jin laughed. “If I find that it can be done cheaply, I will.”',
    'Xu was a widow who wrote poems. Qiu was planning an armed rising against the emperor’s government. That same day she had drawn a secret map of the roads.',
    'One night in late May somebody knocked at Xu’s door. The rising was near, and the money was gone. Xu turned out her jewel box and gave it all to her. Qiu pulled two bracelets off her arms. “As one never knows what may happen,” she said, “I should like you to have these.” Then, at the door: “Of course I can trust you to keep the promise that you gave me?”',
    'On 15 July, at daybreak, they cut off Qiu Jin’s head. None of her family dared to come for her. A charity put her in a coffin and buried it on a hill at Shaoxing.',
    'That autumn Xu’s young daughter died. On 27 November Xu crossed the river in wind and snow. She climbed the hill by night with Qiu Jin’s elder brother, and by candle and torch they looked for the coffin until they found it. In January she buried her friend beside the lake, as she had said she would.',
    'Before the year was out the government had the grave levelled, and wanted Xu under arrest. In 1912, when there was no emperor any more, she fetched the coffin back and did it again.',
    'Qiu Jin had left a daughter of six. In July 1927, when the girl was grown up and had finished her studies, Xu gave her the two bracelets, and wrote down where they had come from.'], 18, 262, 222, 124, 3, { size: 13.4, leading: 1.31, gutter: 7 }),
  pic('n11-bracelets', 18, 388, 107, 70.73),
  set(['“To see them is like', 'seeing your mother.”'], 134, 397, 124, 34, 38, { color: RED, leading: 1.08 }),
  text('So Xu wrote to Qiu Jin’s daughter in 1927. She died in 1935. Her grave looks across at her friend’s.', 134, 432, 116, 22, 1, { size: 15.5, leading: 1.3 }),
  note('The bracelets were of green jade, which this paper cannot print. Drawn by The World Post.', 134, 455, 112, 8),
];
