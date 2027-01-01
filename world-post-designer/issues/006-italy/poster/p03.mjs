import { fol, flood, set, text, note, pic, rule, INK, RED, WHITE, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources (research_notes/new-look):
// Frogs: L. Spallanzani, Dissertations relative to the Natural History of Animals and Vegetables II, London 1784, pp. 11-12 and 18-19 (read). Our breeches are drawn from that one sentence.
// The girl: Encyclopaedia of Islam THREE, Ahmad Bey (abstract only, via search: taken by corsairs in 1798 from a small island off Sardinia, raised at the court, married to Mustafa); the raid: W. H. Smyth, Sketch of the Present State of the Island of Sardinia, London 1828, pp. 308-310 (read: six Tunisian vessels, the best islanders away at the fisheries, 850 people, the man who was too fat); Treccani, Carloforte; the decree of 23 January 1846: journals.openedition.org/slaveries/3989 (read by our web reader). Not to say: that he did it because of her; that slavery stopped in fact.
// Teachers: Il Post, 22 June 2016 (read): nine from Senigallia, one from Montemarciano; the Florence judges, 4 August 1906; "not by what article 24 said but by what it did not say".
// Glacier: S. W. King, The Italian Valleys of the Pennine Alps, 1858, pp. 272-274 (read). Bell: Luca Landucci, A Florentine Diary, 1927, 30 June 1498, 6 June 1509 and the editor's note (read).
// Cyclist: Il Foglio 2017, 2020, 2024; Il Giorno 2020 (read). The well is a story that is told. Not: "the timekeepers went home".
const T = { size: 15.8, leading: 1.3, hyphens: false, gutter: 6 }, H = { leading: 1.08 };
export default [
  fol('Six short ones, all true'),
  set(['A priest made trousers for frogs', 'to find out where babies come from.'], 10, 19, 311, 46, 58.6, { leading: 1.05 }),
  pic('n03-breeches', 10, 62, 312, 58),
  text(['In the 1770s nobody could say how a frog becomes a father. Two French scholars had once put male frogs into breeches of waxed taffeta, watched them for weeks and learned nothing. Lazzaro Spallanzani, a priest and professor, liked the idea, “however whimsical and ridiculous it may appear”. He dressed his own.',
    'The frogs did not let it put them off. They courted, he wrote, “with equal eagerness”. But no egg ever hatched.',
    'Then he looked into the breeches, and saw a few drops. He put them on fresh eggs, and the eggs became tadpoles. So that was how.'], 10, 119, 312, 42, 3, { ...T, size: 14.8 }),
  flood(10, 163, 153, 133, RED),
  set(['Raiders stole a girl', 'from Italy. Her son', 'set slaves free.'], 17, 167, 142, 44, 33, { ...H, color: WHITE }),
  text(['In 1798 six ships came from Tunis to an island off Sardinia. Many of the men were away fishing. The raiders took the town, and carried off 850 men, women and children. An English captain once asked a survivor why he had not run to the hills. “My fat,” he said gravely, “prevented that.”',
    'One of the girls was Francesca Rosso. She grew up at the court of Tunis, and was married to a prince. Their son Ahmad became the ruler. In January 1846 he signed a decree: black slaves could ask for papers that made them free. France followed two years later, the United States after nineteen.'], 17, 207.5, 140, 87, 2, { ...T, color: WHITE }),
  set(['The law never said “men”.', 'So ten women asked', 'for the vote.'], 171, 167, 151, 44, 33, H),
  text(['It was 1906, and it was true. The law said who could vote in Italy, and nobody had thought of writing that they must be men. Ten schoolteachers from near Ancona asked to be put on the list. The judge, Lodovico Mortara, read the law again and said yes.',
    'A court in Florence, asked by other women, was appalled. One day, it warned, Italy might offer the world “the new and bizarre spectacle of a government of women”.',
    'The highest court took the vote away again. It went not by what the law said, but by what it did not say. Italian women voted forty years later.'], 171, 207.5, 151, 88, 2, T),
  flood(10, 301, 100, 164, CREAM),
  set(['The climbers put up', 'their tent inside the', 'glacier, and lit a fire.'], 16, 305, 93, 38, 26, H),
  text(['Monte Rosa, 1820. It was getting dark, the wind was bitter, and there was no rock to hide behind. Then Joseph Zumstein found a crack in the glacier, eighteen metres deep, with snow at the bottom. Joseph Beck cut forty steps in the ice and went down.',
    'What was under the snow, they could not tell. They put up the tent on it, lit a fire, and warmed the soup. At the far end stood a cave of blue crystals.',
    'Next summer Zumstein climbed up there again. The place was gone.'], 16, 337.5, 89, 126, 1, T),
  set(['Florence sentenced', 'a bell to fifty years', 'in exile.'], 117, 305, 92, 38, 26.5, H),
  text(['In 1498 the friar Savonarola was burned in the main square. His enemies had not finished. On 30 June they took the bell from his monastery and sent it out of the city. For fifty years, said the decree, anybody who brought it home would be a rebel.',
    'But eleven years later Florence was about to win back the town of Pisa, and was in a good mood. On 6 June 1509 a chemist, Luca Landucci, wrote in his diary that the bell had been sent home.'], 117, 337.5, 89, 126, 1, T),
  flood(212, 301, 110, 164, INK),
  set(['The cyclist hid in haylofts', 'and punctured his own tyres,', 'to come last.'], 218, 305, 100, 38, 23.6, { ...H, color: WHITE }),
  text(['In the Giro d’Italia of the 1940s the last rider wore a black jersey, and people loved him. They sent him hams and money. Luigi Malabrocca could ride. He did all he could to hide it. He hid in farmyards and haylofts. He punctured his own tyres. A farmer, they say, found him in a dry well. “I’m riding the Giro d’Italia.” “Oh yes? In my well?”',
    'He was last in 1946 and in 1947. In 1949 a bricklayer, Sante Carollo, was two hours further behind. So on the last day Malabrocca sat down in an inn. When he rolled in, two hours late, the timekeepers had given up. They wrote him down with all the others.',
    'He came last but one.'], 218, 337.5, 99, 126, 1, { ...T, color: WHITE, size: 15.3 }),
];
