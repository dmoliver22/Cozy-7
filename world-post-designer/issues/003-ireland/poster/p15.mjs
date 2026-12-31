import { fol, flood, head, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Caratnia: Gubretha Caratniad, an Irish law text of the 8th or early 9th century, one complete copy in Rawlinson B 502 (12th century); Thurneysen, Zeitschrift fuer celtische Philologie 15 (1925), 302-370: sections 30, 36, 24, 19, 42, 2, read; English ours, shortened. The rules: his notes to the same sections (36: all who see a find together have a share in it; 24: children cannot make a binding bargain; 42: a judge may not judge on one side's pleading). A schoolroom figure, not a real judge; section 39 never here. The two wrong reasons under each case are ours: the page says so.
// The dog and the bees: Ancient Laws of Ireland IV pp. 121-123, 177-179; III. The long explanations in those volumes are later commentary: hence "old Irish law", no century given.
// The words: P. W. Joyce, English as We Speak It in Ireland (1910), glossary, read: goureen-roe, farbreaga, culla-greefeen, kimmel-a-vauleen, devil's needle [snahad-a-dheel], piper's invitation [curra-peebara], launa-vaula, cushlamochree. His spellings, his literal meanings.
const Q = [      // the rule (from Thurneysen's notes to each section), what Caratnia did, the three reasons
  ['A son must look after his old father.', 'This son need not.', ['The father had never once thanked him.', 'The father had given him away as a serf.', 'The father had the bigger house.']],
  ['Two who see a find together share it.', 'This man gets nothing.', ['The man was blind.', 'He had talked the whole way.', 'He did not need it as much.']],
  ['A bargain between children does not count.', 'This one counts.', ['The children were the best of friends.', 'They had spat on their hands.', 'It was an open swap, and nobody was cheated.']],
  ['Two witnesses beat one.', 'Here one beats two.', ['He told it better than they did.', 'He had caught the two of them doing wrong.', 'He had come a longer way.']],
  ['A judge must hear both sides.', 'Caratnia heard only one.', ['The first man was known to be honest.', 'It was getting dark.', 'The other man could not be found.']],
  ['After one night, a sale is final.', 'It may go back the next day.', ['It was silver, and it hid its flaws.', 'It was a cloak, and it was too long.', 'It looked smaller in the morning.']],
];
const WORDS = [['Goureen-roe', 'little goat of the frost'], ['Farbreaga', 'a false man'], ['Culla-greefeen', 'the griffin’s sleep'], ['Snahad-a-dheel', 'the devil’s needle'], ['Curra-peebara', 'the piper’s invitation'], ['Kimmel-a-vauleen', 'rub the bag'], ['Launa-vaula', 'full bags'], ['Cushlamochree', 'pulse of my heart']];
const MEAN = ['a dragonfly', 'somebody you love', 'a scarecrow', 'plenty of everything', 'no invitation at all', 'a snipe, a bird of the bogs', 'pins and needles', 'wild fun'];
const A = { size: 11.4, leading: 1.36, rotate: 180 }, O = { size: 12.8, leading: 1.26, gap: 0, indent: false, hyphens: false };
export default [
  fol('Get a pencil. You are the judge today.'),
  flood(10, 18, 312, 266, RED),
  head(['Fifty-one times the king called', 'this judge wrong. Fifty-one times', '=the judge was right.'], 18, 23, 296, 76, { color: WHITE, leading: 1.04 }),
  text(['Caratnia was the judge of King Conn, says an Irish law book of more than eleven hundred years ago. “You judged falsely,” the king would say. “It was right for me,” said Caratnia, and he gave one fact that changed everything.',
    'Here are six of his judgments. Each one breaks the rule above it. Pick the reason that makes him right. The other two reasons are ours, and worth nothing.'], 18, 101, 296, 28, 2, { size: 14, leading: 1.31, gap: 0, color: WHITE }),
  ...Q.flatMap(([u, q, o], i) => { const x = i % 2 ? 169 : 18, y = 131 + Math.floor(i / 2) * 50; return [flood(x, y, 145, 47, CREAM), set(String(i + 1), x + 5, y + 3, 14, 20, 40, { color: RED }), text([`The rule: ${u}`], x + 19, y + 4.2, 124, 7, 1, { size: 13, leading: 1.2, gap: 0, indent: false, hyphens: false }), set(q, x + 19, y + 11, 124, 13, 30, {}),
    text(['a', 'b', 'c'], x + 19, y + 26.6, 6, 19, 1, { ...O, color: RED, weight: 700 }), text(o, x + 25, y + 26.6, 118, 19, 1, O)]; }),
  set(['Say “Kimmel-a-vauleen” aloud.', 'What did you just say?'], 10, 287, 200, 25, 31.5, { leading: 1.05 }),
  text(['On page 2 a reporter writes down Irish as it sounds, for people who read English. A book of 1910 does the same. Beside each word is what it says. But what does it mean? Put a letter in the box.'], 10, 313.5, 200, 14, 1, { size: 13, leading: 1.31, gap: 0, indent: false }),
  ...WORDS.flatMap(([w, l], i) => { const y = 330.5 + i * 10.45; return [rule(10, y - 1.4, 112, { thickness: .35 }), set(w, 10, y, 58, 9, 20, { color: RED }), text([l], 68, y + 1.3, 52, 8, 1, { size: 13.6, leading: 1.2, gap: 0, indent: false, hyphens: false }), flood(124, y - .5, 11, 8.2, '#e5dfd2')]; }),
  ...MEAN.flatMap((m, i) => { const y = 330.5 + i * 10.45 + 1.3, o = { size: 13.6, leading: 1.2, gap: 0, indent: false, hyphens: false }; return [text(['abcdefgh'[i]], 145, y, 7, 8, 1, { ...o, color: RED, weight: 700 }), text([m], 152, y, 60, 8, 1, o)]; }),
  flood(218, 290, 104, 122, CREAM),
  pic('n15-pile', 249, 292, 42, 42),
  set(['Your dog leaves this on', 'your neighbour’s grass.', 'What do you owe?'], 225, 334.5, 94, 28, 22, { leading: 1.1 }),
  text(['Old Irish law knew. Dig it out, and stamp fine clay into the hole. Then pay “its size of butter and its size of dough and its size of curds”.', 'And when a bee had blinded a man? Lots were drawn among all the hives, and the unlucky one paid.'], 225, 362.5, 92, 48, 1, { size: 13.4, leading: 1.29, gap: .4, indent: false, hyphens: false }),
  rule(10, 416.5, 312),
  note(['THE JUDGE. 1b A serf is not free to look after anybody. 2a He had not seen it. 3c Openly done, and fair. 4b He was an honest witness. They were not. 5c So Caratnia spoke in his place. 6a You could not have seen them. Six right: apply to King Conn.'], 196, 420, 126, 43, A),
  note(['THE WORDS. Goureen-roe f: on frosty evenings its flight sounds like the bleat of a goat. Farbreaga c. Culla-greefeen g: why a griffin? “I cannot tell,” says Dr Joyce, who wrote the book. Snahad-a-dheel a. Curra-peebara e: pipers came unasked to the houses of the well-to-do, played, and were well treated. Kimmel-a-vauleen h: he does not say why, but it is also a jig. Launa-vaula d. Cushlamochree b: say it to somebody tonight.'], 10, 420, 178, 43, A),
];
