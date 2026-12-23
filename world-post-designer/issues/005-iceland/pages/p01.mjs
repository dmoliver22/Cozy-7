// Issue 005 · page 1 · front: Heimaey, 23 January 1973. The headline across the top, the seawater photograph four columns wide,
// "The first night" down the right, the opening in four columns under the picture.
// Facts: research_notes/verify-heimaey.md §2 (the night, from heimaslod.is: main article, annal, boat register "1973 Allir í bátana",
// the police officer's account), §5 (seawater), §4 (the one death: USGS 1983 wording only). USGS 1976/1983 booklets for "Iceland's most
// important fishing port", "approximately one-third of the town". Stat: research_notes/verify-regulars.md (about 30 active volcanic systems).
// Picture: USGS general-interest booklet (1976 printing, p.12), uncredited US federal work, public domain; the booklet's date "May 4, 1975"
// is a misprint for 1973 (verify-heimaey.md §7). Descreened from the printed halftone.

const opening = `On the evening of Monday 22 January 1973 the wind dropped at last over the Westman Islands, off the south coast of Iceland. All that day a storm had blown at hurricane force, and the whole fishing fleet of Heimaey, the only island with people on it, lay tied up in the harbour. About 5,300 people lived in its town, Vestmannaeyjar, the most important fishing port in the country.
At five minutes to two in the morning a woman rang the police station to report a fire in the east of the town. The officers looked out and saw a column of flame. It was not a house. Just east of the old farm of Kirkjubær, little more than a kilometre from the town centre, the ground had split open, and along a crack that soon ran 1,600 metres across the island, lava was spouting into the dark in a curtain of fire. It was the first eruption in Iceland ever to begin inside a town.
The sirens went off on the roof of the police station and at the fire station. Firemen drove through the streets calling through loudhailers, and neighbours hammered on each other’s doors. Within an hour the town was awake and on its way down to the quays.
The storm had done them one kindness: every boat was in. At about half past two the first left with people on board, and over the next hours fifty-eight boats and ships carried the islanders across to Þorlákshöfn on the mainland. The fullest, Gjafar, took 375. The old and the sick, about three hundred of them, were flown out from the island’s airfield, some by helicopter. By morning all but two or three hundred people had left, and most of those who stayed behind were men.
The eruption went on for five months and took about a third of the town. In all that time one man died, killed by gas inside a building. Before it was over, the islanders had tried something that sounded mad: they turned the sea itself on the lava.
Continued on page 2.`;

const inside = `The fire and the sea · page 2
Strange but true · page 3
The haze · page 4
New ground · page 5
The assembly · page 6
The books come home · page 7
The map of Iceland · pages 8 and 9
The first · page 10
The house by the sea · page 11
The day off · page 12
The last · page 13
The table · page 14
Games and puzzles · page 15
Next month · page 16`;

export default {
  template: 'frontsentence',
  headline: ['At two in the morning the island split open. By daylight the town had gone to sea.'],
  dateline: [{ place: 'HEIMAEY, VESTMANNAEYJAR', date: '23 JANUARY 1973' }],
  body: [opening, inside],
  image: [
    { img: 'p01-seawater-jets',
      caption: 'Seawater sprayed straight onto the front of the lava from the outer harbour, 4 May 1973, to keep it from filling the harbour entrance. How the islanders did it is on page 2.',
      credit: 'PHOTOGRAPH: US GEOLOGICAL SURVEY, 1973 · PUBLIC DOMAIN' }
  ],
  _layout: [
    { find: { type: 'masthead', nth: 0 }, set: { h: 46 } },
    { add: { type: 'edition', x: 10, y: 60, w: 154, h: 28, size: 66 } },
    { find: { type: 'dateline', nth: 0 }, set: { x: 168, y: 64, w: 154, h: 8, align: 'right' } },
    { find: { type: 'headline', nth: 0 }, set: { y: 95, h: 44, w: 312, size: 50, leading: 0.95 } },
    { find: { type: 'image', nth: 0 }, set: { x: 10, y: 142, w: 206.67, h: 172 } },
    { find: { type: 'body', nth: 0 }, set: { x: 10, y: 319, w: 206.67, h: 101, columns: 3, size: 10, leading: 1.36, dropcap: true } },
    { add: { type: 'image', x: 220.67, y: 142, w: 101.33, h: 206, img: 'p01-first-night', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'stat', x: 220.67, y: 356, w: 101.33, h: 64, number: '30', unit: 'volcanic systems',
      label: 'Iceland has about thirty that are active, by the Icelandic Met Office’s count. Heimaey and Surtsey belong to the same one; page 5 has the island it made in 1963.' } },
    { find: { type: 'rule', nth: 0 }, set: { y: 426 } },
    { find: { type: 'kicker', nth: 0 }, set: { y: 430 } },
    { find: { type: 'body', nth: 1 }, set: { y: 439, h: 26, columns: 4, size: 9.5, leading: 1.55 } }
  ]
};
