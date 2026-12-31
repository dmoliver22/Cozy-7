import { fol, head, set, text, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
// Source: Bernardino de Sahagún, Historia general de las cosas de Nueva España, book 6, ch. 30 and 31, ed. C. M. de Bustamante, vol. II (Mexico 1829), pp. 191-197, read by the editor in the archive.org text (historiagenerald02saha). Free everywhere. Our English from his Spanish. Notes: research_notes/new-look/D, item 3.
// Cuts are marked with dots: "creator and redeemer" (the friar), the blighted maize, the thief, food earned with sweat. Not to say: every Aztec baby heard it; a poem; not compared with the Nahuatl.
export default [
  fol('To be read aloud, quietly'),
  head(['The midwife shouted', '=like a warrior.', '=Then she spoke', '=to the baby.'], 10, 19, 205, 104, { leading: .98 }),
  pic('m06-feather', 222, 18, 100, 446),
  text(['A birth was a battle, and the mother had won it. She had taken a prisoner. So when a child was born, among the Aztecs, the midwife gave the cries of a warrior in war. If the prisoner was a girl, this is what she said to it.'], 10, 125, 205, 30, 1, { size: 14.6, leading: 1.36, color: RED }),
  text(['“My lady, my dearly loved, you are welcome here. You have had hard work. You have come into this world, where your own people live in grief and weariness, where the heat is harsh, and there is cold, and wind . . . My daughter, we do not know if you will live long in this world. Perhaps we do not deserve to have you. We do not know if you will live until you come to know your grandfathers and your grandmothers, or if they will have the joy of you for a few days . . .',
    'What is it that you were adorned with? What is it that you were given, like a thing tied up in cloth, before the sun shone?',
    'You are welcome, my daughter. We are glad that you have come, dearly loved girl, precious stone, rich feather, thing of great price. Now you have arrived. Rest, and be still. Here are your grandfathers and your grandmothers, who have been waiting for you. You have come into their hands. Do not sigh, do not weep. You have arrived, who were so longed for . . .',
    'Though you are our daughter, surely we do not deserve you. It may be that, small as you are, he who made you will call you. Perhaps you will be like a thing that passes suddenly before our eyes. In one instant we shall see you, and then we shall see you no more. My daughter, my dearly loved.”'], 10, 159, 205, 240, 1, { size: 20.8, leading: 1.36 }),
  text(['Then she cut the cord. A boy’s cord was given to soldiers, to be buried on a battlefield. The girl’s was buried beside the hearth, so that she would never leave the house.'], 10, 408, 205, 30, 1, { size: 14.6, leading: 1.36, color: RED }),
  note(['Bernardino de Sahagún, a Spanish friar, wrote this down in the 1500s from what old Aztec nobles told him in their own language. This is our English, from his Spanish, with cuts where you see the dots.'], 10, 447, 205, 16, { size: 10, leading: 1.36 }),
];
