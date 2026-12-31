import { fol, flood, head, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Caratnia: Gubretha Caratniad, an Irish law text of the 8th or early 9th century, one complete copy in Rawlinson B 502 (12th century); Thurneysen, Zeitschrift fuer celtische Philologie 15 (1925), 302-370: sections 30, 36, 24, 19, 42, 2, read; English ours. A schoolroom figure, not a real judge; section 39 never here. The two wrong reasons under each case are ours: the page says so.
// The dog and the bees: Ancient Laws of Ireland IV pp. 121-123, 177-179; III. The long explanations in those volumes are later commentary: hence "old Irish law", no century given.
// The words: P. W. Joyce, English as We Speak It in Ireland (1910), glossary, read: goureen-roe, farbreaga, culla-greefeen, kimmel-a-vauleen, devil's needle [snahad-a-dheel], piper's invitation [curra-peebara], launa-vaula, cushlamochree. His spellings, his literal meanings.
const Q = [
  [['A son need not look', 'after his old father.'], ['The father had cursed him at a feast.', 'The father had put him into bondage.', 'The father was the richer of the two.']],
  [['You need not share what you', 'found with the man behind you.'], ['The man behind was blind.', 'The man behind was his own servant.', 'It had fallen out of his own bag.']],
  [['A bargain between', 'two children is binding.'], ['Both of the mothers were watching.', 'They had spat on their hands.', 'It was an open swap, and nobody was cheated.']],
  [['One man’s word beats', 'the word of two.'], ['He was a poet, and they were not.', 'He had caught the two of them doing wrong.', 'The two were brothers.']],
  [['I heard only one side,', 'and I gave judgment.'], ['It was getting dark.', 'The other side was a well-known liar.', 'The other man could not be found.']],
  [['You may give back what', 'you bought, the next day.'], ['It was silver, and it hid its flaws.', 'It was a horse, and it bit.', 'You had been drunk when you paid.']],
];
const WORDS = [['Goureen-roe', 'little goat of the frost'], ['Farbreaga', 'a false man'], ['Culla-greefeen', 'the griffin’s sleep'], ['Snahad-a-dheel', 'the devil’s needle'], ['Curra-peebara', 'the piper’s invitation'], ['Kimmel-a-vauleen', 'rub the bag'], ['Launa-vaula', 'full bags'], ['Cushlamochree', 'pulse of my heart']];
const MEAN = ['a dragonfly', 'somebody you love', 'a scarecrow', 'plenty of everything', 'a guest nobody asked', 'a snipe, a bird of the bogs', 'pins and needles', 'wild fun'];
const A = { size: 11.4, leading: 1.36, rotate: 180 }, O = { size: 12.8, leading: 1.26, gap: 0, indent: false, hyphens: false };
export default [
  fol('Get a pencil. You are the judge today.'),
  flood(10, 18, 312, 266, RED),
  head(['Fifty-one times the king called', 'this judge wrong. Fifty-one times', '=the judge was right.'], 18, 23, 296, 76, { color: WHITE, leading: 1.04 }),
  text(['Caratnia was the judge of King Conn, says an Irish law book of more than eleven hundred years ago. “You judged falsely,” the king would say. “It was right for me,” said Caratnia, and he gave one fact that changed everything.',
    'Here are six of his judgments. Under each there are three facts. One is Caratnia’s. The other two are ours, and worth nothing. Which one makes him right?'], 18, 101, 296, 28, 2, { size: 14, leading: 1.31, gap: 0, color: WHITE }),
  ...Q.flatMap(([q, o], i) => { const x = i % 2 ? 169 : 18, y = 131 + Math.floor(i / 2) * 50; return [flood(x, y, 145, 47, CREAM), set(String(i + 1), x + 5, y + 3, 14, 20, 40, { color: RED }), set(q, x + 19, y + 4, 123, 21, 23.5, { leading: 1.06 }),
    text(['a', 'b', 'c'], x + 19, y + 26.6, 6, 19, 1, { ...O, color: RED, weight: 700 }), text(o, x + 25, y + 26.6, 118, 19, 1, O)]; }),
  set('Now say these aloud.', 10, 288, 200, 20, 42, {}),
  text(['Myles Joyce’s last words reached the newspaper as an English ear heard them. So did these Irish words, in a book of 1910. Beside each is what it says, word for word. But what is it?'], 10, 306.5, 200, 20, 1, { size: 14, leading: 1.31, gap: 0, indent: false }),
  ...WORDS.flatMap(([w, l], i) => { const y = 329 + i * 10.6; return [rule(10, y - 1.4, 125, { thickness: .35 }), set(w, 10, y, 58, 9, 20, { color: RED }), text([l], 68, y + 1.3, 52, 8, 1, { size: 13.6, leading: 1.2, gap: 0, indent: false, hyphens: false }), rule(121, y + 7, 14, { thickness: .5 })]; }),
  ...MEAN.flatMap((m, i) => { const y = 329 + i * 10.6 + 1.3, o = { size: 13.6, leading: 1.2, gap: 0, indent: false, hyphens: false }; return [text(['abcdefgh'[i]], 145, y, 7, 8, 1, { ...o, color: RED, weight: 700 }), text([m], 152, y, 60, 8, 1, o)]; }),
  flood(218, 290, 104, 122, CREAM),
  pic('n15-pile', 249, 292, 42, 42),
  set(['Your dog leaves this on', 'your neighbour’s grass.', 'What do you owe?'], 225, 334.5, 94, 28, 22, { leading: 1.1 }),
  text(['Old Irish law knew. Dig it out, and stamp clean clay into the hole. Then pay “its size of butter and its size of dough and its size of curds”.', 'And when a bee had blinded a man? Lots were drawn among all the hives, and the unlucky one paid.'], 225, 362.5, 92, 48, 1, { size: 13.4, leading: 1.29, gap: .4, indent: false, hyphens: false }),
  rule(10, 416.5, 312),
  note(['THE JUDGE. 1b He was not free to look after anybody. 2a Two who see a thing together share it. The blind man had not seen it. 3c Openly done, and fair. 4b He was an honest witness, and they were not. 5c So Caratnia spoke for him himself. 6a You could not have seen them. Six right: apply to King Conn.'], 196, 420, 126, 43, A),
  note(['THE WORDS. Goureen-roe f: on frosty evenings its flight sounds like the bleat of a goat. Farbreaga c. Culla-greefeen g: why a griffin, asked Dr Joyce, who wrote the book? “I cannot tell.” Snahad-a-dheel a. Curra-peebara e: a piper walked into any house that looked cheerful, and was welcome. Kimmel-a-vauleen h: it is also the name of a jig. Launa-vaula d. Cushlamochree b: say it to somebody tonight.'], 10, 420, 178, 43, A),
];
