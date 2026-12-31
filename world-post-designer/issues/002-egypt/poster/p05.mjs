import { fol, head, set, text, note, pic, RED, INK, WHITE } from '../../../scripts/poster-kit.mjs';
// Sources and rules: p04.mjs. The meeting with Sadat, the irons, the pipe and the condition are Idris's account. The words: Youm7, 21 September 2021 and 7 October 2022. The medal: October 2017. Seven places with the name: Habbob, p. 131.
const T = { size: 14, leading: 1.31, gap: 5 };
export default [
  fol('Nobody was to know. Not even his wife.'),
  pic('n04-lake-R', 0, 18, 322, 429.3, { fold: true }),
  set(['“Bring me the sergeant', 'tomorrow, in irons.”'], 10, 21, 158, 36, 46, { color: RED, leading: 1.04 }),
  text(['The commander of the army rang the president. Anwar Sadat asked who else had heard this. Four men, he was told. Then he gave his order.',
    'Idris was driven in handcuffs to a place he did not know. He thought he had been taken for a spy. He waited an hour and more. “I was terrified,” he said.',
    'Then a hand was laid on his shoulder. Sit down, my son. The president heard him out, and laughed for a quarter of an hour, and lit his pipe. We will do it, he said.',
    'It was the sergeant who made a condition. The children who had grown up since 1964 had lost the language. “Bring the people who were brought up in Old Nubia.”',
    'He came back from leave and found headquarters full of Nubians. “We began naming the equipment,” he said, “in Nubian.” Some of the words are here, on the water. “Don’t let it out, not even to your wife,” Sadat had said. In October 1973 the army crossed the canal.',
    'We cannot say how much the words helped, and for that room we have only the sergeant’s word. He told nobody in his family for forty years, until another man claimed the idea on television. In 2017 he was given a medal. He died in 2021.',
    'Seven places are called Tomas wa Afya today. The doors that the keys fit are down there, in the black.'], 10, 59, 146, 149, 2, { ...T, gutter: 7 }),
  set('olum', 10, 263, 58, 22, 52, { color: WHITE, align: 'center' }), note('crocodile. Also a tank', 10, 283, 58, 6, { size: 11.5, color: WHITE, align: 'center' }),
  set('aslangi', 88, 294, 74, 15, 36, { color: WHITE, align: 'center' }), note('snake. Anything on tracks', 88, 308, 74, 6, { size: 11.5, color: WHITE, align: 'center' }),
  set('oshria', 178, 96, 32, 11, 25, { color: WHITE, align: 'center' }), note('strike!', 178, 107, 32, 6, { size: 11.5, color: WHITE, align: 'center' }),
  set('zandanabi', 187, 242, 36, 9, 20, { color: WHITE, align: 'center' }), note(['mosquito.', 'An aircraft'], 187, 250.5, 36, 11, { size: 11.5, leading: 1.3, gap: 0, color: WHITE, align: 'center' }),
  note(['Lake Nasser, photographed from the International Space Station on 16 June 2020. North is at the upper left. The desert is printed as blank paper.'], 10, 450, 312, 12, { size: 10.6, leading: 1.35 }),
];
