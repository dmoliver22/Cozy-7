import { readFileSync } from 'node:fs';
import { fol, flood, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// The letter in numbers: M. F. Paz Soldan, Historia del Peru independiente I, Lima 1868, pp. 110-120 (letter and second key seen on the scans); Mendiburu, Diccionario II, 1876, pp. 55-56 (the mint, the ship, the lawsuit). Decoded by us with the printed key. The song: codex Trujillo del Peru II, fol. 180; Middendorf, Peru II, 1894, pp. 415-416; L. Andrade, Lexis XXIII.1, 1999, p. 184. Notes: research_notes/new-look/B (section 2) and G (section 2).
// Not to say: that it is a love letter of his; that the jewels were false; that the last row is solved; that the song is entirely in Mochica or that nothing is left of the language.
const SYL = JSON.parse(readFileSync(new URL('./n15-song.json', import.meta.url), 'utf8'));
const KEY = 'a b c d e f g h i j k l ll m n ñ o p q r s t u v x y z'.split(' ');
export default [
  fol('Games. The answers are on page 16'),
  set(['“For God’s sake, my dear:', '[red]46 54 18 36 18 52 42 16 42[/]”'], 10, 20, 312, 62, 73, { leading: 1.08 }),
  set(['This secret letter is written in numbers. Use the key to finish its sentence.'], 10, 76, 312, 11, 24),
  pic('n15-letter', 10, 88, 176, 176 * 1092 / 1784),
  text(['Lima, about February 1821. The king’s army holds the city, and General San Martín’s is waiting up the coast to take it. A man is in prison, and will die, they say, unless he gives a name. A note is brought to a house. “To be read at once,” it says, and then: “Dearest of my life”.', 'Then it turns into numbers. The key is below.'], 196, 87, 126, 53, 1, { size: 15, leading: 1.33, indent: true }),
  ...[['1', 'Who told the writer the bad news? [red]48 42 16 26 32[/]'], ['2', 'What must the dear one be careful with? Near the end: [red]32 42 50   44 10 44 18 32 18 50[/]'], ['3', 'And what must be done, for God’s sake? See the headline. Two words.'], ['4', 'The last row does not open with this key. We could not read it. Can you?']].map(([n, t], i) => set([`${n}  ${t}`], 196, [139, 150, 167.5, 185][i], 126, 15, 18, { leading: 1.14 })),
  flood(10, 203, 312, 23, INK),
  ...KEY.flatMap((k, i) => { const x = 12 + i * 11.4; return [set([k], x, 204.5, 11.4, 11, 24, { color: CREAM, align: 'center', leading: 1 }), note(String(10 + 2 * i), x, 216.5, 11.4, 7, { size: 13.5, color: CREAM, align: 'center', weight: 700 })]; }),
  note('Some Spanish that may help:  papeles, papers;  caballo, horse;  queme, burn;  cartas, letters;  todo, everything;  noche, night.', 10, 228, 312, 7, { size: 13.4, align: 'center' }),
  set(['Sing this tonight. Nobody alive understands all the words.'], 10, 237.3, 312, 16, 37),
  text(['In the 1780s the bishop of Trujillo had his whole diocese painted, and its songs written down. This one is in Mochica, the old language of the north coast. About a hundred years later a German doctor found a married couple in Eten who still spoke it when they were alone.', 'In the twentieth century Simón Quesquén of Eten had some of it from the lips of his grandmother, Lela Nuntón. You have to make your lips round, he showed people. Today Eten is teaching it again. The song seems to ask for pardon. In its later verses there are words of Spanish, such as Jesu Christo, and perdonar, to forgive.'], 10, 253, 312, 34, 3, { size: 14.2, leading: 1.33, indent: true, gutter: 7 }),
  pic('n15-song', 10, 284.5, 312, 78),
  ...SYL.map(([s, x, t]) => note(t, 10 + x - 14, 284.5 + (s ? 73.6 : 33.6), 28, 7, { size: 14, align: 'center' })),
  rule(10, 367, 312, { thickness: 1.2 }),
  set(['Seven people in this newspaper got away. Who goes with what?'], 10, 370, 312, 15, 32, { leading: 1 }),
  pic('n15-escape', 10, 385, 312, 40),
  ...['a hat', 'green fodder', 'scissors', 'a bed', 'a visiting card', 'tobacco', 'a sock'].map((t, i) => note(`${'ABCDEFG'[i]}  ${t}`, 10 + i * 312 / 7, 426, 312 / 7, 7, { size: 13, weight: 700, align: 'center' })),
  note('José Carlos', 10 + 4 * 312 / 7, 399.5, 312 / 7, 7, { size: 12.5, align: 'center' }), note('Müller', 10 + 4 * 312 / 7, 404.5, 312 / 7, 7, { size: 12.5, align: 'center' }),
  text(['1 Antonia Moreno   2 Dominga Gutiérrez   3 Juan Bautista   4 J. C. Hasskarl   5 Catalina de Erauso   6 Franz Gómez   7 Francisca Zubiaga'.replaceAll('   ', ' \u00a0 \u00a0')], 10, 436, 312, 9.5, 1, { size: 14, leading: 1.3, gap: 0, indent: false, align: 'center' }),
  rule(10, 446, 312, { thickness: .5 }),
  set(['Ten beads of a friar’s rosary are', 'lost in this newspaper. Find them.'], 10, 447.6, 130, 17.3, 20.5, { leading: 1.12 }),
  text(['It is the friar of no. 8 on page 9. He dropped more beads than we have drawn there: no page has more than one of them. They look like this:'], 142, 449, 168, 15.9, 1, { size: 14, leading: 1.33, indent: false, gap: 0 }),
  pic('n-bead', 279.5, 456.4, 4, 4),
];
