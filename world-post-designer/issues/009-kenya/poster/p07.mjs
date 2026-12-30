// Sources: research_notes/L, story 2: Africa Digest 1959 (three issues), The Spectator, 30 January 1959, Reuter in The Bombay Chronicle, 7 December 1958, Hansard, 9 April and 30 June 1959.
// All three must stand: he swore it; the court said he had not been bribed; the government admitted the money and called it protection. Never "paid to lie" as a fact.
import { fol, head, set, text, note, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
const rows = [['A passage to Britain', '£278'], ['Two years at university', '£1,000'], ['Money for his family', '£250'], ['Afterwards', 'a government job'], ['If he is murdered', 'school for his sons']];
const Y = 93, H = 30;
export default [
  fol('Four minutes. Read the last line twice.'),
  head(['His word put a future president', 'in prison. This is what he was offered.'], 10, 17, 312, 80),
  ...rows.flatMap(([a, b], i) => [
    rule(10, Y + i * H, 312, { thickness: i ? 0.25 : 1 }),
    set(a, 10, Y + 2.5 + i * H, 225, H - 2, 63, { weight: 400 }),
    set(b, 112, Y + 2.5 + i * H, 210, H - 2, 63, { color: RED, align: 'right' }),
  ]),
  rule(10, Y + 5 * H, 312, { thickness: 1 }),
  note('What the secret letter offered the witness Rawson Macharia. It was dated 19 November 1952, before he gave his evidence.', 10, Y + 5 * H + 2.2, 312, 5, { size: 9.4 }),
  text([
    'In January 1959 Rawson Macharia stood in court and pleaded guilty to the wrong crime. “I am guilty of perjury in Jomo Kenyatta’s case,” he said, “but not guilty of this offence.”',
    'Six years before, he had been the first witness against Kenyatta. The British said that Kenyatta was running the secret rising called Mau Mau. Macharia swore that he had watched him give men the oath. Ten people swore that it was not so. The magistrate said that he believed Macharia. Kenyatta got seven years’ hard labour.',
    'In November 1958 Macharia swore again. This time he swore that there had been no oath, and that he had made it up. He had been promised things, he said, and he had the letter. Its terms are printed above. If he were murdered for his evidence, the government would keep his family, and educate his two sons.',
    'There was no inquiry. They arrested him, for swearing that he had been bribed.',
    'In March the court moved to Kitale, in the north, so that a prisoner could be brought in from the desert to speak. It was Kenyatta. Had this man lied about him? He was “definite about that”, he said. As they drove him away, the people outside clapped. The lawyer who had defended Kenyatta was now defending the man who had put him in prison.',
    'The magistrate gave his answer on 4 April 1959. Yes, Macharia had lied at Kenyatta’s trial. No, he had not been bribed to do it. Two years, less the three months he had served.',
    'In June a minister told Parliament what the witness and his family had cost: £426 in Kenya and £1,644 in Britain. Macharia had asked for protection, he said.',
    'Kenyatta was a free man in August 1961. In December 1964 he became Kenya’s first president. Macharia lived quietly, always in a suit, until he was 96.',
  ], 10, 259, 312, 148, 3, { size: 16.3, leading: 1.32, gutter: 8 }),
  head(['Then he swore that he had lied.', '[red]This time they sent him to prison.[/]'], 10, 411, 312, 54),
];
