import { fol, flood, head, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Caratnia: Gubretha Caratniad, an Irish law text of the 8th or early 9th century, one complete copy in Rawlinson B 502 (12th century); Thurneysen, Zeitschrift fuer celtische Philologie 15 (1925), 302-370: sections 30, 36, 24, 19, 42, 2, read; English ours. A schoolroom figure, not a real judge; section 39 never here.
// The law cases: Ancient Laws of Ireland III (Book of Aicill) pp. 227-229, 285-287, 291, 353; IV pp. 121-123, 177-179. The long explanations in those volumes are later commentary: hence "old Irish law", no century given for a single case.
const Q = [['A son need not look', 'after his old father.'], ['You need not share what you', 'found with the man behind you.'], ['A bargain between', 'two children is binding.'], ['One man’s word beats', 'the word of two.'], ['I heard only one side,', 'and I gave judgment.'], ['You may give back what', 'you bought, the next day.']];
const THINGS = [['hive', 'A bee has blinded a man in one eye. Nobody knows which hive it came from. Who pays?'], ['chip', 'A chip flies off the carpenter’s axe and hits you. Does he owe you anything?'], ['nail', 'You have cut off a harp player’s fingernail. What must you give him?'],
  ['brooch', 'Your brooch pricks somebody in a crowd. Is it your fault?'], ['balls', 'A juggler’s ball lands on your head. Does he pay?'], ['pile', 'Your dog leaves this on your neighbour’s grass. What do you owe?']];
const X = [10, 117, 224], A = { size: 11.2, leading: 1.36, rotate: 180 };
export default [
  fol('Get a pencil. You are the judge today.'),
  flood(10, 18, 312, 267, RED),
  head(['Fifty-one times the king called', 'this judge wrong. Fifty-one times', '=the judge was right.'], 18, 23, 296, 76, { color: WHITE, leading: 1.04 }),
  text(['Caratnia was the judge of King Conn, says an Irish law book of more than eleven hundred years ago. His own people had cut him and left him, and the king took him in.',
    'His judgments always sounded wrong. “You judged falsely,” said the king. “It was right for me,” said Caratnia, “for …”, and he gave one fact that changed everything. The book has fifty-one of them. Here are six. Find a fact that makes each one right.'], 18, 104, 296, 30, 2, { size: 14.6, leading: 1.33, gap: 0, color: WHITE }),
  ...Q.flatMap((q, i) => { const x = i % 2 ? 169 : 18, y = 136 + Math.floor(i / 2) * 49; return [flood(x, y, 145, 45, CREAM), set(String(i + 1), x + 5, y + 3, 14, 20, 40, { color: RED }), set(q, x + 19, y + 4, 123, 23, 24.5, { leading: 1.07 }),
    note('“It was right for me, for', x + 19, y + 32.5, 50, 6, { size: 10.4 }), rule(x + 62, y + 38.5, 76, { thickness: .35 })]; }),
  head(['Now you judge. These are cases from old Irish law.'], 10, 289, 312, 20, {}),
  ...THINGS.flatMap(([n, t], i) => { const x = X[i % 3], y = 311 + Math.floor(i / 3) * 52; return [pic('n15-' + n, x, y, 46, 46), text([t], x + 51, y + 1, 47, 48, 1, { size: 14.2, leading: 1.32, gap: 0, indent: false, hyphens: false })]; }),
  rule(10, 416, 312),
  note(['THE KING’S JUDGE. 1 The father had put his son into bondage. He was not free to help. 2 Those who see a find together share it. The man behind was blind. 3 They had swapped, openly, and nobody was cheated. 4 He was an honest witness, and he had caught the two of them doing wrong. 5 The other man could not be found. Caratnia spoke for him himself. 6 It was silver, and it hid its flaws.'], 200, 420, 122, 44, A),
  note(['YOU JUDGE. The hive: draw lots among all the hives. The one the lot falls on pays. The chip: no, if you are awake, grown up and can see. Yes, if he aimed it. A famous builder’s daughter could hit anyone she chose. The fingernail: a fine, and “a wing-nail” in its place. The brooch: not if you wore it in the right place and it did not stick out. The juggler: yes, and more if you stood outside his ring. The dog: dig it out, stamp in clean clay, and pay “its size of butter and its size of dough and its size of curds”.'], 10, 420, 182, 44, A),
];
