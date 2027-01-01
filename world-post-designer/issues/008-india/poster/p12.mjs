import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Not to say: that the traveller asked him to write his life (the wish was his own).
import { lines } from './read-widths.mjs';
// Ghulam Rassul Galwan, Servant of Sahibs: A Book to be Read Aloud, Heffer, Cambridge 1923, pp. v, 7-8, 14, 128, 240 (all five seen on the page); his handwriting, p. xviii; the editor, pp. xiii-xiv. Notes: research_notes/new-look/D, section 1.
// His words as the book prints them; the lines in red are ours and stand wherever something is left out. Not to say: that the river is named after him (one neutral line at most, none used); that nobody helped; "explorer". Younghusband called him lazy and later wrote the introduction (pp. 30-40, xi).
const S = 14.8, LD = 1.36, L = S * .3528 * LD, W = 165;
const B = [
  ['Read this page aloud. He greets his readers:', ['King and Queen and ladies and gentlemen who will read this poor boy’s book:']],
  ['As a boy in Leh he made toy foreigners, and played at being their servant:', [
    'I made some sahibs and mem sahibs. Their faces made with white dobe, their hats and boots with bocha (mean one thing make oil from). Myself was servant to sahib. That time our house-master put new roof one side our house, that side where tailor-man lived with family. That tailor-man was of Kashmir. Plenty time I played on that new roof. Sometime, when went into fields with young goats, did take my sahib and memsahib, and played, making myself servant of sahib. Plenty I spoke with my sahib. Then always found good money. Always sahib like me. In my play, too, found for myself good wife.',
    'One day, in the nice thinking-time, in the fields, came my brother very quickly. He said: “Come quick.” He made angry. I did ask to him: “Why want me?” He said: “You made plenty different things on roof; to-day found bad luck.” Another word not say. I thinking: “What matter is?”',
    'When I came home, near our house were very many people, and wazir. Middle them was mother. Mother catch to me, put me quickly in. What was that trouble, I not know then. After, I know that new roof, where I made sahib and chairs and table, fall down. There died, in that tailor’s family, two women and four children. My mother first in thinking I died too.']],
  ['His toys, said the owner of the house, had brought the bad luck:', ['I did not make any more that sort work from that day.']],
  ['One day he was to guard the bread, but he was busy making a banjo:', ['In this business I did forget the bread and door and goats. One time I heard the noise of goats from our room. I did came down into room. There were all our goats. They had reached, while before, and had gone the bread, all. These our goats were robber, like our grandfather.']],
  ['Years later, newly married, he left his wife for fifteen months:', ['We both cried, and I said: “We are not rich. If we had enough money, then I would not go away from you.” We cried again and made our pillow wet, and I gave her five rupees to hide from my mother for her needs. And I said: “I must make you a very good present.” She said: “Does not matter present. If you come back well, that is enough.”']],
  ['And then he came home, for one night:', ['I said salaam to my mother; and my wife, when see me, laughed, and said: “Welcome.”']],
];
const column = () => { const o = []; let y = 164.5; for (const [r, t] of B) {
  o.push(note(r, 10, y, W, 6.6, { size: 12.4, color: RED, weight: 700 })); y += 6.1;
  const h = t.reduce((a, p) => a + lines(p, W - 1.5, S) * L, 0); o.push(text(t, 10, y, W, h + 1.2, 1, { size: S, leading: LD, gap: 0, hyphens: false })); y += h + 2.2; }
  console.log('p12 list ends', y.toFixed(1)); return o; };
export default [
  fol('Leh, Ladakh. In his own voice'),
  pic('n12-rassul', 179, 81, 143, 383.5),
  set(['He knew a dozen', 'words of English.', 'So he wrote', 'a book in it.'], 10, 20, 206, 112, 73, { color: RED, leading: 1.04 }),
  note('Ghulam Rassul Galwan led caravans for foreign travellers. One of them helped him to write his life. He had a dozen words of English, and learned more from talk, letters and a Bible. It took fourteen years. The traveller and his wife cut and corrected it, and put his own words back where that showed. One of his forefathers was a famous robber. The book, Servant of Sahibs, came out in Cambridge in 1923.', 224, 21, 98, 56, { size: 12, color: INK, leading: 1.36 }),
  pic('n12-hand', 10, 134, 165, 28.4),
  ...column(),
];
