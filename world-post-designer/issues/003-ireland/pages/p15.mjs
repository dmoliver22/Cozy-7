// Issue 003 · page 15 · GAMES & ACTIVITIES: word search, quiz, road bowling, ogham. Facts: research_notes/warm-hurling-song-shorts-almanac.md §D.

const quiz = `Every answer is somewhere in this issue. Five easy, six harder, four for the experts. Answers at the foot of the page.
1. On what date in 1907 was the safe in the Bedford Tower found open, and how many days later did the King arrive?
2. What was in Clonycavan Man's hair, and where had it come from?
3. Which bird did Sir Hugh Beaver miss on 10 November 1951, and what did the argument that followed produce?
4. What was the toll on the Ha'penny Bridge when it opened, and in what year was it abolished?
5. To what did Captain Wynne compare the women and children in the turnip fields of Clare Abbey?
6. How much Choctaw money did the New York relief committee record receiving in 1847?
7. How wide could the antlers of a giant deer span?
8. What is the nearest living relative of the giant deer?
9. On what date was the battering ram first used at Kilrush, and at whose house?
10. For about how many minutes does the midwinter sun light the chamber at Newgrange?
11. How far did Tom Crean walk alone in February 1912, and what did he have to eat?
12. How many people were living on the Great Blasket on the day it was left, and how many of them were women?
13. How many separate pieces make up the Ardagh Chalice?
14. In hurling, how many points is a scoreboard reading 2-17, and which flag goes up for a goal?
15. What did the Armagh Observatory register say for 6 January 1839?

Scoring, on your honour. Twelve or more: you may set next month's. Eight to eleven: respectable, and you read the ledger. Under eight: read the issue again, which was the idea. No prizes, apart from knowing.`;

const bowling = `On the back roads of County Cork and County Armagh, and almost nowhere else on earth, people throw an iron ball along the road and bet on it. Road bowling is the simplest game in this issue and the hardest to explain to the police.
The ball, called the bowl in Cork and the bullet in Armagh, is solid iron, 28 ounces, about 18 centimetres round, and sits in the palm like a small cannonball. The course is a stretch of ordinary country road, usually two or three kilometres with bends in it, and the aim is to get the bowl from the start to the finishing line in the fewest throws. If two players reach the line in the same number of throws, whoever's last bowl travels farthest past it wins.
Each throw is taken from a chalk mark, the butt, drawn where the previous bowl stopped; in Armagh the mark is often a tuft of grass. Step over it before the bowl leaves your hand and you have broken butt, and the throw counts for nothing. The thrower's helper, the road shower, walks up the road ahead and drops a sop of grass on the spot where the bowl should first land to take the best line; a good thrower splits the sop. At a bend you do not follow the road. You loft the bowl through the air over the corner, and if it comes down in a field the throw is lost and taken again from the butt.
Cork players run up and whirl the arm over like a fast bowler; Armagh players throw underarm off a run. Both shout "Fág an bealach!", clear the way, and the spectators, who line the ditches and have money on it, clear it. A match is a score, from the twenty throws it once allowed, and to be a full throw ahead is to have a bowl of odds. The game is at least three hundred years old; one theory brings it in with Dutch soldiers in the 1690s. Ból Chumann na hÉireann, the governing body, was founded at Enniskeane in West Cork in 1954; Cork and Armagh first met for the All-Ireland in 1963, and the champions are called the King and Queen of the Roads. Mick Barry of Cork, who died in 2014, won eight All-Irelands and once lofted a bowl clean over the Chetwynd viaduct outside the city. You can play with a cricket ball on any quiet lane, counting throws. Mind the traffic, and the hedge.`;

const answers = `Answers. 1. Saturday 6 July 1907; four days later, on 10 July (pages 1 and 2). 2. A dressing of plant oil and pine resin, from trees of south-western France or northern Spain (page 1). 3. A golden plover, on the North Slob in Wexford; the Guinness Book of Records (page 3). 4. A halfpenny; 1919 (page 3). 5. "A flock of famishing crows" (page 4). 6. $170; a frontier newspaper reported $710 subscribed (page 4). 7. Up to about 3.6 metres (page 5). 8. The fallow deer (page 5). 9. 18 July 1888, at Michael Cleary's house at Carrowdoty (page 6). 10. About seventeen (page 7). 11. Thirty-five miles; a few biscuits and a stick of chocolate (page 10). 12. Twenty-one; four of them women (page 11). 13. 354 (page 12). 14. Twenty-three; the green flag (page 12). 15. "Tremendous gale in the night" (page 13).
Write your name in ogham: the chart at the left gives the twenty letters of the oldest Irish alphabet, cut into the edges of standing stones in the fourth to sixth centuries, mostly in Cork and Kerry, where about 400 of them survive. Each letter is a group of one to five strokes set to the right of a line, to the left of it, across it, or notched on it. Start at the bottom and read upwards; a stone that runs out of room continues over the top and down the other side. Nearly every stone says the same thing, the name of a man and of his father.
There is no P in the old alphabet, and no J, V, W, X or Y: use the nearest sound, B for P, I for J or Y, F for V or W. A C does for K, and Q is a letter of its own. Mark the beginning and end of your name with the feather-shaped arrow the stone-cutters used. A name of six letters takes about a span of stone, which is why the kings of Munster kept theirs short.`;

export default {
  template: 'games',
  section: 'GAMES & ACTIVITIES',
  wordsearch: [{
    title: 'WORD SEARCH: FOURTEEN WORDS ENGLISH OWES TO IRISH',
    intro: 'Find them forwards, backwards, up, down and diagonally. Galore is go leor, enough; whiskey is uisce beatha, the water of life; banshee is bean sí, the woman of the fairy mound; tory is tóraidhe, an outlaw, an insult thrown at the court party in 1681 that stuck. Boycott is a Mayo land agent (page 3). Smithereens is the doubtful one: Irish smidirín and the English word are so alike that the dictionaries cannot say which borrowed from which.',
    words: 'GALORE, WHISKEY, BROGUE, BOG, BANSHEE, SHAMROCK, SLEW, BOYCOTT, LEPRECHAUN, COLLEEN, POTEEN, KEEN, TORY, SMITHEREENS',
    size: 13
  }],
  kicker: ['THE IRELAND QUIZ: FIFTEEN QUESTIONS'],
  body: [quiz, bowling, answers],
  sectionhead: [null, { text: 'HOW TO PLAY: ROAD BOWLING' }],
  image: [{ img: 'p15-bowling', treatment: 'none',
    caption: 'A score on a country road: the butt where the last bowl stopped, the road shower dropping a sop of grass on the line, and a bowl lofted over the bend. Drawn for this issue.',
    credit: 'DRAWING: THE WORLD POST' }],
  stat: [{ number: '28', unit: 'ounces', label: 'of solid iron, about 18 centimetres round: the bowl. The course is two or three kilometres of road; the fewest throws wins.' }],
  _layout: [
    { find: { type: 'image', nth: 0 }, set: { h: 86 } },
    { remove: { type: 'stat', nth: 0 } },
    { add: { type: 'image', x: 10, y: 358, w: 101.33, h: 103, img: 'p15-ogham', treatment: 'none', fit: 'contain',
      caption: 'The ogham alphabet: four groups of five letters, read from the bottom up, after McManus (1991).',
      credit: 'DRAWING: THE WORLD POST' } }
  ]
};
