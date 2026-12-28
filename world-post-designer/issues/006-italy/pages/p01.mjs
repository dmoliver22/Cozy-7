// Issue 006 · page 1 · front: the wall. The headline is the couplet Pompeii scratched on three of its walls; under it, six of the
// scratched messages as CIL IV (1871) drew them from the plaster, set on a plastered wall with our translations (drawings/p01_wall.py);
// the opening in three columns; the coast figure and a note on reading the scratches down the right; the contents along the foot.
// Facts: research_notes/vesuvius-graffiti-pliny-scrolls.md §1.1 (Mau 1899 and 1902: more than 6,000 inscriptions, about 3,000 graffiti,
// about 1,600 election notices, more than 100 candidates; CIL 1864 Samius; the couplet in full in 1904 and 2487, the first line in 2461;
// the Basilica panels cut out in 1841, nineteen of them), §1.3 (Naples), §1.4 (576 and the sleepers and late drinkers, 64, 138, 807, 1477,
// 1852, 2119, 2124, 1684). "II" for E: CIL's note to 1864. Zangemeister: the plates are signed "C. Z. fecit".
// Stat: ISPRA 2024, more than 8,300 km, islands included (pisa-iceman-wolves-venice-facts.md; plan.md, the edition settings).

const opening = `Pompeii talked on its walls. In the streets and the shops, in the corridors of the theatre and the amphitheatre, on the plaster of the great hall called the Basilica, its people painted notices and scratched messages with anything sharp they had to hand. When Vesuvius buried the town, it buried what they had written, and kept it.
By 1899 more than 6,000 inscriptions had been recorded there, and about 3,000 of them were scratched messages, according to the archaeologist August Mau. About 1,600 more were painted election notices, naming more than a hundred candidates. Not all of them were kind. “The sneak thieves request the election of Vatia as aedile,” says one. Nearby, “all the people who are asleep” and “the whole company of late drinkers” back the same Vatia.
The walls were the town’s small ads, too. A shop that had lost a copper pot offered 65 sesterces to whoever brought it back, and something more, now too worn to read, for the thief. In the Arrius Pollio block, shops with rooms over them and “fine upper chambers” were to let from the first of July. Julia Felix offered her baths, “fitted up for the best people”, on a five-year lease. An inn was to let, with a dining room of three couches.
The scratches are where the people speak for themselves. “Samius to Cornelius: go hang yourself.” “Health to you, Victoria, and wherever you are may you sneeze sweetly.” A gambler boasted of his winnings. Someone saluted the emperor Nero and left two letters out of his titles. An old man begged a woman called Victoria for help. And a man called Pyrrhus heard that his colleague Chius had died, and said goodbye on a wall.
Someone even wrote a verse about all the writing: the couplet across the top of the wall above. It turns up three times, in full in the amphitheatre and in the Basilica, and its first line in the Large Theatre, so it was the kind of joke people copied.
In 1841 the Basilica’s plaster was cut away in nineteen panels and taken to the museum in Naples. Thirty years later the scholar Karl Zangemeister published drawings of the scratches, made from the walls themselves. Six of them are above.
Then, in AD 79, the writing stopped. Page 2 tells how.`;

const reading = `The scribblers of Pompeii wrote an E as two straight strokes, II, so NIIRONI on the wall is NERONI, “to Nero”.
The drawings above are each at their own size, not to one scale.`;

const inside = `The last day · page 2
Strange but true · page 3
The river of fire · page 4
The starry messenger · page 5
The tower that did not fall · page 6
The burnt library · page 7
The map of Italy · pages 8 and 9
The man in the ice · page 10
All brothers · page 11
The vote · page 12
“I can write!” · page 13
The table · page 14
Games and puzzles · page 15
Next month · page 16`;

export default {
  template: 'frontsentence',
  headline: ['‘I’m amazed, wall, that you haven’t fallen down’'],
  dateline: [{ place: 'POMPEII', date: 'AD 79' }],
  body: [opening, inside],
  image: [
    { img: 'p01-wall', fit: 'contain',
      caption: 'The wall: six messages scratched into the plaster of Pompeii, as they were drawn from the walls themselves for the Corpus of Latin Inscriptions (Berlin, 1871). The translations are ours.',
      credit: 'FACSIMILES: CIL IV, 1871 · PUBLIC DOMAIN · ARRANGED BY THE WORLD POST' }
  ],
  _layout: [
    { find: { type: 'masthead', nth: 0 }, set: { h: 46 } },
    { add: { type: 'edition', x: 10, y: 60, w: 154, h: 28, size: 66 } },
    { find: { type: 'dateline', nth: 0 }, set: { x: 168, y: 64, w: 154, h: 8, align: 'right' } },
    { find: { type: 'headline', nth: 0 }, set: { y: 93, h: 22, w: 312, size: 44, leading: 0.95 } },
    { add: { type: 'deck', x: 10, y: 117, w: 312, h: 9, size: 13,
      text: 'Before Vesuvius buried it, Pompeii wrote on every wall it had. Here is some of what it said.' } },
    { find: { type: 'image', nth: 0 }, set: { x: 10, y: 129, w: 312, h: 186 } },
    { find: { type: 'body', nth: 0 }, set: { x: 10, y: 321, w: 206.67, h: 101, columns: 3, size: 10, leading: 1.36, dropcap: true } },
    { add: { type: 'stat', x: 220.67, y: 321, w: 101.33, h: 56, number: '8,300', unit: 'km of coast',
      label: 'More than that, islands included, by the count of ISPRA, Italy’s national environment agency, in 2024. The map is on pages 8 and 9.' } },
    { add: { type: 'kicker', x: 220.67, y: 382, w: 101.33, h: 7, text: 'READING THE WALL', color: 'ink' } },
    { add: { type: 'body', x: 220.67, y: 390, w: 101.33, h: 32, columns: 1, size: 9, leading: 1.4, dropcap: false, indent: false, gap: 1.2, text: reading } },
    { find: { type: 'rule', nth: 0 }, set: { y: 426 } },
    { find: { type: 'kicker', nth: 0 }, set: { y: 430 } },
    { find: { type: 'body', nth: 1 }, set: { y: 439, h: 26, columns: 4, size: 9.5, leading: 1.55 } }
  ]
};
