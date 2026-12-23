// Issue 005 · page 3 · STRANGE BUT TRUE: a museum case of seven true things and four that are not quite true.
// Checks: research_notes/verify-p3.md (third round) and verify-regulars.md; re-read this session where marked.
// Apollo: W. C. Phinney, Science Training History of the Apollo Astronauts (NASA SP-2015-626), main text and Appendix E (1965: ten
//   names; 1967: Armstrong among them; eight of the twelve moonwalkers on the two lists; Askja; the revision of the Icelandic
//   geologists' interpretation); E. A. King, Moon Trip (1989) for the rim of Askja and the Drekagil camp; NASA Science, 13 Sep 2024
//   (Artemis II crew in Iceland). Photo S67-37714: NASA names no one and no place.
// Geysir: Skeat (1911) for "gusher"; Uno von Troil, Letters on Iceland (1780), pp. 256–262, re-read; Dufferin, Letters from High
//   Latitudes (1857), Letter VII, re-read (first-night chess, Strokkur and the sods, the fourth day); Stjórnarráðið, 17 June 2020.
// Beer: Hagstofa (1908 and 1933 votes), AP 1 March 2019 (1915, Spain and fish, 74 years, bjórlíki, Beer Day), Smithsonian 2015
//   (Brennivín), Dunt, Jiang & Room 2026 (wine 1922, spirits 1935). TV: Smithsonian 2015. Dogs: Smithsonian 2015 (1924, the
//   tapeworm); Saarma et al., Parasitology 2023 (one in five, highest ever recorded, offal and deworming, gone by 1979), re-read;
//   reykjavik.is, "Hundahald" (registration), read this session. Spar: Bartholin, Phil. Trans. 5 (1670); Whittaker (1910);
//   Le Floch et al. 2013 via NBC/LiveScience and Száz et al. 2016. Names: stjornarradid.is, "Mannanöfn", read this session; the 1991
//   act: the 2005 report. Myths: Landnámabók, tr. Ellwood (1898), I ch. II and II ch. XIV, re-read; Gunnell's 2007 survey via
//   AP/LiveScience; AP 22 Dec 2013 (Supreme Court); Smithsonian 2014 (Álftanes), 2022 (helmets, Viksø c. 900 BC), 2025 (mosquitoes). Cut for want of a source: the phone book,
//   the hot-dog stand, Geysir's soap and its Victorian owner, the year 1647.

const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33;

const apollo = `Before men walked on the Moon, NASA sent them to Iceland to learn about lava. Ten astronauts came in July 1965 and more than twenty in July 1967, Neil Armstrong among them. They walked the rim of Askja, a great volcanic crater in the empty highlands of the north-east, with two Icelandic geologists, Sigurður Þórar­ins­son and Guðmundur Sig­val­da­son, as their teachers. In 1965 they spent one night in pup tents at Drekagil, the gorge of the dragons. Bert King, a NASA geologist, spent most of that trip on the rim with Dave Scott and Gene Cernan, who both later walked on the Moon.
“Iceland was probably the most Moon-like of all the field areas that were visited,” wrote William Phinney, a NASA geologist, in his history of the training. There was “practically no vegetation cover”.
The astronauts gave something back. NASA says that what they noticed around the edge of Askja led Icelandic geologists to rethink how some of its rocks had formed.
Of the twelve men who walked on the Moon, eight had trained in Iceland. NASA still comes: in 2024 the crew of Artemis II trained here for their own flight around the Moon.`;

const geysir = `Every geyser in the world is named after one hot spring in a valley in south Iceland: Geysir, ‘the gusher’, from the Icelandic verb geysa, to gush.
On 21 September 1772 a Swedish visitor, Uno von Troil, watched it all day. Before it spouted came a noise “like the discharge of a cannon”. He measured the column with a quadrant at 92 feet. Stones his party threw into the pipe were thrown back out.
In 1856 the British traveller Lord Dufferin waited beside it for four days. On the first night, over chess and “coffee brewed in Geysir water”, the ground rumbled. His Icelandic companion, Sigurdr, leapt up and upset the board (“I was just beginning to get the best of the game”), but it was a false alarm. In revenge they fed turf to a smaller spring called Strokkur, ‘the churn’, until it threw up “a column of water forty feet high, which carries with it all the sods”. On the fourth day, just at lunchtime, Geysir finally went off: “a sheaf of columns wreathed in robes of vapour”.
It has been a protected monument since 17 June 2020.`;

const names = `Most Icelanders have no family name. If Jón and Guðrún have a daughter called Anna, she is Anna Jónsdóttir, Jón’s daughter, and her brother Ólafur is Ólafur Jónsson. Some take their mother’s name instead. No one may take up a new family name.
First names have rules too. A child must be named before it is six months old, and the name must not be one that could embarrass whoever bears it. Since 1991 a names committee has kept a register of approved first names. Parents who want one that is not on it must apply, pay a fee and wait up to four weeks for a ruling. If the committee says no, the name cannot be registered, and the child needs another.`;

const beer = `In 1908 Icelanders voted to ban imports of alcohol, and from 1915 the country was dry. It did not stay that way. Spain refused to buy Iceland’s main export, fish, unless Iceland bought Spanish wine, so wine came back in 1922. A second vote, in 1933, ended prohibition, and spirits were on sale again from 1935. But parliament kept strong beer banned. Bartenders invented bjórlíki, ‘beer-substitute’: alcohol-free beer with a shot of Brennivín, the local schnapps. Beer was finally allowed on 1 March 1989, after seventy-four years. Icelanders call the anniversary Beer Day.`;

const tv = `Icelandic state television began in 1966, and for most of its first twenty years it went dark every Thursday. It took the whole of July off, too. The usual explanation is that Thursday evenings were left free so that people would go out and see each other, and that July was the holiday month. The first July with television came in 1983. Thursday programmes followed in 1987.`;

const dogs = `In 1924 Reykjavík banned dogs as pets. The reason was a tapeworm that passes from dogs to people and causes hydatid disease, which grows cysts inside the body. In the 19th century Iceland had the highest rate of the disease ever recorded anywhere, and in 1863 more than a quarter of its dogs carried the worm. A campaign against it, begun in the 1860s, kept dogs away from raw offal and dosed them against worms, and by 1979 the disease was gone. The last person known to have died of it was a woman of 23, in 1960. The ban went too, in time: dogs in Reykjavík now simply have to be registered.`;

const spar = `Some time before 1669 a sailor brought clear crystals from Reyðarfjörður, a fjord in east Iceland, to Copenhagen. The mathematician Erasmus Bartholin noticed something odd: anything seen through one appeared twice. In 1669 he published a book on this ‘Icelandic crystal’ and its “wonderful and unusual refraction”. The stone, a clear form of calcite, became known as Iceland spar.
An old theory says Vikings used such crystals as ‘sunstones’ to find the sun on cloudy days. It is still unproven. But in 2013 researchers described a crystal of Iceland spar found close to a pair of navigation dividers in the wreck of the Alderney, an English warship that sank near the Channel Islands in 1592.`;

const myths = `“Iceland got a cold name to keep people away.” Not according to the Book of Settlements. An earlier visitor had called it Snowland. Then Flóki sailed from Norway with three ravens to find it. The first flew back, the second flew up and came back to the ship, “but the third flew forth straightway over the stem in the direction in which they found the land.” Flóki spent his first winter there fishing and forgot to make hay, and all his animals died. In spring he climbed a mountain, saw a fjord “full of drift ice”, and named the land for it. One of his men went home saying that “butter dropped from every blade of grass”, and was called Thorolf Butter ever after. It was Greenland that got a nice name on purpose: Eirik the Red said “many men would desire to visit it if he gave the land a good name.”
“Most Icelanders believe in elves.” In a 2007 University of Iceland survey, 8 per cent said elves certainly exist and 17 per cent probably; 37 per cent more thought it possible. Elves still made the news in 2013, when a group called Friends of Lava fought a new road across a lava field near Álftanes. Some of them said elves lived among its rocks, and that it held an elf church. Work stopped while the case went to Iceland’s Supreme Court.
“Vikings wore horned helmets.” There is no sign they did. The idea seems to come from Scandinavian artists of the 1800s. The famous horned helmets found at Viksø in Denmark date from about 900 BC, some 1,700 years before the first Vikings.
“Iceland has no mosquitoes.” True until October 2025, when a man spotted “a strange fly on a red wine ribbon” at his home and caught three. An entomologist from the Natural Science Institute of Iceland identified them as Culiseta annulata, the first found in the wild in Iceland.`;

// one exhibit: dateline, headline, body
const exhibit = (x, y, place, date, head, hh, bodyH, text) => [
  { add: { type: 'dateline', x, y, w: W2, h: 7, place, date } },
  { add: { type: 'headline', x, y: y + 8, w: W2, h: hh, size: 19, leading: 1.02, text: head } },
  { add: { type: 'body', x, y: y + 9 + hh, w: W2, h: bodyH, columns: 1, size: 9.5, dropcap: false, text } }
];

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'STRANGE BUT TRUE', sub: 'Seven true things about Iceland that sound made up, and four that are not quite true' } },
    // the lead exhibit: the astronauts
    { add: { type: 'image', x: 10, y: 38, w: 206.67, h: 127, img: 'p03-apollo',
      caption: 'Astronauts at geology training in Iceland in 1967, below a cliff of basalt columns. NASA did not record who is in the picture or exactly where it was taken.',
      credit: 'NASA' } },
    { add: { type: 'dateline', x: X[4], y: 38, w: W2, h: 7, place: 'ASKJA, NORTH-EAST ICELAND', date: '1965 AND 1967' } },
    { add: { type: 'headline', x: X[4], y: 46, w: W2, h: 20, size: 26, leading: 0.98, text: 'Before the Moon, they came to Iceland' } },
    { add: { type: 'body', x: X[4], y: 68, w: W2, h: 99, columns: 2, size: 9.5, dropcap: true, text: apollo } },
    { add: { type: 'rule', x: 10, y: 169, w: 312, h: 1, thickness: 0.6 } },
    // column 1: Geysir, names
    ...exhibit(X[0], 173, 'HAUKADALUR, SOUTH ICELAND', '1772 AND 1856', 'The spring that named them all', 8, 0, ''),
    { add: { type: 'image', x: X[0], y: 191, w: W2, h: 68, img: 'p03-geiser',
      caption: '“Geiser” (circled) on the map in Uno von Troil’s Letters on Iceland, 1780, between Thingvalla and Hekla.',
      credit: 'WELLCOME COLLECTION · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: X[0], y: 262, w: W2, h: 92, columns: 1, size: 9.5, dropcap: false, text: geysir } },
    ...exhibit(X[0], 357, 'ALL OF ICELAND', 'SINCE 1991', 'A committee for babies’ names', 8, 51, names),
    { add: { type: 'image', x: X[0], y: 427, w: W2, h: 38, img: 'p03-names', fit: 'contain', caption: 'How an Icelandic surname is made.', credit: 'DRAWING: THE WORLD POST' } },
    // column 2: beer, television, dogs
    ...exhibit(X[2], 173, 'ALL OF ICELAND', '1915–1989', 'Seventy-four years without beer', 8, 56, beer),
    { add: { type: 'image', x: X[2], y: 247, w: W2, h: 60, img: 'p03-bans', fit: 'contain',
      caption: 'Sources: Statistics Iceland; Associated Press; Drug and Alcohol Review (2026).', credit: 'DRAWING: THE WORLD POST' } },
    ...exhibit(X[2], 313, 'ALL OF ICELAND', '1966–1987', 'No television on Thursdays', 8, 34, tv),
    ...exhibit(X[2], 367, 'REYKJAVÍK', 'FROM 1924', 'The city that banned dogs', 8, 52, dogs),
    { add: { type: 'stat', x: X[2], y: 438, w: W2, h: 27, number: '1 in 5', unit: '', label: 'Icelanders infected with hydatid disease before the campaign against it began in the 1860s' } },
    // column 3: Iceland spar, the myths
    ...exhibit(X[4], 173, 'REYÐARFJÖRÐUR, EAST ICELAND', '1669', 'The stone that sees double', 8, 0, ''),
    { add: { type: 'image', x: X[4], y: 191, w: W2, h: 46, img: 'p03-spar', fit: 'contain',
      caption: 'What Bartholin saw: one word, seen twice through the crystal.', credit: 'DRAWING: THE WORLD POST' } },
    { add: { type: 'body', x: X[4], y: 240, w: W2, h: 58, columns: 1, size: 9.5, dropcap: false, text: spar } },
    { add: { type: 'box', x: X[4], y: 302, w: W2, h: 163, border: 0.4, borderColor: 'ink', fill: '#f3eee2' } },
    { add: { type: 'kicker', x: X[4] + 3, y: 305, w: W2 - 6, h: 7, color: 'red', text: 'FOUR THINGS THAT ARE NOT QUITE TRUE' } },
    { add: { type: 'body', x: X[4] + 3, y: 313, w: W2 - 6, h: 150, columns: 1, size: 9.5, dropcap: false, text: myths } },
    { add: { type: 'rule', x: X[2] - 2.5, y: 173, w: 1, h: 292, orientation: 'v', thickness: 0.3 } },
    { add: { type: 'rule', x: X[4] - 2.5, y: 173, w: 1, h: 292, orientation: 'v', thickness: 0.3 } }
  ].filter((op) => !(op.add && op.add.type === 'body' && op.add.h === 0))
};
