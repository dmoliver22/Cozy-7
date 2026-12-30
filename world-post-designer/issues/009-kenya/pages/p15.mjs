// Issue 009 · page 15 · GAMES: the whole page is one kanga. Its border is sewn from the nine strips of the story pages, lettered A to I, and is a game.
// Sources (research_notes/V6, 1 and 4; H, story 6):
// - A. C. Hollis, The Nandi (1909), preface p. v: riddles "from children who entered whole-heartedly into the fun"; "in February last" he went through some of
//   his notes with "the chief medicine man of Lumbwa, Ar-ap-Koileke". P. 133: "only asked after dark"; Tongoch, Cho. Plate XIX (Powter). Pages seen.
// - Riddles 1 to 6: M. W. H. Beech, Aids to the Study of Ki-Swahili (1918), pp. 130-131, Mombasa (seen). 7 and 8: Hollis, The Nandi, pp. 136, 138 (seen).
//   9 and 10: Hollis, The Masai (1905), p. 254 (scan text).
// - The lime and the boat: Beech, pp. 126-128, read this session; fifteen doctors, a wall without an opening, a trench, a jinn "on the top of the lime tree".
// - The egg-box game: Rev. A. C. Good on the Fang of Gabon, in S. Culin, Mancala, the National Game of Africa (1896), p. 602 note, read this session.
//   Left out: his exception for a single bean. The end of rule 5 is partly ours. 2,000 games by computer: 48 to 47 per cent.
// - The kanga: University of Illinois, swahiliproverbs.afrst.illinois.edu/kangas.htm (pindo, mji, jina; writing said to be from about 1910, K. H. Essak).
// - Proverbs: W. E. Taylor, African Aphorisms (1891), nos. 412, 304, 557, 448, 527, 70, 532, 86, and 481 across the middle; pages seen.
// Answers are drawn upside down in p15_cloth.py: if the order changes here, change it there. Not printed: that the riddles are Kipchomber's own.
const ASK = `Kipchomber, in the turban, was chief medicine man of the Kipsigis. One February he sat down with an Englishman, A. C. Hollis, who was writing a book about their neighbours, the Nandi, and helped him to go through his notes.
Most of the riddles in that book came from children, “who entered whole-heartedly into the fun”. There is one rule. You may only ask them after dark.
You call out: Tongoch! Everybody answers: Cho! Then you ask.`;
const RIDDLES = `1. The sultan’s tooth makes the world laugh.
2. My house is large and has but one pole.
3. There is fruit in the garden but it is not eaten.
4. Long is my string yet it cannot tie anything up.
5. We are two on a road: nor does one say to the other, “Let us rest.”
6. My servants are forever going: they return not: nor know I whither they go.
7. What is in the cup from which both the thunder-god and ourselves obtain food?
8. I have a hundred children and I support them all. What am I and what are they?
9. I whistle, and they all come running from the forests. What am I?
10. I have two skins, one to lie on and the other to cover myself with. What are they?`;
const LIME = `A man has been ill for many days. Fifteen doctors come, each by his own road, and each says the same: only a sour lime can cure him.
There is one lime tree in the town. It has a stone wall round it, and the wall has no door. Inside the wall is a trench, and the trench has no bridge. In the top of the tree lives its owner, a jinn, who will see nobody and speak to nobody.
You are outside. How do you get the lime?`;
const BOAT = `You must cross a creek with a leopard, a goat and a load of grass. The boat holds the ferryman and one of them. Alone together, the leopard eats the goat, and the goat eats the grass. What goes first?`;
const EGG = `1. Two players. Take a box of twelve. The six cups nearest you are yours. Put four beans in every cup.
2. On your turn, take all the beans out of one of your cups. Drop them one at a time into the cups that follow, to the right and then back along the other side.
3. If your last bean lands on the other side and makes two or three in that cup, you win them all.
4. With twelve beans or more you come right round. Skip the cup that you started from.
5. Stop when nobody can win any more, or when the player to move has no beans. Most beans won is the winner.
All down this coast people play a harder game, bao, on thirty-two holes. This is a simple cousin from the other side of Africa. Dry beans are for playing, not for eating raw.`;
const CLOTH = `This page is a kanga, the cotton cloth that is worn all along the coast. A kanga has a border, a middle, and a line of writing that says what its owner would like to say. The writing, people say, was first added in about 1910 by a trader in Mombasa, Kaderdina Harjee Essak.
Our border is sewn from nine pieces, A to I. Each comes from the foot of a story in this issue, and is made from something in it. Which page is each one from?`;
const HALF1 = `1. When two elephants jostle,
2. The rider of two horses
3. Unless you stop the crack,
4. When the cat goes away,
5. When you mention a snake,
6. A few and a few
7. The tongue
8. Haste, haste,`;
const HALF2 = `a. you will build a wall.
b. get hold of a cudgel.
c. has no bone.
d. that which is hurt is the grass.
e. has no blessing.
f. splits asunder.
g. fills up the measure.
h. the rat holds sway.`;
const A = 34, B = 125, C = 216, W = 82;
const head = (x, y, h, size, text) => ({ add: { type: 'headline', x, y, w: W, h, size, leading: 1.02, text } });
const body = (x, y, w, h, size, text, columns = 1) => ({ add: { type: 'body', x, y, w, h, columns, gutter: 7, size, leading: 1.34, justify: false, dropcap: false, text } });
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'GAMES', sub: 'Played on a cloth, with the answers on their heads' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 427, img: 'p15-cloth', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'image', x: A, y: 61, w: 170, h: 113.5, img: 'p15-kipchomber', fit: 'cover', caption: 'Kipchomber, also called arap Koileke, second from left in the middle row, with his son and his advisers at Mombasa, before 1909. Photograph: Powter.', credit: 'A. C. HOLLIS, THE NANDI · PUBLIC DOMAIN' } },
    { add: { type: 'headline', x: 211, y: 60, w: 90, h: 31, size: 37, leading: 1.02, color: '#B5121B', text: 'Do not ask these\nbefore dark' } },
    body(211, 93, 87, 82, 12.2, ASK),
    body(A, 180, 264, 47, 11.6, RIDDLES, 3),
    head(A, 261, 20, 27, 'The jinn in\nthe lime tree'), body(A, 283, W, 76, 12, LIME),
    head(A, 363, 11, 25, 'The boat for two'), body(A, 376, W, 50, 12, BOAT),
    head(B, 261, 20, 27, 'A whole game\nin an egg-box'),
    { add: { type: 'image', x: B, y: 283, w: W, h: 39, img: 'p15-box', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    body(B, 325, W, 101, 10.4, EGG),
    head(C, 261, 11, 27, 'Whose cloth is it?'), body(C, 274, W, 70, 11.4, CLOTH),
    head(C, 345, 11, 25, 'Finish the proverb'), body(C, 357, 39, 69, 10, HALF1), body(C + 43, 357, 40, 69, 10, HALF2),
  ],
};
