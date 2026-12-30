// Sources: research_notes/next-china.md and V6, 6: A. Stein, Ancient Khotan (Oxford, 1907), vol. I, pp. 229-230, 259-260; vol. II, pl. LXIII. A legend, and Stein calls it one.
// Not said: that the princess was searched; that this is how silk reached the West. The teasers must match what Issue 010 prints: the boy and the paper men, 010-china/research_notes/R; the wife's letter, P.
import { fol, flood, head, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
const small = { size: 13.4, leading: 1.32 };
export default [
  fol('Next month: China'),
  flood(10, 18, 312, 262, RED),
  head(['Nobody dared search the princess.', 'Look where her servant is pointing.'], 18, 19, 296, 78, { color: CREAM }),
  pic('p16-princess', 18, 82, 296, 75.9),
  note('A board painted at Dandan-Uiliq, in the desert near Khotan. From left: the servant, a basket of cocoons, the princess, a god with four arms, a woman at a loom. Plate from A. Stein, Ancient Khotan, 1907.', 18, 160, 296, 5, { color: CREAM }),
  set('No one was allowed to carry silkworms out of China. So when the king of Khotan was to marry a Chinese princess, he sent her a private message. If she wanted silk robes in her new home, she had better bring the worms with her. At the frontier, says the old tale, there was one thing that the chief of the guards did not dare to examine.', 18, 174, 196, 100, 29, { color: CREAM, weight: 400, leading: 1.08 }),
  head('China', 222, 176, 92, 62, { color: CREAM }),
  set('Issue 010. October 2027.', 218, 262, 96, 12, 25, { color: CREAM, align: 'right' }),
  head('Also in China', 10, 286, 60, 16, { color: RED }),
  set('The boy was tied for beheading. Then he shouted his real name.', 10, 306, 100, 62, 34, { leading: 0.98 }),
  set('All night they beat gongs, to keep off men made of paper.', 116, 306, 100, 62, 34, { leading: 0.98, weight: 400 }),
  set('She wrote to tell her husband that she would sooner be married to a pig.', 222, 306, 100, 62, 34, { leading: 0.98 }),
  rule(10, 372, 312, { thickness: 1 }),
  set('A country a month.', 10, 377, 98, 13, 26), set('Tell us a story.', 117, 377, 98, 13, 26), set('How we know.', 224, 377, 98, 13, 26),
  text(['Sixteen big pages of true stories, sent to you flat, with a map to pin up. Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India and Kenya are out. China is next, and then Australia and Ethiopia.', 'Every issue is made to be kept. Subscriptions, and gifts for somebody who has read everything, are on our website.'], 10, 391, 98, 74, 1, small),
  text(['We read every letter. If you know a true story that we have missed, or find a mistake in one of ours, write to us at the address on our website. We may shorten the letters that we print.'], 117, 391, 98, 74, 1, small),
  text(['Every story comes from the record: the documents where they survive, and the newspapers of the day. Where the sources disagree, we say so. We print legend as legend.',
    'Our chief sources for this issue were Robert Press, Ripples of Hope; Hugh Tracey’s notes in the International Library of African Music; V. E. Fuchs in The Geographical Journal, 1935; Africa Digest and Hansard, 1959; Felice Benuzzi, No Picnic on Mount Kenya; the High Court in London, 5 October 2012; and Boxer and Azevedo, Fort Jesus.'], 224, 391, 98, 74, 1, { size: 11.2, leading: 1.31 }),
];
