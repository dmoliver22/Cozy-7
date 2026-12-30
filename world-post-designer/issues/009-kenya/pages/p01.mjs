// Issue 009 · page 1 · front: the mothers. KENYA as the big word; the right half of the page is the park in the dark, with fifty-two drawn candles, one for each
// name on the mothers' list, and one mother's words above them (Milcah Wanjiku Kinuthia, to Press, 12 Oct 2002: Press p. 237); headline, deck and story down the
// left half; four picture teasers and a one-line index at the foot. (Until 30 Dec 2026 a portrait of Wangari Maathai was planned here; it now goes to page 2.)
// Sources (V1, section 1 and 3; the eyewitness pages read again in the scan's text, 30 Dec 2026):
// - Robert M. Press, Ripples of Hope (Amsterdam University Press, 2015), pp. 233-237: Monica Wamwere, her teeth, the song, the locked arms,
//   Nyayo House across the street, the three mothers and Nakuru, the Attorney General's advice, the candles, the canopy, "Look at this bunch
//   of crazy women" (Maathai, 23 Sept 2002), the charge, the canister, "some of the mothers stripped at least partially", "That is a curse"
//   (Margaret Wangui Kinuthia, 12 Oct 2002). One-party rule ended in December 1991: p. 233.
// - 28 February, 52 names: KBC, 9 March 1992, FBIS-AFR-92-047. 3 March, lunch hour, hymns, "shut up", the birds: KNA, FBIS-AFR-92-043 p. 5.
//   Maathai: AFP, FBIS-AFR-92-044 p. 7 [page image]; "I spent the rest of the time in hospital": FBIS-AFR-92-047 p. 8. 10.30 p.m.: 92-044 p. 8.
// - That Press's scene and the lunch hour of 3 March are one afternoon is our inference (V1): AFP and the papers date the stripping to that day.
// Not printed: ages; how many undressed; who; "the police beat the women" (Press saw no evidence of it); the priest; who gave sanctuary.
import { have } from '../standby.mjs';
const story = `Monica Wamwere began to sing. She was standing under a canopy in Uhuru Park, in the middle of Nairobi, with a dozen or so other women. Round them sat a ring of young men with their arms locked together. Round the men stood the riot police, with shields and clubs. When Monica Wamwere smiled you could see that most of her front teeth were gone. The song was an old one, in Kikuyu. It was Tuesday 3 March 1992, and some of the women had not eaten since Friday.
They wanted their sons back. The sons were political prisoners. They had asked for reform in a country where, until three months before, the president’s party was the only one allowed. Some had been tortured in the basement of a government building across the street. Now there was a rumour that they would be put to death.
Three of the mothers had found one another first. On the Friday they had taken the Attorney General a list of fifty-two names. He told them to go home and wait. They walked to the park and stopped eating. A stranger lent them the canopy, the kind that is put up for garden parties. When it got dark they lit candles, one for each prisoner.
Wangari Maathai was with them. She was a scientist who was famous for planting trees, and for standing up to the president; page 2 tells how. People came just to stare, she said later: “Look at this bunch of crazy women who are sleeping outside!” By the third day they were staying to talk. Strangers stood in the park and told what had been done to them in the cells.
On the Tuesday, at lunchtime, police closed off the corner. The people round the canopy sang hymns, and officers told them to shut up. The reporters there said that even the birds were “flying away from the charging policemen”. The government’s own news agency printed it.
Then the police charged the ring of men, who fell back on top of the women. A tear-gas canister bounced off the head of a reporter, Robert Press, and exploded. Maathai was taken to hospital; one news agency said that she had been beaten unconscious. And some of the mothers did the most terrible thing they knew. They took off their clothes in front of the police.
A clergyman told the papers that it was “immoral and shameful”. The women knew exactly what it was. “That is a curse,” said Margaret Wangui Kinuthia, whose brother was one of the prisoners, “a way of cursing those people – the president and the people who had imprisoned our sons unfairly.”
At half past ten that night armed policewomen took the women away. The police drove them home, to towns and villages far from the city, and that should have been the end of it.
Within a week they were back.`;
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const TEASERS = [
  ['p01-giraffe', 'A GIRAFFE AND A PILOT', 'How do you thank a man for a giraffe?', 4],
  ['p01-cloth', 'THE CLOTH THAT TALKS', 'Don’t say it.\nWear it', 6],
  ['p01-lion', 'A BOWL FROM TSAVO', 'Two lions, a murder plot and a silver bowl', 7],
  [have('p01-keino') ? 'p01-keino' : 'p01-lap', 'EIGHT DAYS IN MEXICO', 'The runner who stopped for a hug', 13],
];
const teasers = TEASERS.flatMap(([img, k, t, pg], i) => {
  const x = 10 + i * 79;
  return [
    { add: { type: 'image', x, y: 409, w: 29, h: 40, img, fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'kicker', x: x + 32, y: 408.5, w: 43, h: 9, style: 'plain', size: 6.8, color: '#B5121B', text: k } },
    { add: { type: 'headline', x: x + 32, y: 417, w: 43, h: 27, size: 16.5, leading: 1.02, text: t } },
    { add: { type: 'kicker', x: x + 32, y: 444.4, w: 43, h: 5, style: 'plain', size: 7.6, color: 'ink', text: `PAGE ${pg}` } },
  ];
});
// the candles in the dark, one mother's words above them, and the story to the foot of the column
const VIGIL = [
    { add: { type: 'body', x: 10, y: 189.5, w: 154, h: 215.5, columns: 3, gutter: 4, size: 11, leading: 1.38, justify: false, dropcap: true, text: story } },
    { add: { type: 'image', x: 168, y: 60, w: 154, h: 346, img: 'p01-vigil', fit: 'cover',
      caption: 'Fifty-two candles, one for each name on the list that the mothers gave the Attorney General. What happened next is on page 2.', credit: 'DRAWN BY THE WORLD POST' } },
    { add: { type: 'headline', x: 176, y: 68, w: 142, h: 60, size: 45, leading: 1.04, color: '#ffffff', text: '“What can I be afraid of when my son had been locked up?”' } },
    { add: { type: 'body', x: 176, y: 122, w: 138, h: 8, columns: 1, size: 12, leading: 1.3, justify: false, dropcap: false, color: '#f2d7d3', text: 'Milcah Wanjiku Kinuthia, one of the first three mothers' } },
];
export default {
  template: 'blank',
  _layout: [
    { remove: { type: 'folio' } },
    { add: { type: 'masthead', x: 10, y: 10, w: 312, h: 46, titleSize: 103 } },
    { add: { type: 'edition', x: 10, y: 58, w: 157, h: 57, size: 176, nudge: -0.052, number: 'KENYA', text: '' } },
    { add: { type: 'dateline', x: 10, y: 116, w: 154, h: 7, align: 'left', style: 'plain', color: 'accent', size: 11, place: 'NAIROBI', date: '3 MARCH 1992' } },
    { add: { type: 'headline', x: 10, y: 123.5, w: 156, h: 44, size: 56, leading: 0.98, text: 'The mothers who\nwould not go home' } },
    { add: { type: 'deck', x: 10, y: 167.5, w: 154, h: 19, size: 13.5, text: 'They sat down in a park, lit a candle for every prisoner and stopped eating. When the riot police came, one of them sang, and some of them did the most terrible thing they knew.' } },
    ...VIGIL,
    ...teasers,
    { add: { type: 'rule', x: 10, y: 453.5, w: 312, h: 1, thickness: 0.4 } },
    { add: { type: 'body', x: 10, y: 456, w: 312, h: 9, columns: 1, size: 8.4, leading: 1.2, dropcap: false, indent: false, justify: false,
      text: 'ALSO INSIDE   The tower in the park 2 · Strange but true 3 · Two children 5 · The map of Kenya 8–9 · Two flags on one mountain 10 · The hidden files 11 · The keys of Fort Jesus 12 · The table 14 · Games 15 · Next month 16' } },
  ],
};
