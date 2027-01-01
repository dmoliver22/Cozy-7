import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// The man of Collegno. La Stampa, 1 March 1927, p. 4 (Ugo Pavia, who was there; checked on the scan); Il Piccolo, 12 March 1927, 2 May, 6 and 13 June 1931, 6 May 1933; Mundo Argentino, 21 November 1934, pp. 70-72 (portraits, birth of the daughter); Epoca 494, 1960; Correio da Manhã, 21 April 1960 (ANSA); Il Post, 2026. Notes: research_notes/new-look/B, story 1.
// Not to say: impostor, swindler, deceived; "DNA solved it"; "still a mystery"; that Rosa was paid; shoe sizes.
const P = [
  'In March 1926 the keepers of a cemetery in Turin stopped a bearded man who was trying to slip out with a small metal vase from a grave. He could not, or would not, tell the police his name. In his pocket was a postcard in a child’s writing, to his dear daddy, from his loving Giuseppino.',
  'He was taken to the asylum at Collegno and given a number: 44170. He spoke beautiful Italian, and painted. After eleven months a newspaper printed his picture and asked who knew him.',
  'In Verona a friend read about him, wired the doctors, and then told Giulia Canella, whose husband Giulio, a professor of philosophy, had vanished in the war, in 1916. Their little son was called Giuseppe.',
  'She did her hair as she had worn it when he was with her. Then she walked through the asylum garden, past the man, without a word, as the doctors had told her to. He stopped, and took two steps towards her. She walked on. He sank down on a low wall and hid his face, and so he did not see that behind him she had fallen on her knees.',
  'When they met again she ran into his arms. “Giulio!” The doctors had tears in their eyes and she took him away.',
  'Within a week the police fetched him back. An unsigned letter had said that this was no professor but Mario Bruneri, a printer from Turin, who had left his wife and was wanted for fraud.',
  'So they sent for the wife. Rosa Bruneri did not hesitate: it was Mario. Their son, who was also called Giuseppe, said so too. The man said that he did not know them.',
  'Italy split in two. For Canella there spoke a wife, a brother, priests, officers and two very small feet, just like the professor’s. For Bruneri there spoke a wife, a son, a brother, three fingerprints and a patch on a sleeve. A woman in Milan had once given Bruneri that piece of cloth, and she still had a piece of it. Somebody played the man Beethoven. He wept, and could not say what it was.',
  'On 5 November 1928 a court in Turin decided that he was Mario Bruneri. Sixteen days later Giulia gave birth to his daughter.',
  'In the end the highest court agreed that he was Bruneri, and he had to serve Bruneri’s time in prison. When he came out in 1933, in law the husband of Rosa, he went home with Giulia. They sailed for Brazil with the children. Italy had refused him a passport as Canella, so he travelled as Mario Bruneri.',
  'Rosa had gone to court over his name, but she did not want to live with him again. “He is, alas, my husband,” she had told a reporter at her door. When she was old, she said that Giulia had once come and offered her money. She had answered: “I make you a present of my husband, because he is worth nothing.” Her son asked the State to take away his father’s name and give him hers.',
  'The man died in Rio in 1941, and on the grave stands the name of Professor Giulio Canella. But in 1960 a magazine printed letters which, it said, he had sent the Bruneris from the asylum in April 1926. “If you say who I am, you know that you are sending me to prison … Mamma, I am your son Mario, who has suffered so much.”', 'In 2014 a television programme compared the DNA of one of the man’s sons with that of a grandson of the professor. The grandson opened the envelope. “It is not the result that I expected,” he said, “but … for us it changes nothing.” Exactly what it said, he kept to himself.',
  'And the postcard? Giulia knew it. Her little Giuseppe had written it, she said, and she had guided his hand. Rosa’s Giuseppe knew it too. He had written it himself, he said, and given it to his father in the street.',
];
export default [
  fol('Turin, 1927. A man without a name.'),
  flood(10, 18, 312, 447, INK),
  set(['“I cannot recognise the others, but the others ought to recognise me!”'], 18, 21.5, 296, 12, 27.5, { color: CREAM, align: 'center' }),
  note('The man himself, to the doctors. From La Stampa, 1927', 18, 33.8, 296, 5, { size: 10.5, color: CREAM, align: 'center' }),
  pic('n04-prison', 18, 40, 146.5, 146.5 * 614 / 598), pic('n04-passport', 167.5, 40, 146.5, 146.5 * 614 / 598),
  note('“From the prison file of Mario Bruneri”', 18, 191.6, 146.5, 5, { size: 10.5, color: CREAM }), note('“From a passport issued in the name of Julio Canella”', 167.5, 191.6, 146.5, 5, { size: 10.5, color: CREAM, align: 'right' }), set(['Is this one man, or two?'], 86, 190.7, 132, 8, 16, { color: CREAM, align: 'center' }),
  set(['Two wives said he was theirs. The court', 'chose one. He chose the other.'], 18, 199.5, 296, 44, 49.5, { color: CREAM, leading: 1.1 }),
  text(P, 18, 247.5, 296, 207, 4, { size: 13.9, leading: 1.32, indent: true, color: CREAM, gutter: 6 }),
  note('Portraits and captions (shortened): one page of Mundo Argentino, Buenos Aires, 21 November 1934. The magazine does not say who issued the passport in the name of Canella, or when.', 18, 457, 296, 5, { size: 9.4, color: CREAM }),
];
