import { fol, head, set, text, note, pic, RED, INK, WHITE } from '../../../scripts/poster-kit.mjs';
// Sources and rules: p04.mjs. The meeting with Sadat, the irons, the pipe and the condition are Idris's account. The words: Youm7, 21 September 2021 and 7 October 2022. The medal: October 2017. Seven places with the name: Habbob, p. 131.
const T = { size: 13.6, leading: 1.3, gap: 5 };
export default [
  fol('Nobody was to know. Not even his wife.'),
  pic('n04-lake-R', 0, 18, 322, 429.3, { fold: true }),
  set(['“Bring me the sergeant', 'tomorrow, in irons,”', 'said the president.'], 10, 20, 150, 50, 43, { color: RED, leading: 1.04 }),
  text(['The commander of the army rang the president. Anwar Sadat asked who else had heard this. Four men, he was told. Then he gave his order. This is the sergeant’s own account.',
    'Idris was driven in handcuffs to a place he did not know. He thought he had been taken for a spy. Then he was told whom he was going to meet. “I was terrified,” he said.',
    'Then a hand was laid on his shoulder. Sit down, my son. The president heard him out, and laughed for a quarter of an hour, and lit his pipe. We will do it, he said.',
    'It was the sergeant who made a condition. Those who had come north in the removal, he said, no longer had the language properly. “Bring the people who were brought up in Old Nubia.”',
    'He came back from leave and found headquarters full of Nubians. “We began naming the equipment,” he said, “in Nubian.” Some of the words are here, on the water. “Don’t let it out, not even to your wife,” Sadat had said. In October 1973 the army crossed the canal.',
    'How much the words helped we cannot say. Idris told nobody in his family for forty years, until another man claimed the idea on television. In 2017 he was given a medal. He died in 2021.',
    'Seven places are called Tomas wa Afya today. The doors that the keys fit are down there, in the black.'], 10, 70, 141, 146, 2, { ...T, gutter: 6 }),
  set('zandanabi', 11, 266, 64, 18, 40, { color: WHITE, align: 'center' }), note('mosquito. In the code, an aircraft', 11, 283, 64, 6, { size: 11.5, color: WHITE, align: 'center' }),
  set('aslangi', 87, 298, 58, 20, 48, { color: WHITE, align: 'center' }), note('snake. Anything on tracks', 87, 317, 58, 6, { size: 11.5, color: WHITE, align: 'center' }),
  set('oshria', 197, 67, 33, 13, 29, { color: WHITE, align: 'center' }), note('strike!', 197, 79, 33, 6, { size: 11.5, color: WHITE, align: 'center' }),
  set('olum', 172.5, 169, 32, 14, 32, { color: WHITE, align: 'center' }), note(['crocodile.', 'Also a tank'], 176, 182, 32, 11, { size: 11.5, leading: 1.3, gap: 0, color: WHITE, align: 'center' }),
  note(['Lake Nasser, photographed from the International Space Station on 16 June 2020. North is at the upper left. The desert is printed as blank paper.'], 10, 450, 312, 12, { size: 10.6, leading: 1.35 }),
];
