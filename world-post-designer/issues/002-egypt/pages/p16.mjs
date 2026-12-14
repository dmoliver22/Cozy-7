// Issue 002 · page 16 · back page: next month Ireland; subscribe; obituary; corrections; how the paper is made.
// Facts: almanac-prices-obituary-pictures.md (Job C); Ireland items from general knowledge, to be checked by the Issue 003 research.

const teaser = `Older than the pyramids. The passage tomb at Newgrange, in the valley of the Boyne, was built about 3200 BC, some five centuries before the Great Pyramid of Giza. At dawn on the days around the winter solstice the sun shines down its 19-metre passage and lights the chamber for about seventeen minutes.
A monastery on a rock. Skellig Michael stands twelve kilometres off the coast of Kerry, and monks lived on it in beehive cells of dry stone, 600 steps above the sea, from about the sixth century to the twelfth.
The last of the islanders. In November 1953 the remaining two dozen people of the Great Blasket were taken off to the mainland. The island had produced three of the classics of modern Irish prose, written by a fisherman, a storyteller and a young man who left.
The jewels that vanished. In July 1907, days before a royal visit, the Irish Crown Jewels were found to be missing from a safe in Dublin Castle. Nobody was ever charged, and they have never been found.
Also in Issue 003: the book that monks illuminated 1,200 years ago and tourists queue to see; the ship built in Belfast that everybody has heard of and the ones nobody has; and the love songs from Deir el-Medina in the Chester Beatty Library, which turn out to be in Dublin (see page 14).`;

const subscribe = `One country. One newspaper. A month of extraordinary true stories, each printed with the date and the place it happened.
The World Post is published once a month on real newsprint, in a single edition. When an edition sells out it is not reprinted, so the simplest way to keep every country is to subscribe: twelve issues delivered flat, with each year's map pages ready to pull out and pin up. The first year, one country a month: Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India, Kenya, China, Australia and Ethiopia.
Details of how to subscribe, and of gift subscriptions, are on our website; the address is printed inside the front cover of every issue.`;

const obituary = `Nahed Yousri, who died in Cairo on 2 December 2026 at the age of 79, was one of the faces of Egyptian cinema in the years when it still filled the picture houses of the whole Arab world.
She was born Nahed Hassan Shukri in Cairo on 6 February 1947, by the most common account, and began acting in films in 1965, at eighteen. Her breakthrough came in 1971 with two pictures released in the same year, The Lady of the Black Moons and A Woman of Fire, which fixed the type she would play for a decade: glamorous, knowing and slightly dangerous. In the 1970s she also worked, as many of her generation did, in Lebanon, and in the 1980s she moved to the television serials that had become the Arab world's evening habit. Her last film, Disappeared Wife, was released in 1990, after which she withdrew from acting altogether.
She would have been 80 this month. Egyptian newspapers reported her death with the long filmographies they reserve for the stars of the old studios, and the Arabic channels ran the films again, as they do.`;

const letters = `Corrections. No corrections to Issue 001, Japan, have reached us. When they do we will print them here, with the page number and what the sentence should have said.
Letters. We read everything. If you know a true story about a country we have not yet visited, or have one to add about a country we have, write to the address inside the front cover; the strangest ones usually arrive by post. Write about this issue too: if a date, a name or a translation is wrong, we would rather hear it from you than from nobody. Letters chosen for print may be shortened, and we print a writer's name and town unless asked not to.`;

const colophon = `The World Post is written, checked and laid out once a month, one country at a time, on sixteen pages of 332 by 475 millimetres.
Every story is researched from the record: the documents themselves where they survive, the museums that hold them, the newspapers of the day and the scholars who have studied them. The facts in this issue were checked against the sources listed in our research notes before they were set in type; where the sources disagree, or the evidence is thin, or we could not reach the document itself, the sentence says so. We print rumour as rumour and superlatives with their owner's name attached.
The photographs are taken from collections that have placed them in the public domain or released them under open licences, chiefly the Library of Congress, the Metropolitan Museum of Art and NASA; the credit line under each one names the source and the licence. The maps and diagrams are drawn for the paper.
Issue 002 was researched and written in December 2026 and January 2027. The research notes and a list of sources are kept with each issue; readers who want to see them can ask.`;

export default {
  template: 'back',
  section: 'NEXT MONTH',
  headline: ['Next month: Ireland, and a tomb older than the pyramids'],
  deck: ['Issue 003 crosses to the Atlantic edge on 1 March: a tomb that catches the midwinter sun, monks on a rock in the ocean, the islanders who left the Blaskets in 1953, and the jewels that vanished from Dublin Castle in 1907 and have never been found.'],
  image: [{ img: 'p16-glendalough',
    caption: 'Glendalough, in the Wicklow mountains south of Dublin, where St Kevin founded a monastery in the sixth century. A photochrom print of about 1890 to 1900.',
    credit: 'PHOTOCHROM PRINT, ABOUT 1890–1900 · LIBRARY OF CONGRESS' }],
  kicker: ['SUBSCRIBE, AND COLLECT EVERY EDITION', 'OBITUARY · NAHED YOUSRI, 1947–2026'],
  body: [subscribe, obituary],
  _layout: [
    { find: { type: 'image', nth: 0 }, set: { h: 120 } },
    { find: { type: 'box', nth: 0 }, set: { x: 10, y: 310, w: 101.33, h: 145 } },
    { find: { type: 'kicker', nth: 0 }, set: { x: 15, y: 316, w: 91.33 } },
    { find: { type: 'body', nth: 0 }, set: { x: 15, y: 327, w: 91.33, h: 124, size: 9.5, leading: 1.5 } },
    { find: { type: 'kicker', nth: 1 }, set: { x: 115.33, y: 310, w: 101.33 } },
    { find: { type: 'body', nth: 1 }, set: { x: 115.33, y: 321, w: 101.33, h: 134, columns: 1, size: 9.5, leading: 1.45, dropcap: false, indent: true, justify: true } },
    { add: { type: 'kicker', x: 10, y: 224, w: 206.67, h: 7, text: 'IN ISSUE 003 · IRELAND · MARCH 2027' } },
    { add: { type: 'body', x: 10, y: 233, w: 206.67, h: 71, columns: 3, size: 9.5, leading: 1.4, gap: 0.3, dropcap: false, indent: false, justify: true, text: teaser } },
    { add: { type: 'kicker', x: 220.67, y: 224, w: 101.33, h: 7, text: 'CORRECTIONS & LETTERS' } },
    { add: { type: 'body', x: 220.67, y: 233, w: 101.33, h: 71, columns: 1, size: 9, leading: 1.42, gap: 0.3, dropcap: false, indent: false, justify: false, text: letters } },
    { add: { type: 'kicker', x: 220.67, y: 310, w: 101.33, h: 7, text: 'HOW THIS PAPER IS MADE' } },
    { add: { type: 'body', x: 220.67, y: 321, w: 101.33, h: 134, columns: 1, size: 9, leading: 1.42, gap: 0.3, dropcap: false, indent: false, justify: false, text: colophon } }
  ]
};
