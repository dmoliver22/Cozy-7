import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Two games of our own. The names: Government Offices of Iceland, stjornarradid.is, "Mannanöfn" (most people carry a father's or mother's first name, not a family name). The household is invented.
// The words: visindavefur.is 1013 (tölva, 1965, Sigurður Nordal; number + prophetess), 5588 (raf, amber), 4841 (ljósmóðir), 640 (sími, a thread), 69043 (mörgæs, fat + goose); grapevine.is 18 May 2017 (hvalreki), 4 April 2025 (grýlukerti); gluggaveður: gluggi, window + veður, weather.
const T = { size: 15, leading: 1.32, gap: 0 }, F = 312 / 384, TAG = [12, 78, 156, 262, 336].map((x) => 10 + x * F), WID = [44, 50, 72, 54, 38];
export default [
  fol('Take your shoes off'),
  flood(10, 18, 312, 447, CREAM),
  set(['One family,', 'five surnames.', 'Whose boots', 'are whose?'], 18, 23, 186, 116, 77, { leading: .98 }),
  text(['Most Icelanders have no family name. A girl whose father is called Jón is Jónsdóttir, Jón’s daughter. Her brother is Jónsson. When Jónsson has a son, the boy takes his father’s first name, and so it changes again. Husband and wife keep the names they were born with.', 'So five people can live in one house, all of one family, with five names on the door. This house has a man, his wife, their son and daughter, and the man’s father.'], 208, 26, 106, 112, 1, { ...T, size: 16, leading: 1.34 }),
  pic('n15-boots', 10, 143, 312, 122 * F),
  ...['A', 'B', 'C', 'D', 'E'].map((l, i) => set([l], TAG[i], 230.5, 10, 11, 25, { color: INK })),
  ...TAG.map((x, i) => rule(x + 9, 240, WID[i] - 9, { thickness: .5 })),
  set(['Names in a muddle'], 18, 247, 142, 12, 26, {}),
  text(['First names: Anna, Björn, Einar, Helga, Ólafur.', 'Second names: Björnsson, Einarsson, Ólafsson, Einarsdóttir, Jónsdóttir.'], 18, 260, 142, 27, 1, { ...T, indent: false, gap: .25 }),
  set(['Six clues'], 18, 288, 142, 12, 26, {}),
  text(['1. The largest boots are the father’s.', '2. The smallest are the boy’s. He is called Ólafur.', '3. The grandfather has patched his.', '4. The mother has put hers between her husband’s and her daughter’s.', '5. Helga’s father is called Jón. He lives next door.', '6. Nobody in this house is Jón.'], 18, 301, 142, 72, 1, { ...T, indent: false, gap: .2 }),
  set(['Eight words from the letter'], 18, 374, 142, 12, 26, {}),
  flood(172, 249, 142, 187, WHITE),
  set(['A letter, translated too well'], 180, 253, 128, 12, 26, {}),
  ...[['Dear Aunt,', 266.5], ['It is [red]window-weather[/] today, with [red]ogress’s candles[/] a metre long over the front door.', 277.5], ['Last night the [red]amber-power[/] went. The [red]number-prophetess[/] is dead, the [red]thread[/] is silent, and Grandfather is telling the one about the ship again.', 297.5], ['At four in the morning the [red]light-mother[/] came over the hill on skis. An hour later there were six of us. A girl! After two years of hoping she is a [red]stranded whale[/], and she looks exactly like a [red]fat-goose[/].', 335], ['We need more boots.', 382]].map(([t, y], i) => set([t], 180, y, 128, [10, 18, 36, 46, 10][i], 19.6, { leading: 1.27 })),
  text(['Icelandic likes to build a new word out of old ones. The eight in red are real words, taken to pieces. What are they?', 'And the baby will be called Sigríður. What is her second name?'], 180, 396.5, 127, 38, 1, { ...T, size: 14.4, indent: false, gap: .3, hyphens: false }),
  ...['window-weather', 'ogress’s candle', 'amber-power', 'number-prophetess', 'thread', 'light-mother', 'stranded whale', 'fat-goose'].flatMap((w, i) => { const x = 18 + (i % 2) * 73, y = 389 + Math.floor(i / 2) * 11.4; return [text([w], x, y, 69, 7, 1, { ...T, size: 14, indent: false }), rule(x, y + 9.4, 69, { thickness: .35 })]; }),
  note(['ANSWERS. From the left: A Anna Einarsdóttir, B Helga Jónsdóttir, C Einar Björnsson, D Björn Ólafsson, E Ólafur Einarsson. Window-weather (gluggaveður): lovely to look at, horrible to be out in. Ogress’s candle (grýlukerti): an icicle. Amber-power (rafmagn): electricity. Number-prophetess (tölva): a computer. Thread (sími): a telephone. Light-mother (ljósmóðir): a midwife. Stranded whale (hvalreki): a stroke of luck. Fat-goose (mörgæs): a penguin. The baby is Sigríður Einarsdóttir.'], 18, 439, 296, 23, { size: 10.6, leading: 1.36, rotate: 180 }),
];
