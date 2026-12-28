// Issue 005 · page 16 · NEXT MONTH, the back page: Italy next; on this day, 10 May 1940; three corrections to Issue 004's back
// page; subscribe; how the paper is made.
// Sources, read directly:
//   Italy (Issue 006): Corpus Inscriptionum Latinarum IV, ed. Zangemeister (Berlin, 1871; archive.org inscriptionespari00zang):
//     no. 1852 (Basilica), drawn at half size on plate XXII no. 4, "Pyrrhus Chio conlegae sal. / moleste fero quod audivi / te
//     mortuom. itaq(ue) vale" (our translation); nos. 1904, 2461 and 2487, the couplet "Admiror, paries, te non cecidisse ruinis,
//     qui tot scriptorum taedia sustineas" on the walls of the Basilica, the large theatre and the amphitheatre (our translation);
//     no. 2487 drawn at a tenth of its size on plate XI no. 11; no. 1864 (Basilica), "Samius Cornelio suspendere" (Kelsey: "go hang
//     yourself"). Mau, Pompeii, its Life and Art, tr. Kelsey (1902), ch. LVII:
//     "about three thousand" graffiti. Pliny the Younger, Letters VI.16, tr. Melmoth, rev. Bosanquet (Gutenberg 2811): the fleet
//     at Misenum, "Fortune ... favours the brave", the bath, the cheerful dinner, the snoring, the pillows tied on their heads. Philosophical Transactions 4 (1669),
//     pp. 1028-1034 (archive.org OCR, paraphrased only, not quoted): the lava over Catania's walls; people removing "the very
//     tiles, and beams". NASA Science, "Galileo's Finger": cut off by Gori on 12 March 1737 when the remains were moved within
//     Santa Croce; brought in 1841 to the Tribuna di Galileo, Florence; marble base with an inscription by Tommaso Perelli.
//   10 May 1940: FRUS 1940 vol. II, doc. 792 (Lothian to Hull, 10 May 1940) and doc. 795 (Kuniholm, Reykjavík, 29 May 1940);
//     Government of Iceland, Foreign Ministry note of 8 May 2020 (Howard Smith sailed with the force and presented his credentials
//     the day the occupation began, "probably unique"); E. Linklater, The Northern Garrisons (HMSO, 1941), pp. 24, 33; Department
//     of State Bulletin 5:107 (12 July 1941): Roosevelt to Congress, 7 July 1941, and the Icelandic Prime Minister's message of
//     1 July 1941 (Roosevelt would act only at the invitation of the Iceland Government; condition 1, withdrawal "immediately on
//     conclusion of present war"). Garrison about 41,000 before midsummer 1943; 120,000 inhabitants; Reykjavík 39,000 in 1941: Conn et al. 1964,
//     pp. 538, 499. Photograph: Conn, Engelman and Fairchild, Guarding the United States and Its Outposts (US Army Center of
//     Military History, 1964), p. 525, "U.S. Army Troops Arriving in Reykjavík, January 1942" (Department of Defense; PD).
//   Corrections: this issue's page 1 (first boats about 2.30 a.m.; by morning all but two or three hundred had left; heimaslod)
//     and page 12 (the organisers' own estimate; the act of 1976 and its Equal Status Council).
// Via search, attributed or hedged: the German consul taken away (Vikan 1961, Lesbók Morgunblaðsins 1972: "by later Icelandic
//   accounts"); the government's protest (an Althing speech; a 1950 Morgunblaðið retrospective); the last US servicemembers
//   leaving Iceland on 30 September 2006 (US Air Force news, af.mil; not printed). Not printed: the papers burning in the consul's bathtub, the
//   746 marines, the time of the landing (no 1940 source read); the Herculaneum scrolls and Ötzi (sources not opened).
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W4 = 206.67;
const small = { size: 9.5, leading: 1.4, gap: 0.3, dropcap: false, indent: false, justify: false };

const items = [
  ['What Pompeii wrote on its walls', `Before Vesuvius buried it in AD 79, Pompeii scribbled on its walls: greetings, insults, love notes and jokes, about three thousand of them found by 1900. One told a man called Cornelius to go and hang himself. And the same couplet turns up on three different walls: “I am amazed, O wall, that you have not fallen down in ruins, when you bear the tedious scribbles of so many writers.”`],
  ['The admiral who sailed towards the fire', `Pliny the Elder commanded the Roman fleet across the bay. When the great cloud rose he put to sea, telling his pilot that fortune favours the brave. At Stabiae, to calm his friend, he bathed, dined cheerfully and went to sleep, snoring. In the morning they went out with pillows tied on their heads against the falling stones. His nephew wrote down what happened next.`],
  ['The river of fire at Catania', `In the spring of 1669 lava from Etna crept for weeks across the villages on the mountain’s flank, up to the walls of Catania, and over them. It came so slowly, wrote English merchants living in Sicily, that people had time to carry off their goods and even the tiles and beams of their houses.`],
  ['The finger in the museum', `In 1737, when Galileo’s remains were moved to a new tomb inside the church of Santa Croce in Florence, a scholar called Anton Francesco Gori cut off one of his fingers. Since 1841 it has been on show in Florence, set on a marble base carved with an inscription in its honour.`],
];
const also = `Also in Issue 006: what things cost in euros, and the map.`;
const IY = [46, 85, 119, 149], IH = [32, 27, 23, 23];

const story = `Ice\u00adland had no army. Its king was the king of Den\u00admark, and on 9 April 1940 Ger\u00admany seized Den\u00admark. In London the Brit\u00adish government decided that if the Ger\u00admans came, even “on a very small scale”, Ice\u00adland could not stop them, and that Brit\u00adain would get there first.
On the morning of 10 May Brit\u00adish warships arrived off Reyk\u00adja\u00advík, and troops came ashore. With them, on the same voyage, came Howard Smith, Brit\u00adain’s new minister to Ice\u00adland, who presented his credentials that same day. That, Ice\u00adland’s For\u00adeign Min\u00adistry has remarked, was probably unique. Ice\u00adland’s government protested. The Ger\u00adman consul, Ice\u00adlandic accounts say, was taken away by the Brit\u00adish that same day.
The Icelanders, the Brit\u00adish novelist Eric Link\u00adlater wrote in an official booklet in 1941, “were displeased by the occupation of their country and, being unable to prevent it, they decided to ignore it”, with “an attitude of frosty indifference”. A neutral country, he admitted, “can hardly be expected to welcome the appearance of a foreign army at its quays”. The soldiers had their own complaint. Icelandic beer, Link\u00adlater reported, was “the depressing sort known as near-beer”. Page 3 explains why.
In June 1941 Brit\u00adain told Ice\u00adland that it needed its troops elsewhere. Pres\u00adident Roose\u00advelt would send Amer\u00adican troops instead, but only if he was invited, and Ice\u00adland invited him, with conditions: the Americans must leave “immediately on conclusion of present war”, and must send “only picked troops”, for Icelanders “have been unarmed for centuries and are entirely unaccustomed to military discipline”. On 7 July 1941 Pres\u00adident Roose\u00advelt told Con\u00adgress that forces of the US Navy “have today arrived in Ice\u00adland”, and promised that when the emergency was over “all Amer\u00adican forces will be at once withdrawn”.`;

const cable = `“British occupation of Iceland proceeding without resistance. Prime Minister estimates troops at 4,000. Other officials put figure as high as 7,000 … Radio station, harbor entrance, bridges, piers, and principal public buildings occupied … Feeling generally is that military occupation is necessary evil.”`;
const note = `“His Majesty’s Government accordingly decided to preclude this possibility, which would deprive Iceland of her independence, by themselves landing a force in Iceland; and that was done this morning. They have explicitly assured the Icelandic Government that they are acting solely to ensure the security of Iceland against a German invasion, that the force will be withdrawn at the end of the war and that they will not interfere with the administration of the Island.”`;

const letters = `Corrections. On the back page of Issue 004 we told you three things about Iceland that went further than the record.
We wrote that within six hours nearly all of Heimaey’s 5,300 people had been taken to the mainland. The words were the US Geological Survey’s, but the islanders’ own records are more careful: the first boat left at about half past two in the morning, and by morning all but two or three hundred people had left the island (page 1).
We wrote that nine Icelandic women in ten joined the day off “by the usual count”. It was the organisers’ own estimate (page 12).
And we wrote that within a year the Althing had passed a law guaranteeing women equal rights. That promised more than the law did. The act of 1976 was on the equality of women and men, and set up an Equal Status Council to promote it (page 12).
Later printings of Issue 004 carry the corrected sentences.
Letters. We read everything. If you know a true story about a country we have not yet visited, or have one to add, write to us at the address on our website. If a date, a name or a translation in this issue is wrong, we would rather hear it from you than from nobody. Letters chosen for print may be shortened, and we print a writer’s name and town unless asked not to.`;

const subscribe = `One country. One newspaper. A month of extraordinary true stories, each printed with the date and the place it happened.
The World Post is published once a month on real newsprint, one country to an issue. The simplest way to keep every country is to subscribe. Twelve issues are delivered flat, each year’s map pages ready to pull out and pin up. The first year, one country a month: Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India, Kenya, China, Australia and Ethiopia.
Details of how to subscribe, and of gift subscriptions, are on our website.`;

const colophon = `The World Post is written, checked and laid out once a month, one country at a time, on sixteen pages of 332 by 475 millimetres.
Every story is researched from the record: the documents themselves where they survive, the museums and libraries that hold them, the newspapers of the day and the scholars who have studied them. Where the sources disagree, or the evidence is thin, or we could not reach the document itself, the sentence says so. We print rumour as rumour, and legend as legend. Nothing in this issue depends on the month it was printed except the two dated panels on page 14, which carry their dates for that reason. Translations from Icelandic, Danish and Latin are our own unless a translator is named.
The pictures come from collections that have placed them in the public domain or released them under open licences, chiefly the US Geological Survey, NASA, the Ronald Reagan Presidential Library, the US Army, the libraries whose old books the Internet Archive has scanned, and the naturalists of iNaturalist, who are named. The maps and diagrams are drawn for the paper, chiefly from Natural Earth and OpenStreetMap: © OpenStreetMap contributors, under the Open Database Licence.
Issue 005 was researched and written in December 2026. The research notes and a list of sources are kept with the issue; readers who want to see them can ask.`;

const BY = 201;    // the 1940 band
const CY = 341;    // corrections, subscribe, colophon

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'NEXT MONTH', sub: 'Italy next, the morning the British came, three corrections, and goodbye until June' } },

    // A · next month: Italy, around two Pompeii graffiti
    { add: { type: 'kicker', x: 10, y: 38, w: W4, h: 7, text: 'NEXT MONTH · ISSUE 006 · ITALY', color: 'ink' } },
    { add: { type: 'headline', x: 10, y: 46, w: W4, h: 14, size: 30, leading: 1.0, text: 'Italy, and the wall that ought to have fallen down' } },
    { add: { type: 'deck', x: 10, y: 61, w: W4, h: 13, text: 'Issue 006 goes south on 1 June: what Pompeii wrote on its walls, an admiral who sailed towards Vesuvius, the lava that came over the walls of Catania, and Galileo’s finger.' } },
    { add: { type: 'image', x: 10, y: 76.5, w: W4, h: 71, img: 'p16-pyrrhus', fit: 'contain',
      caption: 'Scratched on a wall of the Basilica at Pompeii, and drawn at half size in 1871: “Pyrrhus to his colleague Chius, greetings. I am sorry to hear you are dead. So, farewell.”',
      credit: 'CORPUS INSCRIPTIONUM LATINARUM IV (BERLIN, 1871), PLATE XXII · VIA ARCHIVE.ORG · PUBLIC DOMAIN' } },
    { add: { type: 'image', x: 10, y: 150.5, w: W4, h: 45, img: 'p16-admiror', fit: 'contain',
      caption: '“I am amazed, O wall …”: the couplet as scratched in the amphitheatre, drawn at a tenth of its size.',
      credit: 'CIL IV (1871), PLATE XI' } },
    { add: { type: 'kicker', x: X[4], y: 38, w: W2, h: 7, text: 'IN ISSUE 006', color: 'ink' } },
    ...items.flatMap(([title, text], i) => [
      { add: { type: 'headline', x: X[4], y: IY[i], w: W2, h: 6, size: 12.5, leading: 1.0, text: title } },
      { add: { type: 'body', x: X[4], y: IY[i] + 6, w: W2, h: IH[i], columns: 1, size: 9.5, gap: 0, dropcap: false, indent: false, justify: true, text } }
    ]),
    { add: { type: 'body', x: X[4], y: 190.5, w: W2, h: 5, columns: 1, size: 9.5, gap: 0, dropcap: false, indent: false, justify: false, italic: true, text: also } },

    // B · on this day: 10 May 1940
    { add: { type: 'rule', x: 10, y: BY - 3.5, w: 312, h: 1, orientation: 'horizontal', thickness: 0.6 } },
    { add: { type: 'image', x: 10, y: BY, w: W2, h: 94, img: 'p16-troops',
      caption: 'American soldiers arriving in Reykjavík in January 1942, from the US Army’s own history of 1964. By the summer of 1943 the garrison had grown to about 41,000, in a country of about 120,000 people, of whom some 39,000 lived in Reykjavík.',
      credit: 'US ARMY PHOTOGRAPH · PUBLIC DOMAIN' } },
    { add: { type: 'box', x: 10, y: BY + 101, w: W2, h: 33, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
    { add: { type: 'kicker', x: 14, y: BY + 103, w: W2 - 8, h: 6, color: 'red', text: 'THE US CONSUL’S CABLE · 29 MAY 1940' } },
    { add: { type: 'body', x: 14, y: BY + 110.5, w: W2 - 8, h: 21, columns: 1, size: 8.8, leading: 1.3, gap: 0, dropcap: false, indent: false, justify: false, italic: true, text: cable } },
    { add: { type: 'kicker', x: X[2], y: BY, w: W4, h: 7, text: 'ON THIS DAY · 10 MAY 1940', color: 'ink' } },
    { add: { type: 'headline', x: X[2], y: BY + 8, w: W4, h: 12, size: 24, leading: 1.0, text: 'The envoy who came with an army' } },
    { add: { type: 'body', x: X[2], y: BY + 22, w: W4, h: 78, columns: 4, size: 9.5, dropcap: true, text: story } },
    { add: { type: 'box', x: X[2], y: BY + 101, w: W4, h: 33, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[2] + 4, y: BY + 103, w: W4 - 8, h: 6, color: 'red', text: 'WASHINGTON, 10 MAY 1940 · THE BRITISH AMBASSADOR TO THE US SECRETARY OF STATE' } },
    { add: { type: 'body', x: X[2] + 4, y: BY + 110.5, w: W4 - 8, h: 21, columns: 2, size: 9.8, leading: 1.3, gap: 0, dropcap: false, indent: false, justify: false, italic: true, text: note } },

    // C · corrections and letters; subscribe; how this paper is made
    { add: { type: 'kicker', x: 10, y: CY, w: W2, h: 7, text: 'CORRECTIONS & LETTERS', color: 'ink' } },
    { add: { type: 'body', x: 10, y: CY + 9, w: W2, h: 115, columns: 1, ...small, text: letters } },
    { add: { type: 'box', x: X[2], y: CY, w: W2, h: 124, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[2] + 5, y: CY + 5, w: W2 - 10, h: 7, text: 'SUBSCRIBE, AND COLLECT EVERY EDITION', color: 'ink' } },
    { add: { type: 'body', x: X[2] + 5, y: CY + 14, w: W2 - 10, h: 105, columns: 1, size: 12, leading: 1.5, gap: 0.4, dropcap: false, indent: false, justify: false, text: subscribe } },
    { add: { type: 'kicker', x: X[4], y: CY, w: W2, h: 7, text: 'HOW THIS PAPER IS MADE', color: 'ink' } },
    { add: { type: 'body', x: X[4], y: CY + 9, w: W2, h: 115, columns: 1, ...small, size: 9.2, text: colophon } }
  ]
};
