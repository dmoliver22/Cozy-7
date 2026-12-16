// Issue 004 · page 7 · INVENTED HERE: rubber and the ballgame.
// Sources: research_notes/verify-p6-p7.md §7.1–7.9, plus:
//   Read directly: Ortiz Ceballos, Rodríguez & Mora, "Los instrumentos de molienda de El Manatí", Arqueología 51 (INAH, 2016),
//   abstract and PDF (the hill like an island among lagoons; springs; hematite reddening the water, "as if the hill bleeds";
//   anaerobic mud preserving wooden figures, seeds and rubber balls with jadeite and serpentine axes; an offering of six balls,
//   the largest 30 cm, among 46 axes; one ball with red hematite paint, leaves perhaps of the rubber tree under another;
//   earliest deposits C14 1730–1400 BC). Sahagún, Robredo ed. 1938 (Wellcome OCR): vol. 2 Libro VIII cap. X (balls of ulli kept
//   by a page, solid, "salta como pelota de viento"; good players before the lord against other nobles; the stakes; the court's
//   walls, line and rings; no hands; gloves and leather belt; game given up as suspected of idolatry), vol. 3 §10 (ulli a black
//   gum from a tree, towards the sunrise; rubber sandals), vol. 1 Libro II cap. XXXIV (four captives killed in the teotlachco).
//   The Weiditz caption, transcribed from the Commons scan of GNM Hs. 22474 ff. 10–11. Met records 318990, 316267, 749344.
//   Attributed, not checked at source: Weiditz in Spain 1528–29 and Cortés's players (en.wikipedia citing Classen 2004 and
//   de la Garza & Izquierdo 1980); "Olmec" from olli (en.wikipedia citing Diehl 2004); Hosler et al., Science 1999 (MIT team;
//   latex with morning-glory juice); Paso de la Amada about 3,400 years (title of Hill, Blake & Clark, Nature 1998);
//   ulama in Sinaloa (Leyenaar 2001), worded as surviving "into modern times", with no claim about today.
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W1 = 48.67, W2 = 101.33, W3 = 154, W4 = 206.67;

const story = `In 1528 a German artist named Christoph Weiditz, travelling in Spain, watched two men from Mexico play a game he had never seen. He drew them crouching low, with a pale ball hanging in the air between them, and wrote beside the picture what he could make of it. The Indians, he wrote, play with a blown-up ball, striking it with the backside and never touching it with their hands, and they wear a hard leather over the backside to take the rebound, and leather gloves.
He was right about the hands and the leather. He was wrong about the air. The ball was solid. It was made of rubber, which hardly anyone in Europe had seen, and it bounced as if it were full of wind. The players had come over with Hernán Cortés, who brought them to Spain to show the emperor Charles V. Their game was already very old.
At El Manatí, in the south of Veracruz, a hill rises from the plain like an island among lagoons, with springs at its foot. Iron ore in the ground stains the spring water red, so that the hill seems to bleed. People treated the place as sacred and left offerings in its waters: polished axes of jade and other fine stone, figures carved in wood, seeds, and balls of rubber. The waterlogged mud kept what would normally have rotted away. In one offering the excavators found six balls, the largest 30 centimetres across, among forty-six fine stone axes. One still had traces of red paint on it, and under another lay leaves that may be from a rubber tree. The oldest layers at the spring have been dated by radiocarbon to between about 1700 and 1400 BC. Three and a half thousand years ago, people on this coast were already making rubber balls, and giving them to their gods. To the archaeologists who found them, they showed that the ball game was an Olmec idea, and a very old one.
Rubber comes from the milky sap of a tree. The Aztecs called it ulli, and the friar Bernardino de Sahagún, who spent decades in the 1500s writing down what Nahua elders told him, described it as a black gum from a tree of the same name that grew in the country towards the sunrise. The Aztecs called the people of that coast the Olmeca, from olli, rubber: the rubber people. Archaeologists later borrowed the name for the far older civilisation of the same coast, whose own name for itself is lost.
Sap alone makes a sticky, weak rubber. In 1999 a team at MIT led by the archaeologist Dorothy Hosler reported in the journal Science that the makers mixed it with juice from a morning-glory vine, turning it into firm, springy rubber, long before Charles Goodyear learned to cure rubber with sulphur in 1839. People made sandals of it too, Sahagún says.
He also described the game as the lords had played it. The court, called tlachtli, was two walls twenty or thirty feet apart and forty or fifty feet long, plastered white like the floor, and about a man and a half high. A line ran across the middle. Halfway along, set into each wall and facing each other, were two stones like millstones, each with a hole just wide enough for the ball. Whoever put the ball through won the game. The players never used their hands. They struck the ball with the hips and backside, and wore gloves and a leather belt to take the blows.
A lord’s own balls were kept for him by a page, and good players played before him against teams of other nobles. The stakes could be enormous: gold and jade, turquoise, rich cloaks and feather capes, loads of cacao, slaves, maize fields and houses.
Courts are far older than the Aztecs. One at Paso de la Amada, near the Pacific coast of Chiapas, has been dated to about 3,400 years ago, and clay figures of players, like the two on this page, were made across Mexico for centuries.
People often say that the losers were sacrificed. The old accounts are more careful. Sahagún did record that at one great festival in Tenochtitlan four captives were killed in the ball court of the temple precinct. But in his account of the game itself he writes only of what was won and lost, and nothing there says that the players who lost were killed.
After the conquest the game was given up, Sahagún says, because it was suspected of idolatry. It did not vanish. A version called ulama, still struck with the hip, survived into modern times in Sinaloa, in the north-west.
Weiditz never learned what the ball was made of. He drew it anyway: a small pale sphere in the air between two men, about to come down.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'INVENTED HERE', sub: 'Rubber, and the game it was made for' } },

    { add: { type: 'image', x: 10, y: 38, w: W4, h: 147.5, img: 'p07-weiditz',
      caption: 'Two players from Mexico, drawn in Spain by the German artist Christoph Weiditz in 1528–29. His note, top right, says the ball was blown up with air. It was solid rubber.',
      credit: 'DRAWING: CHRISTOPH WEIDITZ, TRACHTENBUCH · GERMANISCHES NATIONALMUSEUM, NUREMBERG' } },
    { add: { type: 'image', x: X[4], y: 38, w: W2, h: 147.5, img: 'p07-seated',
      caption: 'A seated ballplayer with his ball, western Mexico, 200 BC–AD 300. Clay, 48 cm tall.',
      credit: 'THE METROPOLITAN MUSEUM OF ART, NEW YORK' } },
    { add: { type: 'rule', x: 10, y: 189.5, w: 312, h: 1, thickness: 0.6 } },

    { add: { type: 'headline', x: 10, y: 193, w: W4, h: 13, size: 30, leading: 1.0, text: 'The ball that came out of a tree' } },
    { add: { type: 'deck', x: 10, y: 207, w: W4, h: 13, size: 12, text: 'Three and a half thousand years ago, people on Mexico’s Gulf coast were making balls from the sap of a tree. By the time the Spaniards came, the game played with them could win a man a house, or lose him one.' } },
    { add: { type: 'body', x: 10, y: 222, w: W3, h: 243, columns: 3, size: 9.5, dropcap: true, text: story } },

    { add: { type: 'image', x: X[3], y: 222, w: W1, h: 87, img: 'p07-nopiloa',
      caption: 'A ballplayer in a heavy belt and tall headdress, Gulf coast (Nopiloa style), 600s–900s. Clay, 27 cm tall.',
      credit: 'THE METROPOLITAN MUSEUM OF ART' } },
    { add: { type: 'pullquote', x: X[3], y: 314, w: W1, h: 70, text: 'It is very light, and it bounces like a ball full of air.', attribution: 'Sahagún, on rubber (our translation)' } },
    { add: { type: 'image', x: X[3], y: 389, w: W1, h: 76, img: 'p07-olmec',
      caption: 'A kneeling figure carved by the Olmec, 900–400 BC. Serpentine, 29 cm tall.',
      credit: 'THE METROPOLITAN MUSEUM OF ART' } },

    { add: { type: 'image', x: X[4], y: 193, w: W2, h: 272, img: 'p07-court', fit: 'contain',
      caption: 'Drawn for this page from Sahagún’s description and the El Manatí excavation report.',
      credit: 'DRAWING: THE WORLD POST' } },
    { add: { type: 'rule', x: X[4] - 2.5, y: 193, w: 1, h: 272, orientation: 'v', thickness: 0.3 } }
  ]
};
