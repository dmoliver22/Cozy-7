import { fol, flood, head, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/P, story 1 with its SECOND ROUND and PAGE-READY list. N. Sims-Williams, "The Sogdian Ancient Letters 1, 2, 3, and 5", with D. C. Waugh's introduction (depts.washington.edu/silkroad), read: short credited quotations only.
// A. Stein, Ruins of Desert Cathay II (1912), pp. 112-114, and Serindia II (1921), pp. 669-676, read: the find, the string, the opening at Oxford in 1910.
// Not said: that she held the pen, that he left her on purpose, "slaves", how old Shayn was, "the oldest letters on paper", why the post stopped there. The year is Waugh's: the letter has none.
export default [
  fol('Three minutes. Read it aloud, with feeling.'),
  flood(10, 18, 312, 447, RED),
  head(['“I would rather be', 'a dog’s or a pig’s', 'wife than yours!”'], 18, 21, 296, 121, { color: CREAM, leading: 1.03, maxSize: 108 }),
  pic('n12-ink', 18, 143, 296, 175),
  text(['Miwnay was a Sogdian. Her people were the great traders of Asia, and their home was the country round Samarkand. About the year 313 she was stuck at the other end of the road, in Dunhuang, with no money and hardly any clothes. She was living on a priest’s charity.',
    'She had come because her husband, Nanai-dhat, told her to. Her mother and her brothers had told her not to. That was three years ago. “Again and again I send you a letter,” she told him. He did not answer.',
    'She asked a councillor for help. He sent her to a relative of her husband’s. The relative sent her to a man called Farnkhund. Farnkhund told her to wait. As many as five times there was a way out, and every time she was refused.',
    'So she sent him one more. It begins on bended knee, as good manners required. It ends with the words at the top of this page.',
    'Then their daughter, Shayn, had her say, in the margin. She hoped that her father was well. She was minding animals, she told him. And Farnkhund had run away, and left his debts to the two of them. “We have become the servants of the Chinese,” she wrote, “I together with (my) mother.”',
    'The letter was folded, tied with string and addressed. It got ninety kilometres. In 1907 two men who were digging for the explorer Aurel Stein found it in the rubbish of a ruined watchtower.'], 18, 322, 158, 132, 2, { size: 13, leading: 1.3, gutter: 7, color: CREAM }),
  head('The letter never reached him.', 186, 324, 128, 26, { color: CREAM }),
  pic('n12-packet', 180, 355, 142, 43.85),
  text('This is how they found it: still shut, with the string pulled tight. Nobody opened it for nearly sixteen hundred years. Nobody knows why the post stopped there, or what became of the three of them.', 186, 404, 128, 34, 1, { size: 15.5, leading: 1.3, color: CREAM }),
  note('The packet is shown at its real size, the open letter at about two thirds. It is in the British Library. The number on the end was put there by the diggers. From A. Stein, Serindia, 1921. English words by Nicholas Sims-Williams.', 186, 445, 128, 16, { color: CREAM }),
];
