// Issue 009 · page 15 · GAMES: the whole page is one kanga. Its border is sewn from the nine strips of the story pages, lettered A to I, and is a game.
// Sources (research_notes/V6, 1 and 4; H, story 6):
// - A. C. Hollis, The Nandi (1909), preface p. v: riddles "from children who entered whole-heartedly into the fun"; "in February last" he went through some of
//   his notes with "the chief medicine man of Lumbwa, Ar-ap-Koileke". P. 133: "only asked after dark"; Tongoch, Cho. Plate XIX (Powter). Pages seen.
// - Riddles 1 to 6: M. W. H. Beech, Aids to the Study of Ki-Swahili (1918), pp. 130-131, Mombasa (seen). 7 and 8: Hollis, The Nandi, pp. 136, 138 (seen).
//   9 and 10: Hollis, The Masai (1905), p. 254 (scan text).
// - The lime: Beech, pp. 126-128, read this session; fifteen doctors, a wall without an opening, a trench, a jinn "on the top of the lime tree".
// - Shisima: C. Zaslavsky, Math Games & Activities from Around the World (1998): "Children in western Kenya play a three-in-a-row game called Shisima", "a body of
//   water", "imbalavali or water bugs", moved fast (publisher's text, via search); Tiriki: paukwa.or.ke (via search); board, start, moves, draw: the Wikipedia article,
//   read. We played it out by computer (1,600 positions): neither side can force a win. It replaced a game from Gabon after the first review.
// - Who said it: pages 2, 4, 5, 7, 10 and 12 of this issue, where each line has its source.
// - Proverbs: W. E. Taylor, African Aphorisms (1891), nos. 412, 304, 557, 448, 527, 70, 532, 86, and 481 across the middle; pages seen.
// Answers are drawn upside down in p15_cloth.py: if the order changes here, change it there. Not printed: that the riddles are Kipchomber's own.
const ASK = `Kipchomber, in the turban, was chief medicine man of the Kipsigis. One February he sat down with an Englishman, A. C. Hollis, who was writing a book about their neighbours, the Nandi, and helped him to go through his notes.
The Nandi riddles in that book came from children, “who entered whole-heartedly into the fun”. There is one rule. You may only ask them after dark.
You call out: Tongoch! Everybody answers: Cho! Then you ask.`;
const MOMBASA = `1. The sultan’s tooth makes the world laugh.
2. My house is large and has but one pole.
3. There is fruit in the garden but it is not eaten.
4. Long is my string yet it cannot tie anything up.
5. We are two on a road: nor does one say to the other, “Let us rest.”
6. My servants are forever going: they return not: nor know I whither they go.`;
const NANDI = `7. What is in the cup from which both the thunder-god and ourselves obtain food?
8. I have a hundred children and I support them all. What am I and what are they?`;
const MAASAI = `9. I whistle, and they all come running from the forests. What am I?
10. I have two skins, one to lie on and the other to cover myself with. What are they?`;
const LIME = `A man has been ill for many days. Fifteen doctors come, each by his own road, and each says the same: only a sour lime can cure him.
There is one lime tree in the town. It has a stone wall round it, and the wall has no door. Inside the wall is a trench, and the trench has no bridge. In the top of the tree lives its owner, a jinn, who will see nobody and speak to nobody.
You are outside. How do you get the lime?`;
const LINES = `1. “I stopped because it gave me a shock.”
2. “We regret causing you this bother.”
3. “How could it be my virtuous power which brought this about?”
4. “I may as well not plant another tree.”
5. “Since I have someone to do this for me, I went for a walk.”
6. “If they are coming tomorrow, they may as well come today.”`;
const PEOPLE = `a. A governor
b. Kamoya Kimeu
c. An emperor
d. Wangari Maathai
e. Richard Turere
f. Felice Benuzzi`;
const POOL = `Children in western Kenya call this game Shisima. The word is Tiriki, and means a body of water: the pool in the middle. The pieces are imbalavali, water bugs.`;
const BUGS = `1. Two players, three beans or coins each. Set them out on the rings, red against black.
2. Take turns. Slide one bug along a line to the next empty place, round the edge or into the pool. No jumping.
3. Three in a straight line, one of them in the pool, and you have won.
4. If you both keep making the same moves, call it a draw.`;
const FAST = `Go as fast as a water bug. If nobody slips, nobody wins: a computer played it out for us.`;
const CLOTH = `This whole page is a kanga, the cloth that talks on page 6, and the line across the middle is what it says.
Its border is sewn from nine pieces, A to I. Each comes from the foot of a story in this issue, and is made from something in it. Which page is each one from?`;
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
const body = (x, y, w, h, size, text, more = {}) => ({ add: { type: 'body', x, y, w, h, columns: 1, gutter: 7, size, leading: 1.34, justify: false, dropcap: false, text, ...more } });
const list = (x, y, w, h, size, text, more = {}) => body(x, y, w, h, size, text, { indent: false, gap: 0.22, hang: 1.02, hyphens: false, ...more });
const from = (x, w, text) => ({ add: { type: 'kicker', x, y: 175, w, h: 5, color: '#B5121B', style: 'plain', text } });
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'GAMES', sub: 'Played on a cloth, with the answers on their heads' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 427, img: 'p15-cloth', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'image', x: A, y: 58, w: 170, h: 113.5, img: 'p15-kipchomber', fit: 'cover', caption: 'Kipchomber, also called arap Koileke, second from left in the middle row, with his son and his advisers at Mombasa, before 1909. Photograph: Powter.', credit: 'A. C. HOLLIS, THE NANDI · PUBLIC DOMAIN' } },
    { add: { type: 'headline', x: 211, y: 59, w: 90, h: 31, size: 37, leading: 1.02, color: '#B5121B', text: 'Do not ask these\nbefore dark' } },
    body(211, 92, 87, 82, 12, ASK),
    from(A, 134, 'RIDDLES FROM MOMBASA'), list(A, 182, 134, 47, 11, MOMBASA, { columns: 2, gutter: 6 }),
    from(174, 60, 'FROM THE NANDI'), list(174, 182, 60, 47, 11, NANDI),
    from(240, 60, 'FROM THE MAASAI'), list(240, 182, 60, 47, 11, MAASAI, { hang: 1.45 }),
    head(A, 261, 20, 27, 'The jinn in\nthe lime tree'), body(A, 282, W, 67, 11, LIME),
    head(A, 349, 11, 25, 'Who said it?'), list(A, 361, W, 48, 10, LINES, { gap: 0.15 }), list(A, 410.5, W, 16, 10, PEOPLE, { columns: 2, gutter: 4, gap: 0 }),
    head(B, 261, 11, 27, 'Catch the water'),
    body(B, 273, W, 21, 10, POOL, { hyphens: false }),
    { add: { type: 'image', x: B, y: 295, w: W, h: 72, img: 'p15-shisima', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    list(B, 369.5, W, 46.5, 10, BUGS, { gap: 0.12 }), body(B, 416, W, 11, 10, FAST),
    head(C, 261, 11, 27, 'Whose cloth is it?'), body(C, 273, W, 50, 11.6, CLOTH),
    head(C, 325, 11, 25, 'Finish the proverb'), list(C, 338, 39, 88, 11, HALF1, { gap: 0.4 }), list(C + 42, 338, 40, 88, 11, HALF2, { gap: 0.4 }),
  ],
};
