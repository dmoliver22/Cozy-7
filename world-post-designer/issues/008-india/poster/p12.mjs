import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Ghulam Rassul Galwan, Servant of Sahibs: A Book to be Read Aloud, Heffer, Cambridge 1923, pp. v, 7-8, 14, 128, 240 (all five seen on the page); his handwriting, p. xviii; the editor, pp. xiii-xiv. Notes: research_notes/new-look/D, section 1.
// His words as the book prints them; every cut is marked. Not to say: that the river is named after him (one neutral line at most, none used); that nobody helped; "explorer". Younghusband called him lazy and later wrote the introduction (pp. 30-40, xi).
export default [
  fol('Leh, Ladakh. In his own voice'),
  pic('n12-rassul', 181, 80.5, 141, 384),
  set(['He knew a dozen', 'words of English.', 'So he wrote', 'a book in it.'], 10, 20, 206, 112, 73, { color: RED, leading: 1.04 }),
  note([
    'Ghulam Rassul Galwan led caravans for foreign travellers. One of them encouraged him to write his life, and gave him a Bible to learn English from. It took fourteen years. The traveller and his wife cut and corrected it, and put his own words back where that showed. His great-grandfather was a famous robber.',
    'Cambridge, 1923: “A Book to be Read Aloud”. Do that here.',
  ], 224, 21, 98, 56, { size: 12, color: INK, leading: 1.36 }),
  pic('n12-hand', 10, 134, 165, 28.4),
  text([
    'King and Queen and ladies and gentlemen who will read this poor boy’s book: (…) In the much travelling I was very tired, but, for my children, food wanted again and again, and other work I had no learning for, beside travel. I wanted very much to write a book, but was not able. (…)',
    'Then I made some sahibs and mem sahibs. Their faces made with white dobe, their hats and boots with bocha (mean one thing make oil from). Myself was servant to sahib. That time our house-master put new roof one side our house, that side where tailor-man lived with family. That tailor-man was of Kashmir. Plenty time I played on that new roof. Sometime, when went into fields with young goats, did take my sahib and memsahib, and played, making myself servant of sahib. Plenty I spoke with my sahib. Then always found good money. Always sahib like me. In my play, too, found for myself good wife. One day, in the nice thinking-time, in the fields, came my brother very quickly. He said: “Come quick.” He made angry. I did ask to him: “Why want me?” He said: “You made plenty different things on roof; to-day found bad luck.” Another word not say. I thinking: “What matter is?” When I came home, near our house were very many people, and wazir. Middle them was mother. Mother catch to me, put me quickly in. What was that trouble, I not know then. After, I know that new roof, where I made sahib and chairs and table, fall down. There died, in that tailor’s family, two women and four children. My mother first in thinking I died too. (…) I did not make any more that sort work from that day. (…)',
    'When mother done her bread, then said me: “Take care, Rassul, don’t let the goats eat the bread.” Then mother went out room. (…) In this business I did forget the bread and door and goats. One time I heard the noise of goats from our room. I did came down into room. There were all our goats. They had reached, while before, and had gone the bread, all. These our goats were robber, like our grandfather.',
  ], 10, 166, 165, 211, 1, { size: 14.7, leading: 1.36, gap: 0, hyphens: false }),
  note('Years later, before a journey that kept him away for fifteen months, and after it:', 10, 378, 165, 7, { size: 12, color: RED, weight: 700 }),
  text([
    'We both cried, and I said: “We are not rich. If we had enough money, then I would not go away from you.” We cried again and made our pillow wet, and I gave her five rupees to hide from my mother for her needs. And I said: “I must make you a very good present.” She said: “Does not matter present. If you come back well, that is enough.” (…)',
    'Now come near Leh. At that time pleased, how shall I write? Every one traveller know this happy; after long journey, reaching at home. (…) I said salaam to my mother; and my wife, when see me, laughed, and said: “Welcome.” (…) Was so pleased I cannot tell all that happy.',
  ], 10, 385.5, 165, 79, 1, { size: 14.7, leading: 1.36, gap: 0, hyphens: false }),
];
