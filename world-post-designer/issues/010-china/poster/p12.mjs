import { fol, flood, head, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/P, story 1 with its SECOND ROUND and PAGE-READY list. N. Sims-Williams, "The Sogdian Ancient Letters 1, 2, 3, and 5", with D. C. Waugh's introduction (depts.washington.edu/silkroad), read: short credited quotations only.
// A. Stein, Ruins of Desert Cathay II (1912), pp. 112-114, and Serindia II (1921), pp. 669-676, read: the find, the string, the opening at Oxford in 1910.
// Not said: that she held the pen, that he left her on purpose, "slaves", how old Shayn was, "the oldest letters on paper", why the post stopped there. The year is Waugh's: the letter has none.
export default [
  fol('Two minutes. Read it aloud, with feeling.'),
  flood(10, 18, 312, 447, RED),
  head(['“I would rather be', 'a dog’s or a pig’s', 'wife than yours!”'], 18, 21, 296, 121, { color: CREAM, leading: 1.03, maxSize: 108 }),
  pic('n12-letter', 19, 137, 294, 184.47),
  text(['“Again and again I send you a letter,” Miwnay told her husband. He did not answer. It was about the year 313, and she was stuck in the oasis town of Dunhuang with no money and hardly any clothes. She was living on a priest’s charity.',
    'She had come because he told her to. Her mother and her brothers had told her not to. That was three years ago. They were Sogdians, the great traders of Asia, and home was the country round Samarkand, more than two thousand kilometres away.',
    'She asked a councillor for help, and a relative, and a man called Farnkhund. Five times there was a way out, and every time she was refused.',
    'So she sent her husband, Nanai-dhat, one more letter. It begins on bended knee, as good manners required. By the end she has got to the words at the top of this page.',
    'Then their daughter, Shayn, had her say, in the margin. She hoped that her father was well. She was minding animals, she told him. And Farnkhund had run away, and left his debts to the two of them. “We have become the servants of the Chinese,” she said, “I together with (my) mother.”',
    'The letter was folded, tied with string and addressed. It got about ninety kilometres. In April 1907, a month after the two friends on page 11 had their joke, men digging for the explorer Aurel Stein found it in the rubbish of a ruined watchtower.'], 18, 327, 158, 132, 2, { size: 13.2, leading: 1.3, gutter: 7, color: CREAM }),
  head('He never got it.', 186, 325, 128, 32, { color: CREAM }),
  pic('n12-packet', 180, 360, 142, 43.85),
  text('This is how they found it: still shut, with the string pulled tight. Nobody opened it for nearly sixteen hundred years.', 186, 409, 128, 32, 1, { size: 18.5, leading: 1.3, color: CREAM }),
  note('Above, the letter, opened at last, at about two thirds of its size. Here, the packet at its real size, with the diggers’ number on the end. Both are in the British Library. From A. Stein, Serindia, 1921. English words by Nicholas Sims-Williams.', 186, 445, 128, 16, { color: CREAM }),
];
