// Issue 008 · page 9 · THE MAP, right half: the far north enlarged and the three lines; the rains; one clock; and the list of
// places, numbered as on page 8's map.
// Sources (all read at source this round unless stated):
// - Cease-fire line agreement, Karachi, 27 July 1949 (UNCIP, annex 26), as printed in P. L. Lakhanpal, Essential Documents
//   and Notes on Kashmir Dispute, Delhi 1965, pp. 177-179 (archive.org vaze-essential-documents-and-notes-on-kashmir-dispute-b,
//   OCR): "Chorbat La (Point 16700), Chalunka (on the Shyok River), Khor thence north to the glaciers"; the one-inch map;
//   "so as to eliminate any no-man's-land"; "Done in Karachi on 27 July 1949", signed for India by S. M. Shrinagesh, for
//   Pakistan by J. Cawthorn, and for the Commission.
// - Simla Agreement, 2 July 1972, para 4(ii) (archive.org 6218758-India-Pakistan-720702-Simla-Agreement, the UN Peacemaker PDF).
// - Rajya Sabha, written answer 2134, 14 August 1986 (archive.org rsdebate.nic.in.325260): defence secretaries' talks on the
//   Siachen dispute, "a negotiated settlement of the issue in accordance with the Simla Agreement".
// - The 2007 trekking protest and India's reply: Lok Sabha unstarred 222, 19 November 2007, read at source.
// - Lok Sabha, question 44, 26 February 2016 ("defence personnel deployed at Siachen"; archive.org eparlib.nic.in.675641);
//   question 222, 19 November 2007 (trekking at Siachen, Pakistan's protest; eparlib.nic.in.554632).
// - Lok Sabha, unstarred 490, 26 April 2000: "The two sides have differences in perception of LAC"; the 1993 and 1996
//   agreements on "Peace and Tranquillity along the Line of Actual Control" (eparlib.nic.in.419526; also 403917, 2001).
// - Criminal Law Amendment Act 1961, ss. 2 and 4, Gazette of India, 18 May 1961 (research_notes/V5 §1a, page image).
// - Lok Sabha, unstarred 4071, 10 August 2016: Pakistan's Permanent Representative's letter of 2 May 2016 against the draft
//   Geospatial Information Regulation Bill's provisions on "wrong or false topographic information of India"
//   (archive.org eparlib.nic.in.687518, re-read this round).
// - The lines on the map: Natural Earth 5.1.1 (2022); the LAC leaves India's claimed frontier only in Ladakh (V5 §3c, point 3).
// - Rain: MoSPI, Statistical Year Book India, ch. 34 "Rainfall": "more than 75 %"; "Normal" within 10% of the long period
//   average, "Excess" above 110%, "Deficient" below 90% (V4, Question 3, read at source). Onset "around the start of June" in
//   Kerala, "by early July" and "from mid-September": V4's hedged wording (IMD unreachable).
// - Page 5's twenty-two feet: Yule, August 1841, 264 inches in the month, as page 5 prints it. Page 3: Subandhu's frogs.
// - The clock: our calculation (scripts M_clock.py, V4_almanac.py), 15 August, sea-level horizon: east tip (27.995 N 97.362 E)
//   rises 4.30, sets 5.39 p.m.; west tip (23.613 N 68.143 E) 6.32 and 7.30 p.m.; New Delhi 5.50. IST = UTC + 5.30.
// - Places: every line checked against the page it cites (see the notes beside PLACES below).

const THREE = `The Line of Control divides the part of Kashmir that India holds from the part held by Pakistan. It began as a ceasefire line. On 27 July 1949, at Karachi, officers of the two armies, meeting under a United Nations commission, signed an agreement. It traced the line across the mountains from place to place, by village, pass and numbered summit, as far as Chalunka, on the Shyok river, and Khor. After that it said only “thence north to the glaciers”. The line was to be drawn on a one-inch map, where there was one, and checked on the ground by the local commanders of both sides, “so as to eliminate any no-man’s-land”.
After the fighting of December 1971 the two governments agreed at Simla on 2 July 1972 that “the line of control resulting from the cease-fire of December 17, 1971 shall be respected by both sides without prejudice to the recognized position of either side”. Neither would “seek to alter it unilaterally”.
The Siachen Glacier, beyond the line’s end, is claimed by both. Indian soldiers are posted on it. When trekking parties went up in 2007, Pakistan protested; India replied that such expeditions had been going for years. In 1986 India’s Parliament was told that the two countries had agreed to seek a settlement “in accordance with the Simla Agreement”.
The Line of Actual Control runs between the ground India holds and the ground China holds. On our map it parts from the frontier India claims only in Ladakh, around Aksai Chin; elsewhere, in the data we use, the two run together. Even its course is not agreed. In 2000 India’s government told Parliament that the two sides “have differences in perception of LAC”. Agreements of 1993 and 1996 were made to keep “peace and tranquillity” along it.
A map of this frontier is also a matter of law. Under an Indian Act of 1961, anyone who questions “the territorial integrity or frontiers of India” in a way likely to harm its safety or security can be jailed for up to three years or fined, and every copy of a newspaper that does so can be declared forfeit. When India drafted a bill in 2016 against “wrong or false topographic information of India”, Pakistan’s representative at the United Nations wrote to object. Our lines are those of Natural Earth’s data of 2022.`;

const RAINS = `The arrows on the map opposite are the south-west monsoon, the wind that carries the summer rains in from the sea. It usually reaches Kerala, in the far south-west, around the start of June, and spreads north from there. By early July it has normally covered the whole country, and from mid-September it begins to withdraw from the north-west.
In those four months India gets about three-quarters of its rain for the year: “more than 75 %”, in the words of the government’s statistical year book. The same book calls a season “Normal” when the country’s rain from June to September comes within 10 per cent of the long-term average. Below 90 per cent it is “Deficient”; above 110, “Excess”.
The rains run all through this issue. Subandhu pictured them playing chess with frogs (page 3). At Cherrapunji, in August 1841, a rain gauge measured twenty-two feet of rain in the month (page 5).`;

const CLOCK = `All India keeps one time, Indian Standard Time, five and a half hours ahead of Greenwich: the clock of the meridian 82½ degrees east, which runs down the middle of the country. But the country spans almost thirty degrees of longitude, from 68° east in Kutch to 97° east in Arunachal Pradesh, and the Earth turns through a degree every four minutes. So the Sun keeps hours of its own. On Independence Day it rises over the eastern tip of India about two hours before it rises over the western one, and it sets there nearly two hours sooner. At the eastern tip it is highest in the sky at about five past eleven in the morning; in Kutch, at about two minutes past one. In Delhi it is up at about ten to six, and at Kanyakumari, in the far south, at about twelve minutes past six.`;

// PLACES: number · place: what · pages. Same numbers as the map (scratchpad scripts/M_places.json). Each checked:
// 1 p1 Assembly at 11 p.m. in New Delhi; p2 crowds, Red Fort; p3 Mehrauli pillar, Jai Singh's observatory at Delhi; p14 eclipse.
// 2 p2 Gandhi in Calcutta (Beliaghata); p3 Blochmann's American ice; p10 Sikdar "a mathematician from Calcutta".
// 3 p2 Khulna raised the flag on the 15th; the award gave it to Pakistan. 4 p2 "madness still raged in Lahore"; p3 ice 45 kos.
// 5-8 p3 (Mysore rockets; Jaipur sundial; Lonar; Assam tea). 9 p4 Madras clerk; p10 Lambton near Madras.
// 10 p4 Bose at Dacca University. 11 p5 Cherrapunji. 12 p6 Gwalior zero; p14 rice from Gwalior. 13-14 p7.
// 15 p1 stat, p10. 16 p10 Waugh at Dehra; p11 Nain Singh trained at Dehra; p12 Chandramukhi Basu's school in Dehra.
// 17 p10 theodolite at Tanjore; p13 Burnell "chiefly at Tanjore". 18 p10 Sandakphu (Harman, 1882); p11 A--k left Darjeeling
// (Sandakphu is 27 km west of Darjeeling: GeoNames 10366720 and the Darjiling point). 19-20 p11. 21-22 p12.
// 23 p12 school in Bombay; p14 Bombay household book, 1852. 24-25 p13. 26-27 p14. 28-29 p15. 30 p16.
const places = `The red numbers on the map follow the pages, in the order the stories are told. The figures at the end of each line are the pages to turn to.
1 · New Delhi: the Assembly’s midnight sitting, the crowds next morning, the iron pillar, Jai Singh’s observatory, and the eclipse · 1–3, 14
2 · Kolkata (Calcutta): Gandhi’s Independence Day, American ice at two annas, and the mathematician Radhanath Sikdar · 2, 3, 10
3 · Khulna, now in Bangladesh: the district that raised India’s flag on the 15th, and was given to Pakistan · 2
4 · Lahore, now in Pakistan: where “madness still raged”, and the ice came from mountains 45 kos away · 2, 3
5 · Mysuru (Mysore): Tipu Sultan’s rockets, which bounced · 3
6 · Jaipur: the giant sundial whose two halves disagree · 3
7 · Lonar: a lake in a meteorite crater · 3
8 · Assam: where tea grew wild · 3
9 · Chennai (Madras): the clerk who wrote to Cambridge, and the start of Lambton’s triangles · 4, 10
10 · Dhaka (Dacca), now in Bangladesh: the paper Satyendra Nath Bose sent to Einstein · 4
11 · Cherrapunji: the living bridges of the Khasi hills, and the rain · 5
12 · Gwalior: the zero cut in stone, and rice for Akbar’s kitchen · 6, 14
13 · Adalaj: the stepwell that, its stone says, a queen built · 7
14 · Patan: the Queen’s well · 7
15 · Peak XV (Everest): measured from the plains of India · 1, 10
16 · Dehradun (Dehra): the survey’s office, where Nain Singh learnt the stars, and Chandramukhi Basu’s school · 10–12
17 · Thanjavur (Tanjore): the theodolite dashed against a temple tower, and the judge Burnell · 10, 13
18 · Darjeeling, and Sandakphu to its west: where the explorer A——k set out, and Harman drew Peak XV · 10, 11
19 · Milam: Nain Singh’s birthplace, under the passes into Tibet · 11
20 · Lhasa: where Nain Singh walked in, counting his steps · 11
21 · Serampore: where Anandibai Joshee explained herself, in 1883 · 12
22 · Pune (Poona): where she was born · 12
23 · Mumbai (Bombay): her school, and a household book of 1852 · 12, 14
24 · Surat: the merchants who promised to stop writing Indian words, in 1617 · 13
25 · Patna: where Sake Dean Mahomed came from · 13
26 · Bahraich: rice for the emperor · 14
27 · Kanyakumari: the eclipse of 2 August 2027, from the southern tip · 14
28 · Fatehpur Sikri: Akbar’s city, and the story of a courtyard board · 15
29 · Kangra: the school of the chaupar drawing · 15
30 · Kozhikode (Calicut): where Vasco da Gama’s pilot steered, in 1498 · 16`;

const R = 220.67, LW = 206.67;
const BY = 334;                           // the two boxes under the story
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'The three lines in the north, the rains, one clock, and every place in this issue' } },

    { add: { type: 'kicker', x: 10, y: 38, w: LW, h: 7, text: 'THE FRONTIER ON OUR MAP', color: 'red' } },
    { add: { type: 'headline', x: 10, y: 45, w: LW, h: 14, size: 30, text: 'Three lines in the north' } },
    { add: { type: 'deck', x: 10, y: 60, w: LW, h: 11, size: 12, text: 'The black line round India on page 8 is the frontier India claims. In the far north it takes in ground India does not hold, and two more lines run inside it.' } },
    { add: { type: 'image', x: 10, y: 72, w: LW, h: 153, img: 'p09-north', fit: 'contain', treatment: 'none',
      caption: 'The far north of the map opposite, nearly three times larger. Glaciers are white; the hatching shows who holds what.',
      credit: 'MAP: THE WORLD POST · FRONTIERS, LINES, GLACIERS: NATURAL EARTH · PLACES: GEONAMES (CC BY 4.0)' } },
    { add: { type: 'body', x: 10, y: 228, w: LW, h: 102, columns: 3, gutter: 5, size: 9.8, leading: 1.4, dropcap: false, indent: true, justify: true, text: THREE } },
    { add: { type: 'rule', x: 10, y: BY - 2, w: LW, h: 1, orientation: 'h', style: 'solid', thickness: 0.3 } },

    { add: { type: 'kicker', x: 10, y: BY, w: 101.33, h: 7, text: 'THE RAINS', color: 'ink' } },
    { add: { type: 'image', x: 10, y: BY + 8, w: 101.33, h: 25.5, img: 'p09-rain', fit: 'contain', treatment: 'none', showCaption: false,
      credit: 'DRAWING: THE WORLD POST' } },
    { add: { type: 'body', x: 10, y: BY + 36, w: 101.33, h: 95, columns: 1, size: 9.8, leading: 1.4, dropcap: false, indent: true, justify: true, text: RAINS } },
    { add: { type: 'rule', x: 113.2, y: BY, w: 0.5, h: 131, orientation: 'v', style: 'solid', thickness: 0.3 } },
    { add: { type: 'kicker', x: 115.33, y: BY, w: 101.33, h: 7, text: 'ONE CLOCK FOR ALL INDIA', color: 'ink' } },
    { add: { type: 'image', x: 115.33, y: BY + 8, w: 101.33, h: 38, img: 'p09-clock', fit: 'contain', treatment: 'none', showCaption: false,
      credit: 'DRAWING: THE WORLD POST' } },
    { add: { type: 'body', x: 115.33, y: BY + 49, w: 101.33, h: 82, columns: 1, size: 9.8, leading: 1.4, dropcap: false, indent: true, justify: true, text: CLOCK } },

    { add: { type: 'rule', x: R - 2.5, y: 38, w: 0.5, h: 427, orientation: 'v', style: 'solid', thickness: 0.3 } },
    { add: { type: 'kicker', x: R, y: 38, w: 101.33, h: 7, text: 'PLACES IN THIS ISSUE', color: 'ink' } },
    { add: { type: 'body', x: R, y: 46, w: 101.33, h: 419, columns: 1, size: 9.6, leading: 1.36, gap: 1.6, dropcap: false, indent: false, justify: false, text: places } }
  ]
};
