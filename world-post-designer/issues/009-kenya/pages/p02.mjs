// Issue 009 · page 2 · THE TOWER AND THE TREE · custom: a tower the height of the page in the fifth column, to scale, with a woman and a tree at
// its foot; beside it, down the sixth column, the trees that were planted, one for each hundred thousand; the story in four columns at the left; Maathai's own retort across them (Press p. 217, to him in 2002); and at the
// foot the government's own list of the dead of 1922 as a document.
// Sources (V1, sections 3-7):
// - The tower: P. Stamp, Current History, May 1991, pp. 228-229 [read]; Defending the Earth (HRW/NRDC, 1992), pp. 43-46 [read]; October 1989: Mutongi 2017 p. 209.
//   Press 2015, pp. 216-217 (read again 30 Dec 2026): polite letters, donors, "It has been cracked by this woman", "Don't come talking to me about my womanhood".
//   19 June 1990: Daily Nation, 20 June 1990, in FBIS-AFR-90-144. Scrapped by May 1991: Stamp.
// - Trees: UNESCO Courier, December 1999, p. 46 [page image]; Defending the Earth pp. 43-44; thirty million by 2004: the Nobel Committee.
// - 10 March 1992: KNA, FBIS-AFR-92-048 p. 4. The cathedral basement, "all but one" by the end of the year: Press p. 237. Eleven months: The Standard,
//   28 Oct 2020. The last man: "by most accounts" (search only). The matatus: Mutongi pp. 209-210.
// - Ihururu, 8 October 2004: O. D. Mjos, presentation speech, 10 December 2004 [read].
// - "Binti", daughter: A. Werner's translation of Utendi wa Mwana Kupona, "my daughter" (research_notes/C-coast.md).
// - 1922: Cmd. 1691 (May 1922), pp. 15, 17, 19 [page images]; Thuku: McGregor Ross 1927, pp. 224-228. Nyanjiru: the wording settled in V1, section 6.
// Not printed: February 1990; July 1990; where the statue would have stood; the seven trees' names; the hotel; Mount Kenya; any homecoming.
import { have } from '../standby.mjs';
const STORY = `The president of Kenya said that the people who were against his tower had insects in their heads.
It was to have some sixty storeys, with a statue of the president, Daniel arap Moi, four storeys high, and it was to stand in the middle of Uhuru Park, where Nairobi lay down on the grass at lunchtime. In October 1989 Wangari Maathai heard about it, and she sat down and wrote a letter.
She wrote to the government, and to the foreign lenders who would be asked to pay, and she kept every letter polite. The answers were not. Parliament stopped its work to talk about her, and members made crude jokes about her divorce. Women of the ruling party marched against her, with police officers leading the way. Her organisation was given twenty-four hours to leave the office it had used for ten years.
What her organisation did was plant trees. She was a scientist, the first woman in East and Central Africa to earn a doctorate. In 1977 she and some other women planted seven trees in a small park, with “no tree nursery, no staff and no funds”. Then she went to the villages. She called the women who joined her “foresters without diplomas”, and paid them a little for each seedling that lived three months.
“If I didn’t react to their interfering with the central park,” she said, “I may as well not plant another tree.”
The letters went on, and the lenders began to ask questions. By May 1991 the skyscraper had been given up. People had believed that the party was a rock, she said years later, and that nobody could move it. Now they told one another: “It has been cracked by this woman.”
That is why the mothers on page 1 came to her house. A week after the police took them out of the park they were back in the city, and so was she. They chained their hands together, and hers with them, and led a huge procession through the streets. They moved into the basement of All Saints’ Cathedral, beside the park, and stayed for eleven months. The drivers of matatus, the painted minibuses of Nairobi, changed their routes to pass the mothers’ corner and sound their horns. By the end of the year all but one of some fifty prisoners had been let out.
On 8 October 2004 Maathai was in the village of Ihururu, handing out food, when somebody rang from Oslo on a bad line. “My God, my God,” she said. She told the people round her, most of them women, that she had won the Nobel Peace Prize. They clapped politely. Then she told them that it came with so much money that she couldn’t even count it, and they laughed out loud.`;
const OLD = `On 16 March 1922 seven or eight thousand people stood outside the police lines in Nairobi and asked for Harry Thuku. He worked the telephone switchboard at the Treasury, he had spoken up against cuts in wages, and he was locked up inside.
Soon after midday the crowd’s own delegates asked it to go home, and people got up to leave. Then some women called the men cowards. At about five to one there was a shot, and firing for a minute or two.`;
const OLD2 = `The list has twenty names, spelled as the clerk spelled them, and a boy whom nobody could name. Look for the women. There are four: Njeri of Ewongo; Njeri, daughter of Kamau; Dinah; and Miriam, daughter of Gitura. The coroner found no evidence that anyone had ordered the police to fire. He thought the firing justified. He regretted “the unfortunate interference by the women of the crowd”.
Kenyans remember one of the women as Muthoni Nyanjiru. The story, handed down and printed long afterwards, is that she pulled up her dress and told the men to trade it for their trousers. The report does not name her, and her name is not on the list.`;
const P = have('p02-maathai') ? 86 : 0;                        // the portrait, when it is there, pushes the trees down (redraw p02_trees with SIZE=48.67x249 COLS=10)
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE TOWER AND THE TREE', sub: 'Nairobi, 1977 to 2004' } },
    { add: { type: 'headline', x: 10, y: 37, w: 206.67, h: 57, size: 76, leading: 0.96, text: 'The tower that\nwas never built' } },
    { add: { type: 'deck', x: 10, y: 96, w: 206.67, h: 7, size: 13, text: 'Before the mothers could sit in Uhuru Park, somebody had to save the park. She did it by post.' } },
    { add: { type: 'body', x: 10, y: 106, w: 206.67, h: 150, columns: 4, gutter: 4, size: 11, leading: 1.37, justify: false, dropcap: true, text: STORY } },
    { add: { type: 'headline', x: 10, y: 259.5, w: 206.67, h: 26, size: 29, leading: 1.08, color: '#B5121B', text: '“Don’t come talking to me about my womanhood, because I’m not interested in your manhood.”' } },
    { add: { type: 'body', x: 10, y: 286, w: 206.67, h: 6.5, columns: 1, size: 11, leading: 1.3, justify: false, dropcap: false, text: 'Wangari Maathai, on what she told the men who mocked her' } },
    // 1922
    { add: { type: 'box', x: 10, y: 294, w: 206.67, h: 151, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 14, y: 297, w: 198.67, h: 5, color: '#B5121B', text: 'SEVENTY YEARS BEFORE' } },
    { add: { type: 'headline', x: 14, y: 303.5, w: 198.67, h: 13, size: 27, leading: 1, text: '“The women of the crowd”' } },
    { add: { type: 'image', x: 80, y: 319, w: 132.67, h: 72.5, img: 'p02-list', fit: 'cover',
      caption: 'The government’s own list, and the government’s own word for the people it had shot. The red lines are ours.', credit: 'CMD. 1691, LONDON, 1922 · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: 14, y: 318, w: 61, h: 81, columns: 1, size: 10.7, leading: 1.36, justify: false, dropcap: false, text: OLD } },
    { add: { type: 'body', x: 14, y: 399.5, w: 198.67, h: 44.5, columns: 4, gutter: 4, size: 10.7, leading: 1.36, justify: false, dropcap: false, text: OLD2 } },
    // the tower and its numbers
    { add: { type: 'image', x: 220.67, y: 37, w: 48.67, h: 408, img: 'p02-tower', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    ...(P ? [{ add: { type: 'image', x: 273.33, y: 37, w: 48.67, h: 82, img: 'p02-maathai', fit: 'cover', caption: 'Wangari Maathai in 2006.', credit: 'AGÊNCIA BRASIL · CC BY 3.0 BR' } }] : []),
    { add: { type: 'kicker', x: 273.33, y: 37 + P, w: 48.67, h: 5, color: '#B5121B', text: '1977' } },
    { add: { type: 'headline', x: 273.33, y: 43 + P, w: 48.67, h: 12, size: 24, leading: 1, text: 'Seven trees' } },
    { add: { type: 'image', x: 273.33, y: 57 + P, w: 48.67, h: 9, img: 'p02-seven', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'kicker', x: 273.33, y: 74 + P, w: 48.67, h: 5, color: '#B5121B', text: '2004' } },
    { add: { type: 'headline', x: 273.33, y: 80 + P, w: 48.67, h: 12, size: 24, leading: 1, text: 'Thirty million' } },
    { add: { type: 'body', x: 273.33, y: 93 + P, w: 48.67, h: 12, columns: 1, size: 11, leading: 1.32, justify: false, dropcap: false, text: 'Here one tree stands for a hundred thousand.' } },
    { add: { type: 'image', x: 273.33, y: 110 + P, w: 48.67, h: 335 - P, img: 'p02-trees', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p02-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
