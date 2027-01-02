import { fol, head, deck, set, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
// Sources: B. P. Grenfell and A. S. Hunt, The Oxyrhynchus Papyri, part I (London, 1898), no. 119, pp. 185-186, read on archive.org: the wording is theirs, whole; the three dots and the question mark are theirs too. Second or third century AD.
// How we know: number in red, then the works; the sums of lines are checked on the proof.
// Not said: what happened next (nobody knows). The three other teasers must be printed in Issue 002: British Museum EA 5634; the ships of 1967; the dinner: the same book, no. 110, p. 177, read: “Chaeremon requests your company at dinner at the table of the lord Sarapis in the Serapaeum to-morrow, the 15th, at 9 o’clock”, second century. A widower’s letter to his dead wife (papyrus Leiden I 371) was dropped: no translation of it could be read at source.
const D = 14, HK = [
  [['2', 'Nakajima Tsukasa, 1924, in the Kanagawa police history, 1926; the Kanagawa Shimbun, 2022; the Cabinet Office report.', 3],
   ['3', 'Shoku Nihon kōki, 869; Kenkō, translated by W. N. Porter, 1914; Ōta Nanpo; Natsume Sōseki, 1911; Terada Torahiko, 1922.', 3],
   ['4', 'Musashi abumi, 1661; the Cabinet Office report on the fire of 1657.', 2],
   ['6', 'The papers of the temple Tōkeiji, in Hozumi Shigetō, 1942; Takagi Tadashi, 1992, through Waraku; Meiji University’s museum.', 3]],
  [['7', 'Arizono Masayo, 2007; leprosyhistory.org; the National Hansen’s Disease Museum; Waraku; nippon.com.', 3],
   ['8', 'Inoue Enryō, Obake no shōtai, 1914; Hiroshige’s board, 1855.', 2],
   ['10', 'Kōda Shigetomo, 1910; Mori Ōgai, 1914.', 1],
   ['11', 'Doi Toshitsura, Sekka zusetsu, 1832; Nakaya Ukichirō, 1939.', 2],
   ['12', 'The Ise wonders of 1771; Nishina Kunio, 2013; the Ise guidebook of 1797.', 2]],
  [['13', 'Kinoshita Naoe, among other essays the one on the old man’s last days, 1933.', 2],
   ['14', 'Masaoka Shiki, 1900 and 1901; the diary of Shishido Tamaki; the National Diet Library’s reference service.', 2],
   ['15', 'Jinkōki, 1600s.', 1],
   ['16', 'Grenfell and Hunt, The Oxyrhynchus Papyri, 1898.', 1],
   ['', 'Old prints, portraits and the Tokyo photograph: National Diet Library. The watchman, and many of the Japanese texts: Aozora Bunko. Maps: Natural Earth. All other drawings are ours.', 4]]];
const list = () => { const o = [], L = 4.93; HK.forEach((col, c) => { let y = 402; for (const [n, t, l] of col) { const x = 10 + c * 106; if (n) o.push(text([n], x, y, 9, L + 2.2, 1, { size: 10.8, leading: 1.295, gap: 0, indent: false, weight: 700, color: RED })); o.push(text([t], x + 8, y, 92, l * L + 2.2, 1, { size: 10.8, leading: 1.295, gap: 0, indent: false, hyphens: false })); y += l * L + 1.3; } }); return o; };
export default [
  fol('Next month: Egypt'),
  head('“I won’t eat, I won’t drink; there now!”', 10, 17, 312, 34, {}),
  deck('A boy to his father. Egypt, about 1,800 years ago.', 10, 45, 312, 8, 19, {}),
  pic('n16-papyrus', 10, 57, 312, 204),
  set(['“Theon to his father Theon, greeting.', 'It was a fine thing of you not to take me with you to the city! If you won’t take me with you to Alexandria I won’t write you a letter or speak to you or say goodbye to you; and if you go to Alexandria I won’t take your hand nor ever greet you again. That is what will happen if you won’t take me. Mother said to Archelaus, ‘It quite upsets him to be left behind (?).’ It was good of you to send me presents … on the 12th, the day you sailed. Send me a lyre, I implore you. If you don’t, [red]I won’t eat, I won’t drink; there now![/]”'], 22, 66, 224, 192, 36, { leading: 1.13, weight: 400 }),
  pic('n16-lyre', 249, 124, 62, 128.04),
  note('From the rubbish heaps of Oxyrhynchus. Translated by the two men who dug it up, B. P. Grenfell and A. S. Hunt, 1898. The question mark is theirs. What his father did, nobody knows.', 10, 277.5 - D, 312, 5, { size: 9.4 }),
  head('Egypt', 10, 286 - D, 132, 62, {}),
  set('Issue 2', 10, 350 - D, 132, 12, 27, { color: RED }),
  text(['Sixteen big pages of true stories, with a map to pin up. After Egypt come Ireland, Mexico, Iceland, Italy, Peru, India, Kenya, China, Australia and Ethiopia. Every issue is made to be kept. Ask for the next one where you found this one.'], 10, 364 - D, 132, 32, 1, { size: 14, leading: 1.31 }),
  note('ALSO NEXT MONTH', 154, 288 - D, 100, 6, { color: RED, size: 10 }),
  set('You are invited to dinner tomorrow. The table belongs to a god.', 154, 295 - D, 168, 32, 27, { leading: 1.08 }),
  set('The war lasted six days. It left fourteen ships in a lake for eight years.', 154, 328 - D, 168, 32, 27, { leading: 1.08, color: RED }),
  set('“Brewing beer”: a scribe’s list of why the men stayed at home.', 154, 361 - D, 168, 32, 27, { leading: 1.08 }),
  rule(10, 385.5, 312),
  set('How we know', 10, 387.5, 70, 12, 24),
  text(['Every story here comes from a record that you can look up. Where a record gives only one side, or only a legend, we say so. Translations are ours, except from Porter, Grenfell and Hunt.'], 116, 388.2, 206, 13, 1, { size: 11.4, leading: 1.28, gap: 0, indent: false, hyphens: false }),
  ...list(),
];
