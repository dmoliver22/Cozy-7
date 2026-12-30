// Sources: research_notes/L, story 2: Africa Digest 1959 (three issues), The Spectator, 30 January 1959, Reuter in The Bombay Chronicle, 7 December 1958, Hansard, 9 April and 30 June 1959.
// All three must stand: he swore it; the court said he had not been bribed; the government admitted the money and called it protection. Never "paid to lie" as a fact.
import { fol, head, set, deck, text, note, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
const rows = [['A passage to Britain', '£278'], ['Two years at university', '£1,000'], ['Money for his family', '£250'], ['Afterwards', 'a government job'], ['If he is murdered', 'school for his sons']];
const Y = 86, H = 25.5, E = Y + 5 * H;
export default [
  fol('Three minutes. Read the last line twice.'),
  head(['His word put a future president', 'in prison. This is what he was offered.'], 10, 17, 312, 56, { leading: 1.04 }),
  deck('The future president was Jomo Kenyatta. The man who swore against him, in 1952, was Rawson Macharia.', 10, 73, 312, 11, 19),
  ...rows.flatMap(([a, b], i) => [
    rule(10, Y + i * H, 312, { thickness: i ? 0.25 : 1 }),
    set(a, 10, Y + 1.6 + i * H, 225, H - 1, 55, { weight: 400 }),
    set(b, 112, Y + 1.6 + i * H, 210, H - 1, 55, { color: RED, align: 'right' }),
  ]),
  rule(10, E, 312, { thickness: 1 }),
  note('From the secret letter offering Rawson Macharia his terms. It was dated 19 November 1952, before he gave his evidence.', 10, E + 2, 312, 5, { size: 9.4 }),
  text([
    'In January 1959 Rawson Macharia stood in court and pleaded guilty to the wrong crime. “I am guilty of perjury in Jomo Kenyatta’s case,” he said, “but not guilty of this offence.”',
    'Six years before, he had been the first witness against Kenyatta. The British said that Kenyatta was running the secret rising called Mau Mau. Macharia swore that he had watched him give men the oath. Ten people swore that it was not so. The magistrate said that he believed Macharia. Kenyatta got seven years’ hard labour.',
    'In November 1958 Macharia swore again. This time he swore that there had been no oath, and that he had made it up. He had been promised things, he said, and he had the letter. If he were murdered for his evidence, the government would keep his family, and educate his two sons.',
    'There was no inquiry. They arrested him, for swearing that he had been bribed.',
    'In March the court moved to Kitale, in the west, so that a prisoner could be brought in from the desert to speak. It was Kenyatta. Had this man lied about him? He was “definite about that”, he said. As they drove him away, the people outside clapped.',
    'And the lawyer who had defended Kenyatta was now defending the man who had put him in prison.',
    'The magistrate gave his answer in April. Yes, Macharia had lied at Kenyatta’s trial. No, he had not been bribed to do it. Two years, less the three months he had served.',
    'In June a minister told Parliament what the witness and his family had cost. It was £542 more than the money in the letter. Macharia had asked for protection, the minister said.',
    'Kenyatta was a free man in August 1961, and in December 1964 he became Kenya’s first president. Macharia lived quietly, always in a suit, until the age of\u00a096.',
  ], 10, 226, 312, 144, 3, { size: 16, leading: 1.32, gutter: 8 }),
  rule(10, 374, 312, { thickness: 1 }),
  set('The letter offered', 10, 377, 110, 14, 27, { weight: 400 }), set('£1,528', 10, 387, 110, 28, 66, { color: RED }),
  set('The government admitted spending', 126, 377, 196, 14, 27, { weight: 400 }), set('£2,070', 126, 387, 110, 28, 66, { color: RED }),
  rule(10, 413, 312, { thickness: 1 }),
  head(['Then he swore that he had lied.', '[red]This time they sent him to prison.[/]'], 10, 415, 312, 50),
];
