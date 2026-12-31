import { fol, head, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/A, story 1. Nakajima Tsukasa, Shinsai bidan (1924), in the Kanagawa police's own history (1926), vol. 1, pp. 480-484 (NDL 981925). The dead: Cabinet Office report on 1923, part 2, and its page of 2023 ("dead or missing"). The grandson: Kanagawa Shimbun, 28 December 2022.
// The bottles, the siege and the vow come from that one book: the page says so. The four men were Chinese. He had already looked at the bottles. 290 on the evening of 3 September, 301 on 9 September. The old text's words for Koreans and Chinese are insults now: do not print them.
// Photograph: Daishinsai shashin gaho 1, Osaka Asahi Shimbun, 1923 (NDL 987150, frame 11). Its caption: "Tokyo, turned to scorched earth". It is Tokyo, not Tsurumi, and shows no mob.
export default [
  fol('The last word on this page is Korean.'),
  pic('n02-tokyo', 10, 18, 312, 116),
  note('“Tokyo, turned to scorched earth.” From a newspaper’s book of pictures, 1923. Look closely: there are people in it.', 10, 136, 312, 6, { size: 10.5 }),
  head(['[red]“Finish me first,”[/]', 'the police chief told the mob.'], 10, 139, 312, 94, { leading: 1.02 }),
  pic('n02-inside', 10, 222, 312, 50),
  note('The people he had taken in by the evening of 3 September. Every figure is one of them: 220 Koreans, and in outline 70 Chinese.', 10, 274, 312, 6, { size: 10.5, color: RED }),
  text(['Four exhausted men were drinking from a well, and one of them had two bottles. A crowd caught them and marched them to the police. They have poisoned the well, it said. Here is the poison.',
    'It was noon on 2 September 1923, in Tsurumi, outside Yokohama. The day before, an earthquake had struck. It and its fires left about 105,000 people dead or missing. Then a story ran through the ruins. Koreans, it said, were burning houses and poisoning the wells. It was not true. Crowds went out to find them, with swords and bamboo poles.',
    'Ōkawa Tsunekichi, the chief, looked at the men and at the bottles. These were not Koreans, he said. They were Chinese, and this was not poison. Nobody believed him.',
    'So he climbed up where everybody could see him, and drank from both. One was beer. The other was soy sauce. “The beer must have tasted good,” says the book that tells the story, “but the soy sauce cannot have been easy to get down.” So it is not poison, people said, and they calmed down.',
    'The next day was worse. People had been dragged to the station from every side, many of them wounded, and Ōkawa took them in: 220 Koreans and 70 Chinese by the evening. The leading men of Tsurumi told him to turn them out. He refused. Some had children with them, he said, and outside they would be killed.',
    'A thousand people or more closed round the station. “Finish me first,” he told them. “As long as my men can lift their arms, I will not hand you a single one.”',
    'And if one of them escapes? He beat his chest with his fist. Then, he said, “I will cut open my belly in front of you.”',
    'He handed over nobody. More came in, and on 9 September he put all 301 of them on a ship. The book says that he let out a long breath.',
    'Elsewhere there was often no such policeman. Some police had spread the story themselves. That week mobs, and some soldiers and constables, murdered Koreans, and Chinese too, across the region. The courts counted 233 Koreans. Historians speak of thousands. Nobody ever made a full count.',
    'The bottles, the vow and his words to the crowd all come from one book of the next year, which the police reprinted. Ōkawa’s own report has none of them. But in 1953 it was the Koreans of Tsurumi who put up a stone to him.',
    'In 1995 people in Seoul wanted to thank his grandson. There was only one thing he could say to them, he answered: I am sorry. He said it in Korean. “Mianhamnida.”'], 10, 284, 312, 180, 4, { size: 15.8, leading: 1.31, gap: 8 }),
];
