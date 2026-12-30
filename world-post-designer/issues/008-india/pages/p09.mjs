// Issue 008 · page 9 · THE MAP, right half of the spread (rebuilt after the independent review, 30 Dec 2026). The map runs
// across both pages: one drawing, drawings/wall_map.py with drawings/wall_places.json, 624 x 426 mm, cut at the fold. Its
// right-hand strip (page x 168-322) is left white for three boxes set here: one clock, with a drawn map of sunrise; the rains; the
// three lines in the north (the enlarged inset was dropped after the second review: the lines are on the big map). The places' hooks are on the map itself; each was checked against the page it cites (see wall_places.json).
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
//   rises 4.30, sets 5.40 p.m.; west tip (23.613 N 68.143 E) 6.33 and 7.31 p.m.; New Delhi 5.50 and 7.01 p.m., to the nearest minute. IST = UTC + 5.30.
// - The sunrise lines: drawings/p09_sunrise.py, the same NOAA equations.
// - Garden time: [via search, 30 Dec 2026, not read at source: the news sites are outside this session's network] several
//   independent accounts (Deccan Herald opinion page, The National, Newstrack, Wikipedia "Indian Standard Time" and "Time in India")
//   say Assam's tea estates have by a custom of British days kept "garden time" (bagan time), an hour ahead of IST; some say it is
//   not kept everywhere now. So the copy says "many" and "have long".

const CLOCK = `India keeps one time from end to end, five and a half hours ahead of Greenwich. But it spans almost thirty degrees of longitude, and the Earth takes four minutes to turn through each. On Independence Day the Sun is up over the eastern tip of Arunachal Pradesh at half past four. In Kutch, by the same clock, there are still two hours of night to go.
The tea gardens of Assam found their own answer. By a custom said to go back to the British planters, many have long kept “garden time”, an hour ahead of the rest of the country, so that the day’s picking starts nearer the light. On a garden that keeps it, nine o’clock is eight o’clock at the railway station.`;

const RAINS = `The dashed arrows on the map are the south-west monsoon, the wind that brings the summer rains in from the sea. It usually reaches Kerala around the start of June, and has normally covered the country by early July. In four months India gets “more than 75 %” of its year’s rain, says the government’s statistical year book. Subandhu pictured the rains playing chess with frogs (page 3). At Cherrapunji, in August 1841, a gauge caught twenty-two feet in the month (page 5).`;

const NORTH = `The black line round India on our map is the frontier India claims. India holds the plain ground inside it; the hatched ground in the north is held by Pakistan or by China.
The dashed line is the Line of Control with Pakistan. It began as a ceasefire line, agreed at Karachi in 1949, which ran from village to pass to numbered summit as far as Chalunka on the Shyok river, and then said only “thence north to the glaciers”. Both countries claim the Siachen, beyond where the words gave out, and Indian soldiers are posted on it.
The dotted line is the Line of Actual Control with China. The two sides, India’s government told Parliament in 2000, “have differences in perception” of where it runs.`;

const X = 170, W = 150;                   // the white strip of the map, inside the hairline at x 168
const box = (y, h, text) => ({ add: { type: 'body', x: X, y, w: W, h, columns: 2, gutter: 4.5, size: 10, leading: 1.4, dropcap: false, indent: true, justify: false, text } });
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'One clock and three sunrises, the rains, and three lines in the north' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 426, img: 'p09-map', fit: 'cover', treatment: 'none', showCaption: false,
      credit: 'MAP: THE WORLD POST · FRONTIERS, LINES, RIVERS: NATURAL EARTH · PLACES AND HEIGHTS: GEONAMES (CC BY 4.0)' } },

    { add: { type: 'kicker', x: X, y: 40, w: W, h: 6, text: 'ONE CLOCK FOR ALL INDIA', color: '#B5121B' } },
    { add: { type: 'headline', x: X, y: 46, w: W, h: 11, size: 24, text: 'In the east, the Sun is two hours early' } },
    { add: { type: 'image', x: X, y: 60, w: W, h: 146, img: 'p09-sunrise', fit: 'cover', treatment: 'none', showCaption: false,
      credit: 'DRAWING: THE WORLD POST · OUTLINE: NATURAL EARTH' } },
    box(212, 48, CLOCK),

    { add: { type: 'kicker', x: X, y: 266, w: W, h: 6, text: 'THE RAINS', color: 'ink' } },
    { add: { type: 'image', x: X, y: 273, w: W, h: 26, img: 'p09-rain', fit: 'cover', treatment: 'none', showCaption: false,
      credit: 'DRAWING: THE WORLD POST' } },
    box(302, 36, RAINS),

    { add: { type: 'kicker', x: X, y: 341, w: W, h: 6, text: 'THREE LINES IN THE NORTH', color: 'ink' } },
    box(349, 49, NORTH)
  ]
};
