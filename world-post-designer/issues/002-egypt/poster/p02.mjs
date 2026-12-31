import { fol, head, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Source: Muhammad Naguib, Kuntu ra'isan li-Misr ("I Was President of Egypt", Cairo 1984), pp. 351-371, facsimiles pp. 379-382, read on the page; our translation, short quotations. Notes: research_notes/new-look/F and A, story 2. The quarrel of 2017: Youm7, 27 September 2017.
// Not "erased until 2011"; not "thirty years a prisoner": the last bans went in 1971, he stayed in the villa until October 1983. The deaths of his sons are his account; nothing about who killed Ali. No cheque number. Pictures: art/n01_hole.py, art/n02_two.py.
// The man stands exactly behind the hole of page 1: same frame, turned round.
const T = { size: 15, leading: 1.31, gap: 5 };
export default [
  fol('He is back to front on purpose. Turn back and see.'),
  head(['The president’s son', 'opened his schoolbook.', 'His father was not in it.'], 10, 19, 312, 104, { leading: 1.06, maxSize: 91 }),
  pic('n02-man', 10, 220.4, 312, 215.6),
  pic('n02-two', 234, 127, 88, 95.3),
  note(['The president and the next one, 1954. Naguib, in uniform, offers a cigarette to Gamal Abdel Nasser.'], 234, 224, 88, 15.5, { size: 10.2, leading: 1.3 }),
  text(['The boy was close to tears. “Father,” said Faruq, “is it true that you were president?”',
    'Muhammad Naguib made light of it. Yes, my son. Why did he ask? The boy held out his schoolbook. Gamal Abdel Nasser, it said, was the first president of the Republic of Egypt.',
    '“They passed a death sentence on my name,” Naguib wrote, “while I was still alive.” He never knew which of the two his son believed, his father or the book.',
    'He had been the first. He was the general at the head of the officers who sent the king away in 1952. In November 1954 the younger officers told him that he was relieved of office. He left the palace with a Qur’an in his hand, and they drove him to a villa outside Cairo. It would be for a few days, they said.',
    'Two years later Britain, France and Israel attacked Egypt. Naguib wrote to Nasser. Let me fight as an ordinary soldier, he asked, under a false name. “I promise you on my honour to return to my detention if I am still alive.” Nasser did not answer.',
    'So he sent the army five pounds. It was all he had in the bank, he said. The head of the military police sent the money back, out of pity: “Someone like you needs them more.” Naguib thanked him. He would keep the sum, he wrote, until he could raise it to a level that suited his vast wealth.',
    'In midsummer the windows had to stay shut. An officer sat in on every visit and noted what was said. He kept dogs and cats, and one of the dogs nursed a kitten. In 1952 his slogan had been “Unity, Order, Work”. Only the animals, he said, had ever lived by it.',
    'Once foreign radio reported his death. Telegrams of condolence came to the villa, and he read them himself.'], 10, 125, 100, 339, 1, T),
  text(['Two of his sons died in those years, Faruq among them. Not everyone pities him. In 2017 a son of Nasser said that Naguib had blessed a plot to kill his father in 1954. Naguib’s grandson answered that he was still president then, and would not even arrest the men who plotted against him.',
    'The last bans were lifted in 1971. He stayed on until 1983, when a court gave the villa back to its owners, and died the next year.',
    'One day a letter had come from Denmark. A schoolboy was collecting the signatures of presidents. The young Egyptian who read it to him was puzzled. “How do they know you in Denmark,” he asked, “and we do not know you in Egypt?”'], 118, 125, 108, 113, 1, T),
  note(['He is printed back to front, so that the light puts him right. Naguib in the port of Alexandria, about 1953. The officer saluting beside him is on page 1.'], 118, 443, 204, 20, { size: 11.4, leading: 1.36 }),
];
