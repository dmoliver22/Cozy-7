// Issue 004 · page 16 · NEXT MONTH, the back page: Iceland next; Zapata at the anniversary; a correction to Issue 003; subscribe;
// how the paper is made.
// Sources, read directly:
//   USGS, "Man Against Volcano: the eruption on Heimaey, Vestmann Islands, Iceland" (Williams and Moore, INF-75-22; public domain):
//     the eruption began early on 23 January 1973; "Within 6 hours after the eruption began, nearly all of Heimaey's 5,300
//     residents had been safely evacuated to the mainland"; "The fishing fleet in port expedited the evacuation"; seawater sprayed
//     from 7 February to 10 July 1973 (the booklet gives 7.3 and 7.8 million cubic yards in two places, so no volume is printed);
//     "The tongue of lava that almost blocked the harbor entrance … is now acting as a breakwater".
//   Library of Congress, Bain News Service negative "Gen. Zapata & staff" (LC-DIG-ggbain-01724; June 1911; names from the LoC
//     record; no known restrictions on publication). The 1914 Vanegas Arroyo broadside "El entierro de Zapata" (LoC 99615921),
//     seen and transcribed at research: three centavos, the Posada cut, the verses quoted (our translation).
//   This issue's page 5 for the correction (the cathedral's 2.4 m by October 1989, the 1993–98 underexcavation, Bellas Artes with
//     no figure, the Angel's nine steps and fourteen more).
// Via search, attributed or hedged:
//   Zapata: killed at the Hacienda de Chinameca on 10 April 1919 (UNAM, CNDH); born 8 August 1879 in Anenecuilco, "the date
//     usually given"; Guajardo's battalion feigned a revolt (Excélsior 2019); the Zapatista report of that day, quoted only in the
//     fragments confirmed ("El clarín tocó tres veces llamada de honor … al llegar el general en jefe al dintel de la puerta, de
//     manera alevosa y cobarde, a quemarropa"; "cayó para no levantarse más"), author not named; the body taken to Cuautla and
//     shown (Guajardo's own report on Wikisource; INEHRM); the double and the "compadre árabe" (UNAM), as what people said.
//     Plan de Ayala, 28 November 1911: "la inmensa mayoría de los pueblos y ciudadanos mexicanos no son más dueños que del terreno
//     que pisan" (article number not given, as editions differ). Jonacatepec and the horse are left out: not confirmed.
//   Iceland: Surtsey from 14 November 1963 to 5 June 1967, a reserve from 1965, scientists only (Environment Agency of Iceland,
//     UNESCO nomination, CSM); the women's day off, 24 October 1975, about 90 per cent, a crowd put at 25,000, the equal-rights law
//     the next year; the Althing from about 930 at Þingvellir until 1798, abolished 1800, meeting again in Reykjavík in 1845;
//     Laki, June 1783 to February 1784, followed by the loss of about a fifth of the population.
// Corrected Dec 2026, from Issue 005 as written (pp. 1, 12), and noted in Issue 005's Corrections: the evacuation ("by
// morning all but two or three hundred", not "within six hours"), the organisers' own estimate, and the act of 1976.
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W4 = 206.67;
const small = { size: 9.5, leading: 1.4, gap: 0.3, dropcap: false, indent: false, justify: false };

const items = [
  ['The town that fought a volcano', `In the early hours of 23 January 1973 the ground split open on Heimaey, an island off Iceland’s south coast, at the edge of its only town. By morning all but two or three hundred of its 5,300 people had left for the mainland, most of them in the fishing fleet, which was in port. Then the island fought back. For five months men sprayed seawater onto the advancing lava, and the tongue of it that had nearly closed the harbour mouth ended up, the US Geological Survey reported, as a breakwater sheltering the harbour from storms.`],
  ['An island born from the sea', `On 14 November 1963 the sea off the south coast began to smoke, and by the next day there was a new island. Surtsey went on erupting until June 1967. It was made a nature reserve while it was still growing, and no one but a few scientists may land on it, to watch how plants, insects and birds arrive on new ground.`],
  ['The day the women stopped', `On 24 October 1975 the women of Iceland took the day off: from their jobs, and from the cooking, the cleaning and the children. The organisers reckoned that nine in ten joined in, and a crowd put at 25,000 filled the centre of Reykjavík. The next year the Althing passed an act on the equality of women and men.`],
  ['The parliament in the open air', `From about 930 the chieftains of Iceland travelled each summer to Þingvellir, a plain of lava and cliffs north-east of where Reykjavík now stands, to make the laws and settle the feuds. The Althing met there until 1798. Abolished two years later, it met again, in Reykjavík, in 1845.`]
];
const also = `Also in Issue 005: the summer of 1783, when the Laki fissure poisoned the grass and a famine followed in which about one Icelander in five died; what things cost in krónur; and the map.`;
// where each promise starts, and the height of its text
const IY = [46, 97.25, 130.5, 163.75], IH = [41, 23, 23, 23];

const obituary = `Emiliano Zapata, who led the villages of Morelos through the Revolution, was shot dead at the gate of the Hacienda de Chinameca on 10 April 1919. He was thirty-nine.
He had been invited there by an enemy. For weeks Colonel Jesús Guajardo of the government army had been letting Zapata know that he was ready to change sides, and his battalion had staged a revolt to prove it. Zapata agreed to come to Chinameca, and rode in with about ten men. A guard was drawn up at the gate to honour him. A Zapatista report written that day says that “the bugle sounded the honour call three times”, and that as the commander-in-chief reached the threshold the soldiers fired, treacherously and cowardly, at point-blank range, and “our General Zapata fell, never to rise again.”
Zapata was born in the village of Anenecuilco on 8 August 1879, the date usually given, and grew up a farmer and a horseman in a state where the sugar estates had for years been taking the villages’ land. He joined the Revolution when it broke out, and when its new president was slow to give the land back he turned on him. His Plan de Ayala of 28 November 1911 said that “the immense majority of Mexico’s villages and citizens own no more than the ground they walk on”, and demanded that what had been taken from them be returned. He fought every government that would not do it.
In December 1914 Zapata’s army and Pancho Villa’s took Mexico City together. On the 6th the two men were photographed in the National Palace, Villa sitting in the president’s chair and Zapata beside him. Zapata, by one account, had refused to sit in it.
The army carried his body to Cuautla and put it on show, so that no one could doubt he was dead. Many in Morelos doubted it anyway. A double had died in his place, the story went, and Zapata had ridden away, some said to Arabia with an Arab friend.
He had been buried before. In 1914 word went round that he had died and been buried by his own men, and a Mexico City printer, Antonio Vanegas Arroyo, sold a sheet of verses about it, “El entierro de Zapata”, for three centavos, under a picture of him signed by José Guadalupe Posada. Even the verses were not sure. The soldiers sent to dig him up, they said, could not find the grave, for “Zapata always ran from that terrible bald lady”. They meant Death. She caught up with him five years later.`;

const letters = `Corrections. In Issue 003, on page 16, we promised that in Mexico City “the cathedral leans; the opera house has gone down by the height of a room”. The first half was out of date and the second we cannot stand behind. The cathedral did lean: by 1989 the foot of its west tower stood 2.4 metres lower than the far end of the church. But between 1993 and 1998 engineers drew clay out from under the parts that had sunk least, and undid most of the tilt. The Palacio de Bellas Artes did begin to sink almost as soon as it was built, but the figures for how far disagree, so we print none. The Angel of Independence tells the story better: see page 5. Later printings of Issue 003 carry the corrected sentence.
Letters. We read everything. If you know a true story about a country we have not yet visited, or have one to add about a country we have, write to us at the address on our website. If a date, a name or a translation in this issue is wrong, we would rather hear it from you than from nobody. Letters chosen for print may be shortened, and we print a writer’s name and town unless asked not to.`;

const subscribe = `One country. One newspaper. A month of extraordinary true stories, each printed with the date and the place it happened.
The World Post is published once a month on real newsprint, one country to an issue. The simplest way to keep every country is to subscribe. Twelve issues are delivered flat, each year’s map pages ready to pull out and pin up. The first year, one country a month: Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India, Kenya, China, Australia and Ethiopia.
Details of how to subscribe, and of gift subscriptions, are on our website.`;

const colophon = `The World Post is written, checked and laid out once a month, one country at a time, on sixteen pages of 332 by 475 millimetres.
Every story is researched from the record: the documents themselves where they survive, the museums and libraries that hold them, the newspapers of the day and the scholars who have studied them. Where the sources disagree, or the evidence is thin, or we could not reach the document itself, the sentence says so. We print rumour as rumour, and legend as legend. Nothing in this issue depends on the month it was printed except the two dated panels on page 14, which carry their dates for that reason. Translations from Spanish are our own unless a translator is named.
The photographs and pictures come from collections that have placed them in the public domain or released them under open licences, chiefly the Library of Congress, the US Geological Survey and NOAA, the Metropolitan Museum of Art, NASA and the naturalists of iNaturalist, who are named. The maps and diagrams are drawn for the paper; the coastlines are from Natural Earth.
Issue 004 was researched and written in December 2026. The research notes and a list of sources are kept with the issue; readers who want to see them can ask.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'NEXT MONTH', sub: 'Iceland next, Zapata at the anniversary, a correction, and goodbye until May' } },

    // A · next month: Iceland. Headline, deck and the drawn map across four columns; the promises down the right
    { add: { type: 'kicker', x: 10, y: 38, w: W4, h: 7, text: 'NEXT MONTH · ISSUE 005 · ICELAND', color: 'ink' } },
    { add: { type: 'headline', x: 10, y: 46, w: W4, h: 26, size: 30, leading: 1.0, text: 'Iceland, and the town that fought a volcano with the sea' } },
    { add: { type: 'deck', x: 10, y: 73, w: W4, h: 13, text: 'Issue 005 goes north on 1 May: a town that fought lava with the sea, an island born in 1963, the day the women stopped, and a parliament in the open air.' } },
    { add: { type: 'image', x: 10, y: 90, w: W4, h: 120.5, img: 'p16-iceland', fit: 'contain',
      caption: 'The places in Issue 005, and where Iceland lies: just south of the Arctic Circle, between Greenland and Norway.',
      credit: 'MAP: THE WORLD POST, FROM NATURAL EARTH' } },
    { add: { type: 'kicker', x: X[4], y: 38, w: W2, h: 7, text: 'IN ISSUE 005', color: 'ink' } },
    ...items.flatMap(([title, text], i) => [
      { add: { type: 'headline', x: X[4], y: IY[i], w: W2, h: 6, size: 12.5, leading: 1.0, text: title } },
      { add: { type: 'body', x: X[4], y: IY[i] + 6, w: W2, h: IH[i], columns: 1, size: 9.5, gap: 0, dropcap: false, indent: false, justify: true, text } }
    ]),
    { add: { type: 'body', x: X[4], y: 197, w: W2, h: 15, columns: 1, size: 9.5, gap: 0, dropcap: false, indent: false, justify: true, italic: true, text: also } },

    // B · at the anniversary: Zapata. Obituary in four columns; the 1911 photograph on the right
    { add: { type: 'kicker', x: 10, y: 220, w: W4, h: 7, text: 'AT THE ANNIVERSARY · EMILIANO ZAPATA, 1879–1919', color: 'ink' } },
    { add: { type: 'headline', x: 10, y: 228, w: W4, h: 12, size: 22, leading: 1.0, text: 'The bugle sounded three times, and then they fired' } },
    { add: { type: 'body', x: 10, y: 242, w: W4, h: 100, columns: 4, size: 9.5, dropcap: true, text: obituary } },
    { add: { type: 'image', x: X[4], y: 220, w: W2, h: 93.6, img: 'p16-zapata',
      caption: 'Emiliano Zapata, seated at the table in the centre, with his staff in June 1911. Seated left is his brother Eufemio; standing second from left, by the Library of Congress’s list of names, is Gildardo Magaña, to whom the report of Zapata’s death was sent eight years later.',
      credit: 'PHOTOGRAPH: BAIN NEWS SERVICE · LIBRARY OF CONGRESS' } },
    { add: { type: 'pullquote', x: X[4], y: 316, w: W2, h: 30, style: 'rules', size: 12, text: 'The immense majority of Mexico’s villages and citizens own no more than the ground they walk on.', attribution: 'Plan de Ayala, 1911 (our translation)' } },

    // C · corrections and letters; subscribe; how this paper is made
    { add: { type: 'kicker', x: 10, y: 348, w: W2, h: 7, text: 'CORRECTIONS & LETTERS', color: 'ink' } },
    { add: { type: 'body', x: 10, y: 357, w: W2, h: 108, columns: 1, ...small, text: letters } },
    { add: { type: 'box', x: X[2], y: 348, w: W2, h: 117, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[2] + 5, y: 353, w: W2 - 10, h: 7, text: 'SUBSCRIBE, AND COLLECT EVERY EDITION', color: 'ink' } },
    { add: { type: 'body', x: X[2] + 5, y: 362, w: W2 - 10, h: 98, columns: 1, size: 10.5, leading: 1.5, gap: 0.4, dropcap: false, indent: false, justify: false, text: subscribe } },
    { add: { type: 'kicker', x: X[4], y: 348, w: W2, h: 7, text: 'HOW THIS PAPER IS MADE', color: 'ink' } },
    { add: { type: 'body', x: X[4], y: 357, w: W2, h: 108, columns: 1, ...small, size: 9.2, text: colophon } }
  ]
};
