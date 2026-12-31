import { fol, head, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Source: Muhammad Naguib, Kuntu ra'isan li-Misr ("I Was President of Egypt", Cairo 1984), pp. 351-371, facsimiles pp. 379-382, read on the page; our translation, short quotations. Notes: research_notes/new-look/F and A, story 2. The quarrel of 2017: Youm7, 27 September 2017.
// Not "erased until 2011"; not "thirty years a prisoner": the last bans went in 1971, he stayed in the villa until October 1983. The deaths of his sons are his account (Faruq: p. 360; nothing about who killed Ali). Who is who in the cigarette picture we do not say: the book's caption only says that Naguib offers it. No cheque number. Pictures: art/n01_hole.py, art/n02_two.py.
// The man stands exactly behind the hole of page 1: same frame, turned round, 1.4 mm fuller all round.
const T = { size: 14.6, leading: 1.3, gap: 5 };
export default [
  fol('Now turn back, and hold the front page up to the light.'),
  head(['Egypt’s first president', 'read the telegrams', 'about his own death.'], 10, 19, 312, 100, { leading: 1.05, maxSize: 88 }),
  pic('n02-man', 10, 190.4, 312, 215.6),
  pic('n02-two', 234, 121, 88, 95.3),
  note(['The president and the next one, 1954. Naguib is offering Gamal Abdel Nasser a cigarette, says his book.'], 234, 218.5, 88, 16, { size: 10.2, leading: 1.3 }),
  text(['More than once, foreign radio said that he was dead. Telegrams of condolence came to the villa, and Muhammad Naguib, who was not dead, sat and read them.',
    'He had been the general at the head of the officers who sent the king away in 1952, and the first president of the new republic. In November 1954 the younger officers told him that he was relieved of office. He left the palace with a Qur’an in his hand, and they drove him to a villa outside Cairo. It would be for a few days, they said.',
    'One day his son Faruq came to him, close to tears, with the question on our front page. Yes, my son, said Naguib, making light of it. Why did he ask? The boy held out his schoolbook. The first president of the republic, it said, was Gamal Abdel Nasser.',
    '“They passed a death sentence on my name,” Naguib wrote, “while I was still alive.” He did not know, that day, whom his son believed: his father, or the book.',
    'In 1956 Britain, France and Israel attacked Egypt. Naguib wrote to Nasser. Let me fight as an ordinary soldier, he asked, under a false name. “I promise you on my honour to return to my detention if I am still alive.” Nasser did not answer.',
    'So he sent the army five pounds. It was nearly all he had left in the bank, he said. The head of the military police sent them back, with an insult: “Someone like you needs them more.” Naguib answered politely. He would keep the sum, he wrote, until he could raise it to a level that suited his vast wealth.',
    'In midsummer they kept the windows shut, against the mosquitoes and the noise that the soldiers made on purpose. For years nobody could visit. He kept dogs and cats, and one of the dogs nursed a kitten. In 1952 his slogan had been “Unity, Order, Work”. Only the animals, he said, had ever lived by it.',
    'The last bans were lifted in 1971. Naguib stayed on until 1983, when a court gave the villa back to its owners, and died the next year.'], 10, 119, 101, 346, 1, T),
  text(['Nasser’s family tells it differently. In 2017 one of his sons said that Naguib had blessed a plot to kill Nasser. A grandson of Naguib’s denied it.',
    'And Faruq grew up. One day the detective who followed him said that his father had never been more than a scarecrow. Faruq hit him. He got five and a half months in prison for it, Naguib wrote.',
    'The boy with the schoolbook died before his father did.'], 118, 119, 108, 86, 1, T),
  set(['“How do they know you in Denmark,', 'and we do not know you in Egypt?”'], 118, 412, 204, 32, 38, { color: RED, leading: 1.06 }),
  note(['A Danish schoolboy who collected the signatures of presidents had written to Naguib. The young Egyptian who read the letter to him was puzzled. The large photograph shows Naguib in the port of Alexandria, about 1953. The officer saluting beside him is on page 1.'], 118, 447, 204, 18, { size: 11.4, leading: 1.36 }),
];
