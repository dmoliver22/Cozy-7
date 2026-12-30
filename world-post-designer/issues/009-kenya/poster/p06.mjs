// Source: research_notes/M, story 1: V. E. Fuchs, The Geographical Journal, August 1935, pp. 114-142. Photograph: NASA iss072e421838, 3 January 2025 (public domain).
// Not printed: that they drowned (nobody saw it), that Dyson reached the island, that fires were seen there, that they rowed (the boat had a motor), the size of the island by Fuchs.
import { fol, flood, head, set, text, note, pic, INK, RED, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Two minutes. Nobody has ever solved it.'),
  pic('n06-island', 10, 18, 312, 447), pic('n06-marks', 10, 18, 312, 447),
  head('Two men set out for an island.', 18, 19, 296, 46, { color: CREAM }),
  head(['A hat', 'came back.'], 18, 329, 184, 130, { color: CREAM, leading: .9 }),
  set(['The hat: nearly 70 miles', 'to the north, off the top', 'of this picture'], 70, 66, 62, 24, 17, { color: CREAM, leading: 1.14, align: 'right' }),
  set('The island', 146, 205, 40, 9, 17, { color: CREAM }),
  flood(208, 150, 106, 307, WHITE),
  text([
    'About midday on 28 July 1934 the wind dropped. Vivian Fuchs, who would one day lead the first overland crossing of Antarctica, started the outboard motor and crossed to the eastern shore. He left one man on South Island: an American surveyor called Martin, nicknamed Snaffle.',
    'Nobody lived there. The El Molo, the people of the lake, told Fuchs that neither they nor their ancestors had ever set foot on it, and that they had no wish to. But he and Martin had found thirteen goats near the top, as wild as antelope. They had also found some human bone.',
    'Next day the expedition’s doctor, Dyson, set out for the island in the same boat, with a load of supplies. Martin and the doctor had until 13 August. They had agreed on a signal. One fire on the island, or two, might be somebody’s dinner. Three meant: help.',
    'On 9, 10 and 11 August Fuchs signalled to the island at night. Nobody answered. The 13th came, and they did not. On the 18th he flew low over their first camp in an aeroplane. “There was nothing to be seen,” he wrote.',
    'That day a message came by wireless. A helmet had been found on the west shore of the lake, nearly 70 miles to the north. It was the doctor’s hat. Nobody knows if he ever reached the island.',
    'Two fires seen on the shore had been lit by local people.',
    'Fuchs tried once more. He sent for a boat from Lake Victoria and sailed south for eight days. Two miles from the island, half an hour before dark, the waves drowned his engine for the third time. The wind drove him off for five hours in the dark.',
    'Two oars came ashore, and two tins. The boat had two drums in it to keep it afloat. It was never found.',
    'Nobody ever reported three fires.',
  ], 213, 155, 96, 298, 1, { size: 14.3, leading: 1.32 }),
  note('Lake Turkana, then called Lake Rudolf, from the International Space Station. Photograph: NASA, 2025.', 18, 457.5, 190, 5, { color: CREAM }),
];
