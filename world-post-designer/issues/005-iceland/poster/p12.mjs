import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Iceland's first Eurovision. glatkistan.com (Icy-hópurinn, 2016; Söngvakeppni Sjónvarpsins 1986, 2015); RÚV 2019, 2023, 3 May 2026; Grapevine 6 May 2005. Notes: research_notes/new-look/B, section 1.
// Not to say: that a minister promised a hall; which neighbour; "the whole nation"; the bitter remark; more than the first line of the song. The joke is on the certainty, never on the singers.
const Y = [100, 221, 342];
export default [
  fol('A song contest, three years running'),
  flood(10, 18, 312, 447, RED),
  set(['Iceland was so sure of winning', 'Eurovision, it worried where', 'to hold the next one.'], 18, 22, 300, 76, 63, { color: WHITE, leading: 1.03 }),
  pic('n12-sixteen', 18, 100, 125.84, 352.0),
  ...[['1986', 'Bergen'], ['1987', 'Brussels'], ['1988', 'Dublin']].map(([a, b], i) => set(['th'], 145, Y[i] - 4.5, 42, 26, 62, { color: WHITE })), ...[['1986', 'Bergen'], ['1987', 'Brussels'], ['1988', 'Dublin']].map(([a, b], i) => set([a, b], 146.3, Y[i] + 21, 42, 22, 25, { color: WHITE, leading: 1.05 })),
  text([
    'Two of the three singers held up two fingers for the photographer: victory. The third, a newspaper said, “makes do with a victory smile on her lips”. Then they flew to Bergen.',
    'It was spring 1986, and Iceland had never been in the Eurovision Song Contest. It had only watched. When television asked for a song, 287 came in. Before one was even chosen, people were discussing which building would do for the final next year. None, it was feared, was big enough. By April some neighbouring country, said the papers, would have to lend a hall.',
    'The song was “Gleðibankinn”, the Bank of Joy. Pálmi Gunnarsson, Helga Möller and Eiríkur Hauksson sang it. They called themselves Icy, after a vodka. A British bookmaker said sixth; that was thought needlessly gloomy. Eiríkur himself guessed fifth to eighth.',
    'On 3 May the streets of Reykjavík were almost empty. Several countries voted, and there was nothing for Iceland. People began to understand. It came sixteenth out of twenty.',
    '“Europe was not ready for Iceland,” said one headline. Another said: “Could have been worse, we could have won.” The head of the delegation compared it to surgery: the operation had gone well, but the patient had not survived. The joke went round of somebody at the bar who asked for an Icy in Tab, vodka in diet cola. In Icelandic it sounds the same as losing.',
    'In 1987 Iceland tried again. In 1988 it promised that this time would be better. It had now won sixteenth place outright, people said, to keep.',
    'In 1989 it came last, with no points at all. And in 1990, with nearly twice as many points as in the four years before put together, it came fourth.',
    'The Bank of Joy has been forgiven. The Symphony Orchestra has recorded it.',
  ], 204, 97.5, 110, 362, 1, { size: 16, leading: 1.31, color: WHITE }),
];
