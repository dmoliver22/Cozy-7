import { fol, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: Wikipedia, the pages on the four men's 10,000 m finals (results tables), on Sileshi Sihine and on Tirunesh Dibaba; AFP in The Daily Star, 27 October 2008 (the wedding). The election of 22 December 2024: the headlines of ENA, The Reporter and KBC, through a search.
// The times: Athens 27:05.10 and 27:09.39; Helsinki 27:08.33 and 27:08.87; Osaka 27:05.90 and 27:09.03; Beijing 27:01.17 and 27:02.77. 4.29 + 0.54 + 3.13 + 1.60 = 9.56.
// Osaka: she won on Saturday 25 August 2007, he was second on Monday 27th. Beijing: 15 August 2008 was a Friday, 17th a Sunday, 22nd a Friday. 17 August to 26 October 2008 = ten weeks.
// Not to say: how they met; a number of guests; how many children; that he won by two votes (one report).
const x0 = 254, L = 17;
export default [
  fol('Four finals and a wedding, 2004 to 2008'),
  pic('e13-track', 10, 18, 312, 447),
  ...[['Athens', '2004', '4.29'], ['Helsinki', '2005', '0.54'], ['Osaka', '2007', '3.13'], ['Beijing', '2008', '1.60']].flatMap(([a, b, c], i) => [
    note([a, b], x0 + i * L - (i === 3 ? 0 : .6), 180.5, i === 3 ? L : L + 1.2, 14, { size: 11, weight: 700, color: CREAM, align: 'center', leading: 1.25 }),
    note([c, 'sec'], x0 + i * L + .4, 352, L - .8, 15, { size: 12.5, weight: 700, color: CREAM, align: 'center', leading: 1.25 }),
  ]),
  note('Sileshi', 10 + L - .6, 289.5, L, 7, { size: 11, weight: 700, color: CREAM, align: 'center' }),
  note('Tirunesh', 10 + 2 * L - 1, 289.5, L + 1.6, 7, { size: 11, weight: 700, color: CREAM, align: 'center' }),
  set(['He came', 'second', 'four times.', 'Then he', 'married the', 'champion.'], 84, 98, 164, 128, 57, { align: 'center', leading: 1.03 }),
  text([
    'Sileshi Sihine ran the 10,000 metres for Ethiopia. In four great finals, two Olympics and two World Championships, he came second to the same man, Kenenisa Bekele. That is forty kilometres of running. Add up all the time he lost by, and it comes to 9.56 seconds.',
    'Tirunesh Dibaba ran for Ethiopia too. In Osaka in 2007 she fell, was in pain all the way, and won. That was the Saturday. On the Monday he came second.',
    'In Beijing in 2008 she won on the Friday. On the Sunday he came second. On the next Friday she won again. No woman had ever won both the 5,000 and the 10,000 metres at one Olympics.',
    'Ten Sundays after his last silver, they were married in Addis Ababa. Thousands came to see it, and it was live on television.',
    'In December 2024 the country’s athletics federation chose a new president. There was a vote. Sileshi Sihine came first.',
  ], 89, 232, 154, 138, 2, { size: 15, leading: 1.36, gutter: 8, hyphens: false }),
  note('On the right, the end of each 10,000 metres. White is the winner, black is Sileshi. One second is 25 millimetres.', 106, 375, 120, 14, { size: 11, align: 'center' }),
];
