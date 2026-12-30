// Sources: research_notes/V5: The Conversation, 5 May 2021 (Australia and Spain editions); Max Planck Institute, 5 May 2021. No size for the grave; the pillow and the wrapping are inferences and the page says "probably".
import { fol, flood, head, set, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Two minutes. Read it slowly.'),
  flood(10, 18, 312, 348),
  pic('n05-child', 18, 80, 296, 284.6),
  head(['Someone tucked this child in', '=78,000 years ago.'], 18, 21, 296, 68, { color: CREAM, leading: .97 }),
  set('There are 78,000 dots in this picture, one for every year since. Find the red one. That is the year you are reading this.', 18, 323, 84, 42, 20, { color: CREAM, leading: 1.1 }),
  text([
    'Look at how it was done. The child lay on the right side with the knees drawn up, as you might lie tonight. The bones of the back were still in order, so the body had been covered quickly. It had probably been wrapped, in a hide or in leaves. And the head had turned, as a head does when something soft underneath it rots away. Somebody, probably, had put a pillow there.',
    'It was a child of two and a half or three. Nobody can tell if it was a girl or a boy. They called the child Mtoto, which is the Swahili for child.',
    'The grave was three metres down in Panga ya Saidi, a cave near the sea that the Mijikenda people hold sacred. The bones were too soft to lift, so in 2017 the diggers took out the whole patch of earth in one block. Only in the laboratory did they see that it was a person. When the news came out in 2021 it was the oldest burial that anybody had found in Africa.',
    '“It is a grave, yes,” said María Martinón-Torres, who studied the bones in Spain, “but the child has been tucked in and laid out as if in bed, asleep.” Why would you do that, she asked, if it is no longer of any use? For that very reason, she said.',
  ], 10, 372, 312, 62, 3, { size: 12.6, leading: 1.31, gutter: 8 }),
  head('“That it is of no use is what gives it all its worth.”', 10, 436, 312, 22, { color: RED }),
  note('The cloth and the pillow are worked out from the way the bones lay. The words are translated from the Spanish. Drawn by The World Post.', 10, 459.5, 312, 5),
];
