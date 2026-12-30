import { fol, set, head, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/A, story 1. Nakajima Tsukasa, Shinsai bidan (1924), in the Kanagawa police's own history (1926), vol. 1, pp. 480-484 (NDL 981925). The dead: Cabinet Office report on 1923, part 2. The grandson: Kanagawa Shimbun, 28 December 2022.
// The four men were Chinese. He had already looked at the bottles. 290 on the evening of 3 September, 301 on 9 September. The old text's words for Koreans and Chinese are insults now: do not print them.
export default [
  fol('Three minutes. The last word is Korean.'),
  pic('n02-crowd', 10, 18, 312, 84),
  note('Outside, 3 September 1923: a thousand people.', 10, 104.5, 200, 6, { size: 10.5 }),
  head(['[red]“Finish me first,”[/]', 'the police chief told the mob.'], 10, 107, 312, 94, { leading: 1.02 }),
  pic('n02-bottles', 10, 198, 48, 57.6),
  note('Beer.', 17, 257.5, 20, 6, { size: 10.5 }), note('Soy sauce.', 37.5, 257.5, 24, 6, { size: 10.5 }),
  pic('n02-inside', 72, 198, 182, 58),
  note('Inside: 290. Every figure is one person.', 126, 257.5, 90, 6, { size: 10.5, color: RED }),
  pic('n02-heading', 317.8, 199, 3.592, 63),
  note('“If you mean to lay hands on the Koreans, finish me first.” The heading of this story in the history that the police printed in 1926.', 271, 232, 43, 30, { size: 9.4 }),
  text(['Four exhausted men were drinking from a well, and one of them had two bottles. A crowd caught them and marched them to the police. They have poisoned the well, it said. Here is the poison.',
    'It was noon on 2 September 1923, in Tsurumi, outside Yokohama. The day before, an earthquake and the fires that followed it had killed about 105,000 people in and around Tokyo. Then a story ran through the ruins. Koreans, it said, were burning houses and poisoning the wells. It was not true. Crowds went out to find them, with swords and bamboo poles.',
    'Ōkawa Tsunekichi, the chief, looked at the men and at the bottles. These were not Koreans, he said. They were Chinese, and this was not poison. Nobody believed him.',
    'So he climbed up where everybody could see him, and drank from both. One was beer. The other was soy sauce. “The beer must have tasted good,” says the book that tells the story, “but the soy sauce cannot have been easy to get down.” So it is not poison, people said, and they calmed down.',
    'The next day was worse. By then people had been dragged to the station from every side, many of them wounded, and Ōkawa had taken them in: 220 Koreans and 70 Chinese. The leading men of Tsurumi told him to turn them out. He refused. Some had children with them, he said, and outside they would be killed.',
    'A thousand people closed round the station. “Finish me first,” he told them. “As long as my men can lift their arms, I will not hand you a single one.”',
    'And if one of them escapes? He beat his chest with his fist. “Then I will cut open my belly in front of you.”',
    'He handed over nobody. By 9 September there were 301 of them, and he put them all on a ship. Then, says the book, he let out a long breath.',
    'Elsewhere there was often no such policeman. Some police had spread the story themselves. That week mobs, and some soldiers and constables, murdered Koreans across the region. The courts counted 233. Historians speak of thousands. Nobody ever made a full count.',
    'The story of the bottles comes from one book of the next year, which the police were glad to reprint. But in 1953 it was the Koreans of Tsurumi who put up a stone to him.',
    'In 1995 people in Seoul wanted to thank his grandson. There was only one thing he could say to them, he answered. He said it in Korean. “Mianhamnida.” I am sorry.'], 10, 268, 312, 195, 4, { size: 16.3, leading: 1.33, gap: 8 }),
];
