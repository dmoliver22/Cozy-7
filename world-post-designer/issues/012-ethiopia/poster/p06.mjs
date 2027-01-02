import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// The long story, pages 6 and 7. Sources: F. Costantino, Modern Asian Studies 59(1), 2025 (CC BY 4.0), pp. 212-233 and nn. 28, 38-44, 93-97, 124; Heruy Welde Selassie's Amharic book on Japan, 1932, scans 40-43 and 162-169 (Fesseha Atlaw collection, archive.org); Manchuria Daily News, 22 Jan 1934. Notes: research_notes/E, 1.
// Not to say: prince, nephew, heir; hundreds of applicants; that Italy or Mussolini forbade it; a love story.
export const T = [
  'Before supper the host had a wish. Would his guests from Ethiopia please put on Japanese clothes and have their picture taken? They did it to please him. It was December 1931, in Tokyo. At the right end of the row knelt Araya Abebe, who was about 22. He would ask for a Japanese wife, choose one by telegram, and never meet her.',
  'Ethiopia was one of the last countries in Africa that Europe did not rule. Japan was strong, and nobody ruled it either. So Ethiopia’s foreign minister, Heruy, went to have a look, and wrote everything down. Araya, a relation of the emperor, was allowed to come along.',
  'Lunch with the Empress of Japan went like this. Your emperor sent us lions, she said. Are they big ones? Heruy explained that big lions do not get used to a new country, so they had sent smallish, middling ones. Had he any children? By God’s goodness, six, he said, and grandchildren too.',
  'After the supper a man danced with a sword. A learned guest praised both countries out of the greatness of his joy, “and kept lifting his cup, quickly, quickly”. And the host, a lawyer called Tomoyoshi Sumioka, sat down and proved that Ethiopians and Japanese were brothers. He used the map. Ethiopia had Gondar, Japan had Gondo. Harar, Hara. Awash, Awaji. He was afraid, he added, that this was far from being certain. Heruy printed it all.',
  'Araya had an idea of his own. “Already on the ship back home,” he remembered as an old man, “I was secretly thinking how I wished a Japanese lady as a wife.” He wanted to tie the two countries together. He asked the lawyer to find her.',
  'So in November 1933 the readers of a Tokyo newspaper were told what was wanted: a Japanese woman, beautiful, fluent in English, between 19 and 24. About twenty wrote in. Some of them did not tell their parents. Their photographs travelled to Addis Ababa, and on 19 January 1934 a telegram came back. It gave his first choice: Masako Kuroda.',
  'She was 21. Her father was a viscount without much money, and for four years of her childhood she had lived with other people because of it. Her family had tried to stop her. Now her face was in the paper, next to the telegram.',
  'Then the post came, dozens of letters a day. People wanted to be her nurse, her maid, her bodyguard. Some wrote in blood. She was sent silk, and sweet beans, and for Girls’ Day a set of dolls. Some other dolls had her face, and his. The papers called Araya a prince, which he was not. She bought a Bible, because he was a Christian.',
  'Was she not satisfied with Japanese men, a reporter asked. That was not it, she said. “Ethiopia and Japan share the same national spirit.” She wrote a magazine article: “I’m Off to Ethiopia to be Married”. In America, Black newspapers carried the news with joy.',
  'Other people liked it less. A court historian in Tokyo said that a viscount’s daughter needed permission. The foreign ministry told parliament that it had never touched the subject. In Rome, where they had their eye on Ethiopia, officials had been writing worried letters since January.',
  'Masako answered all of them in the Japan Times. “I will go to Ethiopia even in the capacity of a private citizen, if the Imperial Household authorities should disapprove.”',
  'On 3 April another Tokyo paper reported that the wedding was off. It was not the couple who had stopped it, said the paper, but “a certain country”. It meant Italy. Some days later it blamed Ethiopia. Italy blamed the Japanese court. The lawyer blamed his own foreign ministry. Heruy, asked about it the next year, said: “Fairy tales! Goodness knows where they sprang from!” Nobody has ever proved who it was.',
  'In October 1935 Italy invaded Ethiopia. Araya fled, and lived in Bath, in England, and in New York. They say she wrote to him in Bath in 1938. We do not know what she wrote. He went home in 1943. In 1975, after a revolution, he had to flee once more, with his wife. They walked to Kenya. He was 66 or so.',
  'She married, and went into politics. In 1957 a newspaper wrote: “Lady Once Engaged to Prince of Ethiopia Now Seeking Votes”.',
  'In the middle of the 1980s there was famine in Ethiopia, and in Japan people collected money for it. One of them was a woman past seventy. Her name was Masako Yonekura. Once, for ten weeks, Ethiopia had nearly been her home.',
];
export default [
  fol('Tokyo and Addis Ababa, from 1931'),
  pic('e06-wire-left', 10, 18, 322, 165, { fold: true }),
  set(['He chose her by telegram,', 'and she said yes'], 10, 186, 312, 54, 66, { leading: 1.03 }),
  text(T.slice(0, 10), 10, 243, 312, 222, 3, { size: 15.6, leading: 1.375 }),
];
