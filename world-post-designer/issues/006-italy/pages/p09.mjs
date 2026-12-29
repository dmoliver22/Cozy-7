// Issue 006 · page 9 · THE MAP, right half: the south, the islands, the volcanoes, the Bay of Naples; two stories the
// map can show: Venice's high water and the ground at Pozzuoli.
// Venice: the tide office's calendar for 2023 (Comune di Venezia, CPSM, with ISPRA and CNR-ISMAR), Tabella 4a, counted
//   by year in drawings/venice_tides.json (324 tides of 110 cm or more, 1872-2019; decade totals checked against the
//   calendar's Figure 6); Tabella 5 for the records (194 cm, 4 Nov 1966; 189 cm, 12 Nov 2019; 151 cm, 17 Nov 2019);
//   Tabella 4b's heading for MOSE ("from October 2020 the failure to reach 110 cm in Venice is due to the operation of
//   the MOSE system"), its row of 3 Oct 2020 (city blank, offshore 119 cm) and 8 Dec 2020 (139 cm in the city).
//   Mean sea level "about 33 cm higher" than the 1897 datum: p. 23. Months: November 108 of 324.
//   Not printed: a reason for 8 December 2020 (the table gives none); counts after 2021.
// Pozzuoli: Lyell, Principles of Geology, vol. 1 (1830), pp. 453-457 (PD; the pull quote is p. 453); the Civil Protection Department's "Past
//   events" page for the Phlegraean Fields (1905-45, 1970-72, the arch, 3 March 1970, 1982-84, 4 Oct 1983,
//   Monteruscello); the Prefettura di Napoli's plan of December 2023 ("the ruins of the Roman market").
//   Not printed: how many people were moved (no official figure), "16,000" vs "10,000" earthquakes ("thousands").
// The picture: Lyell's frontispiece, engraved by T. Bradley after de Jorio (1820), Wellcome Collection b29328123_0001,
//   canvas 8, Public Domain Mark; the brown foxing taken out by printing from the red channel only.

const venice = `What has changed in Venice is not that the sea comes in, but how often. The city’s tide office lists every tide of 110 centimetres or more measured in the city since 1872. There were 30 in the 78 years to 1949, and 294 in the 70 years after. The worst month is November, with a third of them.
The highest of all, 194 cm, came on 4 November 1966, the day the Arno flooded Florence. The second, 189 cm, came on 12 November 2019, in a year with 28. One reason the numbers climb: the heights are measured from a zero fixed in 1897, and the average sea now stands about 33 cm above it.
Since October 2020, the tide office notes, the tides that would have reached 110 cm have been held off by MOSE, the movable barriers between the lagoon and the sea. Not all of them: on 8 December 2020 the water in the city reached 139 cm.`;

const pozzuoli = `In 1830 the geologist Charles Lyell opened his Principles of Geology with this picture: three marble columns at Pozzuoli, on the Bay of Naples. They were, he wrote, “forty-two feet in height; their surface is smooth and uninjured to the height of about twelve feet above their ped\u00ades\u00adtals. Above this, is a zone, twelve feet in height, where the marble has been pierced by a species of marine perforating bivalve”. In the holes there were still shells.
Only the sea could have put them there. The columns, Lyell reasoned, must first have sunk under the waves, and then been raised out again. The building was not the Temple of Serapis of its old name but a Roman market, and the ground under it is still on the move.
Between 1905 and 1945 it sank about a metre. In the crisis of 1970–72 it rose about 177 cen\u00adti\u00adme\u00adtres, and for a few months boatmen could pass under an arch in the harbour standing up in their boats. On 3 March 1970, with cracks in many houses, the people of the Rione Terra quarter began to be moved out. From 1982 to 1984 it rose another 179 cen\u00adti\u00adme\u00adtres, 3.34 metres since 1970, with thousands of small earthquakes. In October 1983 one of magnitude 4 damaged the town, and part of its people were moved, in the end to a new district at Monteruscello. Here the slow rise and fall has its own name: bradisismo.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE MAP', sub: 'The south: two active volcanoes, nine dormant ones, and the Bay of Naples enlarged' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 426, img: 'p09-map', fit: 'contain', treatment: 'none',
      caption: 'Volcanoes as the Civil Protection Department classes them: active ones have erupted in the last few years; those last active more than 10,000 years ago count as extinct and are not shown.',
      credit: 'MAP: THE WORLD POST · VOLCANOES: DIPARTIMENTO DELLA PROTEZIONE CIVILE · PLACES: GEONAMES (CC BY 4.0)' } },
    { add: { type: 'box', x: 138, y: 42, w: 180, h: 98, fill: '#ffffff', border: 0.3 } },
    { add: { type: 'kicker', x: 142, y: 46, w: 172, h: 7, text: 'THE HIGH WATER IN VENICE', color: 'ink' } },
    { add: { type: 'image', x: 142, y: 55, w: 172, h: 47, img: 'p09-tides', fit: 'contain', treatment: 'none', showCaption: false,
      credit: 'SOURCE: COMUNE DI VENEZIA, CENTRO PREVISIONI E SEGNALAZIONI MAREE (WITH ISPRA AND CNR-ISMAR), TIDE CALENDAR 2023' } },
    { add: { type: 'body', x: 142, y: 104, w: 172, h: 33, columns: 3, gutter: 4, size: 8.5, leading: 1.3, gap: 0.3, dropcap: false, indent: true, text: venice } },
    { add: { type: 'box', x: 214, y: 264, w: 104, h: 190, fill: '#ffffff', border: 0.3 } },
    { add: { type: 'kicker', x: 218, y: 268, w: 96, h: 7, text: 'THE GROUND THAT BREATHES', color: 'ink' } },
    { add: { type: 'image', x: 218, y: 277, w: 46, h: 75, img: 'p09-lyell', fit: 'contain', treatment: 'none',
      caption: 'Lyell’s frontispiece, 1830. The rough band halfway up each column is the bored marble.',
      credit: 'WELLCOME COLLECTION (PUBLIC DOMAIN)' } },
    { add: { type: 'pullquote', x: 268, y: 279, w: 46, h: 72, style: 'rules', size: 12, text: 'The memorials of physical changes, inscribed on the three standing columns in most legible characters by the hand of nature.', attribution: 'Charles Lyell, 1830' } },
    { add: { type: 'body', x: 218, y: 355, w: 96, h: 96, columns: 2, gutter: 4, size: 8.5, leading: 1.3, gap: 0.3, dropcap: false, indent: true, text: pozzuoli } }
  ]
};
