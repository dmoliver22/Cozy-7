import { fol, flood, head, set, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Four minutes. Read it slowly.'),
  flood(10, 18, 312, 348),
  pic('n05-child', 10, 64, 312, 300),
  head(['Someone tucked this child in', '=78,000 years ago.'], 18, 21, 296, 66, { color: CREAM }),
  text([
    'In 2017 the diggers at last uncovered the whole of a small round patch of earth that was the wrong colour. It was three metres down in Panga ya Saidi, a cave fifteen kilometres from the sea. The Mijikenda, who live there, hold the cave sacred, and the people of the place had said that they might dig.',
    'There were bones in the patch, and they were too soft to lift. “We weren’t sure what we had found,” says Emmanuel Ndiema, of the National Museums of Kenya. “The bones were just too delicate to study in the field.”',
    'So they lifted the ground. They covered the whole patch in plaster and took it out in one block. It went to Nairobi, and later to a laboratory at Burgos, in Spain. When two teeth came to light, they began to think that this was a person.',
    'It was a child of two and a half or three. Nobody can tell if it was a girl or a boy. They called the child Mtoto, which is the Swahili for child.',
    'Mtoto was buried about 78,000 years ago. When the news came out in 2021 it was the oldest burial that anybody had found in Africa.',
    'Look at how it was done. The child lay on the right side with the knees drawn up. The bones of the back and the ribs were still in order, so the body had been covered quickly. It had probably been wrapped, in a hide or in leaves. And the head had turned, as a head does when something soft underneath it rots away. Somebody, probably, had put a pillow there.',
    'María Martinón-Torres, who studied the bones at Burgos, wrote about it in Spanish. “It is a grave, yes,” she said, “but the child has been tucked in and laid out as if in bed, asleep.” Why would you do that, she asked, if it is no longer of any use? For that very reason. “That it is of no use is what gives it all its worth.”',
  ], 10, 373, 236, 92, 4, { size: 11, leading: 1.31, gutter: 5.5 }),
  set('There are 78,000 dots in this picture: one for every year since. Find the red one. That is the year you are reading this.', 255, 373, 67, 62, 23.5, { color: RED, leading: 1.02 }),
  note('The cloth and the pillow are worked out from the way the bones lay. Drawn by The World Post.', 255, 440, 67, 14),
];
