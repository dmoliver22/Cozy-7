import { readFileSync } from 'node:fs';
import { fol, flood, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// The letter in numbers: M. F. Paz Soldan, Historia del Peru independiente I, Lima 1868, pp. 110-120 (letter and second key seen on the scans); Mendiburu, Diccionario II, 1876, pp. 55-56 (the mint, the ship, the lawsuit). Decoded by us with the printed key. The song: codex Trujillo del Peru II, fol. 180; Middendorf, Peru II, 1894, pp. 415-416; L. Andrade, Lexis XXIII.1, 1999, p. 184. Notes: research_notes/new-look/B (section 2) and G (section 2).
// Not to say: that it is a love letter of his; that the jewels were false; that the last row is solved; that the song is entirely in Mochica or that nothing is left of the language.
const SYL = JSON.parse(readFileSync(new URL('./n15-song.json', import.meta.url), 'utf8'));
const KEY = 'a b c d e f g h i j k l ll m n ñ o p q r s t u v x y z'.split(' ');
export default [
  fol('Games. Answers at the foot of the page'),
  set(['“For God’s sake, my dear:', '[red]46 54 18 36 18 52 42 16 42[/]”'], 10, 20, 312, 62, 73, { leading: 1.08 }),
  set(['A secret letter and its key. Finish the sentence.'], 10, 76, 312, 11, 24),
  pic('n15-letter', 10, 88, 176, 176 * 1092 / 1784),
  text(['Lima, about February 1821. A note is brought to a house. The king’s army holds the city, and General San Martín’s is waiting up the coast to take it. “To be read at once,” it says. “Dearest of my life …”', 'Then it turns into numbers. Here is the key its writer used. You need no Spanish to begin.'], 196, 88, 126, 48, 1, { size: 15.6, leading: 1.35, indent: true }),
  ...[['1', 'Who told the writer the bad news? [red]48 42 16 26 32[/]'], ['2', 'What must the dear one be careful with? Near the end: [red]32 42 50   44 10 44 18 32 18 50[/]'], ['3', 'And what must be done, for God’s sake? See the headline. Two words.'], ['4', 'The dear one has a number too: 180. Who is she?']].map(([n, t], i) => set([t], 196, [142, 153.5, 172, 190][i], 126, 15, 18, { leading: 1.14 })),
  flood(10, 203, 312, 23, INK),
  ...KEY.flatMap((k, i) => { const x = 12 + i * 11.4; return [set([k], x, 204.5, 11.4, 11, 24, { color: CREAM, align: 'center', leading: 1 }), note(String(10 + 2 * i), x, 216.5, 11.4, 7, { size: 13.5, color: CREAM, align: 'center', weight: 700 })]; }),
  set(['Sing this tonight. Nobody alive understands all the words.'], 10, 233, 312, 16, 37),
  text(['In the 1780s the bishop of Trujillo had his whole diocese painted, and its songs written down. This one is in Mochica, the old language of the north coast. About a hundred years later a German doctor found a married couple in Eten who still spoke it when they were alone.', 'In the twentieth century Simón Quesquén of Eten had some of it from the lips of his grandmother, Lela Nuntón. You have to make your lips round, he showed people. Today Eten is teaching it again.'], 10, 250, 312, 34, 3, { size: 14.2, leading: 1.33, indent: true, gutter: 7 }),
  pic('n15-song', 10, 284, 312, 78),
  ...SYL.map(([s, x, t]) => note(t, 10 + x - 14, 284 + (s ? 73.6 : 33.6), 28, 7, { size: 14, align: 'center' })),
  rule(10, 372, 312, { thickness: 1.2 }),
  set(['“Father, you', 'dropped your', 'rosary.”'], 10, 377, 76, 40, 32, { leading: 1.07 }),
  text(['The friar on page 9 lost more beads than we have drawn there. Ten are hidden on other pages of this newspaper, one to a page. They look like this one:'], 10, 418, 76, 40, 1, { size: 14.2, leading: 1.33, indent: false }),
  pic('n-bead', 64, 444.6, 4, 4),
  set(['Answers. Not yet!'], 98, 377, 100, 12, 26),
  text(['The bad news came from Rodil, an officer of the king. The dear one must be careful with los papeles, the papers, and queme todo: burn everything.', 'And number 180 was no lady. He was José Boqui, a silversmith, San Martín’s secret agent in Lima. A friend of theirs was in prison, and the writer, a colonel inside the king’s own fortress, was afraid that he would talk.', 'Their plot failed, but in July San Martín entered Lima, and the silversmith was made director of the mint. In June 1823 the king’s army came back. The government gave Boqui its silver to save from the enemy. He put it on a ship and sailed with it to Europe. Years later Peru went to court in Italy against his heirs. It got nothing back.', 'The last row of the letter, 77 99 55 91 33 11 18 17 15 12, was not explained by the historian who printed it in 1868. The key does not open it. We could not read it. If you can, you may be the first.', 'The song goes on, and seems to ask for pardon. Later come words of Spanish, such as Jesu Christo, and perdonar, to forgive.', 'The beads are on pages 2, 3, 4, 5, 6, 7, 10, 12, 13 and 14.'], 98, 390, 224, 75, 3, { size: 12.9, leading: 1.3, indent: true, gutter: 6 }),
];
