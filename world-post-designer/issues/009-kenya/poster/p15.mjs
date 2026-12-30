// Sources: research_notes/V6. Riddles 1 to 6: M. W. H. Beech, Aids to the Study of Ki-Swahili (1918), pp. 130-131, Mombasa; 7: A. C. Hollis, The Nandi (1909), p. 138; 8 and 9: Hollis,
// The Masai (1905), p. 254. "Only asked after dark", Tongoch, Cho: The Nandi, p. 133. The lime: Beech, pp. 126-128. Proverbs: W. E. Taylor, African Aphorisms (1891).
// Shisima: rules as given on Wikipedia, read for the first version of this page; the computer check is ours (1,600 positions). The page read again, 30 December 2026: it gives Kenya, the name ("body of water") and the water bugs, without a source, so no region and no people is named. The Moon's quarter turn: from the equator, facing east, north is to the left.
import { fol, flood, head, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
const list = { indent: false, gap: 0.24, hang: 1.05, hyphens: false };
const L = 24 * 1.09 * 0.3528, G = 2.0; let y0 = 104;
const RIDDLES = [['The sultan’s tooth makes the world laugh.', 2], ['My house is large and has but one pole.', 2], ['There is fruit in the garden, but it is not eaten.', 2], ['Long is my string, yet it cannot tie anything up.', 2],
  ['We are two on a road: nor does one say to the other, “Let us rest.”', 3], ['My servants are forever going: they return not, nor know I whither they go.', 3], ['I have a hundred children, and I support them all.', 2], ['I whistle, and they all come running from the forests.', 2]]
  .map(([s, n], i) => { const y = y0; y0 += n * L + G; return [y, n * L + 3, String(i + 1), s]; });
export default [
  fol('As long as you like. After sunset.'),
  flood(10, 18, 312, 291),
  pic('n15-moon', 134, 66, 186, 186),
  head('Never ask a riddle before dark.', 18, 19, 296, 44, { color: CREAM }),
  set('That was the rule of the Nandi. You call out “Tongoch!” Everybody answers “Cho!” Then you ask. Here are nine, from the Nandi, the Maasai and Mombasa.', 18, 57, 114, 45, 20, { color: CREAM, weight: 400, leading: 1.1 }),
  ...RIDDLES.map(([y, h, n, s]) => [set(n, 18, y, 9, 9, 24, { color: CREAM, weight: 400 }), set(s, 26, y, 106, h, 24, { color: CREAM, leading: 1.09 })]).flat(),
  set('9', 134, 261, 12, 26, 34, { color: CREAM, weight: 400 }), set('I have two skins, one to lie on and the other to cover myself with.', 144, 261, 172, 28, 34, { color: CREAM, leading: 1.06 }),
  note('One of the answers is in the picture. The Moon as it comes up over Kenya. Picture: NASA Goddard Space Flight Center.', 18, 302.5, 296, 5, { color: CREAM }),
  set('How do you rob a jinn?', 10, 314, 104, 13, 27),
  text([
    'A man has been ill for days, and only a sour lime can cure him. There is one lime tree in the town. A stone wall goes all the way round it, with no door. Inside the wall is a trench, with no bridge.',
    'In the top of the tree sits the owner, a jinn. He will see nobody and speak to nobody.',
    'You are outside the wall. How do you make him give you a lime?',
  ], 10, 328, 98, 66, 1, { size: 13.4, leading: 1.31 }),
  set('Why is this Moon lying down?', 10, 396, 104, 13, 24),
  pic('n15-moon-nairobi', 72, 409.5, 16, 16), pic('n15-moon-london', 92, 409.5, 16, 16), note('Nairobi', 72, 426.3, 16, 5, { size: 8.5 }), note('London', 92, 426.3, 16, 5, { size: 8.5 }),
  text('Because this is the view from the equator. The farther north you live, the more upright it comes up. Over Nairobi the thin new Moon lies down too, like a boat.', 10, 409, 58, 35, 1, { size: 11.4, leading: 1.26 }),
  set('You are a water bug. Go!', 117, 314, 100, 13, 27),
  pic('n15-pool', 129, 325, 74, 74),
  text([
    '1. The game is Shisima, said to come from Kenya. The pieces are water bugs. Two players have three beans each, set out as shown.',
    '2. In turn, slide a bug along a line to an empty place, round the edge or into the pool. No jumping.',
    '3. Three in a straight line, one of them in the pool: you have won.',
    '4. Go fast. If nobody slips, nobody wins.',
  ], 117, 400, 98, 44, 1, { size: 11, leading: 1.25, ...list }),
  set('Finish these proverbs.', 224, 314, 98, 13, 27),
  text(['1. When two elephants jostle,', '2. The rider of two horses', '3. Unless you stop the crack,', '4. When the cat goes away,', '5. When you mention a snake,', '6. A few and a few', '7. The tongue', '8. Haste, haste,'], 224, 329, 50, 84, 1, { size: 12.2, leading: 1.26, ...list, gap: 0.45 }),
  text(['a. you will build a wall.', 'b. get hold of a cudgel.', 'c. has no bone.', 'd. that which is hurt is the grass.', 'e. has no blessing.', 'f. splits asunder.', 'g. fills up the measure.', 'h. the rat holds sway.'], 276, 329, 46, 84, 1, { size: 12.2, leading: 1.26, ...list, gap: 0.45 }),
  text('Eight Swahili proverbs, collected by W. E. Taylor at Mombasa and printed in 1891, cut in half. So what becomes of the man with two horses?', 224, 423, 98, 18, 1, { size: 11.4, leading: 1.28 }),
  rule(10, 445, 312),
  note('ANSWERS. Riddles (1 to 6 Swahili, 7 Nandi, 8 and 9 Maasai): 1 the Moon; 2 a mushroom; 3 the stars; 4 a road; 5 a man and his shadow; 6 the water of a river; 7 the pole in the middle of the house, and the poles of the roof; 8 the rain; 9 the bare ground and the sky. The lime: throw a stone at the jinn. He cannot come down, so he will throw the only thing he has at you. Proverbs: 1 d, 2 f, 3 a, 4 h, 5 b, 6 g, 7 c, 8 e. Grains of rice on page 12: 5,054.', 10, 448, 312, 16, { rotate: 180, size: 9 }),
];
