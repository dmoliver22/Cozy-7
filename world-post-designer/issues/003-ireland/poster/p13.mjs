import { fol, flood, head, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: the sheet itself, "The Bon Ton Skillig List" (spelt so; Harvard, Houghton Library, EB8.A100.830b; our reading of the library's image, old spelling kept); Clodagh Tait, RTE Brainstorm, 16 February 2026. Notes: research_notes/new-look/C, section 3.
// Not to say: that the names are invented; that couples really sailed out and were married; a date for this sheet (undated; Harvard's shelf mark suggests about 1830). Numbers of lists and sheets (Coleman 1895) only seen through a search: left out.
const T = { size: 15.8, leading: 1.38, gap: 0 };
const V = { size: 13, leading: 1.31, gap: 0, indent: false, hyphens: false };
const VERSES = [
  [330, 'Miss Cox next appears with her only beau,', 'Whose shanks will scarce hold up his body to go,', 'However he’ll brace up his nerves for the trial …'],
  [353, 'Miss Margaret Cashman feels very mournful,', 'For the loss of her dandy tailor Turnbull,', 'She’ll take a beau though she don’t love the man,', 'And strut along with poor Dan Donovan.'],
  [382, 'Quick coming after, fresh for any lark,', 'Is Safford Johnson trying to be a spark,', 'With his big nose and ugly chin he tries', 'To appear a dandy in the ladies eyes …'],
  [411, 'Poet Meagher he finds himself left on the shelf,', 'As he has no one to go with he’ll go by himself.'],
  [428, 'Now that my task is o’er as I intended', 'I hope no lad or lass has been offended …', 'Old maidens, bachelors, beaus and nymphs divine,', 'As I found out all your names I pray you find out mine.'],
];
export default [
  fol('Names, streets and noses, all in rhyme.'),
  head(['Still single by spring? Cork', 'printed your name, and', 'whom you ought to marry.'], 10, 208, 294, 93, { leading: 1.04 }),
  pic('n13-hut', 222, 88.5, 100, 106.4),
  pic('n13-piano', 10, 17, 312, 184),
  note(['Tall Mr Hart and Miss Power are drawn by us. The stone hut is real: a monk’s cell on Skellig Michael, photographed in about 1900, with a priest at the door.'], 10, 202.4, 312, 5, { size: 9.8, leading: 1.2 }),
  set(['“The next that appears is tall Kangaroo Hart,', 'Who says from Miss Power he ne’er will depart,', 'He intends on his back the piano to bring,', 'While with him on the road she’ll merrily sing.”'], 176, 21, 146, 34, 19.5, { leading: 1.12 }),
  text(['Shrove Tuesday in Cork, in the south of Ireland, nearly two hundred years ago. Tomorrow is Lent, and for forty days no priest will marry anybody. A man comes down the street selling a printed sheet. Your name is on it. So is the name of the person you are going away with. Nobody has asked you.',
    'There was one place left to go, people said. The Skelligs are two rocks in the Atlantic, off the south-west coast. The joke was that the calendar out there ran late. Lent had not begun yet, so a slow couple could still sail out and be married.',
    'So the poets of Cork made up the passenger list. They took people who should have been married by now, and sent them off in pairs, with their streets, their trades and their noses.',
    'It was not all fun. Single people could be driven through the streets and into ponds. Tar was put on their houses. Some of them hit back, and attacked the people who sold the sheets. By the 1880s the authorities were trying to stop it.',
    'We know of no couple who really sailed. And nobody seems to have written down whether tall Mr Hart ever lifted the piano.'], 10, 307, 173, 157, 2, T),
  flood(190, 306, 132, 159, CREAM),
  pic('n13-title', 197, 313, 118, 10.2),
  note(['Old spelling kept.'], 197, 456.5, 118, 6, { size: 9.4 }),
  ...VERSES.flatMap(([y, ...l]) => [text(l, 197, y, 122, l.length * 6.1 + 1, 1, V)]),
];
