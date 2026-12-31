import { fol, head, set, text, note, pic, RED, INK, WHITE } from '../../../scripts/poster-kit.mjs';
// Sources: Ahmed Idris's own words to Youm7 (Abdullah Salah, 21 September 2021; also 2019 and 2020), our translation; Maher Habbob, Dotawo 9 (2026), pp. 114-135 (the village, the vote, the train, 26 May 1964); Muhammad Abdullah Mubarak of Aniba, Youm7, 20 October 2013; Paesler, Dotawo 5 (2018), p. 122 (epidemics), p. 123 (the stable, from Fernea); the mud: Mubarak, same article; 1954: Habbob p. 117 and Youm7, 10 October 2019. Notes: research_notes/new-look/A, story 1.
// The code rests on his word; no "code never broken", no number of men; "a language its speakers did not write", never "had never been written"; where his own family went is not known; the babies of 1964 are one man's testimony about one village; the earlier dams belonged to earlier governments. The picture: art/n04_lake.py.
const T = { size: 14, leading: 1.31, gap: 5 };
export default [
  fol('White is desert. Black is water. The villages are in the black.'),
  pic('n04-lake-L', 10, 18, 322, 429.3, { fold: true }),
  head(['The army’s secret code', 'was the language', 'of the villages', 'under the lake.'], 10, 21, 312, 142, { leading: 1.03, maxSize: 97 }),
  text(['The sergeant laughed. Nobody else in the army car had found anything to laugh at for a week.',
    'It was about the beginning of 1971. Israel held Sinai, and it could read whatever the Egyptian army said by radio. For seven days, Ahmed Idris remembered, the army could not send itself a message. He was with the brigade commander and the chief of staff, and neither of them knew what to do.',
    '“They said: why are you laughing? I told them it’s easy. We talk in Nubian.” It was a language that its speakers did not write down. Who could look it up?',
    'What he did not say was where the people who spoke it had gone.',
    'Old Nubia was a string of villages along the Nile, south of Aswan. Idris was born in one of them, Tomas wa Afya, in about 1937. The name, says a scholar with family from there, means something like “good son”.',
    'The water had come for it once before. In 1933, in the days of a king, a dam at Aswan was made higher, and for part of every year the river lay on the village’s fields. The owners were paid half of what the land was worth. A law took away their right to sue. In 1954 the government took the fields for good. In that same year Idris, who was about seventeen, volunteered for its border guard.',
    'Then came the High Dam. It would bring water and electric light to the whole country. It would also make one of the largest lakes that people have ever made, and Nubia was where the lake would be.',
    'In June 1963 the families of Tomas wa Afya were asked where they wanted to go. There were two places to choose from: 364 families chose Kom Ombo, and 999 chose Esna. So the village was cut in two before the water reached it.',
    'Some of the men went ahead to look at the new land. It was no different from the soil at home, an official told them, or so one man remembered. “Carry this mud in your pockets,” he said, “and take it to your people.” The government’s houses would have a stable inside. “What a funny idea!” said a Nubian woman. “Who thought of that?”',
    'Some of the young were hopeful. Some women looked forward to seeing more of their husbands, who worked far off in the cities. Others packed the big wooden keys of their houses. They were going to come back and open the doors.',
    'On 26 May 1964 the first families from the village stepped off a train at Esna. More than fifty thousand Nubians were moved that winter and spring, and their new villages were not ready. In one of them, said a man called Muhammad Abdullah Mubarak, three or four families shared a house, and everybody shared a tap.'], 10, 169, 152, 293, 2, { ...T, gutter: 7 }),
  text(['“We were burying two or three children a day,” he said, “and old people past eighty.” Of the babies born there in 1964, he said, not one was left. When their turn came to start school, there was no class.',
    'We do not know where Ahmed Idris’s own family was sent. He had been a soldier for ten years by then, and he went on being one.',
    'So the state had what it needed: a language that nobody could look up. It had put the people who spoke it on trains.'], 172, 169, 61, 172, 1, { ...T }),
  note(['Under the water here lay Tomas wa Afya.'], 171, 361, 31, 26, { size: 12, leading: 1.3, color: RED, weight: 700 }),
  set('gor', 221, 398, 50, 22, 52, { color: WHITE, align: 'center' }), note('ant. In the code, a tank', 216, 421, 56, 6, { size: 11.5, color: WHITE, align: 'center' }),
  set('osko', 258, 325, 40, 15, 36, { color: WHITE, align: 'center' }), note('move!', 258, 339, 40, 6, { size: 11.5, color: WHITE, align: 'center' }),
];
