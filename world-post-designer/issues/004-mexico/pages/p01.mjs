// Issue 004 · page 1 · front: Parícutin, 20 February 1943, as one giant sentence over the opening of the story.
// Facts: USGS Bulletin 965-D (Foshag and González Reyna, 1956), pp. 374–377, read in the original (research_notes/read-directly.md §1).
// Picture: NOAA NCEI slide 30_613, R.E. Wilcox, USGS, 1943; public domain (read-directly.md §2).

const opening = `Dionisio Pulido had farmed the land called Cuiyusuru, outside the village of Parícutin in the mountains of Michoacán, for thirty-one years. On a little knoll in it there was a hole that he and his brother had been throwing earth into for as long as they could remember, and that never filled. Pulido used to hide his ox yoke and his plough in it, to save carrying them home.
For a fortnight the ground had been shaking, by the end more than two hundred times a day, with noises underneath like distant thunder. In the nearest town, San Juan Parangaricutiro, the priest had the town’s holy image, the Señor de los Milagros, carried out of the church into the plaza in case the walls came down.
On Saturday 20 February 1943 Pulido went up to his land with his wife Paula, their small son, who was to mind the sheep, and his helper Demetrio Toral, to start the ploughing for the spring sowing. The sky was clear. Paula, sitting with the sheep in the shade of an oak, had watched a little whirlwind of dust run along a crack in the ground, laying down a fine grey powder, and had thought it pretty. When her husband came by she told him she had heard thunder under the ground.
A little after four he went to set fire to a pile of branches and saw that a crack had opened through the old hole, half a metre deep, running away across the field. He looked for signs that it had opened in the night and found none. He bent to light the branches again.
“I felt a thunder, the trees trembled,” he told the geologists who later took down his story, “and I turned to speak to Paula; and it was then I saw how, in the hole, the ground swelled and raised itself 2 or 2½ meters high, and a kind of smoke or fine dust—gray, like ashes—began to rise.” There was a hiss, loud and continuous, and a smell of sulphur. He tried to unyoke the oxen, could not find his wife or his son, and cried out to the Señor de los Milagros to save him. Then he got on his mare and galloped home to Parícutin, where his family were waiting, sure that he was dead. Paula had run before him. She had heard “a kind of loud whistle, like the noise of water falling on live coals or hot embers”, and seen pine trees thirty metres from the hole catch fire.
That night the people of San Juan saw red-hot stones flying up between the pine trees, and before midnight the thing in Pulido’s field began to roar. At eight the next morning he went back. Where his field had been there was a hill ten metres high, smoking and throwing out rocks with great violence. It did not stop for nine years.
Continued on page 2.`;

const inside = `The witnesses · page 2
Strange but true · page 3
Under the city · pages 4 and 5
The evidence · page 6
Invented here · page 7
The map of Mexico · pages 8 and 9
The ones who come back · pages 10 and 11
The reply · page 12
The long view · page 13
The table · page 14
Games and puzzles · page 15
Next month · page 16`;

export default {
  template: 'frontsentence',
  headline: ['On 20 February 1943, a farmer’s field in Mexico swelled up, hissed and became a volcano.'],
  dateline: [{ place: 'PARÍCUTIN, MICHOACÁN', date: '20 FEBRUARY 1943' }],
  body: [opening, inside],
  image: [
    { img: 'p01-paricutin-night',
      caption: 'Parícutin erupting at night in 1943, its first year. Red-hot bombs thrown from the crater trace the shape of the cone as they fall.',
      credit: 'PHOTOGRAPH: R. E. WILCOX, US GEOLOGICAL SURVEY, 1943, VIA NOAA NCEI · PUBLIC DOMAIN' }
  ],
  _layout: [
    { find: { type: 'masthead', nth: 0 }, set: { h: 46 } },
    { add: { type: 'edition', x: 10, y: 60, w: 154, h: 28, size: 66 } },
    { find: { type: 'dateline', nth: 0 }, set: { x: 168, y: 64, w: 154, h: 8, align: 'right' } },
    { find: { type: 'headline', nth: 0 }, set: { y: 94, h: 162, size: 98, leading: 0.9 } },
    { find: { type: 'body', nth: 0 }, set: { y: 262, h: 158, size: 11.5, leading: 1.4, dropcap: true } },
    { find: { type: 'image', nth: 0 }, set: { y: 262, h: 84 } },
    { add: { type: 'stat', x: 220.67, y: 352, w: 101.33, h: 68, number: '9', unit: 'years',
      label: 'from the first smoke in Pulido’s field to the last eruption, on 4 March 1952. Scientists watched the whole of its life.' } },
    { find: { type: 'rule', nth: 0 }, set: { y: 426 } },
    { find: { type: 'kicker', nth: 0 }, set: { y: 430 } },
    { find: { type: 'body', nth: 1 }, set: { y: 439, h: 26, columns: 4, size: 9.5, leading: 1.55 } }
  ]
};
