import { fol, flood, set, text, note, pic, rule, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Pudukkottai, 1991-98. P. Sainath, "Where there is a wheel" (Everybody Loves a Good Drought, 1996; ruralindiaonline.org), for Fatima, the camps, the flags and bells, the dealer, the bar, the pots, the 70,000 and his 100,000; L. S. Saraswathi in Paradigms of Learning (Karlekar ed.), pp. 145-148, after Nitya Rao 1998, for how it was later and for Rajamani. Notes: research_notes/new-look/F, section 2.
// Not to say: that 100,000 learned, as fact; that every woman owned one; the author of the song; the veil; that it was the first time a woman rode there.
const L = (t, x, y, w, o = {}) => note(t, x, y, w, o.h ?? 16, { size: 12, color: CREAM, weight: 700, leading: 1.28, ...o });
export default [
  flood(10, 18, 312, 447, RED),
  fol('Pudukkottai, 1992. Plain happiness'),
  set(['“I can’t afford a bicycle.', 'But I hire one every evening', 'just to feel that goodness”.'], 18, 27, 296, 84, 68, { color: CREAM, leading: 1.06 }),
  note('Fatima, schoolteacher', 18, 109.5, 90, 8, { size: 15, color: CREAM, weight: 700 }),
  pic('n13-bicycle', 18, 114, 296, 208.8),
  L('Produce to sell in the next villages.', 106, 124, 52, { h: 12 }),
  L(['A child', 'sits here.'], 174, 194, 28, { h: 12 }),
  L('Flags and a bell, for the ride into town.', 250, 124, 54, { h: 12 }),
  L('Two pots of water, sometimes three. The water could be four kilometres off.', 138.5, 207, 44, { h: 24 }),
  set(['On 8 March 1992 more than 1,500 women rode through Pudukkottai,', 'flags on the handlebars, bells ringing.'], 18, 325.5, 300, 26, 31, { color: CREAM, leading: 1.1 }),
  text([
    '“Of course it’s not economic,” said Fatima, and she gave the reporter a look that made him feel rather stupid. “What money do I make from cycling? I lose money. I can’t afford a bicycle. But I hire one every evening just to feel that goodness, that independence.” She rode for half an hour each time. “There is freedom in cycling,” she said. She was a schoolteacher in Pudukkottai, a poor, dry district in the far south of India.',
    'It had begun as a reading campaign. In 1991 thousands of unpaid teachers set out to teach the district its letters. Most of the pupils were women. The district’s chief officer, Sheela Rani Chunkath, added something to the lessons: cycling. How else would women get from village to village?',
    'In one village they all came to the lesson in their Sunday best. Many who had learned came back to teach the next ones, for nothing. When the ladies’ bicycles ran out they took men’s, and some found them better: you can sit a child on the bar. People made dirty remarks. “I paid no attention,” said Jameela Bibi.',
    'One dealer sold more than four times as many ladies’ bicycles as the year before. He gave out the figure with great caution. For all he knew, the reporter was from the tax office.',
    'Some years later, men still owned nearly all the bicycles in the villages. But they had stopped making jokes about a woman on one. And why did Rajamani, of the village of Manjanviduthi, ride? “I ride a cycle just for fun,” she said. “I put the children on the cycle and give them a ride. I only use it sometimes for work.”',
  ], 18, 355, 296, 107, 3, { size: 15.3, leading: 1.36, gap: 0, gutter: 7, color: CREAM }),
];
