import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Two games of our own. The names: Government Offices of Iceland, stjornarradid.is, "Mannanöfn" (most people carry a father's or mother's first name, not a family name). The household is invented.
// The words: visindavefur.is 1013 (tölva, 1965, Sigurður Nordal; number + prophetess), 5588 (raf, amber), 4841 (ljósmóðir), 640 (sími, a thread), 69043 (mörgæs, fat + goose); grapevine.is 18 May 2017 (hvalreki), 4 April 2025 (grýlukerti); gluggaveður: gluggi, window + veður, weather.
const T = { size: 15, leading: 1.32, gap: 0 }, F = 312 / 384, BX = (i) => 14 + i * 62;
export default [
  fol('Take your shoes off'),
  flood(10, 18, 312, 447, CREAM),
  set(['One family,', 'five surnames.', 'Whose boots', 'are whose?'], 18, 23, 186, 116, 77, { leading: .98 }),
  text(['Most Icelanders have no family name. A girl whose father is called Jón is Jónsdóttir, Jón’s daughter. Her brother is Jónsson. When Jónsson has a son, it changes again: Jón’s son Einar is Einar Jónsson, and Einar’s son is Einarsson. Husband and wife keep the names they were born with.', 'So five people can live in one house, all of one family, with five names on the door. This house has a man, his wife, their son and daughter, and the man’s father.'], 208, 26, 106, 112, 1, { ...T, size: 16, leading: 1.34 }),
  pic('n15-boots', 10, 143, 312, 122 * F),
  ...['A', 'B', 'C', 'D', 'E'].flatMap((l, i) => [flood(BX(i), 228.2, 56, 11.4, WHITE), set([l], BX(i) + 2, 229.2, 9, 11, 24, { color: INK }), rule(BX(i) + 11, 237.4, 42, { thickness: .35 })]),
  set(['Names in a muddle'], 18, 247, 142, 12, 26, {}),
  text(['Give everybody a first name and a second name, and write them under the right boots.', 'Anna, Björn, Einar, Helga, Ólafur.', 'Björnsson, Einarsson, Ólafsson, Einarsdóttir, Jónsdóttir.'], 18, 259, 142, 36, 1, { ...T, indent: false, gap: .25 }),
  set(['Five clues'], 18, 296, 142, 12, 26, {}),
  text(['1. The father has the longest feet.', '2. The grandfather has patched his.', '3. The smallest are the boy’s. Björn is older than Einar.', '4. The mother has put hers between her husband’s and her daughter’s.', '5. Helga’s father is called Jón. He lives next door.', 'One more: who is the boy named after?', 'And you? What would your name be in Iceland?'], 18, 308, 142, 66, 1, { ...T, indent: false, gap: .2 }),
  set(['Eight words from the letter'], 18, 374, 142, 12, 26, {}),
  flood(172, 249, 142, 187, WHITE),
  set(['A letter, translated too well'], 180, 253, 128, 12, 26, {}),
  ...[['Dear Aunt,', 266.5], ['It is [red]window-weather[/]: blue sky, bright sun, and [red]ogress’s candles[/] a metre long over the front door.', 276.5], ['Last night the [red]amber-power[/] went. The [red]number-prophetess[/] is dead, the [red]thread[/] is silent, and Grandfather is telling the one about the ship again.', 296], ['At four in the morning the [red]light-mother[/] came over the hill on skis. An hour later there were six of us. A girl! We had stopped hoping, and she is a [red]stranded whale[/]. In her white shirt, with her black hair, she looks just like a [red]fat-goose[/].', 332], ['We need more boots.', 376.5], ['Your Anna', 385.5]].map(([t, y], i) => set([t], 180, y, 128, [10, 20, 36, 44, 10, 10][i], 18.4, { leading: 1.27 })),
  text(['The eight in red are real Icelandic words, put into English piece by piece. What are they? For the whale, think of a hungry village and a beach.', 'The baby will be called Sigríður. What is her second name?'], 180, 400, 127, 36, 1, { ...T, size: 13.6, indent: false, gap: .3, hyphens: false }),
  ...['window-weather', 'ogress’s candle', 'amber-power', 'number-prophetess', 'thread', 'light-mother', 'stranded whale', 'fat-goose'].flatMap((w, i) => { const x = 18 + (i % 2) * 73, y = 389 + Math.floor(i / 2) * 11.4; return [text([w], x, y, 69, 7, 1, { ...T, size: 14, indent: false }), rule(x, y + 9.4, 69, { thickness: .35 })]; }),
  note(['ANSWERS. From the left: A Anna Einarsdóttir, B Helga Jónsdóttir, C Einar Björnsson, D Björn Ólafsson, E Ólafur Einarsson. The boy has his great-grandfather’s name. Window-weather (gluggaveður): lovely to look at, horrible to be out in. Ogress’s candle (grýlukerti): an icicle. Amber-power (rafmagn): electricity. Number-prophetess (tölva): a computer. Thread (sími): a telephone. Light-mother (ljósmóðir): a midwife. Stranded whale (hvalreki): a stroke of luck. Fat-goose (mörgæs): a penguin. The baby is Sigríður Einarsdóttir.'], 18, 439, 296, 23, { size: 10.6, leading: 1.36, rotate: 180 }),
];
