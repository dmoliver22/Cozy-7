// Sources: research_notes/T, 3b. The washing-up: Sunzi suanjing (about AD 400), last chapter, no. 17 (Project Gutenberg 24038), our translation; in the tower there are 15 bowls for meat, 20 for soup, 30 for rice.
// The number trick: the same book, no. 26 and its rule. The riddle sent back: Hong lou meng, ch. 22 (PG 24264, read; H. B. Joly's English compared), our translation: 角 is both "corner" and "horn", 房上 is "on the roof".
// Nursery riddles and the boy: I. T. Headland, Chinese Mother Goose Rhymes (1900), pp. 58 and 88, both pages seen. The board: S. Culin, Korean Games (1895), pp. 100-101; our computer check: thirty positions, two dead ends.
import { fol, head, set, text, note, pic, rule, RED } from '../../../scripts/poster-kit.mjs';
const b = { size: 13.4, leading: 1.3 };
export default [
  fol('The answers are upside down. So is the boy.'),
  pic('n15-bowls', 214, 18, 108, 447),
  head(['She washed 65', 'bowls. How many', '=came to dinner?'], 10, 18, 196, 96, { leading: 1.03 }),
  set('A woman is washing bowls in the river. An official asks her why there are so many. We have guests, she says. How many guests? “I don’t know. Every two of them shared a bowl of rice. Every three shared a bowl of soup. Every four shared a bowl of meat. There are sixty-five bowls.”', 10, 114, 196, 38, 21, { weight: 400, leading: 1.1 }),
  note('From Master Sun’s Arithmetic, a Chinese book of sums some sixteen hundred years old.', 10, 152, 196, 5),
  rule(10, 160, 196),
  pic('n15-board', 10, 166, 94, 94),
  set('Can you trap a friend with two coins?', 110, 165, 96, 28, 31, { color: RED, leading: 1.09 }),
  text(['Two coins each. Put yours on the black circles, and your friend’s on the red.', 'Take turns to slide one coin along a line to the empty place. No line runs along the bottom, so nobody can go that way.', 'If your friend cannot move, you win. Between two careful players it never ends. So be patient, and wait for one careless move.', 'Pong hau k’i, from Canton, was printed in 1895 by Stewart Culin, who collected games.'], 110, 194, 96, 68, 1, { ...b, indent: false, gap: 0.3 }),
  rule(10, 267, 196),
  set('This riddle was sent to the palace. The palace sent it back.', 10, 272, 94, 38, 29, { leading: 1.05 }),
  text(['In one of China’s best-loved novels, The Dream of the Red Chamber, a boy called Jia Huan sends a riddle to his half-sister, the Emperor’s consort. Back comes a eunuch. This one makes no sense, he says. Her ladyship has not guessed it, and she would like to know what it is.', '“Big Brother has only eight corners.', 'Second Brother has only two horns.', 'Big Brother just sits on the bed.', 'Second Brother likes to squat on the roof.”'], 10, 308, 94, 74, 1, { ...b, indent: false, gap: 0.12 }),
  set('Read a friend’s mind with 70, 21 and 15.', 112, 272, 94, 26, 29, { leading: 1.05 }),
  text(['Ask a friend to choose a number from 1 to 105, and keep it secret. Have it divided by three, then by five, then by seven. You are told only what is left over each time.', 'Multiply the first by 70, the second by 21 and the third by 15, and add them up. If that is more than 105, take away 105, and then again if you must. That is the number. (If you get nothing at all, it was 105.)', 'This trick, too, comes from Master Sun’s book.'], 112, 299, 94, 78, 1, b),
  rule(10, 386, 196),
  set('And who are these two?', 10, 391, 94, 14, 27, { leading: 1.05 }),
  text(['“A plum blossom foot, and a pudding face sweet, he’s taller when he’s sitting than when standing on his feet.”', '“A cock’s comb flower he wears on his head. For his clothes he needs neither thimble nor thread.”', 'From the nurseries of Peking, 1900.'], 10, 406, 94, 59, 1, { ...b, indent: false, gap: 0.3 }),
  pic('n15-dog', 112, 392, 54, 71.2),
  note(['BOWLS. Sixty guests: 30 bowls of rice, 20 of soup, 15 of meat. The quick way is to count the cream bowls in the picture, and double them.', 'BROTHERS. A pillow, which in old China was a hard box with eight corners, and the carved beast on the ridge of a roof. Everybody laughed.', 'THESE TWO. The second is a cock. For the first, turn the paper round. The boy has hold of him.'], 170, 392, 36, 73, { rotate: 180, size: 8.4 }),
];
