import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// The long story, pages 6 and 7. Sources: F. Costantino, Modern Asian Studies 59(1), 2025 (CC BY 4.0), pp. 212-233 and nn. 28, 38-44, 93-97, 124; Heruy Welde Selassie's Amharic book on Japan, 1932, scans 40-43 and 162-169 (Fesseha Atlaw collection, archive.org); Manchuria Daily News, 22 Jan 1934. Notes: research_notes/E, 1.
// Not to say: prince, nephew, heir; hundreds of applicants; that Italy or Mussolini forbade it; a love story.
export const T = [
  'The telegram came to Tokyo on 19 January 1934. In Addis Ababa, Araya Abebe had looked through about twenty photographs of women he had never met. His first choice, said the telegram, was Masako Kuroda.',
  'She was 21. Her father was a viscount without much money, and for four years of her childhood she had lived with other people because of it. Her family had tried to stop her. Now her face was in the paper, next to the telegram.',
  'Then the post came, dozens of letters a day. People wanted to be her nurse, her maid, her bodyguard. Some wrote in blood. She was sent silk, and red beans, and for Girls’ Day a set of dolls. Some other dolls had her face, and his. The papers called Araya a prince, which he was not. She bought a Bible, because he was a Christian.',
  'He was a young relation of Ethiopia’s emperor. Ethiopia was one of the last countries in Africa that Europe did not rule. Japan was strong, and nobody ruled it either. So in 1931 the foreign minister, Heruy, had gone to have a look at it, and Araya was allowed to come along.',
  'One evening in Tokyo their host, a lawyer called Tomoyoshi Sumioka, had a wish. Would his guests please put on Japanese clothes and have their picture taken before supper? They did it to please him. That is the photograph on the next page. Afterwards the lawyer wrote Heruy a letter to prove that Ethiopians and Japanese were brothers. Ethiopia had Gondar. Japan had people called Gondo. He was afraid, he added, that this was far from being certain. Heruy printed it all.',
  '“Already on the ship back home,” Araya remembered later, “I was secretly thinking how I wished a Japanese lady as a wife.” He asked the lawyer to find her. In May 1933 a newspaper told its readers what was wanted: a Japanese woman, beautiful, fluent in English, between 19 and 24. Some of those who wrote in did not tell their parents.',
  'Was she not satisfied with Japanese men, a reporter asked Masako. That was not it, she said. “Ethiopia and Japan share the same national spirit.” She wrote a magazine article: “I’m Off to Ethiopia to be Married”. In America, Black newspapers carried the news with joy.',
  'Other people liked it less. A court historian said that a viscount’s daughter needed permission. In Rome, where they had their eye on Ethiopia, a senior official sent a worried letter to four embassies.',
  'Masako gave her answer in the Japan Times. “I will go to Ethiopia even in the capacity of a private citizen, if the Imperial Household authorities should disapprove.”',
  'On 3 April 1934 another Tokyo paper reported that the wedding was off. It was not the couple who had stopped it, said the paper, but “a certain country”. It meant Italy. Some days later it blamed Ethiopia. Italy blamed the Japanese court. The lawyer blamed his own foreign ministry. Heruy, asked about it the next year, said: “Fairy tales! Goodness knows where they sprang from!” Nobody has ever proved who it was.',
  'In October 1935 Italy invaded Ethiopia. Araya fled, and lived in Bath, in England, and in New York. They say Masako wrote to him in Bath in 1938. We do not know what she wrote. He went home in 1943. In 1975, after a revolution, he had to flee once more, with his wife. They walked to Kenya. He was 66 or so.',
  'Masako married too, and went into politics. In 1957 a newspaper wrote: “Lady Once Engaged to Prince of Ethiopia Now Seeking Votes”. She and Araya never met.',
  'In the middle of the 1980s there was famine in Ethiopia, and in Japan people collected money for it. One of them was a woman past seventy. Her name was Masako Yonekura. Once, for ten weeks, Ethiopia had nearly been her home.',
];
export default [
  fol('Tokyo and Addis Ababa, 1934'),
  pic('e06-wire-left', 10, 18, 322, 165, { fold: true }),
  set(['He chose her by telegram,', 'and she said yes'], 10, 186, 312, 54, 66, { leading: 1.03 }),
  text(T.slice(0, 9), 10, 243, 312, 222, 3, { size: 17, leading: 1.375 }),
];
