import { fol, set, head, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/A, story 1. Nakajima Tsukasa, Shinsai bidan (1924), in the Kanagawa police's own history (1926), vol. 1, pp. 480-484 (NDL 981925). The dead: Cabinet Office report on 1923, part 2. The grandson: Kanagawa Shimbun, 28 December 2022.
// The four men were Chinese. He had already looked at the bottles. 290 on the evening of 3 September, 301 on 9 September. The old text's words for Koreans and Chinese are insults now: do not print them.
export default [
  fol('Three minutes. The last word is Korean.'),
  pic('n02-crowd', 10, 18, 312, 84),
  note('Outside, 3 September 1923: a thousand people.', 10, 104.5, 120, 6, { size: 10.5 }),
  head(['[red]“Finish me first,”[/]', 'the police chief told the mob.'], 10, 107, 312, 94, { leading: 1.02 }),
  pic('n02-inside', 91, 199, 150, 47),
  note('Inside: 290.', 242, 240, 60, 6, { size: 10.5 }),
  text(['Noon, 2 September 1923. Four exhausted men are drinking from a well at Tsurumi, outside Yokohama. One of them has two bottles. A crowd marches all four to the police. They have poisoned the well, it says. Here is the poison.',
    'The day before, an earthquake had struck. It and the fires that followed killed about 105,000 people in and around Tokyo. Then a story ran through the ruins. Koreans, it said, were burning houses and poisoning the wells. It was not true. Crowds went out to find them, with swords and bamboo poles.',
    'Ōkawa Tsunekichi, the chief, looked at the men and at the bottles. These were not Koreans, he said. They were Chinese, and this was not poison. Nobody believed him.',
    'So he climbed up where everybody could see him, and drank from both. One was beer. The other was soy sauce. “The beer must have tasted good,” says the book that tells the story, “but the soy sauce cannot have been easy to get down.” So it is not poison, people said, and they calmed down.',
    'The next day was worse. By then people had been dragged to the station from every side, many of them wounded, and Ōkawa had taken them in: 220 Koreans and 70 Chinese. The leading men of Tsurumi told him to turn them out. He refused. Some had children with them, he said, and outside they would be killed.',
    'A thousand people closed round the station. “Finish me first,” he told them. “As long as my men can lift their arms, I will not hand you a single one.”',
    'And if one of them escapes? He beat his chest with his fist. “Then I will cut open my belly in front of you.”',
    'He handed over nobody. On 9 September he put 301 people on a ship. Then, says the book, he let out a long breath.',
    'Elsewhere there was often no such policeman. Some police had spread the story themselves. That week mobs, and some soldiers and constables, murdered Koreans across the region. The courts counted 233. Historians speak of thousands. Nobody ever made a full count.',
    'The story of the bottles comes from one book of the next year, which the police were glad to reprint. But in 1953 it was the Koreans of Tsurumi who put up a stone to him.',
    'In 1995 people in Seoul wanted to thank his grandson. There was only one thing he could say to them, he answered. He said it in Korean. “Mianhamnida.” I am sorry.'], 10, 252, 288, 211, 4, { size: 16.3, leading: 1.33, gap: 6.5 }),
  pic('n02-heading', 308, 253, 7.18, 126),
  note('“If you mean to lay hands on the Koreans, finish me first.” The heading of the story in the history that the police printed in 1926.', 302, 383, 20, 80, { size: 8.4 }),
];
