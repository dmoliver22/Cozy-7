import { fol, flood, set, text, note, pic, rule, INK, RED, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources (research_notes/new-look):
// Fiske: B section 2 (his letter of July 1852, Memorials of Willard Fiske II, 1920, p. 110; the history sign on Grímsey, panel 8, akureyri.is; Cornell, "Fiske and Iceland"). "It is said" stays with Grimsby. Not: boys called Willard (the sign says Daníel); a set in every home still.
// Hatter: G story 3 (Bishop Jón Helgason, Þegar Reykjavík var fjórtán vetra, 1916, pp. 90-91). Our English keeps the rhyme.
// The street: F. W. W. Howell, Vesturgata, about 1900, Cornell University Library, Fiske Icelandic Collection 1923.1.14 (no known copyright restrictions). Howell drowned in the Héraðsvötn in the summer of 1901 (lemurinn.is, Drekkingarhylur, 1900; read). Not: that anybody was told to stand still.
// Aliens: B section 6 (Helgi Hrafn Guðmundsson, Grapevine, 3 April 2014).
// Bishop: D (Finnur Jónsson, Historia ecclesiastica III, 1775, pp. 624, 633, 643-646; Espólín 1828, pp. 29-30; Guðrún Kvaran, Vísindavefurinn 74530). Neither "she lied" nor "she told the truth".
// Twelve years: B section 4 (Hallgrímur Sveinsson, Vísindavefurinn 3569). Not that she died of grief.
const T = { size: 14, leading: 1.33, hyphens: false }, H = { leading: 1.05 };
const Y = 259.5, L = 152;
export default [
  fol('Six short ones, all true'),
  set(['He sent a chess set to every', 'home on an island where', 'he never set foot.'], 10, 18, 212, 62, 52.5, { leading: 1.02 }),
  text(['Copenhagen, July 1852. Willard Fiske is twenty, an American who has taught himself Icelandic, and he has come to take the ship to Iceland. It had left four days before he came. “My best wishes I send thee, wonderful island,” he writes.',
    'He got there in 1879, twenty-seven years late. Off the north coast he saw a small island on the Arctic Circle, Grímsey. He did not land. The people worked hard, he heard, and played good chess.',
    'He never forgot them. He sent them a library, new books every year, and a chess set for each home. One marble board is still there. Its chessmen never came. They went by mistake, it is said, to Grimsby, in England.',
    'When he died, in 1904, he left Grímsey money, and with it the island built its first school. Boys were christened after him. And every 11 November, his birthday, the island holds a feast for a man who saw it once, from a ship.'], 10, 80, 208, 73, 2, { ...T, size: 13.8 }),
  pic('n03-fiske', 226, 18, 96, 121),
  note(['Willard Fiske, from his own book, Chess in Iceland, 1905.'], 226, 140.5, 96, 5, { size: 9.2 }),
  flood(10, 156, 312, 98.5, CREAM),
  set(['Summoned for a rude rhyme, he changed four words and went home.'], 18, 161.5, 304, 15, 30),
  note(['The rhyme'], 18, 176, 140, 6, { size: 11 }), note(['The one he recited at the hearing'], 171, 176, 140, 6, { size: 11 }),
  set(['The hatter has peat enough and more.', '[red]Rich[/], he gives [red]nothing[/] to the poor.', '[red]Bad[/] is what all the people say,', 'and [red]no[/] fair girl will name the day.'], 18, 181, 150, 42, 24.5, { leading: 1.15 }),
  set(['The hatter has peat enough and more.', '[red]Poor[/], he gives [red]always[/] to the poor.', '[red]Good[/] is what all the people say,', 'and [red]some[/] fair girl will name the day.'], 171, 181, 150, 42, 24.5, { leading: 1.15 }),
  text(['Pétur Ólafsson of Reykjavík made hats and verses, and in the middle of the 1800s one of the verses was about a rich hatter. We do not know which. Pétur was summoned. At the hearing he looked puzzled, and said that the verse went like this.',
    'It had the same hatter in it, and the same peat. Four words had changed their minds. The case was dropped. In his old age Pétur built wooden chests, and painted them in all the colours of the rainbow.'], 18, 223, 296, 30, 2, { ...T, size: 13.6, gutter: 10 }),
  // the street and, under it, the glacier
  pic('n03-street', 10, Y, L, L * 1000 / 1490),
  set(['Somebody in this picture', 'would not stand still.'], 14, Y + 3, 146, 22, 26, { ...H }),
  note(['The horse, for one. Vesturgata, Reykjavík, about 1900, with fish on the cart and a chicken alone in the road. The photographer, Frederick Howell, drowned in an Icelandic river in 1901.'], 10, Y + 103.5, L, 10, { size: 9.6 }),
  flood(10, 375.5, L, 86.5, RED),
  set(['9.07 pm'], 14, 379, 76, 26, 62, { color: WHITE, leading: 1 }),
  set(['500 people', 'came to meet', 'the aliens.'], 89, 378.5, 71, 30, 25.5, { ...H, color: WHITE }),
  ...[['They were due at Snæfellsjökull, a glacier on top of a volcano, on Friday 5 November 1993, at seven minutes past nine in the evening. The hotel nearby welcomed “earthlings and aliens”.',
    'It was a cold night. Seven minutes past came.'], ['Then it was eight minutes past. So they had a party, and let off fireworks as a sign of friendship. Some of the faithful thought afterwards that the rockets had scared the visitors away.']].map((t, i) => text(t, 14 + i * 75, 409, 69, 52, 1, { ...T, size: 13.2, leading: 1.3, color: WHITE, hyphens: false })),
  // two families
  set(['The bishop made', 'his daughter swear', 'that no man had', 'touched her.'], 170, Y, 74, 44, 26.6, H),
  text(['Skálholt, about 1661. Somebody had warned the bishop, Brynjólfur Sveinsson, about his daughter Ragnheiður, who was nineteen, and the handsome young man who taught her, Daði Halldórsson. The bishop made her swear. About nine months later she had a son.',
    'Had she lied? Nine months cannot prove it, and the bishop knew: ten years before, he had himself warned judges that they prove little.',
    'He heard the news in silence. Then he said, in Latin, in the words of a king of Egypt, that the troubles of his house were too great for tears, and Icelanders say it still.',
    'She was dead at twenty-one. He made the boy his heir, and buried him at eleven.'], 170, Y + 43, 72, 161, 1, { ...T, size: 14.2 }),
  set(['She waited twelve', 'years to marry him.', 'Now all Iceland gets', 'his birthday off.'], 250, Y, 72, 44, 24, { leading: 1.19 }),
  text(['The day is 17 June, Iceland’s national day. The man is Jón Sigurðsson, who led the fight for self-government, without a gun. “When Jón Sigurðsson was in Copenhagen studying,” a boy once asked the University of Iceland, “did he never come home to meet Ingibjörg?”',
    'No. They were cousins, and engaged, when he sailed in 1833. He did not come back until 1845. That September they were married.',
    'They had no children, and brought up his sister’s boy.',
    'He died on 7 December 1879. She died nine days later. They lie together in the old churchyard in Reykjavík.'], 250, Y + 43, 72, 161, 1, { ...T, size: 14.2 }),
];
