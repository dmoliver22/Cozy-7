import { fol, flood, set, head, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Sources (research_notes/new-look/A, B, C, E; front-jewels-newgrange.md; letter-odonovan-bmh-famine.md):
// Skinnider: her book Doing My Bit for Ireland, 1917, pp. 9-10, 20-23, 137-148; Irish Times, January 2014, from her pension file; Military Archives, Guide to the Military Service Pensions Collection, p. 58 (paid 1938). Elephant: A. M[ullen], An Anatomical Account of the Elephant, 1682, title page and pp. 4-6, read on the page.
// Jewels: Hansard, 1 April 1908 and 12 December 1912 (vol. 45, cols 747-8). Devlin: Madden, Robert Emmet, 1847, pp. 179-182, read on the page; Madden's letter in The Nation, 27 September 1851 (in Concannon, 1919). Wynne: letter of 24 December 1846 in O'Rourke, ch. VIII. Frawley: Petula Martyn, RTE, 10 November 2024.
// Not to say: Skinnider the only woman hurt, or the only one refused; that anybody stole the jewels by name; Anne Devlin "maid" or "sweetheart", or a date for her arrest; what Wynne was accused of later (never proved); Frawley "first in the world".
const T = { size: 13.4, leading: 1.31, gap: .45, indent: false };
export default [
  fol('Six short ones, all true.'),
  pic('n03-skinnider', 10, 18, 108, 160),
  note(['Margaret Skinnider in boy’s clothes, from her book of 1917. She went round Dublin as a boy with a troop of boy scouts, and they took her for one of them.'], 10, 180, 108, 14, { size: 9.6, leading: 1.32 }),
  head(['Shot three times as a', 'rebel, she asked for', 'a pension. Soldiers,', 'she was told, are men.'], 126, 19, 196, 111, { leading: 1.05 }),
  text(['Margaret Skinnider was a maths teacher from Scotland. At Christmas 1915 she took the boat to Dublin with bomb detonators in her hat, and slept on it all night.', 'At Easter 1916 Irish rebels held the middle of Dublin against the British for six days. She carried messages in a grey dress and shot from a roof in green breeches. She was hit three times as she ran to burn down a building.',
    'In 1925 she asked the new Irish state for a wound pension. The law, came the answer, was “only applicable to soldiers as generally understood in the masculine sense”. The law was changed in 1934. She was paid in 1938.'], 126, 134, 196, 60, 2, { ...T, size: 14.4 }),
  flood(10, 198, 312, 94, RED),
  pic('n03-elephant', 16, 204, 53.8, 82),
  set(['Few could pay to see', 'the elephant. When it burned,', 'everybody wanted a piece.'], 78, 202, 240, 62, 53, { color: WHITE, leading: 1.06 }),
  text(['At three one morning in 1681 the elephant’s booth in Dublin caught fire, and the elephant died. Tickets had been dear. Now the crowd tried to take bits of it home. That night butchers cut it up. “Thus the Elephant,” wrote the doctor in charge, “was disjointed by Candle-light.”'], 78, 265, 236, 26, 2, { ...T, size: 14.4, color: WHITE, gap: 0 }),
  set(['She went to prison rather than take', '£500 and say where the rebel was.'], 10, 297, 206, 28, 36, { leading: 1.06 }),
  text(['Anne Devlin kept house for Robert Emmet, whose rising of 1803 failed in one night. Soldiers asked where he was, with bayonets. “I have nothing to tell,” she said. They tried a rope. The chief of police tried money.', 'They locked her up for over two years. In the prison yard she met Emmet, and raised a finger to her lips. He passed as if he had never seen her. He was hanged. Forty years later, a washerwoman, she told it herself. She died in a garret, “mostly of want”.'], 10, 328, 204, 47, 2, T),
  set(['Where are the Irish crown', 'jewels? “I only wish I knew,”', 'said the minister.'], 224, 297, 98, 28, 23, { leading: 1.09 }),
  text(['A diamond star and badge vanished from a safe in Dublin Castle in 1907. The king was coming in four days. Five years later Augustine Birrell, the minister for Ireland, was still answering for it in Parliament. Nobody was ever charged, and the jewels are still missing.'], 224, 328, 98, 47, 1, { ...T, gap: 0 }),
  rule(10, 378, 150, { thickness: .8 }), rule(172, 378, 150, { thickness: .8 }),
  set(['The captain could stand', 'anything but this: hungry children', 'eating raw turnips in the snow.'], 10, 381, 150, 34, 28.5, { leading: 1.06 }),
  text(['On Christmas Eve 1846, in the famine, the women and children of one parish in Clare were out in the snow, eating raw turnips. The government paid hungry men a little to build roads. A gunman had wounded their foreman, so the work was stopped, and the pay with it. “I am a match for anything else I may meet with here,” wrote the inspector, Captain Edmond Wynne, “but this I cannot stand.” When, he asked, could the works open again?'], 10, 419, 150, 46, 2, T),
  set(['A pirate radio station', 'read out the names', 'of the dead.'], 172, 381, 150, 34, 28.5, { leading: 1.06 }),
  text(['John “The Man” Frawley talked on a radio station in Limerick that had no licence. In the late 1970s he began to read the death notices out of the newspapers, says RTÉ, the national broadcaster.', 'In Ireland a funeral is often held within three days, so the news has to be quick. Others copied him. When local radio became legal, the dead came too. In 2024 a Limerick station still read out their names three times a day.'], 172, 419, 150, 46, 2, T),
];
