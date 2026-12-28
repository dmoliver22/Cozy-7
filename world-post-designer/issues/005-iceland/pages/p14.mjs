// Issue 005 · page 14 · THE TABLE: the Greenland shark and hákarl, skyr in Egil's saga, school dinners by law, the Governor's
// dinner, visitors at table, kleinur from 1858, the month ahead and what things cost.
// Sources, read directly this session:
//   Nielsen et al., "Eye lens radiocarbon reveals centuries of longevity in the Greenland shark", Science 353 (2016) 702-704:
//     the PubMed abstract (PMID 27516602) and the authors' revised manuscript of 27 May 2016 (ora.ox.ac.uk): 28 females, 81-502
//     cm, "collected during scientific surveys in Greenland during 2010-2013", ages counted to 2012; "at least 272 years"; only
//     sharks of 220 cm or less showed the bomb pulse, "a time marker of the early 1960s"; maturity "at least 156 +/- 22 years";
//     the largest (502 cm) "392 +/- 120 years"; "the longest-lived vertebrate known"; eye-lens nucleus proteins formed before
//     birth, "lack of calcified tissues"; adults "typically measure 400-500 cm". First affiliation of J. Nielsen: University of
//     Copenhagen.
//   NOAA National Ocean Service, "How long do Greenland sharks live?" (US federal): no fin spines, vertebrae too soft for growth
//     bands; grows "less than 1 cm per year"; lens proteins "formed before birth and do not degrade"; 272 to 512 years.
//   Anthoni et al., Toxicon 29 (1991), PubMed abstract: the flesh, "especially in fresh condition, is toxic to both dog and man";
//     TMAO reduced in the gut to trimethylamine.
//   Heliyon 2023 (PMID 38074871), abstract: in a small-scale industrial study shark meat was fermented for eight and seven weeks,
//     then dried for five. Int. J. Food Microbiol. 2026 (PMID 41534410), abstract: trimethylamine "responsible for the strong
//     ammonia-like odor".
//   S. Baring-Gould, Iceland: Its Scenes and Sagas (1863), pp. 29-30 (the Latin School diet "as prescribed by law"; "The pupils no
//     longer feed in the college"; "represents pretty fairly the diet of a well-to-do Icelander") and p. 73 (shark's flesh
//     "buried for six months").
//   Egils saga, tr. W. C. Green (1893): ch. XLIII-XLIV (Bard, "bread and butter and large bowls of curds", "Right sorry am I
//     that there is no ale in the house"; the king's feast the same evening; Bard slain), ch. LXXIV-LXXV (Armod, "large bowls
//     full of curds", "very thirsty from weariness", "drank the curds eagerly, Egil drinking far the most", the girl "ten or
//     eleven years old", the verse, "beer of the strongest"; Egil "cut off his beard close to his chin, and put out one of his eyes").
//   Þóra Andrea Nikólína Jónsdóttir, Ný matreiðslubók (Akureyri, 1858), archive.org (National and University Library of
//     Iceland): the preface (Danish cookery books; written a little at a time as it was printed); "Kökur sem sjóðast" p. 137;
//     "Kleinur" p. 138, fractions read on the page image (½ pd sugar, ¼ pela sour cream); "Skyrgjörð" pp. 155-157 (scald the
//     milk, cool it, stir in strained skyr when the milk is "spenavolg", a few drops of rennet from dried calf's and lamb's
//     stomachs, cover until set, strain through a canvas sieve). Our translations.
//   Dufferin, Letters from High Latitudes (1857), Letters VI-VII (Gutenberg; the prescription is dated Tuesday 27 June [1856]); Ida Pfeiffer, Visit to Iceland (1845 journey;
//     English edition 1853, Gutenberg 1894), ch. III; William Morris, Journals of Travel in Iceland, Saturday 2 August 1873.
//   Prices: Central Bank of Iceland home page, late December 2026 (EUR 135.80, USD 127.18; inflation 5.2 %, target 2½ %; key
//     rate 8.00 % from 18 November 2026); Strætó news, 23 December 2026 (single fare 690 -> 700 kr, 4 January 2027; children
//     11 and under free); reykjavik.is pool fees in force 8 December 2026 (adult 2,100; 10-17 400; 0-9 with an adult free).
//   Almanac: calculated here (NOAA/Meeus equations, and checked with PyEphem): Reykjavík sunrise/sunset 1 May 05:01/21:51,
//     15 May 04:14/22:37, 31 May 03:26/23:27; no civil darkness from the night of 19 May to the night of 24 July; solar noon
//     about 13:24; Grímsey sun up all night about 6 June - 6 July; moon new Thu 6 May 10:59, full Thu 20 May 10:59.
// Attributed or general: holidays (1 May, Ascension, Whit Monday) from several calendars and the Nordic Council's list (search);
//   Mothers' Day 9 May 2027 (calendars, search); "Lóan er komin" (song, 1918; title only).
// Not printed: the Bæjarins beztu hot-dog price (not confirmed); milk and bread prices; Bourdain; the shark's growth from one tag.
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W4 = 206.67;

const story = `Somewhere in the cold, dark water off Greenland and Iceland swims a shark that may be older than any other animal with a backbone. The Greenland shark grows to five metres and more, less than a centimetre a year, and does everything slowly. For a long time nobody could tell its age, because it keeps no record of its years. Other sharks lay down rings in their fin spines and backbones, like a tree. This one has no fin spines, and its backbone is too soft.
The answer was in its eyes. The core of the lens of the eye is made of proteins laid down before birth and never renewed, so it holds carbon from the year the shark was born. In 2016 a team led by Julius Niel\u00adsen of the Uni\u00adver\u00adsity of Co\u00adpen\u00adha\u00adgen dated the lenses of 28 females caught during scientific surveys off Greenland between 2010 and 2013. Only the smallest, up to 2.2 metres long, carried the trace of the nuclear-bomb tests of the early 1960s: they alone were younger than that. The largest, a female 5.02 metres long, was 392 years old, give or take 120. The scientists’ conclusion was careful: a life span of “at least 272 years”, enough to make the Greenland shark “the longest-lived vertebrate known”. The females, they found, do not mature until they are at least 156, give or take 22.
So even at the lowest estimate, that shark was alive when Laki erupted in 1783. At the best estimate it was born around 1620, a few years before the corsairs came to Heimaey. The drawing below sets its life against the dates in this issue.
Its flesh is another matter. Eaten fresh it is “toxic to both dog and man”, as a study of 1991 put it, because it is full of a substance that the gut turns into tri\u00admeth\u00adyl\u00adamine, the chem\u00adi\u00adcal behind the smell of stale fish. Icelanders learned long ago that time was the cure. “Shark’s flesh requires to be buried for six months before it loses its rankness and becomes fit for table,” an English visitor wrote in 1863. Today it is left to ferment and then hung to dry: in one recent study, for about two months, then five weeks.
The result is hákarl, cut into small cubes and eaten above all at the midwinter feasts of Þorri. It smells powerfully of ammonia. Those who like it say the taste is milder than the smell.`;

const skyr = `Egil’s saga, written down in the 1200s about men of the 900s, has skyr in it twice, and both times it is a trick.
At the first house, the king’s steward, Bard, serves Egil’s party “bread and butter and large bowls of curds”: “Right sorry am I that there is no ale in the house.” That same evening the king feasted there.
At the second, Armod Beard serves “large bowls full of curds”, sorry he has no beer, and Egil drinks “far the most”. Then the host’s daughter, aged ten or eleven, brings him a verse from her mother:`;

const verse = `So temper thy stomach,
Thus sayeth our lady,
With fare far more worthy
Soon feed we our guests.`;

const skyr2 = `Egil throws down his bowl. The meat comes, and “beer of the strongest”, and the host makes sure his guests drink hard. Neither host came out of it well: Bard was killed that night, and Egil cut off Armod’s beard “close to his chin, and put out one of his eyes”.
To make skyr, says Iceland’s cookbook of 1858, scald the milk and let it cool until it is spenavolg, as warm as milk from the udder. Stir in a spoonful of strained skyr from the last batch and a few drops of rennet. Cover it until it sets, then strain it through canvas. Set with rennet, skyr is closer to a soft cheese than to the yoghurt it is often taken for.
Quoted from W. C. Green’s translation of 1893, which calls skyr “curds”.`;

const school = `The boys of the Latin School in Reykjavík were to be fed by law, Sabine Baring-Gould reported in 1863, as follows. Every meal began with stock-fish and butter: cod dried in the wind “to the consistency of leather”. Then:
Sunday · Meat broth, or pease with meat. Evening: barley-water grout, with milk and butter.
Monday · Meal grout, with milk. Evening: curd with cold milk.
Tuesday · Pease and meat. Evening: cold cods-sound.
Wednesday · Meat soup. Evening: warm fish.
Thursday · Pease and meat. Evening: cold or warm sausages.
Friday · Meal grout, or buckwheat porridge. Evening: haddock and flounder.
Saturday · Warm sausages. Evening: curd with milk.
“They are also to have with each meal some bread or kager (a flat rye and bran cake), or ship’s biscuit ... At Christmas and Easter, they are to be specially indulged in sausages, sheep’s head, and tripe.”
By then the boys no longer ate at the school, but the list, he thought, “represents pretty fairly the diet of a well-to-do Icelander”. Grout is porridge; a cod’s sound is its swim bladder.`;

const governor = `In June 1856 Lord Dufferin, a young Irish peer sailing north in the schooner yacht Foam, was given dinner in Reykjavík by Count Trampe, the Governor of Iceland, with the bishop, the chief justice and the other dignitaries of the island. Dufferin had “lived for five-and-twenty years without touching wine”, but he set out to drink his host under the table, skoal for skoal. Of what followed he had “no distinct recollection”. When he asked the doctor, the island’s chief physician, the doctor “tried to feel my pulse—could not find it—and then wrote the following prescription, which I believe to be nothing more than an invoice of the number of bottles he himself disposed of”:`;

const rx = `vin: claret: iii btls.
vin: champ: iv btls.
vin: sherr: ½ btl.
vin: Rheni: ii btls.
aqua vitae viii gls.`;

const governor2 = `“I gather, then,” Dufferin went on, “... that the dinner was excellent, and that we were helped in Benjamite proportions”: like Benjamin in the Bible, five times as much as anyone else.`;

const visitors = `Ida Pfeiffer, from Vienna, stayed in Reykjavík in 1845. One thing only was good, she decided: the morning coffee. “The cream was so thick, that I at first thought my hostess had misunderstood me, and brought me curds.” The butter was “as white as lard, but the taste was good. The Icelanders, however, find the taste not sufficiently ‘piquant,’ and generally qualify it with train-oil.” Dinner was boiled fish and boiled potatoes, every day. “Unfortunately I am no admirer of fish.”
Lord Dufferin’s cook, sent ahead to Geysir in 1856, “turned an idle babbling little Geysir into a camp-kettle, dug a bake-house in the hot soft clay”, and had dinner ready by “about one o’clock in the morning ... and as light as day”.
On 2 August 1873, near Hekla, William Morris ate “a dish of skyr” in a farmer’s house, where children lay asleep in the beds along the walls. “I asked him how many children he had and he told us he had sixteen but eleven were dead. As we sat over our skyr a queer little head with touselled yellow hair and a chubby red face came up and awoke, and I asked him its name which was Margret.” The farmer would take money for nothing but horse-meat and ropes.`;

const recipeIntro = `From Ný matreiðslubók, ‘A New Cookery Book’, printed in 1858 and written by Þóra Andrea Nikólína Jónsdóttir of Akureyri for the many women, she said, who had seen Danish cookery books and longed for one in Icelandic. Our translation:`;

const recipe = `Whisk 4 eggs with ½ pound of pounded sugar, then stir in ¼ pela of sour cream and 1 pound of flour and, if you like, a little grated lemon peel and ground cardamom. When this has been well kneaded and rolled out into thin sheets, cut with a pastry wheel strips a little longer than a finger and two fingers wide. Make a slit in the middle of each, and pull one end through, so that the cake has a twist on both sides of the slit. Fry them until they are light brown. This makes about 40.`;

const recipeNow = `The book adds: fry only a few at a time, in clarified butter, and lay them on grey paper.
In today’s measures: 4 eggs, 250 g caster sugar, 60 ml soured cream, 500 g plain flour. Whisk the eggs and sugar until pale, then work in the rest to a firm dough. Roll it 3 mm thick; cut strips about 8 cm by 3.5 cm. Fry in oil at about 175 °C, turning once, until light brown, and drain. Never leave hot fat unattended.`;

const almanac = `Iceland keeps Greenwich time all year, so these times need no summer adjustment.
In Reykjavík the sun rises at 5.01 on Saturday 1 May and sets at 9.51 in the evening. On 15 May it rises at 4.14 and sets at 10.37; on 31 May it rises at 3.26 and sets at 11.27. From the night of 19 May it no longer gets properly dark: the sun does not sink more than six degrees below the horizon again until the night of 24 July. It is highest at about 1.25 in the afternoon, not at noon, for the clocks run well ahead of the sun.
The moon is new on Thursday 6 May, at first quarter on Thursday 13 May, full on Thursday 20 May and at last quarter on Friday 28 May. In the bright nights the full moon rides low and pale.
Saturday 1 May is Labour Day, Thursday 6 May Ascension Day and Monday 17 May Whit Monday, all public holidays. Sunday 9 May is Mothers’ Day.
On Grímsey, the small island on the Arctic Circle off the north coast, the sun will stay above the horizon all night from about 6 June to about 6 July.
The golden plover, the lóa, is back. Its return is greeted every spring as the end of winter, with a song, ‘Lóan er komin’, ‘the plover has come’. The puffins are back on their cliffs.
Coming in June: Seamen’s Day on Sunday 6 June, and the National Day on Thursday 17 June.`;

const prices = `These were the prices at the end of December 2026. They will have moved by the time you read this, which is why they are dated.
One US dollar bought 127.18 krónur, one euro 135.80 and one pound sterling 162.30, at the Central Bank of Iceland’s rate.
A single bus ride in the Reykjavík area, 700 krónur, about $5.50 or £4.30, from early January 2027, up from 690. Children aged 11 and under ride free.
A swim at a Reykjavík city pool, 2,100 krónur for an adult, about $16.50 or £13; 400 for children aged 10 to 17; free for younger children with an adult. Ten swims, 7,000 krónur; a year’s swimming, 34,000.
A month’s adult bus pass, 12,400 krónur.
Prices in general were 5.2 per cent higher than a year before, against the Central Bank’s target of 2½ per cent. Its main interest rate stood at 8 per cent.
And in June 1844 a merchant paid eighty rigsbank-dollars, about £9, for the last two great auks (page 13).`;

const boxText = { columns: 2, size: 8.5, leading: 1.32, gap: 0.3, dropcap: false, indent: false, justify: false };
const one = { columns: 1, size: 8.5, leading: 1.32, gap: 0.3, dropcap: false, indent: false, justify: false };

const BY = 232, BH = 98;          // the middle band of boxes
const CY = 334, CH = 131;         // the bottom band

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE TABLE', sub: 'A shark older than the Laki fires, skyr in the sagas, school dinners by law, and kleinur from an 1858 cookbook' } },

    // the shark
    { add: { type: 'headline', x: 10, y: 38, w: W4, h: 18, size: 40, leading: 0.95, text: 'Older than the Laki fires' } },
    { add: { type: 'deck', x: 10, y: 57, w: W4, h: 13, text: 'A shark caught off Greenland was at least 272 years old, and perhaps 512. In Iceland the same fish, poisonous when fresh, is cured for months and eaten as hákarl.' } },
    { add: { type: 'body', x: 10, y: 72, w: W4, h: 92, columns: 4, size: 9.5, text: story } },
    { add: { type: 'image', x: 10, y: 166, w: W4, h: 61, img: 'p14-lifetime', fit: 'contain', caption: '',
      credit: 'DRAWING: THE WORLD POST · AGES FROM J. NIELSEN AND OTHERS, SCIENCE, 2016' } },

    { add: { type: 'image', x: X[4], y: 38, w: W2, h: 66, img: 'p14-shark', fit: 'contain',
      caption: 'A Greenland shark on the deck of a research ship in Baffin Bay, west of Greenland, in October 2024. Its age is written in the lens of its eye.',
      credit: 'PHOTO: JULIEN SAVOIE / INATURALIST, CC BY' } },
    { add: { type: 'box', x: X[4], y: 108, w: W2, h: 121, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[4] + 3, y: 111, w: W2 - 6, h: 6, color: 'red', text: 'SKYR FIRST, ALE LATER' } },
    { add: { type: 'body', x: X[4] + 3, y: 117.5, w: W2 - 6, h: 40, ...one, text: skyr } },
    { add: { type: 'deck', x: X[4] + 20, y: 157.5, w: W2 - 40, h: 18, size: 10, leading: 1.2, text: verse } },
    { add: { type: 'body', x: X[4] + 3, y: 176, w: W2 - 6, h: 52.5, ...one, text: skyr2 } },

    // the middle band
    { add: { type: 'box', x: 10, y: BY, w: W2, h: BH, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
    { add: { type: 'kicker', x: 13, y: BY + 3, w: W2 - 6, h: 6, color: 'red', text: 'SCHOOL DINNERS BY LAW' } },
    { add: { type: 'body', x: 13, y: BY + 9.5, w: W2 - 6, h: BH - 12, ...one, text: school } },

    { add: { type: 'box', x: X[2], y: BY, w: W2, h: BH, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[2] + 3, y: BY + 3, w: W2 - 6, h: 6, color: 'red', text: 'DINNER WITH THE GOVERNOR, 1856' } },
    { add: { type: 'body', x: X[2] + 3, y: BY + 9.5, w: W2 - 6, h: 46, ...one, text: governor } },
    { add: { type: 'deck', x: X[2] + 20, y: BY + 56, w: W2 - 40, h: 24, size: 10.5, leading: 1.2, text: rx } },
    { add: { type: 'body', x: X[2] + 3, y: BY + 81, w: W2 - 6, h: 14.5, ...one, text: governor2 } },

    { add: { type: 'box', x: X[4], y: BY, w: W2, h: BH, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
    { add: { type: 'kicker', x: X[4] + 3, y: BY + 3, w: W2 - 6, h: 6, color: 'red', text: 'VISITORS AT TABLE' } },
    { add: { type: 'body', x: X[4] + 3, y: BY + 9.5, w: W2 - 6, h: BH - 12, ...boxText, text: visitors } },

    // the bottom band: the recipe, the month ahead, the prices
    { add: { type: 'box', x: 10, y: CY, w: W2, h: CH, fill: '#f2d7d3', border: 0 } },
    { add: { type: 'kicker', x: 13, y: CY + 3, w: W2 - 6, h: 6, color: 'red', text: 'AT HOME · KLEINUR, AS PRINTED IN 1858' } },
    { add: { type: 'body', x: 13, y: CY + 9.5, w: W2 - 6, h: 17, ...one, text: recipeIntro } },
    { add: { type: 'body', x: 13, y: CY + 27, w: W2 - 6, h: 30, ...one, italic: true, text: recipe } },
    { add: { type: 'body', x: 13, y: CY + 58.5, w: W2 - 6, h: 36, ...boxText, size: 8.8, leading: 1.34, gap: 0.35, text: recipeNow } },
    { add: { type: 'image', x: 13, y: CY + 94, w: W2 - 6, h: 34.5, img: 'p14-twist', fit: 'contain', caption: '', credit: 'DRAWING: THE WORLD POST' } },

    { add: { type: 'box', x: X[2], y: CY, w: W2, h: CH, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
    { add: { type: 'kicker', x: X[2] + 3, y: CY + 3, w: W2 - 6, h: 6, color: 'red', text: 'THE MONTH AHEAD · ICELAND IN MAY 2027' } },
    { add: { type: 'body', x: X[2] + 3, y: CY + 9.5, w: W2 - 6, h: CH - 12, ...boxText, size: 9, leading: 1.38, gap: 0.5, text: almanac } },

    { add: { type: 'box', x: X[4], y: CY, w: W2, h: CH, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[4] + 3, y: CY + 3, w: W2 - 6, h: 6, color: 'red', text: 'WHAT THINGS COST' } },
    { add: { type: 'body', x: X[4] + 3, y: CY + 9.5, w: W2 - 6, h: CH - 12, ...one, size: 9.5, leading: 1.4, gap: 0.7, text: prices } },
  ],
};
