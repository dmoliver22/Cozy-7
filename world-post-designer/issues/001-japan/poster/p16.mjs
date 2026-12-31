import { fol, head, deck, set, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
// Sources: B. P. Grenfell and A. S. Hunt, The Oxyrhynchus Papyri, part I (London, 1898), no. 119, pp. 185-186, read on archive.org: the wording is theirs, whole; the three dots and the question mark are theirs too. Second or third century AD.
// Not said: what happened next (nobody knows). The three other teasers must be printed in Issue 002: British Museum EA 5634; the ships of 1967; papyrus Leiden I 371.
export default [
  fol('Next month: Egypt'),
  head('“I won’t eat, I won’t drink; there now!”', 10, 17, 312, 34, {}),
  deck('A boy to his father. Egypt, about 1,800 years ago.', 10, 45, 312, 8, 19, {}),
  pic('n16-papyrus', 10, 57, 312, 218),
  set(['“Theon to his father Theon, greeting.', 'It was a fine thing of you not to take me with you to the city! If you won’t take me with you to Alexandria I won’t write you a letter or speak to you or say goodbye to you; and if you go to Alexandria I won’t take your hand nor ever greet you again. That is what will happen if you won’t take me. Mother said to Archelaus, ‘It quite upsets him to be left behind (?).’ It was good of you to send me presents … on the 12th, the day you sailed. Send me a lyre, I implore you. If you don’t, [red]I won’t eat, I won’t drink; there now![/]”'], 22, 67, 224, 204, 36, { leading: 1.13, weight: 400 }),
  pic('n16-lyre', 249, 134, 62, 128.04),
  note('From the rubbish heaps of Oxyrhynchus. Translated by the two men who dug it up, B. P. Grenfell and A. S. Hunt, 1898. The question mark is theirs. What his father did, nobody knows.', 10, 277.5, 312, 5, { size: 9.4 }),
  head('Egypt', 10, 286, 132, 62, {}),
  set('Issue 2', 10, 350, 132, 12, 27, { color: RED }),
  text(['Sixteen big pages of true stories, with a map to pin up. After Egypt come Ireland, Mexico, Iceland, Italy, Peru, India, Kenya and China. Every issue is made to be kept. Ask for the next one where you found this one.'], 10, 364, 132, 32, 1, { size: 14, leading: 1.31 }),
  note('ALSO NEXT MONTH', 154, 288, 100, 6, { color: RED, size: 10 }),
  set('He wrote to his wife and asked her to leave him alone. She was dead.', 154, 295, 168, 32, 27, { leading: 1.08 }),
  set('Fourteen ships went into a canal in June. They came out eight years later.', 154, 328, 168, 32, 27, { leading: 1.08, color: RED }),
  set('The foreman wrote down why each man had stayed at home. One was brewing beer.', 154, 361, 168, 32, 27, { leading: 1.08 }),
  rule(10, 399, 312),
  set('How we know', 10, 401, 100, 12, 24),
  text(['Every story here comes from a record that you can look up. Where a record gives only one side, or only a legend, we say so. Translations are ours, except from Porter, Grenfell and Hunt.',
    'Page 2: Nakajima Tsukasa, 1924, in the Kanagawa police history, 1926; the Kanagawa Shimbun, 2022. 3: Shoku Nihon kōki, 869; Kenkō, translated by W. N. Porter, 1914; Ōta Nanpo; Natsume Sōseki, 1911; Terada Torahiko, 1922. 4: Musashi abumi, 1661. 6: the papers of the temple Tōkeiji, printed by Hozumi Shigetō, 1942. 7: Arizono Masayo, 2007; leprosyhistory.org. 8: Inoue Enryō, Obake no shōtai, 1914; Hiroshige’s board, 1855. 10: Kōda Shigetomo, 1910; Mori Ōgai, 1914. 11: Doi Toshitsura, Sekka zusetsu, 1832; Nakaya Ukichirō, 1939. 12: the Ise wonders of 1771; Nishina Kunio, 2013; the Ise guidebook of 1797. 13: Kinoshita Naoe. 14: Masaoka Shiki, 1900 and 1901; the diary of Shishido Tamaki. 15: Jinkōki, 1600s. 16: Grenfell and Hunt, The Oxyrhynchus Papyri, 1898.',
    'Old prints and portraits: National Diet Library, Tokyo. Many of the Japanese texts: Aozora Bunko. Maps: Natural Earth. All other drawings are ours.'], 10, 412, 312, 53, 4, { size: 11.4, leading: 1.3, gutter: 6 }),
];
