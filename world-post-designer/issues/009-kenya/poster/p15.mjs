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
  pic('n15-boat', 134, 66, 186, 186),
  head('Never ask a riddle before dark.', 18, 19, 296, 44, { color: CREAM }),
  set('That was the rule of the Nandi. You call out “Tongoch!” Everybody answers “Cho!” Then you ask. Here are nine, from the Nandi, the Maasai and Mombasa.', 18, 57, 114, 45, 20, { color: CREAM, weight: 400, leading: 1.1 }),
  ...RIDDLES.map(([y, h, n, s]) => [set(n, 18, y, 9, 9, 24, { color: CREAM, weight: 400 }), set(s, 26, y, 106, h, 24, { color: CREAM, leading: 1.09 })]).flat(),
  set('9', 134, 261, 12, 26, 34, { color: CREAM, weight: 400 }), set('I have two skins, one to lie on and the other to cover myself with.', 144, 261, 172, 28, 34, { color: CREAM, leading: 1.06 }),
  note('One of the answers is in the picture: the thin new Moon. Over Kenya it lies on its back, because Kenya is on the equator.', 18, 301.5, 296, 6, { size: 10.6, color: CREAM }),
  set('How do you rob a jinn?', 10, 314, 150, 17, 40),
  text([
    'A man has been ill for days, and only a sour lime can cure him. There is one lime tree in the town. A stone wall goes all the way round it, with no door. Inside the wall is a trench, with no bridge.',
    'In the top of the tree sits the owner, a jinn. He will see nobody and speak to nobody.',
    'You are outside the wall. How do you make him give you a lime?',
    'It is an old puzzle from Mombasa.',
  ], 10, 333, 142, 92, 1, { size: 17, leading: 1.34 }),
  set('You are a water bug. Go!', 166, 314, 156, 17, 40),
  pic('n15-pool', 162, 333, 78, 78),
  text([
    '1. The game is Shisima, said to come from Kenya. The pieces are water bugs. Two players have three beans each, set out as shown.',
    '2. In turn, slide a bug along a line to an empty place, round the edge or into the pool. No jumping.',
    '3. Three in a straight line, one of them in the pool: you have won.',
    '4. Go fast. If nobody slips, nobody wins.',
  ], 243, 334, 79, 92, 1, { size: 14, leading: 1.33, ...list }),
  rule(10, 431, 312),
  note('ANSWERS. Riddles (1 to 6 Swahili, 7 Nandi, 8 and 9 Maasai): 1 the Moon; 2 a mushroom; 3 the stars; 4 a road; 5 a man and his shadow; 6 the water of a river; 7 the pole in the middle of the house, and the poles of the roof; 8 the rain; 9 the bare ground and the sky. The lime: throw a stone at the jinn. He cannot come down, so he will throw the only thing he has at you. Grains of rice on page 12: 5,054, counting the ones underneath.', 10, 436, 312, 26, { rotate: 180, size: 12 }),
];
