// Sources: research_notes/next-australia.md: The West Australian, 21, 22, 23 and 25 March 1907; the Sunday Times, Perth, 24 and 31 March 1907; read on Trove. The teasers must match what Issue 011 prints.
// Not said: "350 miles from the sea", "desert", that Hughes came by the train, that he was taken for the devil, how it ended. The drawing is an artist's idea of it, and the caption says so.
import { fol, flood, head, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
const small = { size: 13.2, leading: 1.31 };
export default [
  fol('Next month: Australia'),
  flood(10, 18, 312, 337, INK),
  head(['Nine knocks went down the mine.', 'Ten knocks came back.'], 18, 19, 296, 74, { color: CREAM, leading: 1.02 }),
  pic('n16-diver', 138, 79, 184, 276),
  pic('n16-knocks', 18, 98, 116, 22),
  set('In March 1907 a cloudburst drowned a gold mine in Western Australia. Every man got out but one: Modesto Varischetti, a widower with five children. A fellow Italian went down as far as level nine, and knocked nine times on the rock. Ten knocks came back.', 18, 128, 112, 70, 22.5, { color: CREAM, weight: 400, leading: 1.1 }),
  set('So a special train raced 350 miles inland with two diving suits. A thousand feet down, in the dark, a miner called Frank Hughes waded on until he felt the hose of the lost man’s drill. He shook it three times. Nothing.', 18, 202, 112, 62, 22.5, { color: CREAM, weight: 400, leading: 1.1 }),
  set('He shook it again.', 18, 267, 112, 14, 34, { color: CREAM }),
  head('Australia', 18, 290, 116, 40, { color: CREAM }),
  set('Issue 11. November 2027.', 18, 330, 116, 12, 25, { color: CREAM }),
  note('After a drawing by Claude Marquet, who had not been there. Punch, Melbourne, 4 April 1907.', 18, 344, 112, 9, { color: CREAM, align: 'left' }),
  set('Get out of this cell, he was told, and you will be forgiven.', 10, 362, 72, 32, 24, { color: RED, leading: 1.1 }),
  set('The Devil sank through the stage. The singer never sang again.', 10, 397, 72, 40, 24, { leading: 1.1 }),
  set('The rope broke at his hanging. They fetched another.', 10, 442, 72, 23, 24, { color: RED, leading: 1.1 }),
  set('A country a month.', 90, 362, 72, 12, 23), set('Tell us a story.', 170, 362, 72, 12, 23), set('How we know.', 250, 362, 72, 12, 23),
  text(['Sixteen big pages of true stories, sent to you flat, with a map to pin up. Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India, Kenya and China are out. Australia is next, and then Ethiopia.', 'Every issue is made to be kept. Ask for the next one where you found this one. To have a year of it sent to somebody who has read everything, write to us.'], 90, 375, 72, 90, 1, small),
  text(['Do you know a true story that nobody has printed? Have you found a mistake in one of ours? Write to us. We read every letter.'], 170, 375, 72, 30, 1, small),
  pic('n16-men', 170, 402, 72, 53.06), note('Frank Hughes, with the round plate on his chest. Photograph: F. Martyn, Coolgardie, 1907.', 170, 456.2, 72, 8.8, { align: 'left' }),
  text(['Our stories come from the record, wherever it survives. Where the sources disagree, we say so. We print legend as legend. Translations from the Chinese are ours, unless we name somebody.',
    'Page 2: The Peking Gazette, 1881 to 1883. 3: The Washing Away of Wrongs; the Zuo Commentary; M. A. Stein, Ancient Khotan. 4: The Peking Gazette, 1876 and 1877. 5: Jiang Aihua, The Paper, 2024. 6: Li Songshou, Wenhui Daily, 2018. 7: Yangtse Evening Post, 2024 and 2025. 10: Li Yulin’s own account, in several papers. 11: Lionel Giles, 1917; China News Service, 2011. 12: Nicholas Sims-Williams, the Sogdian Ancient Letters. 13: Li Renyuan, Academia Sinica. 14: Tsinghua University; Buwei Yang Chao, 1945. 15: Master Sun’s Arithmetic; I. T. Headland, 1900.'], 250, 375, 72, 90, 1, { size: 10, leading: 1.28 }),
];
