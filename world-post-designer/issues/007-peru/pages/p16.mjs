// Issue 007 · page 16 · NEXT MONTH, the back page: India next; three clarifications to Issue 006's back page; letters;
// subscribe; how the paper is made.
// Sources, read directly (research_notes/next-india.md has the passages):
//   Midnight, 14-15 August 1947: Constituent Assembly Debates, vol. V, 14 August 1947 (Lok Sabha Secretariat reprint, 2014,
//     book 1; archive.org eparlib.nic.in.760449, OCR): the Fifth Session "commenced in the Constitution Hall, New Delhi, at
//     Eleven p.m."; "Shrimati Sucheta Kripalani ... sang the first verse of the VANDE MATARAM song"; Nehru: "At the stroke of
//     the midnight hour, when the world sleeps, India will awake to life and freedom."; the President: "It is just half a minute
//     to 12. I am expecting the clock to strike 12."; "As the clock struck twelve (mid-night), Mr. President and all the Members
//     stood up and took the pledge"; the pledge, "to the service of India and her people".
//   Ramanujan: Collected Papers of Srinivasa Ramanujan, ed. Hardy, Seshu Aiyar and Wilson (Cambridge, 1927; archive.org
//     pli.kerala.rare.28155, OCR): the letter, "Madras, 16th January 1913. Dear Sir, I beg to introduce myself to you as a clerk
//     in the Accounts Department of the Port Trust Office at Madras on a salary of only £20 per annum."; Hardy: the letters
//     "resulted ultimately in his journey to England"; sailed "on the 17th March 1914" (Seshu Aiyar and Ramachandra Rao);
//     Hardy's taxi-cab No. 1729, "rather a dull one", "No, ... it is a very interesting number".
//   Peak XV: A. S. Waugh, letter dated Dehra, 1 March 1856, in "Papers relating to the Himalaya and Mount Everest", Proceedings
//     of the Royal Geographical Society 1 (1857), pp. 345-347 (archive.org in.ernet.dli.2015.104535, OCR): "the peak designated
//     XV", "most probably it is the highest in the whole world", "without any local name that we can discover", "before we are
//     allowed to penetrate into Nepal", "my respected chief and predecessor, Colonel Geo. Everest", "'Mont Everest'", 29,002
//     feet, "the accordance of the independent heights is closer than could have been anticipated".
//   Gwalior (also the oil: "in order (to provide) oil for the lamps", the oil-millers "should give one pali of oil per oil-mill" every
//     month, p. 161): E. Hultzsch, "Two inscriptions of the Vaillabhattasvamin temple at Gwalior", Epigraphia Indica 1 (1892),
//     pp. 154-162 (archive.org in.ernet.dli.2015.69993, OCR): "a small monolithic temple ... on a turn of the road leading up to
//     the Gwalior Fort"; the second inscription "dated in the year 933 (in words and figures)" (Vikrama era, so 876-877 CE: the
//     870s); the town gave land "two hundred and seventy royal hastas — hasta 270 — in length ... for a flower-garden"; the
//     gardeners "should daily give ... fifty garlands — mala 50 —"; "for as long a time as the moon, the sun and the earth exist".
//     No claim is printed about the oldest zero.
//   Photograph: NASA, iss073e0685684 (images-api.nasa.gov record): "Underneath a starry night sky, the city lights of New Delhi,
//     India, and its surrounding suburbs glitter below Earth's atmospheric glow and at the edge of the Himalayas. This
//     photograph was taken at approximately 2:55 a.m. local time as the International Space Station orbited 260 miles above."
//     21 August 2025. Turned the right way up (the frame was shot upside down) and cropped; not recoloured.
//   Clarifications: Acosta in Grimston's English (pages 4-5; Hakluyt Society 1880); Bingham, National Geographic, April 1913,
//     p. 403: "two and one-half times his usual day's wage" against Inca Land (1922), p. 315: "three or four times the ordinary
//     daily wage" (research_notes/front-machu-picchu.md); Acosta, VI.17, p. 423: "at every topu, which was a league and a halfe
//     one from an other" (research_notes/khipu-chasquis-road.md, verify-V2-inca-potato.md).
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33;
const small = { size: 9.5, leading: 1.4, gap: 0.3, dropcap: false, indent: false, justify: false };

const CX = [10, 89.5, 169, 248.5], CW = 73.5;
const items = [
  ['The clock strikes twelve', `At eleven at night on 14 August 1947, India’s Constituent Assembly met in New Delhi, and Sucheta Kripalani sang the first verse of Vande Mataram. Jawaharlal Nehru rose: “At the stroke of the midnight hour, when the world sleeps, India will awake to life and freedom.” Near midnight the President spoke: “It is just half a minute to 12.” As the clock struck, the members stood and pledged themselves to the service of India and her people.`],
  ['A letter from a clerk', `“Dear Sir, I beg to introduce myself to you as a clerk in the Accounts Department of the Port Trust Office at Madras on a salary of only £20 per annum.” Srinivasa Ramanujan sent that letter to G. H. Hardy in Cambridge on 16 January 1913, with pages of his own mathematics. Fourteen months later he sailed for England. Hardy would remember a taxi numbered 1729, and what Ramanujan said about it.`],
  ['Peak XV', `In 1856 the Surveyor General of India, Andrew Waugh, wrote that a mountain known in his office as Peak XV was “most probably the highest in the whole world”. His surveyors were not allowed into Nepal, so they had measured it from afar. Their separate results agreed “closer than could have been anticipated”, at 29,002 feet. It had no local name that he could discover, he wrote, so he named it after his old chief, George Everest.`],
  ['Zeros in stone', `In the 870s the town of Gwalior gave a temple a flower garden 270 royal yards long, and promised it fifty garlands a day from its gardeners, “for as long a time as the moon, the sun and the earth exist”. The stone that records the gift, on a little temple on the road up to Gwalior Fort, gives the numbers in words and in figures, with a zero in each. Every oil-mill in the town was to send oil for the lamps, once a month.`]
];
const also = `Also in Issue 008: what things cost in rupees, and the map.`;

const letters = `Clarifications. The back page of Issue 006 promised you this issue. It told three things less exactly than this issue does. Nothing in it was wrong, but each was less than the whole story.
We quoted José de Acosta on the khipus as if the words were his own. He wrote in Spanish, in 1590; the English is Edward Grimston’s translation of 1604, which is how we quote him throughout this issue (pages 4 and 5).
We wrote that Hiram Bingham paid Melchor Arteaga “three or four times the ordinary daily wage”. Those are Bingham’s words in his book Inca Land, of 1922. In National Geographic in 1913 he had written “two and one-half times his usual day’s wage”.
We joined Cieza de León’s runners, a house every half-league, to Acosta’s sea fish two days old. Acosta himself put the runners’ houses a league and a half apart (page 5).
The rest of that page holds: the small boy is on pages 1 and 2, the knotted strings on page 4, the runners and the fish on page 5, the potato on page 6, the map on pages 8 and 9, and what things cost in soles on page 14.
Letters. We read everything. If you know a true story about a country we have not yet visited, or have one to add, write to us at the address on our website. If a date, a name or a translation in this issue is wrong, we would rather hear it from you than from nobody. Letters chosen for print may be shortened, and we print a writer’s name and town unless asked not to.`;

const subscribe = `One country. One newspaper. A month of extraordinary true stories, each printed with the date and the place it happened.
The World Post is published once a month on real newsprint, one country to an issue. The simplest way to keep every country is to subscribe. Twelve issues are delivered flat, each year’s map pages ready to pull out and pin up. The first year, one country a month: Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India, Kenya, China, Australia and Ethiopia.
Details of how to subscribe, and of gift subscriptions, are on our website.`;

const colophon = `The World Post is written, checked and laid out once a month, one country at a time, on sixteen pages of 332 by 475 millimetres.
Every story is researched from the record: the documents themselves where they survive, the museums and libraries that hold them, the newspapers of the day and the scholars who have studied them. Where the sources disagree, or the evidence is thin, or we could not reach the document itself, the sentence says so. We print rumour as rumour, and legend as legend. Nothing in this issue depends on the month it was printed except the two dated panels on page 14. Translations from Spanish are our own unless a translator is named.
The pictures come from collections that have placed them in the public domain or released them under open licences, chiefly the Royal Danish Library, which keeps Guaman Poma’s drawings, the Internet Archive, the US Geological Survey and NASA. Peru protects photographs for seventy years, so every photograph here is old, or United States government work, or, like the khipu on page 4, given to everyone by the museum that took it; otherwise, we drew. The maps and diagrams are drawn for the paper, chiefly from Natural Earth, GeoNames and OpenStreetMap: © OpenStreetMap contributors, under the Open Database Licence.
Issue 007 was researched and written in December 2026. The research notes and sources are kept with the issue; readers who want to see them can ask.`;

const IY = 225;   // the four promises
const CY = 294;   // clarifications, subscribe, colophon

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'NEXT MONTH', sub: 'India next, three clarifications to Issue 006’s back page, and goodbye until August' } },

    // A · India, Issue 008
    { add: { type: 'kicker', x: 10, y: 38, w: 312, h: 7, text: 'NEXT MONTH · ISSUE 008 · INDIA', color: 'ink' } },
    { add: { type: 'headline', x: 10, y: 46, w: 312, h: 14, size: 32, leading: 1.0, text: 'India, and the night the clock struck twelve' } },
    { add: { type: 'deck', x: 10, y: 61, w: 312, h: 13.5, text: 'Issue 008 goes to India on 1 August: the midnight when an assembly stood to take a pledge, a clerk’s letter to Cambridge, the sums that found the highest mountain, and zeros cut in stone.' } },
    { add: { type: 'image', x: 10, y: 76, w: 312, h: 145, img: 'p16-delhi', fit: 'cover', treatment: 'none',
      caption: 'New Delhi and its suburbs at about 2.55 in the morning, at the edge of the Himalayas, photographed from the International Space Station, some 260 miles up, on 21 August 2025. Above them, the glow of Earth’s atmosphere, and the stars.',
      credit: 'PHOTO: NASA, ISS073-E-0685684 · PUBLIC DOMAIN' } },
    ...items.flatMap(([title, text], i) => [
      { add: { type: 'headline', x: CX[i], y: IY, w: CW, h: 6, size: 12.5, leading: 1.0, text: title } },
      { add: { type: 'body', x: CX[i], y: IY + 6.5, w: CW, h: 51, columns: 1, size: 9.3, leading: 1.36, gap: 0, dropcap: false, indent: false, justify: true, text } }
    ]),
    { add: { type: 'body', x: 10, y: IY + 58.5, w: 312, h: 5, columns: 1, size: 9.5, gap: 0, dropcap: false, indent: false, justify: false, italic: true, text: also } },

    // B · clarifications and letters; subscribe; how this paper is made
    { add: { type: 'rule', x: 10, y: CY - 4, w: 312, h: 1, orientation: 'horizontal', thickness: 0.6 } },
    { add: { type: 'kicker', x: 10, y: CY, w: W2, h: 7, text: 'CLARIFICATIONS & LETTERS', color: 'ink' } },
    { add: { type: 'body', x: 10, y: CY + 9, w: W2, h: 162, columns: 1, ...small, size: 10.5, leading: 1.45, gap: 0.45, text: letters } },
    { add: { type: 'box', x: X[2], y: CY, w: W2, h: 171, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[2] + 5, y: CY + 5, w: W2 - 10, h: 7, text: 'SUBSCRIBE, AND COLLECT EVERY EDITION', color: 'ink' } },
    { add: { type: 'body', x: X[2] + 5, y: CY + 14, w: W2 - 10, h: 150, columns: 1, size: 14, leading: 1.55, gap: 0.6, dropcap: false, indent: false, justify: false, text: subscribe } },
    { add: { type: 'kicker', x: X[4], y: CY, w: W2, h: 7, text: 'HOW THIS PAPER IS MADE', color: 'ink' } },
    { add: { type: 'body', x: X[4], y: CY + 9, w: W2, h: 162, columns: 1, ...small, size: 10.5, leading: 1.45, gap: 0.45, text: colophon } }
  ]
};
