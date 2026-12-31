import { fol, head, set, text, note, pic, rule, RED, INK, WHITE } from '../../../scripts/poster-kit.mjs';
// Sources: Ahmed Idris's own words to Youm7 (Abdullah Salah, 21 September 2021; also 2019 and 2020), our translation; Maher Habbob, Dotawo 9 (2026), pp. 114-135 (the village, the vote, the train, 26 May 1964); Muhammad Abdullah Mubarak of Aniba, Youm7, 20 October 2013; Paesler, Dotawo 5 (2018), p. 122 (epidemics), p. 123 (the stable, from Fernea); the mud: Mubarak, same article; 1954: Habbob p. 117 and Youm7, 10 October 2019. Notes: research_notes/new-look/A, story 1.
// The code rests on his word; no "code never broken", no number of men; "a language its speakers did not write", never "had never been written"; where his own family went is not known; the babies of 1964 are one man's testimony about one village; the earlier dams belonged to earlier governments. Abu Simbel: work began on 1 April 1964, some fifty countries gave half of the money (UNESCO, whc.unesco.org/en/story-abu-simbel, by web search, 31 December 2026). Trains: only the first families of this village (Esna); others went by steamer, barge and coach. The picture: art/n04_lake.py.
const T = { size: 15, leading: 1.31, gap: 5 };
export default [
  fol('White is desert. Black is water. The villages are in the black.'),
  pic('n04-lake-L', 10, 18, 322, 429.3, { fold: true }),
  head(['Egypt drowned a soldier’s', 'village, and then it', 'needed his language.'], 10, 21, 312, 116, { leading: 1.03, maxSize: 97 }),
  text(['The sergeant laughed. Nobody else in the army car saw anything to laugh at.',
    'It was about the beginning of 1971. Israel held Sinai, and it could read whatever the Egyptian army said by radio. The sergeant was Ahmed Idris. For seven days, he remembered, the army could not send itself a message. He was with the brigade commander and the chief of staff, and neither knew what to do.',
    '“They said: why are you laughing? I told them it’s easy. We talk in Nubian.” It was a language, he told the president later, to be heard and not read.',
    'What he did not say was where the people who spoke it had gone.',
    'Old Nubia was a string of villages along the Nile, south of Aswan. Idris was born in one of them, Tomas wa Afya, in about 1937.',
    'The water had come before. From 1933, when a dam at Aswan was made higher, the river lay on the village’s fields for part of every year. At about seventeen, Idris volunteered for the border guard.',
    'Then came the High Dam. It would bring water and electric light to the whole country. It would also make one of the largest lakes that people have ever made, and Nubia was where the lake would be.',
    'In June 1963 the families of Tomas wa Afya were asked to choose between two places. Some chose one and some the other. So the village was cut in two before the water came.',
    'The government invited some elders to Aswan and showed them a model house. The new land itself they did not see. It was no different from the soil at home, an official told them. “Carry this mud in your pockets,” he said, by one man’s account, “and take it to your people.” The houses would have a stable inside. “What a funny idea!” said a Nubian woman. “Who thought of that?”',
    'Some of the young were hopeful. Others packed the old wooden keys of their houses. They were going to come back and open the doors.',
    'In April 1964 work began to save the temple of Abu Simbel from the same water. It was cut into blocks and put together again on higher ground. Some fifty countries helped to pay. The people were moved.',
    'On 26 May 1964 the first families from the village stepped off a train at Esna. More than fifty thousand Nubians were moved that winter and spring, and their new villages were not ready.'], 10, 136, 152, 327, 2, { ...T, gutter: 7 }),
  text(['In one of them, said a man called Muhammad Abdullah Mubarak, three or four families shared a house, and everybody shared a tap. “We were burying two or three children a day,” he said, “and old people past eighty.” Of the babies born there in 1964, he said, not one was left. When their turn came to start school, there was no class.',
    'We do not know where Ahmed Idris’s own family was sent. He had been a soldier for ten years by then, and he stayed one.',
    'So the state had its code, a language, he said, to be heard and not read. Seven years before, it had moved its speakers away.'], 172, 136, 61, 190, 1, { ...T }),
  note(['Near here, under the water, lay Tomas wa Afya.'], 170, 356, 33, 32, { size: 12, leading: 1.3, color: RED, weight: 700 }),
  rule(193, 372.5, 15.5, { weight: 1.4, color: RED }),
  set('gor', 214, 397, 60, 24, 60, { color: WHITE, align: 'center' }), note('ant. In the code, a tank', 214, 420, 60, 6, { size: 11.5, color: WHITE, align: 'center' }),
  set('osko', 276, 297, 46, 22, 54, { color: WHITE, align: 'center' }), note('move!', 276, 318, 46, 6, { size: 11.5, color: WHITE, align: 'center' }),
];
