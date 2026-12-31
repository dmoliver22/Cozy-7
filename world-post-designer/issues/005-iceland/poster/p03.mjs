import { fol, flood, set, text, note, pic, rule, INK, RED, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources (research_notes/new-look):
// Fiske: B section 2 (his letter of July 1852, Memorials of Willard Fiske II, 1920, p. 110; the history sign on Grímsey, panel 8, akureyri.is; Cornell, "Fiske and Iceland"). "It is said" stays with Grimsby. Not: boys called Willard (the sign says Daníel); a set in every home still.
// Hatter: G story 3 (Bishop Jón Helgason, Þegar Reykjavík var fjórtán vetra, 1916, pp. 90-91). Our English keeps the rhyme.
// Telephone: B section 5 (Prime Minister's Office, stjornarradid.is). Not "against progress"; the minister's reasons are given.
// Aliens: B section 6 (Helgi Hrafn Guðmundsson, Grapevine, 3 April 2014).
// Bishop: D (Finnur Jónsson, Historia ecclesiastica III, 1775, pp. 624, 633, 643-646; Espólín 1828, pp. 29-30; Guðrún Kvaran, Vísindavefurinn 74530). Neither "she lied" nor "she told the truth".
// Twelve years: B section 4 (Hallgrímur Sveinsson, Vísindavefurinn 3569). Not that she died of grief.
const T = { size: 14, leading: 1.33 }, H = { leading: 1.05 };
const V = { size: 28, leading: 1.16 };
const COL = (i) => 10 + i * 80;
const Y = 276;
export default [
  fol('Six short ones, all true'),
  set(['He sent a chess set to every', 'home on an island where', 'he never set foot.'], 10, 18, 212, 62, 52.5, { leading: 1.02 }),
  text(['Copenhagen, July 1852. Willard Fiske is twenty, an American who has taught himself Icelandic, and he has come to take the ship to Iceland. It had left four days before he came. “My best wishes I send thee, wonderful island,” he writes.',
    'He got there in 1879, twenty-seven years late. Off the north coast he saw a small island on the Arctic Circle, Grímsey. He did not land. The people worked hard, he heard, and played good chess.',
    'He never forgot them. He sent them a library, new books every year, and a chess set for each home. One marble board is still there. Its chessmen never came. They went by mistake, it is said, to Grimsby, in England.',
    'When he died, in 1904, he left Grímsey money, and with it the island built its first school. Boys were christened after him. And every 11 November, his birthday, the island holds a feast for a man who saw it once, from a ship.'], 10, 80, 208, 73, 2, { ...T, size: 13.8 }),
  pic('n03-fiske', 226, 18, 96, 121),
  note(['Willard Fiske, from his own book, Chess in Iceland, 1905.'], 226, 140.5, 96, 5, { size: 9.2 }),
  flood(10, 156.5, 312, 111, CREAM),
  set(['Accused of a rude rhyme, he changed four words.'], 18, 159.5, 302, 18, 40),
  note(['The rhyme'], 18, 178, 140, 6, { size: 11 }), note(['The one he recited at the hearing'], 171, 178, 140, 6, { size: 11 }),
  set(['The hatter has peat enough and more.', '[red]Rich[/], he gives [red]nothing[/] to the poor.', '[red]Bad[/] is what all the people say,', 'and [red]no[/] fair girl will name the day.'], 18, 184, 150, 46, 25.5, { leading: 1.16 }),
  set(['The hatter has peat enough and more.', '[red]Poor[/], he gives [red]always[/] to the poor.', '[red]Good[/] is what all the people say,', 'and [red]some[/] fair girl will name the day.'], 171, 184, 150, 46, 25.5, { leading: 1.16 }),
  text(['Pétur Ólafsson of Reykjavík made hats and verses, and in the middle of the 1800s one of the verses was about a hatter. He was summoned. At the hearing he looked puzzled, and said that the verse went like this.',
    'It had the same hatter in it, and the same peat. Four words had changed their minds. The case was dropped. In his old age Pétur built wooden chests, and painted them in all the colours of the rainbow.'], 18, 230, 296, 29, 2, { ...T, gutter: 10 }),
  note(['The first in his words: Hattamakarinn hefur hundruð sjö af mó. Engum aumum gefur, er hann ríkur þó. Orð fær slæmt af öllum lýð. Engin vill því eiga hann yngisstúlkan fríð.'], 18, 259.5, 296, 6, { size: 9.2 }),
  // four columns
  set(['Why did the', 'farmers fight', 'the telephone?', 'They wanted', 'something newer.'], COL(0), Y, 76, 50, 26, H),
  text(['In the summer of 1905, in the middle of the hay, more than two hundred farmers put down their scythes and rode to Reykjavík. The minister had ordered a telegraph cable from a Danish company, and a line across the country. They said no. The minister trusted the cable: it was tried, and Denmark would pay most of it. Police kept them out of parliament. The line was built, and news that had taken weeks took hours.',
    'For generations they were the fools who ran from the scythe to fight the future. In fact they wanted the other offer: Marconi’s new wireless.'], COL(0), Y + 50, 72, 129, 1, { ...T, size: 13.7 }),
  flood(COL(1) - 1, Y - 1, 74, 180, RED),
  set(['21.07'], COL(1) + 1, Y + 2, 74, 34, 82, { color: WHITE, leading: 1 }),
  set(['The aliens were', 'due. 500 people', 'came to meet them.'], COL(1) + 4, Y + 35, 68, 32, 23.6, { ...H, color: WHITE }),
  text(['They were due at Snæfellsjökull, a glacier on top of a volcano, on Friday 5 November 1993, at seven minutes past nine in the evening. Telepaths all over the world, it was said, had been told. The hotel nearby welcomed “earthlings and aliens”.',
    'It was a cold night. Seven minutes past came. Then it was eight minutes past. So they had a party, and let off fireworks as a sign of friendship. Some of the faithful thought afterwards that the rockets had scared the visitors away.'], COL(1) + 4, Y + 67, 65, 110, 1, { ...T, size: 13.2, color: WHITE }),
  set(['The bishop made', 'his daughter swear', 'that no man had', 'touched her.'], COL(2), Y, 76, 41, 26, H),
  text(['Skálholt, about 1661. Somebody had warned the bishop, Brynjólfur Sveinsson, about his daughter Ragnheiður, nineteen, and the handsome young man who taught her. He made her swear that no man had touched her. About nine months later she had a son.',
    'Had she lied? The months do not say. Ten years before, the bishop himself had warned judges that they prove little.',
    'He heard the news in silence. Then he said, in Latin, in the words of a king of Egypt, that the troubles of his house were too great for tears. Icelanders say it still. She was dead at twenty-one. He made the boy his heir, and buried him at eleven.'], COL(2), Y + 41, 72, 138, 1, { ...T, size: 13.7 }),
  set(['She was engaged to', 'him for twelve years.', 'She outlived him', 'by nine days.'], COL(3), Y, 72, 41, 23.9, { leading: 1.1 }),
  text(['When Jón Sigurðsson was studying in Copenhagen, a boy asked the University of Iceland’s website, did he never come home to see Ingibjörg?',
    'No. They were cousins, and engaged, when he sailed in 1833. He did not come back until 1845. That September they were married. She was 41, and he was 34.',
    'He never took his degree. He led Iceland’s fight for self-government, without a gun, and his birthday is the national day. They had no children, and brought up his sister’s boy.',
    'He died on 7 December 1879. She died nine days later. They lie together in the old churchyard in Reykjavík.'], COL(3), Y + 41, 72, 138, 1, { ...T, size: 13.7 }),
];
