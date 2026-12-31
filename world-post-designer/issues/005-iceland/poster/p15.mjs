import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Two games of our own. The names: Government Offices of Iceland, stjornarradid.is, "Mannanöfn" (most people carry a father's or mother's first name, not a family name). The household is invented.
// The words: visindavefur.is 1013 (tölva, 1965, Sigurður Nordal; number + prophetess), 5588 (raf, amber), 4841 (ljósmóðir), 640 (sími, a thread), 69043 (mörgæs, fat + goose); grapevine.is 18 May 2017 (hvalreki), 4 April 2025 (grýlukerti); gluggaveður: gluggi, window + veður, weather.
const T = { size: 15, leading: 1.32, gap: 0 }, F = 312 / 384, BX = (i) => 14 + i * 62;
export default [
  fol('Take your shoes off'),
  flood(10, 18, 312, 447, CREAM),
  set(['One family,', 'five surnames.', 'Whose boots', 'are whose?'], 18, 23, 186, 116, 77, { leading: .98 }),
  text(['Most Icelanders have no family name. A girl whose father is called Jón is Jónsdóttir, Jón’s daughter. Her brother is Jónsson. It is made new each time: Jón’s son Einar is Einar Jónsson, and Einar’s son is Einarsson. Some take their mother’s name instead. Husband and wife keep the names they were born with.', 'So five people can live in one house, all of one family, with five names on the door. This house has a man, his wife, their son and daughter, and the man’s father.'], 208, 26, 106, 112, 1, { ...T, size: 16, leading: 1.34 }),
  pic('n15-boots', 10, 134, 312, 122 * F),
  ...['A', 'B', 'C', 'D', 'E'].flatMap((l, i) => [flood(BX(i), 219.2, 56, 11.4, WHITE), set([l], BX(i) + 2, 220.2, 9, 11, 24, { color: INK }), rule(BX(i) + 11, 228.4, 42, { thickness: .35 })]),
  set(['Names in a muddle'], 18, 238, 130, 12, 26, {}),
  text(['Give everybody a first name and a second name, and write them under the right boots.', 'Anna, Björn, Einar, Helga, Ólafur.', 'Björnsson, Einarsson, Ólafsson, Einarsdóttir, Jónsdóttir.', 'One more: who is the boy named after?'], 18, 250, 132, 46, 1, { ...T, indent: false, gap: .3, hyphens: false }),
  set(['Six clues'], 162, 238, 150, 12, 26, {}),
  text(['1. The father has the longest feet.', '2. The grandfather has patched his.', '3. The smallest are the boy’s.', '4. Björn is older than Einar.', '5. The mother’s are between her husband’s and her daughter’s.', '6. Helga’s father is called Jón. He lives next door.'], 162, 249.4, 152, 47.4, 1, { ...T, indent: false, gap: .06, hyphens: false }),
  flood(18, 297, 296, 24, RED),
  set(['In Iceland my name would be'], 24, 303, 92, 12, 20.5, { color: WHITE }), rule(118, 312, 74, { thickness: .5, color: WHITE }), rule(198, 312, 68, { thickness: .5, color: WHITE }), set(['son  /  dóttir'], 268, 303, 44, 12, 20.5, { color: WHITE }),
  note(['your first name'], 118, 313.6, 74, 5, { size: 10, color: WHITE }), note(['your father’s, or your mother’s'], 198, 313.6, 80, 5, { size: 10, color: WHITE }),
  flood(18, 327, 188, 108, WHITE),
  set(['A letter, translated too well'], 25, 330.5, 170, 12, 26, {}),
  ...[['Dear Aunt,', 342.5], ['It is [red]window-weather[/]: blue sky, bright sun, and [red]ogress’s candles[/] a metre long over the front door.', 351], ['Last night the [red]amber-power[/] went. The [red]number-prophetess[/] is dead, the [red]thread[/] is silent, and Grandfather is telling the one about the ship again.', 367.6], ['At four in the morning the [red]light-mother[/] came over the hill on skis. An hour later there were six of us. A girl! We had stopped hoping, and she is a [red]stranded whale[/]. In her white shirt, with her black hair, she looks just like a [red]fat-goose[/].', 392], ['We need more boots. Your Anna', 424.2]].map(([t, y], i) => set([t], 25, y, 174, [9, 17, 25, 33, 9][i], 17.6, { leading: 1.26 })),
  set(['Eight real words'], 214, 327, 100, 12, 26, {}),
  text(['The eight in red are Icelandic, put into English piece by piece. What are they? For the whale, think of a hungry village and a beach.'], 214, 339, 100, 28, 1, { ...T, size: 13.6, indent: false, hyphens: false }),
  ...['window-weather', 'ogress’s candle', 'amber-power', 'number-prophetess', 'thread', 'light-mother', 'stranded whale', 'fat-goose'].flatMap((w, i) => { const y = 364 + i * 9; return [text([w], 214, y, 44, 7, 1, { ...T, size: 13.6, indent: false }), rule(257, y + 5.8, 57, { thickness: .35 })]; }),
  note(['ANSWERS. From the left: A Anna Einarsdóttir, B Helga Jónsdóttir, C Einar Björnsson, D Björn Ólafsson, E Ólafur Einarsson. The boy has his great-grandfather’s name. Window-weather (gluggaveður): lovely to look at, horrible to be out in. Ogress’s candle (grýlukerti): an icicle. Amber-power (rafmagn): electricity. Number-prophetess (tölva, made to sound like völva, a prophetess): a computer. Thread (sími, an old word with a new job): a telephone. Light-mother (ljósmóðir): a midwife. Stranded whale (hvalreki): a stroke of luck. Fat-goose (mörgæs): a penguin.'], 18, 439, 296, 23, { size: 10.6, leading: 1.36, rotate: 180 }),
];
