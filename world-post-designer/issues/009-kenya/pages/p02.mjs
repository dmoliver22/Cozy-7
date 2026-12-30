// Issue 009 · page 2 · THE TOWER AND THE TREE · custom: a tower the height of the page in the fifth column, to scale, with a woman and a tree at
// its foot; the numbers of the affair down the sixth column; the story in four columns at the left; Maathai's retort across them; and at the
// foot the government's own list of the dead of 1922 as a document.
// Sources (V1, sections 3-7):
// - The tower: P. Stamp, Current History, May 1991, pp. 228-229 [read]; Defending the Earth (HRW/NRDC, 1992), pp. 43-46 [read]; October 1989: Mutongi 2017 p. 209.
//   Press 2015, pp. 216-217 (read again 30 Dec 2026): polite letters, donors, "It has been cracked by this woman", "Don't come talking to me about my womanhood".
//   19 June 1990: Daily Nation, 20 June 1990, in FBIS-AFR-90-144. Scrapped by May 1991: Stamp.
// - Trees: UNESCO Courier, December 1999, p. 46 [page image]; Defending the Earth pp. 43-44; thirty million by 2004: the Nobel Committee.
// - 10 March 1992: KNA, FBIS-AFR-92-048 p. 4. The cathedral basement, "all but one" by the end of the year: Press p. 237. Eleven months: The Standard,
//   28 Oct 2020. The last man: "by most accounts" (search only). The matatus: Mutongi pp. 209-210.
// - Ihururu, 8 October 2004: O. D. Mjos, presentation speech, 10 December 2004 [read].
// - 1922: Cmd. 1691 (May 1922), pp. 15, 17, 19 [page images]; Thuku: McGregor Ross 1927, pp. 224-228. Nyanjiru: the wording settled in V1, section 6.
// Not printed: February 1990; July 1990; where the statue would have stood; the seven trees' names; the hotel; Mount Kenya; any homecoming.
const STORY = `In October 1989 Wangari Maathai heard that a tower was to be built in the middle of Uhuru Park, and she sat down and wrote a letter.
The tower would have some sixty storeys. It would belong to the ruling party, and the plan came with a statue of the president, Daniel arap Moi, four storeys high. The park was where Nairobi lay down on the grass at lunchtime. She wrote to the government. She wrote to the foreign lenders who would be asked to pay. She kept every letter polite.
The answers were not. Parliament stopped its work to talk about her, and members made crude jokes about her divorce. The president said that people who were against the tower had insects in their heads. Women of the ruling party marched against her, with police officers leading the way. She went to court and lost. Her organisation was given twenty-four hours to leave the office it had used for ten years.
What her organisation did was plant trees. She was a scientist, the first woman in East and Central Africa to earn a doctorate. In 1977 she and some women from the National Council of Women planted seven trees in a small park. “At that time we had no tree nursery, no staff and no funds,” she wrote. Then she went to the villages. She called the women who joined her “foresters without diplomas”, and paid them a little for each seedling that lived three months.
“If I didn’t react to their interfering with the central park,” she said, “I may as well not plant another tree.”
So the letters went on. In June 1990 Moi was still promising to build. But the money had to come from abroad, and the lenders had begun to ask why. By May 1991 the skyscraper had been given up. People had believed that the party was a rock, she said years later, and that nobody could move it. Now they told one another: “It has been cracked by this woman.”
That is why, in 1992, the mothers on page 1 came to her house. A week after the police took them out of the park they were back in the city, and so was she. On 10 March the High Court turned their sons down. The mothers chained their hands together, and hers with them, and led a huge procession through the streets. The judges could not free their sons, she told the crowd, because the judges were not free either.
They moved into the basement of All Saints’ Cathedral, beside the park, and stayed for eleven months. Drivers of matatus, the painted minibuses of Nairobi, changed their routes so that they could pass the mothers’ corner and sound their horns. By the end of the year all but one of some fifty prisoners had been let out. By most accounts the last of them came out in January 1993.
On 8 October 2004 Maathai was in the village of Ihururu, handing out food, when somebody rang from Oslo on a bad line. “My God, my God,” she said. She told the people round her, most of them women, that she had won the Nobel Peace Prize. They clapped politely. Then she told them that it came with so much money that she couldn’t even count it, and they laughed out loud.`;
const OLD = `On 16 March 1922 seven or eight thousand people stood outside the police lines in Nairobi and asked for Harry Thuku. He worked the telephone switchboard at the Treasury, he had spoken up against cuts in wages, and he was locked up inside.
Soon after midday the crowd’s own delegates asked it to go home, and people got up to leave. Then some women called the men cowards. At about five to one there was a shot, and firing for a minute or two.`;
const OLD2 = `The list has twenty names, spelled as the clerk spelled them, and a boy whom nobody could name. The coroner found no evidence that anyone had ordered the police to fire. He thought the firing justified. He regretted “the unfortunate interference by the women of the crowd”.
Kenyans remember one of the women as Muthoni Nyanjiru. The story, handed down and printed long afterwards, is that she pulled up her dress and told the men to trade it for their trousers. The report does not name her, and her name is not on the list.`;
const NUM = [
  ['60', 'storeys, or a few more: the reports do not agree', 38],
  ['4.3bn', 'shillings: 7 per cent of Kenya’s budget for a year', 108],
  ['24', 'hours for the tree planters to get out of their office', 178],
  ['4', 'storeys of statue', 248],
  ['30m', 'trees planted by her movement by 2004', 318],
  ['7', 'trees to begin with. Two were still standing in the early 1990s', 388],
];
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE TOWER AND THE TREE', sub: 'Nairobi, 1977 to 2004' } },
    { add: { type: 'headline', x: 10, y: 37, w: 206.67, h: 57, size: 76, leading: 0.96, text: 'The tower that\nwas never built' } },
    { add: { type: 'deck', x: 10, y: 96, w: 206.67, h: 12, size: 13, text: 'Before the mothers sat down in Uhuru Park, somebody had to save the park. She did it with polite letters, and she kept on writing them.' } },
    { add: { type: 'body', x: 10, y: 111, w: 206.67, h: 151, columns: 4, gutter: 4, size: 10.3, leading: 1.38, justify: false, dropcap: true, text: STORY } },
    { add: { type: 'headline', x: 10, y: 263, w: 206.67, h: 24, size: 29, leading: 1.08, color: '#B5121B', text: '“Don’t come talking to me about my womanhood, because I’m not interested in your manhood.”' } },
    { add: { type: 'body', x: 10, y: 286, w: 206.67, h: 6, columns: 1, size: 9.4, leading: 1.3, justify: false, dropcap: false, text: 'Wangari Maathai on what she told the men who mocked her, to the reporter Robert Press, 2002' } },
    // 1922
    { add: { type: 'box', x: 10, y: 294, w: 206.67, h: 151, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 14, y: 297, w: 198.67, h: 5, color: '#B5121B', text: 'SEVENTY YEARS BEFORE' } },
    { add: { type: 'headline', x: 14, y: 303.5, w: 198.67, h: 13, size: 27, leading: 1, text: '“The women of the crowd”' } },
    { add: { type: 'image', x: 62.67, y: 319, w: 150, h: 81, img: 'p02-list', fit: 'cover',
      caption: 'The government’s own list, and the government’s own word for the people it had shot.', credit: 'CMD. 1691, LONDON, 1922 · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: 14, y: 318, w: 45, h: 82, columns: 1, size: 9.4, leading: 1.36, justify: false, dropcap: false, text: OLD } },
    { add: { type: 'body', x: 14, y: 404, w: 198.67, h: 39, columns: 4, gutter: 4, size: 10.6, leading: 1.36, justify: false, dropcap: false, text: OLD2 } },
    // the tower and its numbers
    { add: { type: 'image', x: 220.67, y: 37, w: 48.67, h: 408, img: 'p02-tower', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    ...NUM.flatMap(([n, t, y]) => [
      { add: { type: 'headline', x: 273.33, y, w: 48.67, h: 22, size: 54, leading: 1, color: '#B5121B', text: n } },
      { add: { type: 'body', x: 273.33, y: y + 22, w: 48.67, h: 22, columns: 1, size: 10.4, leading: 1.32, justify: false, dropcap: false, text: t } },
    ]),
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p02-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
