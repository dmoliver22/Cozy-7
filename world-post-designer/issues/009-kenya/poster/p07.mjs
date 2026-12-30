// Sources: research_notes/L, story 2: Africa Digest 1959 (three issues), The Spectator, 30 January 1959, Reuter in The Bombay Chronicle, 7 December 1958, Hansard, 9 April and 30 June 1959.
// All three must stand: he swore it; the court said he had not been bribed; the government admitted the money and called it protection. Never "paid to lie" as a fact.
import { fol, head, set, deck, text, note, pic, rule, INK, RED, WHITE } from '../../../scripts/poster-kit.mjs';
const rows = [['A passage to Britain', '£278'], ['Two years at university', '£1,000'], ['Money for his family', '£250'], ['Afterwards', 'a government job'], ['If he is murdered', 'school for his sons']];
const Y = 100, H = 20, W = 206, E = Y + 5 * H;
export default [
  fol('Two minutes. Read the last line twice.'),
  head(['His first story was worth', 'two years at university.'], 10, 17, 312, 70, { leading: 1.0 }),
  deck('He was Rawson Macharia. In 1952 his word helped to put Kenya’s future president, Jomo Kenyatta, in prison.', 10, 87, 312, 11, 19),
  pic('n07-hand-black', 222, 100, 100, 150), set('1952', 242, 228.5, 44, 15, 38, { color: WHITE }),
  ...rows.flatMap(([a, b], i) => [
    rule(10, Y + i * H, W, { thickness: i ? 0.25 : 1 }),
    set(a, 10, Y + 2 + i * H, 140, H - 2, 41, { weight: 400 }),
    set(b, 106, Y + 2 + i * H, W - 96, H - 2, 39, { color: RED, align: 'right' }),
  ]),
  rule(10, E, W, { thickness: 1 }),
  note('The offer, from the letter marked Secret that Macharia produced in 1958. It was dated 19 November 1952, before he gave his evidence.', 10, E + 1.8, W, 8, { size: 9.2 }),
  set('The letter offered', 10, 213, 92, 11, 22, { weight: 400 }), set('£1,528', 10, 221.5, 92, 24, 56, { color: RED }),
  set('The government admitted spending', 88, 213, 130, 11, 22, { weight: 400 }), set('£2,070', 88, 221.5, 60, 24, 56, { color: RED }),
  set(['He had asked for', 'protection, said', 'the minister.'], 150, 222.5, 68, 28, 20, { weight: 400, leading: 1.12 }),
  text([
    'The first witness against Jomo Kenyatta was Rawson Macharia. It was 1952. The British said that Kenyatta was running Mau Mau, the secret rising that wanted land and freedom, and Macharia swore in court that he had watched him give men the oath.',
    'Ten people swore that it was not so. The magistrate said that he believed Macharia. Kenyatta got seven years’ hard labour.',
    'Six years later Macharia swore again. There had been no oath, he said. He had made it up. They had promised him things, and he had the letter to prove it. If he were murdered for his evidence, the government would even keep his family.',
    'There was no inquiry. They arrested him, for swearing that he had been bribed.',
    'In January 1959 he stood in the dock and owned up to the wrong crime. “I am guilty of perjury in Jomo Kenyatta’s case,” he said, “but not guilty of this offence.”',
    'In March the court moved to Kitale, and a prisoner was brought in from the desert to speak. It was Kenyatta. Had this man lied about him? He was “definite about that”, he said. As they drove him away, the people outside clapped. That same month, in a camp near the Tana river, guards beat eleven prisoners to death. Turn to page\u00a011.',
    'The lawyer who had defended Kenyatta was now defending the man who had helped to put him in prison.',
    'The magistrate gave his answer in April. Yes, Macharia had lied at Kenyatta’s trial. No, he had not been bribed to do it. Two years, less the three months he had served.',
    'Kenyatta was a free man in August 1961, and in December 1964 he became Kenya’s first president. Macharia lived quietly, always in a suit, until the age of\u00a096.',
  ], 10, 255, 312, 107, 4, { size: 14.3, leading: 1.31, gutter: 7 }),
  pic('n07-hand-red', 10, 362, 68.5, 102.75), set('1958', 24.5, 450.6, 30, 11, 26, { color: WHITE }),
  head(['His second got him', 'two years in prison.'], 86, 378, 236, 84, { color: RED, leading: 1.02 }),
];
