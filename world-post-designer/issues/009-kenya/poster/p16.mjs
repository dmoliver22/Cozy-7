// Sources: research_notes/next-china.md and V6, 6: A. Stein, Ancient Khotan (Oxford, 1907), vol. I, pp. 229-230, 259-260; vol. II, pl. LXIII. A legend, and Stein calls it one.
// Not said: that the princess was searched; that this is how silk reached the West. The teasers must match what Issue 010 prints: the boy and the paper men, 010-china/research_notes/R; the wife's letter, P.
import { fol, flood, head, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
const small = { size: 13.4, leading: 1.32 };
export default [
  fol('Next month: China'),
  flood(10, 18, 312, 262, RED),
  head(['Nobody dared to search one thing.', 'Look where her servant is pointing.'], 18, 19, 296, 66, { color: CREAM, leading: 1.02 }),
  pic('n16-princess', 18, 69, 296, 141.99),
  note('A painted board from Dandan-Uiliq, in the desert near Khotan: the servant, a basket of cocoons, the princess. Plate from A. Stein, Ancient Khotan, 1907.', 18, 212.5, 296, 5, { color: CREAM }),
  set('No one was allowed to carry silkworms out of China. So when the king of Khotan was to marry a Chinese princess, he sent her a private message. If she wanted silk robes in her new home, she had better bring the worms with her. At the frontier, says the old tale, there was one thing that the chief of the guards did not dare to examine.', 18, 220, 200, 58, 23, { color: CREAM, weight: 400, leading: 1.09 }),
  head('China', 230, 220, 84, 42, { color: CREAM }),
  set('Issue 10. October 2027.', 218, 263, 96, 12, 25, { color: CREAM, align: 'right' }),
  head('Also in China', 10, 286, 60, 16, { color: RED }),
  set('The boy was tied for beheading. Then he shouted that it was not his name.', 10, 306, 100, 62, 34, { leading: 1.06 }),
  set('All night they beat gongs, to keep off men made of paper.', 116, 306, 100, 62, 34, { leading: 1.06, weight: 400 }),
  set('Her letter told her husband that she would sooner be married to a pig.', 222, 306, 100, 62, 34, { leading: 1.06 }),
  rule(10, 372, 312, { thickness: 1 }),
  set('A country a month.', 10, 377, 98, 13, 26), set('Tell us a story.', 117, 377, 98, 13, 26), set('How we know.', 224, 377, 98, 13, 26),
  text(['Sixteen big pages of true stories, sent to you flat, with a map to pin up. Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India and Kenya are out. China is next, and then Australia and Ethiopia.', 'Every issue is made to be kept. Ask for the next one where you found this one. To have a year of it sent to somebody who has read everything, write to us.'], 10, 391, 98, 74, 1, small),
  text(['Do you know a true story that nobody has printed? Have you found a mistake in one of ours? Write to us. We read every letter.', 'We may shorten the ones that we print.'], 117, 391, 98, 74, 1, small),
  text(['Our stories come from the record, wherever it survives: the documents, and the newspapers of the day. Where the sources disagree, we say so. We print legend as legend.',
    'Page 2: Robert Press, Ripples of Hope; Ukombozi Review, 2023. 3: J. H. Patterson, The Man-Eaters of Tsavo; C. H. Stigand, The Land of Zinj; The Standard, Nairobi; PLOS ONE, 2018; Kenya Land Commission, 1934. 4: Hugh Tracey’s notes, International Library of African Music. 5: María Martinón-Torres and others, Nature, 2021. 6: V. E. Fuchs, The Geographical Journal, 1935. 7: Africa Digest and Hansard, 1959. 10: Felice Benuzzi, No Picnic on Mount Kenya. 11: The High Court in London, 5 October 2012. 12: The Mombasa chronicle, in W. F. W. Owen, 1833; Boxer and Azevedo, Fort Jesus. 13: Peter Fullerton, Daily Nation, 2007. 14: Citizen Digital, 2022. 15: The riddles of Beech and Hollis.'], 224, 390, 98, 75, 1, { size: 10, leading: 1.29 }),
];
