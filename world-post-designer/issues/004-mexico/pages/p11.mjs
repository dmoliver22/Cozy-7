// Issue 004 · page 11 · THE ONES WHO COME BACK · II: the gray whales of the Baja California lagoons.
// Read directly: C. M. Scammon, The Marine Mammals of the North-western Coast of North America … together with an Account of
//   the American Whale-Fishery (San Francisco: Carmany; New York: Putnam; copyright entered 1872), the Smithsonian Libraries
//   copy, OCR text from archive.org (marinemammalsofn00scam), read 20 December 2026. Used: the title page (Captain U.S. Revenue
//   Marine; Part II the seals, sea lions and sea otter; Part III the American whale-fishery); the lagoon-whaling chapter: the brig
//   Boston and a small schooner as tender sailed the last of November 1857 for a lagoon off Sebastián Vizcaíno Bay "heretofore
//   unknown to whalers"; on the second day of whaling a whale "gave a dash with its flukes, staving the boat into fragments, and
//   sending the crew in all directions"; one man's leg and another's arm broken; the brig "a contracted and crowded hospital";
//   two boats' crews jumped overboard on nearing a whale; then bomb-lances from the shallows; both vessels "literally crammed
//   with oil"; the next season six more ships found their way in, nine vessels lowering thirty boats; "Every navigable lagoon of
//   the region was discovered and explored"; "devil-fishing" and "Devil-fish"; the book itself calls it Scammon's Lagoon.
//   The gray whale chapter: "Cyamus Scammoni" (Dall); the lagoons "are already nearly deserted" and "ere long it may be
//   questioned whether this mammal will not be numbered among the extinct species of the Pacific" (quoted).
//   Not in the book, so cut: "twenty whales" in the first season; whalers reaching San Ignacio in 1859-60, "swept clean".
//   The lagoon Scammon entered is identified as Ojo de Liebre by the standard sources; the book does not use that name.
// Other sources, via search, each hedged or worded as the sources allow:
//   Dall 1872 named Cyamus scammoni for Scammon; the louse lives on gray whales.
//   Early 1900s: 1,000-2,000 left (Marine Mammal Commission), printed "by one estimate". The end of hunting is left undated
//   (sources disagree between the 1937 agreement and the 1946 convention). 16 June 1994: the eastern North Pacific population
//   delisted, the first marine mammal population to come off the US list (Federal Register / FWS).
//   NOAA: about 10,000 miles round trip (printed as about 16,000 km); summer in the Arctic; first whales in late December,
//   most by mid-February. San Ignacio a whale refuge 1979 (UNESCO nomination file); El Vizcaíno Biosphere Reserve, DOF
//   30 November 1988; World Heritage 1993 (most sources; one says 1994).
//   Pachico Mayoral: the year varies 1970-73, so "early 1970s, 1972 the year usually given", told "as the lagoon tells it";
//   AP obituary: "reputed to have been the first person in the lagoon to get close enough to touch a whale". Accounts disagree
//   on whether he was afraid, so the page does not say. His fishing partner is named in only one account and is not named here.
//   ESSA, owned by the Mexican government and Mitsubishi; opponents (NRDC and others) called the planned salt works the largest
//   in the world; Zedillo announced on 2 March 2000 that it would not be built.
//   The four guesses in the box are those the reporting on the lagoon gives; none is stated as fact.
// Not printed, because dated or unconfirmed: current population counts, the 2025 relisting petition, length and weight,
//   the year Pachico died, the date of the Ojo de Liebre refuge.
// Pictures: iNaturalist obs 198905068, photo 350668272, "Irene" (aparrot1), CC0, 5 February 2024, lower Laguna San Ignacio;
//   iNaturalist obs 35755230, photo 56418155, Clifton Ladd, CC BY, 31 January 2006, Kuyimá, Laguna San Ignacio (the visitor is
//   not named); the timeline is drawn for the paper (drawings/whale_timeline.py).
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W1 = 48.67, W2 = 101.33, W4 = 206.67;

const story = `Every winter the gray whales come south. They spend the summer feeding in the cold seas of the Arctic. They feed on the sea floor, rolling onto one side to scoop up mouthfuls of mud and straining out the tiny animals that live in it, most of them small shrimp-like creatures called amphipods. In the autumn they swim down the Pacific coast of North America to a few warm, shallow lagoons halfway down Baja California. The journey there and back is about 16,000 kilometres. The first whales reach the lagoons in late December, and by the middle of February most of them have arrived. On the way, and in the lagoons, they rarely feed at all. Many of the females give birth there, and for a few weeks the lagoons are nurseries, full of mothers and their newborn calves.
The whalers found them there in the winter of 1857. An American captain, Charles Scammon, took his brig, the Boston, and a small schooner into a lagoon no whaler had entered, the one now called Ojo de Liebre. In English it was long called Scammon’s Lagoon. The next winter six more ships found their way in after him. Soon every lagoon on the coast that a ship could enter had been found, Laguna San Ignacio among them.
It was dangerous work. Scammon’s own account tells how, on his second day of whaling in the lagoon, a whale “gave a dash with its flukes, staving the boat into fragments, and sending the crew in all directions”. One man’s leg was broken and another’s arm, and for days the brig was “a contracted and crowded hospital”. When the hunt began again, the men rowed up to the next whale and jumped overboard. The whalers called the gray whale the devilfish. Yet by the end of that winter his brig and schooner were both “literally crammed with oil”.
Scammon was more than a hunter. He watched the animals he killed and wrote down what he saw. By 1872 he had given up whaling for the US Revenue Marine, the forerunner of the Coast Guard. That year the naturalist William Dall named a tiny crustacean that lives on the skin of gray whales after him: the whale louse Cyamus scammoni. In 1874 Scammon published his own book, on the seals, sea lions, sea otters and whales of the Pacific coast, with his account of the American whale fishery. The lagoons where the gray whales gave birth, he wrote, were “already nearly deserted”, and “ere long it may be questioned whether this mammal will not be numbered among the extinct species of the Pacific”.
He was very nearly right. By the early 1900s, by one estimate, only one or two thousand gray whales were left in the eastern Pacific. Then the whaling nations agreed to stop hunting them, and slowly they came back. On 16 June 1994 the United States took them off its list of endangered species, the first marine mammals ever to come off it.
Mexico protected the lagoons. San Ignacio was made a refuge for whales in 1979, and in 1988 both lagoons became part of the vast El Vizcaíno Biosphere Reserve. In 1993 the whale sanctuary of El Vizcaíno, with both lagoons, was named a World Heritage Site.
By then something had happened in the lagoon that nobody expected. As the lagoon tells it, one day in the early 1970s (1972 is the year usually given) a fisherman, Francisco “Pachico” Mayoral, was out in his panga when a gray whale came up beside the boat. It did not swim away. It stayed close, and at last Pachico reached out his hand and touched it. He is said to have been the first person in the lagoon to do it.
Other whales did the same, and the fishermen began taking visitors out to meet them. A whale surfaces beside a panga, sometimes a mother with her calf, and lies there to be stroked. The lice that Dall named after Scammon are still there, clinging to the skin under the visitors’ hands. Some lift their heads straight up out of the water, as one does in the photograph on this page, as if to look at the people in the boat. The whales come of their own accord, and they leave when they choose.
In the 1990s the lagoon itself was in danger. A salt company owned by the Mexican government and the Japanese firm Mitsubishi planned to build a salt works beside it, and its opponents said it would be the largest in the world. Campaigners and scientists, Mexican and foreign, fought the plan for years, and on 2 March 2000 President Ernesto Zedillo announced at Los Pinos that it would not be built.
So the gray whales came back twice: once to the lagoons the whalers had emptied, and once to the boats. The whalers called them devilfish. A little more than a century later, in the same water, they were swimming up to the fishermen’s boats and waiting for a hand.`;

const guesses = [
  ['They are curious', 'The simplest guess is curiosity: a boat is something new in the lagoon. In the young ones it may be play.'],
  ['The sound of the engines', 'Some whales seem to be drawn to the hum of an outboard motor idling in the water.'],
  ['An itch', 'Gray whales are crusted with barnacles and whale lice. Rubbing against a hull, or a hand, may help to scrape them off.'],
  ['Their mothers', 'Mothers often bring their calves to the boats. If the young learn it from them, the habit may pass down the generations.']
];
const BX = X[2] + 5, BW = W2 - 10;
const GY = [363, 382, 401, 424], GH = [11, 11, 15, 15];

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE ONES WHO COME BACK · II', sub: 'The whales' } },

    // the spy-hop, across four columns
    { add: { type: 'image', x: 10, y: 38, w: W4, h: 157.2, img: 'p11-spyhop',
      caption: 'A gray whale spy-hops, lifting its head out of the water, beside a boat in Laguna San Ignacio.',
      credit: 'PHOTOGRAPH: IRENE (APARROT1) · iNATURALIST (CC0)' } },

    // from devilfish to friendly whale
    { add: { type: 'image', x: 10, y: 199.2, w: W4, h: 118, img: 'p11-timeline', fit: 'contain',
      caption: 'Dates as usually given. The first touch is remembered in the lagoon rather than written down, so its year is not certain.',
      credit: 'DRAWING: THE WORLD POST' } },

    // the touch, and why they come
    { add: { type: 'image', x: 10, y: 321.2, w: W2, h: 143.8, img: 'p11-touch',
      caption: 'A visitor reaches down to a gray whale that has come up beside the boat in Laguna San Ignacio.',
      credit: 'PHOTOGRAPH: CLIFTON LADD · iNATURALIST (CC BY)' } },
    { add: { type: 'box', x: X[2], y: 321.2, w: W2, h: 143.8, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: BX, y: 326.2, w: BW, h: 7, text: 'WHY DO THEY COME TO THE BOATS?', color: 'ink' } },
    { add: { type: 'headline', x: BX, y: 335, w: BW, h: 10, size: 22, leading: 1.0, text: 'Nobody knows' } },
    { add: { type: 'body', x: BX, y: 346, w: BW, h: 15, columns: 1, size: 10, gap: 0, dropcap: false, indent: false, justify: true,
      text: 'In the lagoons some gray whales swim right up to the boats and stay beside them to be touched. These are the four guesses most often made.' } },
    ...guesses.flatMap(([title, text], i) => [
      { add: { type: 'headline', x: BX, y: GY[i], w: BW, h: 6, size: 12.5, leading: 1.0, text: title } },
      { add: { type: 'body', x: BX, y: GY[i] + 6, w: BW, h: GH[i], columns: 1, size: 10, gap: 0, dropcap: false, indent: false, justify: true, text } }
    ]),
    { add: { type: 'body', x: BX, y: 447, w: BW, h: 11, columns: 1, size: 10, gap: 0, dropcap: false, indent: false, justify: false, italic: true,
      text: 'It may be all four, or none of them. The whales are not saying.' } },

    // the story, in a tall column
    { add: { type: 'rule', x: X[4] - 2.5, y: 38, w: 1, h: 427, orientation: 'v', thickness: 0.3 } },
    { add: { type: 'headline', x: X[4], y: 38, w: W2, h: 23, size: 30, leading: 1.0, text: 'The whales that came back to the boats' } },
    { add: { type: 'deck', x: X[4], y: 62, w: W2, h: 23, size: 12, text: 'The whalers who found the gray whales’ nurseries in Baja California nearly wiped them out. Now some of the whales swim up to the fishermen’s boats to be touched, and nobody knows why.' } },
    { add: { type: 'body', x: X[4], y: 87, w: W2, h: 378, columns: 2, size: 9.5, dropcap: true, text: story } }
  ]
};
