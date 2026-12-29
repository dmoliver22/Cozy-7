// Issue 006 · page 16 · NEXT MONTH, the back page: Peru next; on this day, 25 June 1678; two clarifications to Issue 005's back
// page; subscribe; how the paper is made.
// Sources, read directly:
//   Peru (Issue 007): H. Bingham, Inca Land (Boston, 1922; Gutenberg 10772), ch. XVII, pp. 315-324: camp at Mandor Pampa;
//     Melchor Arteaga paid "a sol, three or four times the ordinary daily wage in this vicinity" (p. 315, seen on the page image,
//     archive.org incalandexplorat00bing_0 leaf 425); 24 July "dawned in a cold drizzle"; the bridge of "half a dozen very slender
//     logs ... lashed together with vines", Arteaga and Sergeant Carrasco "took off their shoes and crept gingerly across", Bingham
//     "got down on hands and knees and crawled across"; "an hour and twenty minutes" of hard climb; "dripping gourds full of cool,
//     delicious water" and "a few cooked sweet potatoes"; "Two pleasant Indian farmers, Richarte and Alvarez", crops on the
//     terraces; "They sent a small boy with me as a guide"; "a maze of beautiful granite houses!"; "From a crude scrawl on the walls
//     of one of the finest buildings, we learned that the ruins were visited in 1902 by Lizarraga" (p. 324, seen on the page
//     image, leaf 436; the same book says 1904 on p. 221, so the wall's 1902 is printed as the wall's). The 1913 article's
//     "50 cents" is not used. J. de Acosta, Natural and Moral History of the Indies (1590), tr. E. Grimston (1604), ed. Markham
//     (Hakluyt Society, 1880), vol. II, pp. 406-407 (Book VI ch. 8: the colours; the "egges", "a henne", "two burdens of grasse
//     for his horse") and Book VI ch. 17 ("sea-fish in Cusco, of two dayes old or little more, although it were above a hundred
//     leagues off"). P. de Cieza de León, Crónica del Perú (1553), tr. Markham (1864; Gutenberg 48770): the post-houses "Every
//     half-league", the runner who "before reaching the next house ... called it out to the other runner"; ch. XCIX, the
//     chuñus dried "in the sun", kept "from one harvest to another", and "Many Spaniards have enriched themselves and returned
//     prosperous to Spain by merely taking these chuñus to sell at the mines of Potosi". L. L. Locke, "The Ancient Quipu",
//     American Anthropologist 14 (1912), pp. 325-332: a knot is 1, 10 or 100 by its row, "the number system being strictly
//     decimal". Spooner et al., PNAS 102 (2005), abstract: a single origin of the cultivated potato "in Peru".
//     Photograph: National Geographic Magazine 24:4 (April 1913), p. 433, "MACHU PICCHU A MONTH LATER ... the rows of windowed
//     houses that had been hidden for centuries beneath the tropical forest", "Photo by Hiram Bingham"; the National Geographic
//     Society offprint scanned by BYU-Idaho, archive.org inwonderlandofpe00bing, leaf 57. Published in the US in 1913: public
//     domain there; Bingham died in 1956, so life + 70 ended on 31 December 2026.
//   25 June 1678: M. Deza, Vita di Helena Lucretia Cornara Piscopia (Venice, 1686; archive.org bub_gb_C4UWVV_k0eEC, OCR), ch. I
//     (born in Venice on 5 June 1646; parents of "la Dignità Procuratoria"; tutors in Spanish, French, modern and ancient Greek
//     and Hebrew), ch. VIII (the degree: "dopò modesta, e replicata repulsa piegò il capo all'obbedienza Paterna"; the date
//     chosen after the Octave of St Anthony and the fair; professors fetched from "le Ville intorno" in the vacation; the crowd
//     from Padua and "dalla vicina Dominante"; moved to the Cathedral, a little pulpit by the altar of the Virgin; "quasi
//     smarrita, e fuor di sè"; "il Testo del Filosofo"; "Pendevano dalla bocca di lei molte migliaia di persone"; the laurel and
//     the gown; the applause; the Latin formula, "loco praeter solitum ob nimiam Populi frequentiam ad examen electo"), the
//     theology question debated "da' più eruditi Personaggi d'Italia, e di Francia", some citing St Paul, settled by her illness
//     "à favore della sua modestia", and her death in July 1684, "dell'età sua trent'otto". All translations ours. No cardinal is
//     named: neither Deza nor Lupis (1689) names one.
//   Clarifications: this issue's page 1 (CIL IV 1904 and 2487 in full, 2461 the first line only) and page 5 (Museo Galileo,
//     inv. 2432: "long exhibited at the Biblioteca Laurenziana").
// Not printed: the payment in the 1913 article; the full names Toribio Richarte, Anacleto and Pablito Álvarez (not in Bingham);
//   any chasqui speed; any count of potato varieties (the ministry's page was not opened); Barbarigo.
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W4 = 206.67;
const small = { size: 9.5, leading: 1.4, gap: 0.3, dropcap: false, indent: false, justify: false };

const items = [
  ['Who got there first', `On a wet 24 July 1911 the American explorer Hiram Bingham paid a farmer, Melchor Arteaga, “three or four times the ordinary daily wage” to show him some ruins. He crossed the river on hands and knees, over logs lashed with vines. Up on the ridge two farmers, Richarte and Alvarez, were already growing crops on the old terraces. They gave him water and sweet potatoes, and sent a small boy to lead him into “a maze of beautiful granite houses”: Machu Picchu. On one of its walls a Peruvian, Lizárraga, had already scrawled his name, in 1902.`],
  ['Accounts in knotted string', `The Incas kept accounts in knots on coloured strings. Villagers, wrote the Jesuit José de Acosta in 1590, brought theirs to prove that an officer owed them for “so many egges”, “a henne” and “two burdens of grasse for his horse”. In 1912 Leland Locke showed the knots were numbers, counted in tens like ours.`],
  ['The runners who shouted the news', `Every half-league along the Inca road, wrote Cieza de León in 1553, stood a little house with two runners. Each called the news out to the next before he reached him. So, Acosta wrote, there was always sea fish in Cusco two days old, though the sea was over a hundred leagues away.`],
  ['The potato', `The potato was first grown in Peru, a genetic study concluded in 2005. In the high Collao, Cieza wrote, people dried theirs in the sun to keep from one harvest to the next, and Spaniards went home rich “by merely taking these chuñus to sell at the mines of Potosi”.`]
];
const also = `Also in Issue 007: what things cost in soles, and the map.`;
const IY = [84, 133.5, 164.5, 195.5], IH = [42, 23.5, 23.5, 23.5];

const story = `On 25 June 1678 the University of Padua examined a woman.
Elena Lucrezia Cornaro Piscopia, born in Venice on 5 June 1646, was the daughter of a Procurator of St Mark’s, one of Venice’s highest offices. Tutors came to teach her Spanish, French, Greek old and new, and Hebrew, and then philosophy and theology. It was her father who wanted the degree. Her biographer, Massimiliano Deza, wrote in 1686 that she refused more than once, and gave in only out of obedience to him.
To spare her a crowd, her father chose a day after the feast of St Anthony and Padua’s fair. It was the vacation, and messengers had to be sent round the countryside to fetch the professors. The news went with them. The nobility of Padua came, and ladies, gentlemen and clergy from other cities, above all from Venice, so many that the examination was moved from its usual place into the cathedral, where a little pulpit was set up beside the altar of the Virgin.
She arrived through packed streets “almost lost, and beside herself”, sure she had forgotten everything she had prepared. She knelt at the altar, and her calm came back. Then she explained a passage of Aristotle in elegant Latin, and “many thousands of people hung on her words”. Applause interrupted her again and again. She was made a Mistress and Doctor of Arts and Philosophy, in a doctor’s gown, with a crown of laurel on her head: the first woman known to have taken a doctorate at a university. “The laurel of a doctorate on a man’s brow is an ornament,” Deza wrote; “on a woman’s brow it is a miracle.”
She had studied theology too, and learned men in Italy and France argued over whether a woman could be a doctor of it, some quoting St Paul against it. Then she fell ill, which settled the matter, Deza wrote, in favour of her modesty. She died in 1684, aged 38.`;

const latin = `… eamdem Illustrissimam Dominam Helenam Lucretiam Cornaram Piscopiam, Virginem quidem doctissimam … Artium Liberalium & Philosophiae Magistram ac Doctricem in Dei Nomine approbamus … Datum & actum Paduae in Ecclesia Cathedrali, in Sacello Beatae Mariae Virginis, loco praeter solitum ob nimiam Populi frequentiam ad examen electo.`;
const english = `“… we approve the said most illustrious Lady Elena Lucrezia Cornaro Piscopia, a most learned maiden, as Mistress and Doctor of the Liberal Arts and of Philosophy, in the name of God … Given and done at Padua in the cathedral church, in the chapel of the Blessed Virgin Mary, a place chosen for the examination against custom, because of the very great crowd of people.”`;

const letters = `Clarifications. The back page of Issue 005 promised you two things about Italy that this issue tells more exactly. Neither was wrong; both were less than the whole story.
We wrote that the same couplet turns up on three different walls of Pompeii. It does, but in full on only two, in the Basilica and the amphitheatre; on the third, in the Large Theatre, someone wrote just its first line (page 1).
We wrote that since 1841 Galileo’s finger has been on show in Florence. So it has, but it was on show in Florence before that too: it had long been kept in the Laurentian Library (page 5).
The rest of that page holds: the admiral who sailed towards Vesuvius is on page 2, the lava that came over the walls of Catania on page 4, the map on pages 8 and 9, and what things cost in euros on page 14.
Letters. We read everything. If you know a true story about a country we have not yet visited, or have one to add, write to us at the address on our website. If a date, a name or a translation in this issue is wrong, we would rather hear it from you than from nobody. Letters chosen for print may be shortened, and we print a writer’s name and town unless asked not to.`;

const subscribe = `One country. One newspaper. A month of extraordinary true stories, each printed with the date and the place it happened.
The World Post is published once a month on real newsprint, one country to an issue. The simplest way to keep every country is to subscribe. Twelve issues are delivered flat, each year’s map pages ready to pull out and pin up. The first year, one country a month: Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India, Kenya, China, Australia and Ethiopia.
Details of how to subscribe, and of gift subscriptions, are on our website.`;

const colophon = `The World Post is written, checked and laid out once a month, one country at a time, on sixteen pages of 332 by 475 millimetres.
Every story is researched from the record: the documents themselves where they survive, the museums and libraries that hold them, the newspapers of the day and the scholars who have studied them. Where the sources disagree, or the evidence is thin, or we could not reach the document itself, the sentence says so. We print rumour as rumour, and legend as legend. Nothing in this issue depends on the month it was printed except the two dated panels on page 14. Translations from Italian, Latin and French are our own unless a translator is named.
The pictures come from collections that have placed them in the public domain or released them under open licences, chiefly the Wellcome Collection, the Smithsonian Libraries, NASA, the Metropolitan Museum of Art and the libraries whose old books the Internet Archive has scanned. Where photographing an Italian monument might have needed the state’s permission, we drew it. The maps and diagrams are drawn for the paper, chiefly from Natural Earth, GeoNames and OpenStreetMap: © OpenStreetMap contributors, under the Open Database Licence.
Issue 006 was researched and written in December 2026. The research notes and sources are kept with the issue; readers who want to see them can ask.`;

const BY = 239;    // the 1678 band
const CY = 341;    // clarifications, subscribe, colophon

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'NEXT MONTH', sub: 'Peru next, the day Padua’s cathedral filled to hear a woman examined, two clarifications, and goodbye until July' } },

    // A · Peru, Issue 007
    { add: { type: 'kicker', x: 10, y: 38, w: 312, h: 7, text: 'NEXT MONTH · ISSUE 007 · PERU', color: 'ink' } },
    { add: { type: 'headline', x: 10, y: 46, w: 312, h: 14, size: 32, leading: 1.0, text: 'Peru, and the small boy who showed the explorer round' } },
    { add: { type: 'deck', x: 10, y: 61, w: 312, h: 12, text: 'Issue 007 climbs into the Andes on 1 July: the farmers already living at Machu Picchu, accounts kept in knotted string, runners who shouted the news along the road, and the potato.' } },
    { add: { type: 'image', x: X[2], y: 76, w: W4, h: 155, img: 'p16-machupicchu', fit: 'cover',
      caption: 'Machu Picchu after the forest was cleared, photographed by Hiram Bingham: “the rows of windowed houses that had been hidden for centuries beneath the tropical forest”, as his caption put it in 1913.',
      credit: 'PHOTO: HIRAM BINGHAM · NATIONAL GEOGRAPHIC, APRIL 1913 · PUBLIC DOMAIN' } },
    { add: { type: 'kicker', x: 10, y: 76, w: W2, h: 7, text: 'IN ISSUE 007', color: 'ink' } },
    ...items.flatMap(([title, text], i) => [
      { add: { type: 'headline', x: 10, y: IY[i], w: W2, h: 6, size: 12.5, leading: 1.0, text: title } },
      { add: { type: 'body', x: 10, y: IY[i] + 6, w: W2, h: IH[i], columns: 1, size: 9.5, gap: 0, dropcap: false, indent: false, justify: true, text } }
    ]),
    { add: { type: 'body', x: 10, y: 226, w: W2, h: 5, columns: 1, size: 9.5, gap: 0, dropcap: false, indent: false, justify: false, italic: true, text: also } },

    // B · on this day: 25 June 1678
    { add: { type: 'rule', x: 10, y: BY - 3.5, w: 312, h: 1, orientation: 'horizontal', thickness: 0.6 } },
    { add: { type: 'kicker', x: 10, y: BY, w: W4, h: 7, text: 'ON THIS DAY · 25 JUNE 1678 · PADUA', color: 'ink' } },
    { add: { type: 'headline', x: 10, y: BY + 8, w: W4, h: 12, size: 24, leading: 1.0, text: 'The crowd that came to watch a woman become a doctor' } },
    { add: { type: 'body', x: 10, y: BY + 22, w: W4, h: 73, columns: 3, size: 9.5, dropcap: true, text: story } },
    { add: { type: 'box', x: X[4], y: BY, w: W2, h: 95, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
    { add: { type: 'kicker', x: X[4] + 4, y: BY + 3, w: W2 - 8, h: 6, color: 'red', text: 'THE DEGREE, AS DEZA PRINTED IT IN 1686' } },
    { add: { type: 'body', x: X[4] + 4, y: BY + 11, w: W2 - 8, h: 36, columns: 1, size: 9.8, leading: 1.34, gap: 0, dropcap: false, indent: false, justify: false, italic: true, text: latin } },
    { add: { type: 'body', x: X[4] + 4, y: BY + 50, w: W2 - 8, h: 42, columns: 1, size: 9.8, leading: 1.32, gap: 0, dropcap: false, indent: false, justify: false, text: english } },

    // C · clarifications and letters; subscribe; how this paper is made
    { add: { type: 'rule', x: 10, y: CY - 3.5, w: 312, h: 1, orientation: 'horizontal', thickness: 0.6 } },
    { add: { type: 'kicker', x: 10, y: CY, w: W2, h: 7, text: 'CLARIFICATIONS & LETTERS', color: 'ink' } },
    { add: { type: 'body', x: 10, y: CY + 9, w: W2, h: 115, columns: 1, ...small, text: letters } },
    { add: { type: 'box', x: X[2], y: CY, w: W2, h: 124, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[2] + 5, y: CY + 5, w: W2 - 10, h: 7, text: 'SUBSCRIBE, AND COLLECT EVERY EDITION', color: 'ink' } },
    { add: { type: 'body', x: X[2] + 5, y: CY + 14, w: W2 - 10, h: 105, columns: 1, size: 12, leading: 1.5, gap: 0.4, dropcap: false, indent: false, justify: false, text: subscribe } },
    { add: { type: 'kicker', x: X[4], y: CY, w: W2, h: 7, text: 'HOW THIS PAPER IS MADE', color: 'ink' } },
    { add: { type: 'body', x: X[4], y: CY + 9, w: W2, h: 115, columns: 1, ...small, size: 9.2, text: colophon } }
  ]
};
