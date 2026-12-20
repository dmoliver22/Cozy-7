// Issue 003 · page 16 · back page: next month Mexico; subscribe; Behan at the anniversary; corrections; how the paper is made.
// Facts: Behan from the Dictionary of Irish Biography entry (scratch dib/behan-dib.txt, paraphrased); Mexico items are the candidate stories for Issue 004, to be checked by its research.

const teaser = `A volcano is born. On the afternoon of 20 February 1943 a farmer named Dionisio Pulido was working his cornfield near the village of Parícutin in Michoacán when the ground opened and began to smoke. By the next morning there was a cone taller than a house. It erupted for nine years and buried two villages in lava, leaving the front of a church standing out of the black rock, and it is one of very few volcanoes whose whole life, from the first smoke to the last, scientists have watched.
A temple in the Metro. When the tunnels for Mexico City's underground railway were dug in the 1960s, the workers at Pino Suárez station struck a small round Aztec temple to the wind god. The station was built around it. Passengers change trains beside it every day.
The butterflies that come home. Every autumn monarch butterflies that have never been there fly thousands of kilometres south from Canada and the United States to the same few hillsides of fir forest in the mountains of Michoacán and the State of Mexico, where they hang from the trees in millions all winter. Scientists did not find the place until 1975.
The sinking city. The capital stands on the bed of a lake the Aztecs built their city in, and as the water is pumped out from beneath it, parts of it sink by tens of centimetres a year. The golden Angel of Independence has needed fourteen extra steps since 1910.
Also in Issue 004: what things cost in pesos, a game played with a rubber ball three thousand years ago, and the map.`;

const subscribe = `One country. One newspaper. A month of extraordinary true stories, each printed with the date and the place it happened.
The World Post is published once a month on real newsprint, one country to an issue. The simplest way to keep every country is to subscribe. Twelve issues are delivered flat, each year's map pages ready to pull out and pin up. The first year, one country a month: Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India, Kenya, China, Australia and Ethiopia.
Details of how to subscribe, and of gift subscriptions, are on our website.`;

const obituary = `Brendan Behan died in the Meath Hospital, Dublin, on 20 March 1964. He was forty-one. His funeral to Glasnevin, with full IRA honours, was one of the largest the city had seen.
He was born on 9 February 1923 in Holles Street hospital, the eldest of the five children of a house painter then in prison as a republican, and a nephew of Peadar Kearney, who wrote the words of the national anthem. He joined the Fianna, the IRA's junior wing, at eight and the IRA itself at sixteen, and in November 1939, without anyone's orders, took himself to Liverpool with explosives, where he was arrested within days. After some months in Walton gaol he was sentenced, because of his age, to three years in Borstal, most of it at Hollesley Bay in Suffolk, and most of it, by his own account, he enjoyed. Deported home in 1941, he fired shots at policemen in Dublin within six months and was sentenced to fourteen years, of which he served under five.
Prison made him a writer. After prison came poems in Irish, three fine short stories and the makings of two books. The Quare Fellow, a play about the night before a hanging, opened at the tiny Pike Theatre in Dublin in 1954, the year he married Beatrice Salkeld, the daughter of the painter Cecil Salkeld, and in Joan Littlewood's London production of 1956 made him famous. A drunken television interview that year made him more so and taught him, the Dictionary of Irish Biography observes, "the promotional value of alcoholic outrage". An Giall, written in Irish in 1958, became The Hostage in London; Borstal Boy, published the same year, is his masterpiece, and his last completed book.
The rest was performance. He drank as a diabetic knowing what it would do, signed himself out of hospitals, and was avoided in the pubs where he had once been applauded. The books are still in print and still funny, which is what he would have asked.`;

const letters = `Corrections. No corrections to Issue 002, Egypt, have reached us. When they do we will print them here, with the page number and what the sentence should have said.
Letters. We read everything. If you know a true story about a country we have not yet visited, or have one to add about a country we have, write to us at the address on our website. The strangest ones usually arrive by post. Write about this issue too: if a date, a name or a translation is wrong, we would rather hear it from you than from nobody. Letters chosen for print may be shortened, and we print a writer's name and town unless asked not to.`;

const colophon = `The World Post is written, checked and laid out once a month, one country at a time, on sixteen pages of 332 by 475 millimetres.
Every story is researched from the record: the documents themselves where they survive, the museums and libraries that hold them, the newspapers of the day and the scholars who have studied them. The facts in this issue were checked against the sources listed in our research notes before they were set in type. Where the sources disagree, or the evidence is thin, or we could not reach the document itself, the sentence says so. We print rumour as rumour and superlatives with their owner's name attached. Nothing in this issue depends on the month it was printed except the two dated panels on page 14, which carry their dates for that reason.
The photographs come from collections that have placed them in the public domain or released them under open licences, chiefly the National Library of Ireland, the Library of Congress and the photographers of Wikimedia Commons, who are named. The credit line under each one gives the source and the licence. The maps and diagrams are drawn for the paper.
Issue 003 was researched and written in December 2026. The research notes and a list of sources are kept with each issue; readers who want to see them can ask.`;

export default {
  template: 'back',
  section: 'NEXT MONTH',
  headline: ['Next month: Mexico, and a volcano born in a cornfield'],
  deck: ['Issue 004 crosses the Atlantic on 1 April. A volcano that grew out of a farmer’s field in 1943, a temple inside a Metro station, the butterflies that fly thousands of kilometres to the same few forests every winter, and a capital city sinking into the lake it was built on.'],
  image: [{ img: 'p16-popocatepetl',
    caption: 'Popocatépetl, 5,400 metres, the smoking mountain of the Aztecs, seventy kilometres south-east of Mexico City, photographed from the International Space Station in February 2009 with steam rising from its crater. It has been erupting on and off since 1994.',
    credit: 'PHOTOGRAPH: NASA, ISS EXPEDITION 18 CREW (ISS018-E-028898) · PUBLIC DOMAIN' }],
  kicker: ['SUBSCRIBE, AND COLLECT EVERY EDITION', 'AT THE ANNIVERSARY · BRENDAN BEHAN, 1923–1964'],
  body: [subscribe, obituary],
  _layout: [
    { find: { type: 'image', nth: 0 }, set: { h: 114 } },
    { find: { type: 'box', nth: 0 }, set: { x: 10, y: 310, w: 101.33, h: 145 } },
    { find: { type: 'kicker', nth: 0 }, set: { x: 15, y: 316, w: 91.33 } },
    { find: { type: 'body', nth: 0 }, set: { x: 15, y: 327, w: 91.33, h: 124, size: 9.5, leading: 1.5 } },
    { find: { type: 'kicker', nth: 1 }, set: { x: 115.33, y: 310, w: 101.33 } },
    { find: { type: 'body', nth: 1 }, set: { x: 115.33, y: 321, w: 101.33, h: 134, columns: 1, size: 9, leading: 1.4, dropcap: false, indent: true, justify: true } },
    { add: { type: 'kicker', x: 10, y: 224, w: 206.67, h: 7, text: 'IN ISSUE 004 · MEXICO · APRIL 2027' } },
    { add: { type: 'body', x: 10, y: 233, w: 206.67, h: 71, columns: 3, size: 9.5, leading: 1.4, gap: 0.3, dropcap: false, indent: false, justify: true, text: teaser } },
    { add: { type: 'kicker', x: 220.67, y: 224, w: 101.33, h: 7, text: 'CORRECTIONS & LETTERS' } },
    { add: { type: 'body', x: 220.67, y: 233, w: 101.33, h: 71, columns: 1, size: 9, leading: 1.42, gap: 0.3, dropcap: false, indent: false, justify: false, text: letters } },
    { add: { type: 'kicker', x: 220.67, y: 310, w: 101.33, h: 7, text: 'HOW THIS PAPER IS MADE' } },
    { add: { type: 'body', x: 220.67, y: 321, w: 101.33, h: 134, columns: 1, size: 9, leading: 1.42, gap: 0.3, dropcap: false, indent: false, justify: false, text: colophon } }
  ]
};
