// Sources: research_notes/next-australia.md: The West Australian, 21, 22, 23 and 25 March 1907; the Sunday Times, Perth, 24 and 31 March 1907; read on Trove. The teasers must match what Issue 011 prints.
// Not said: "350 miles from the sea", "desert", that Hughes came by the train, that he was taken for the devil, how it ended. The drawing is an artist's idea of it, and the caption says so.
import { fol, flood, head, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
const small = { size: 13.2, leading: 1.31 };
export default [
  fol('Next month: Australia'),
  flood(10, 18, 312, 337, INK),
  head(['He knocked nine times.', 'Ten knocks came back.'], 18, 19, 296, 74, { color: CREAM, leading: 1.02 }),
  pic('n16-diver', 142, 85, 180, 270),
  pic('n16-knocks', 18, 98, 116, 22),
  set('On 19 March 1907, two days after the joke on page 11, a cloudburst drowned a gold mine in Western Australia. Every man got out but one: Modesto Varischetti, a widower with five children. A fellow Italian went to level nine and knocked nine times. Ten knocks came back.', 18, 128, 112, 70, 22.5, { color: CREAM, weight: 400, leading: 1.1 }),
  set('So a special train raced 350 miles inland with two diving suits. A thousand feet down, in the dark, a miner called Frank Hughes waded on until he felt the hose of the lost man’s drill. He shook it three times. Nothing.', 18, 202, 112, 62, 22.5, { color: CREAM, weight: 400, leading: 1.1 }),
  set('He shook it again.', 18, 265, 112, 14, 34, { color: CREAM }),
  pic('n16-men', 18, 284, 72, 53.06),
  note('Frank Hughes, with the round plate on his chest. Photograph: F. Martyn, Coolgardie, 1907. The diver is after a drawing by Claude Marquet, who had not been there. Punch, Melbourne, 4 April 1907.', 18, 339, 118, 13, { color: CREAM, align: 'left' }),
  note('ALSO NEXT MONTH', 10, 360, 84, 6, { color: RED, size: 10 }),
  set('Escape from this cell, he was told, and you will be forgiven.', 10, 367, 84, 30, 25, { leading: 1.08 }),
  set('The Devil sank through the stage. The singer never sang again.', 10, 400, 84, 30, 25, { color: RED, leading: 1.08 }),
  set('When the rope broke at his hanging, they fetched another rope.', 10, 433, 84, 30, 25, { leading: 1.08 }),
  head('Australia', 104, 358, 102, 36, {}),
  set('Issue 11. November 2027.', 104, 394, 102, 10, 23, { color: RED }),
  text(['Sixteen big pages of true stories, sent to you flat, with a map to pin up. Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India, Kenya and China are out. Ethiopia comes after Australia.',
    'Every issue is made to be kept. Ask for the next one where you found this one.'], 104, 406, 102, 58, 1, { size: 14, leading: 1.31 }),
  set('How we know', 216, 360, 106, 12, 25),
  text(['Our stories come from the record, wherever it survives. We print legend as legend. Translations are ours, or from the books named here. Peking and Beijing are one city. The map has today’s name.',
    'Pages 2 and 4: The Peking Gazette, translated by the North-China Herald. 3: The Washing Away of Wrongs (B. McKnight; H. A. Giles); M. A. Stein, Ancient Khotan; the Zuo Commentary (J. Legge); Guangming Daily; The Paper. 5: Li Renyuan, Academia Sinica. 6: Li Songshou, Wenhui Daily, 2018. 7: Yangtse Evening Post and Hohhot Daily, 2024 and 2025. 10: Li Yulin’s own account, in several papers. 11: Lionel Giles, 1917; China News Service, 2011. 12: Nicholas Sims-Williams, the Sogdian Ancient Letters. 13: Jiang Aihua, The Paper, 2024. 14: Tsinghua University; Buwei Yang Chao, 1945. 15: Master Sun’s Arithmetic; I. T. Headland, 1900.'], 216, 373, 106, 91, 2, { size: 11, leading: 1.29, gutter: 5 }),
];
