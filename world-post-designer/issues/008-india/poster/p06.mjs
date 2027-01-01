import { fol, set, text, pic, RED } from '../../../scripts/poster-kit.mjs';
// Lakshmibai Tilak, Sankshipta Smritichitre (Bombay 1940; she died in 1936): the inkpot pp. 31-32, the month pp. 45-51, the baptism and her brother pp. 54-55; read on the page: 31, 32. The blow: I Follow After (tr. E. J. Inkster, 1950) pp. 108-109. The poem for twenty-five rupees: J. C. Winslow, Narayan Vaman Tilak, 1923, pp. 43-44. Notes: research_notes/new-look/E, story 1.
// Not to say: that anyone's religion won; that he never hurt her; an exact year for the inkpot; "one of the funniest books in Marathi" as our own judgement.
const P = [
  'There was one rupee left in the house and nothing to eat. It was in Nagpur, in the middle of India, in the early 1890s. Lakshmibai Tilak sent her husband to the bazaar for rice. He was back at once, smiling, and he had no rice. From his pocket he took a pretty glass inkpot, and set it down in front of her.',
  '“Look! What a beautiful inkpot!”',
  '“And now? Shall I put the inkpot on to cook?”',
  'He picked it up, marched upstairs, threw it out of the window into the street and shouted down to her: “You do not understand psychology!”',
  'She did not, she wrote when she was old, and she still did not. She supposed that the wife of Socrates had not understood it either.',
  'Narayan Tilak was a poet. He sat down and in two hours wrote a poem that brought in twenty-five rupees. They had been married since she was eleven. He gave away whatever came into his hands, and when he had nothing he borrowed. He made the debts, she said, and she paid them.',
  'Once he vanished for a month, and left her without a coin to look after a servant, a monkey, herself and a small boy. She told the milkwoman that she could not pay. The milkwoman put two rupees down in front of her, and went on bringing milk. One of the two rupees bought a telegram: his wife was ill. He was there the next day. Ill with what?',
  '“I twisted my foot.”',
  'It was not always funny. One night she followed him to see where he went. He chased her home, and she bolted herself in. When she opened the door, he hit her. The next day he saw her back, and was ashamed.',
  'He had been going to read the Bible with a European. In February 1895 he was baptised in Bombay. He had not told her, and it broke their household apart: in a family like hers, nobody could eat with him now. Her brother came to break the news, and began with the faithful wives of the scriptures. She cut him short.',
  '“I know all the scriptures,” she said. “He is alive, isn’t he? Tell me that first.”',
];
export default [
  fol('Nagpur, in the early 1890s. A marriage in two telegrams'),
  pic('n06-inkpot', 10, 18, 322, 447, { fold: true }),
  set(['She gave', 'him their', 'last rupee', 'for rice.', 'He came', 'home with', 'an inkpot.'], 10, 19, 176, 200, 75, { leading: 1.05 }),
  text(P.slice(0, 8), 10, 223, 170, 212, 2, { size: 16.4, leading: 1.36, indent: true, gutter: 7 }),
  set(['“Shall I', 'put the', 'inkpot on', 'to cook?”'], 222, 202, 100, 76, 44, { color: RED, leading: 1.07 }),
  text(P.slice(8), 222, 279, 92, 157, 1, { size: 16.4, leading: 1.36, indent: true }),
];
