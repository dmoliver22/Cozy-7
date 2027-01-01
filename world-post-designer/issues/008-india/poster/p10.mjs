import { fol, set, text, note, pic, INK, CREAM } from '../../../scripts/poster-kit.mjs';
// The satellite television year, 1 August 1975 to 31 July 1976. B. C. Agrawal, Television Comes to Village, ISRO 1978, pp. 45-52, 71, 77; H. L. Galloway, SITE: Reports, NASA TM-X-74146, 1976, pp. ii, 5-10, 36, 44-45, 52, 75. Notes: research_notes/new-look/B, story 1.
// The picture: NASA iss074e0044675, 25 December 2025 (fishing boats: NASA's caption). The screen, 61 cm across the corners, 4:3 = 49 x 37 cm.
// Not to say: that America took it away (one year was agreed from the start); India's first television; that Galloway saw the end; the number of boats; anything against the boats.
export default [
  fol('From space to the village square, 1975 to 1976'),
  pic('n10-night', 10, 18, 312, 447),
  set(['Television came from', 'space to 2,330 villages,', 'and then it went away.'], 18, 23, 300, 108, 90, { color: CREAM, leading: 1.04 }),
  note('India’s west coast at night, seen from the International Space Station in 2025. The green points are fishing boats, with their lamps on.', 18, 178, 84, 30, { size: 12, color: CREAM, leading: 1.36 }),
  pic('n10-set', 21, 262, 290, 200),
  text([
    'On 2 August 1976 the people of Khedli, in Rajasthan, asked the researcher who lived in the village to switch the television on. They had been told when it would end, and told again on the radio. He switched it on, and nothing came. Only then were they sure.',
    'It had been agreed from the start: NASA would lend India a satellite for one year. So 2,330 villages were given a set that took its pictures straight from space, through a dish of chicken wire three metres wide. The neighbours called them the villages with the umbrella. Some people, and above all the women, asked why the government did not send grain.',
    'People watched from roofs, from walls, from trees. The screen was not much bigger than this page turned on its side.',
    'In another village, Pauta, the set had never once worked at night. A repairman got a picture at ten past eight, and wanted to switch off and finish the job. They would not let him.',
    'There were programmes about farming and health, and, since the government was ruling by emergency powers, a song in praise of Indira Gandhi.',
    'Then one day in Khedli a fire broke out, and the villagers ran for water. “Throw sand not water on the fire,” shouted an old farmer, “don’t you remember that it was shown on TV”. He could not read or write. They threw sand.',
    'A widow in Khedli was selling her wheat to the trader at 80 rupees for 100 kilos. She heard on the set that the government was paying 105. She decided to send it to market, and showed others the way.',
    'Then the year was up. A man in Ismailpur, in Bihar, compared it to a death in the family. Children said that their food had lost its taste. Their mothers were not all so sad. In the evenings they no longer had to go out looking for them.',
  ], 37, 277, 218, 161, 3, { size: 14.4, leading: 1.33, gutter: 6, gap: 0 }),
];
