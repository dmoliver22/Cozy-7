import { fol, flood, head, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Notes: P part 1 (Moondyne Joe, Federici, Samuels: each read in full in the paper of the time), G stories 1 and 2 with R (rain guns; Billy Blue: Pybus 2008 and her records), F story 2 (Matters: Hansard, 28 October 1908, and the League's own book, 1913).
// Not to say. Joe: that he broke out of the cell itself; "the Governor promised"; the promise kept in 1871 (one book, unread). Federici: the curtain call; his age. Samuels: innocent; Parramatta; the year he drowned. Blue: proved to have been there; "laughed at". Guns: which two burst; "nobody was ever hurt". Matters: first woman to speak in Parliament; leaflets on the King.
const o = { size: 13.2, leading: 1.35, gap: .3, indent: false, hyphens: false };
const L = 18, M = 112, R = 228, W = 86;
const act = (x, y, w, h, lines, where, t, th, c = INK, size = 13.2, lead = 1.07) => [head(lines, x, y, w, h, { color: c, leading: lead }), note(where, x, y + h, w, 6.5, { size: 11, weight: 700, align: 'center' }), text(t, x, y + h + 7.5, w, th, 1, { ...o, size })];
export default [
  fol('Six acts. Every word is true'),
  flood(10, 18, 312, 447, CREAM),
  head('Nobody will believe you', L, 18.6, 296, 32, { color: RED }),
  rule(L, 53.8, 296, { thickness: 1.1 }), rule(L, 55.8, 296),
  ...act(L, 58.5, W, 39.8, ['The warder took his', 'prisoner’s arm. It was', 'umbrella wire.'], 'Fremantle prison, 1867',
    'Moondyne Joe had escaped so often that the prison built him a cell of his own. If he got out again, he is said to have been told, he would be forgiven. The doctor said that he needed air, so he was sent to break stones in the yard. The heap grew until the warder could see only his top half. One afternoon the warder took that top half by the arm, and was “nearly sick with fright”. It was a hammer, some wire, a cap and a jacket. Joe had gone through the wall behind the heap.', 77),
  pic('k03-dummy', L, 183, W, 52),
  rule(L, 239, W),
  ...act(L, 242, W, 38.5, ['He sang the Devil,', 'sank through the stage', 'and never came back'], 'Melbourne, 3 March 1888',
    'It was the first night of Faust. Frederick Federici sang the Devil, in red. At the end a trapdoor took him down, and he fell on to the shoulders of the man who worked the steam. His heart had stopped. The audience went home and did not know. At the grave the clergyman fainted, and an actor finished the funeral.', 61, RED, 13.4, 1.16),
  pic('k03-blue', M, 58, 108, 138),
  ...act(M, 198, 108, 32.5, ['A sugar thief told all', 'Sydney to salute him'], 'Sydney, until 1834',
    ['In London Billy Blue, a Black man who unloaded ships, was caught four times in one day with sugar under his smock. It cost him seven years and a voyage to Australia. There he ran a ferry, and told the governor that he would like some land. He got 80 acres. “We were just like two children playing,” he said.', 'When he was old he called himself the Commodore, and walked the town in a top hat. Men were to salute him, and women were to curtsy. He swore if they did not.', 'He also said that he had been a spy or guide for the British in the American war, at Little York. Historians called it lying. But Little York was an old name for Yorktown, where the British lost. Hardly anybody outside Virginia knew that.'], 112, INK, 13.9),
  ...act(R, 58.5, W, 42.2, ['Three ropes were', 'not enough to hang', 'Joseph Samuels'], 'Sydney, 26 September 1803',
    'He was to hang for robbery. The first rope broke, and he fell on his face. The second unwound until his feet touched the ground. The third snapped close to his neck. An officer rode to the governor and came back with a reprieve. Later that day they tested one of the ropes. It held 178 kilograms. Samuels remembered nothing. He went on stealing, and was lost off the coast, trying to escape.', 66, RED),
  rule(R, 173.6, W),
  ...act(R, 175.4, W, 42, ['To remove her, they', 'had to remove a piece', 'of Parliament'], 'London, 28 October 1908',
    'Women could watch Parliament only from behind an iron screen. Muriel Matters, of Adelaide, chained herself to it, with a friend, and began a speech. In the end the officials took the screen down, “with the lady still attached to it”. She got a month in prison. In 1909 she flew over London in an airship with VOTES FOR WOMEN on its side.', 62, INK, 13.8),
  pic('k03-matters', R, 289, W, 54),
  note('Muriel Matters in prison dress', R, 344, W, 7, { size: 11, weight: 700, align: 'center' }),
  rule(L, 353, 296), rule(L, 355, 296, { thickness: 1.1 }),
  pic('k03-guns', L, 359, 143, 102),
  ...act(168, 358, 146, 32.3, ['A town aimed six guns at a', 'cloud. Two of them exploded.'], 'Charleville, Queensland, 26 September 1902',
    'In Austria, farmers fired guns at the clouds to stop hail. Queensland had been dry for years, and its weather man, Clement Wragge, thought that guns might bring rain. Charleville paid for six, five metres tall. One had the Premier’s name on it, and one had Wragge’s. At noon each fired ten shots, and a small shower fell. At half past four they tried again. No rain, and two of the guns exploded.', 52, INK, 15),
  note('Pictures: National Library of Australia (Billy Blue, by Charles Rodius, 1834); State Library Victoria (Muriel Matters); State Library of Queensland (the guns, in Brisbane). The dummy is our drawing.', 168, 455, 146, 9, { size: 8.6 }),
];
