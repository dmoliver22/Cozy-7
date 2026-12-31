import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Iceland's first Eurovision. glatkistan.com (Icy-hópurinn, 2016; Söngvakeppni Sjónvarpsins 1986, 2015); RÚV 2019, 2023, 3 May 2026; Grapevine 6 May 2005. Notes: research_notes/new-look/B, section 1.
// Not to say: that a minister promised a hall; which neighbour; "the whole nation"; the bitter remark; more than the first line of the song. The joke is on the certainty, never on the singers.
const T = { size: 16.6, leading: 1.31, color: WHITE, hyphens: false }, LH = T.size * .3528 * T.leading;
const A = [
  'Two of the three singers held up two fingers for the photographer: victory. The third, a newspaper said, “makes do with a victory smile on her lips”. Then they flew to Bergen.',
  'It was spring 1986, and Iceland had never been in the Eurovision Song Contest. It had only watched. When television asked for a song, 287 came in, and before one was even chosen people were discussing which building would do for the final next year. By April the papers were saying that a neighbouring country would have to lend a hall.',
  'The song was “Gleðibankinn”, the Bank of Joy. Pálmi Gunnarsson, Helga Möller and Eiríkur Hauksson sang it. A British bookmaker said sixth. That was thought needlessly gloomy.',
  'On 3 May the streets of Reykjavík were almost empty. One country voted, and another, and there was nothing for Iceland, and people began to understand. It came sixteenth out of twenty. The headlines did what they could.',
];
const B = [
  'That was one. “Europe was not ready for Iceland,” said another. A juror compared the costumes to an over-decorated cream cake. The head of the delegation compared the evening to surgery. The operation had gone well, but the patient had not survived. (The song has long been forgiven.)',
  'In 1987 Iceland tried again. In 1988 it promised that this time would be better. After that, some said, it had won sixteenth place outright, to keep. They were wrong about that as well.',
];
const HA = A.reduce((n, t, i) => n + lines((i ? '   ' : '') + t, 110, T.size) * LH, 0);
const Y = [100, 221, 342];
export default [
  fol('A song contest, three years running'),
  flood(10, 18, 312, 447, RED),
  set(['Iceland was so certain of winning', 'its first Eurovision, it worried', 'about hosting the next.'], 18, 22, 300, 76, 61, { color: WHITE, leading: 1.03 }),
  pic('n12-sixteen', 18, 100, 125.84, 352.0),
  ...[['1986', 'Bergen'], ['1987', 'Brussels'], ['1988', 'Dublin']].map(([a, b], i) => set(['th'], 145, Y[i] - 4.5, 42, 26, 62, { color: WHITE })), ...[['1986', 'Bergen'], ['1987', 'Brussels'], ['1988', 'Dublin']].map(([a, b], i) => set([a, b], 146.3, Y[i] + 21, 42, 22, 25, { color: WHITE, leading: 1.05 })),
  set(['1989', 'Lausanne:', 'last, with', 'no points'], 148.6, 391, 46, 40, 20, { color: WHITE, leading: 1.08 }), set(['1990', 'Zagreb:', 'fourth'], 148.6, 427, 46, 30, 20, { color: WHITE, leading: 1.08 }),
  text(A, 204, 97.5, 110, HA + 2, 1, T),
  set(['“Could have been', 'worse, we could', 'have won.”'], 204, 97.5 + HA + 1.5, 112, 42, 36, { color: WHITE, leading: 1.06 }),
  text(B, 204, 97.5 + HA + 45, 110, 463.5 - 97.5 - HA - 45, 1, T),
];
