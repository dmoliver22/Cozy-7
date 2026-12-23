// Issue 005 · page 6 · THE ASSEMBLY: the Althing at Þingvellir, and the day Iceland chose one law.
// Checks: research_notes/althing-manuscripts-snorri.md (A1-A10) and verify-althing-books.md (items 1a and 2).
// Ari, Íslendingabók, chs. 2-8, in Vigfusson & York Powell, Origines Islandicae (1905), vol. 1 pp. 287-99, re-read in the OCR this
//   session: Úlfljótr and Grímr geitskor, the penny "to the temples", the 364-day year and Þorsteinn the Black's week, "it came
//   mighty near to their fighting together", "out of law", the cloak, the speech, "each side agreed" at its end, the exceptions,
//   Grímr of Mosfell "hoarse of speech". Grágás, Þingskapaþáttr (OI pp. 352-53): each man in his chieftain's booth.
// Þingvellir National Park, read this session (English and Icelandic): history (two weeks, business, 1928 law), Lögberg (two likeliest
//   places, the lawspeaker the only paid official and "the most powerful person in the country" at the assembly, 1262), Law Council
//   (48 chieftains, two advisers each, 1662, 1798), courts (about 960, a Fifth Court early in the 11th century, no executions under
//   the Commonwealth, 1117-18, Stóridómur 1564, Drekkingarhylur, Gálgaklettur, Höggstokkseyri, Brennugjá; the sign: 18 women
//   "most likely"), assembly site (duels on Öxarárhólmi until shortly after the conversion; church 1859; Flosagjá 25 m),
//   independence campaign (1843 decree, 1 July 1845, Latin School, advisory), World Heritage page (2 July 2004).
// Gaimard's atlas, caption of pl. 34 (abolished 1800). FRUS 1944 vol. III doc. 915 (17 June 1944, 2 p.m., at Lögberg; Sveinn
//   Björnsson). Bisiker, Across Iceland (1902): the pool, "infanticide or adultery". Not printed: the rain of 1944, the 13:30
//   opening, the dates of the drownings, Tynwald's claim, 1930 national park, the Doepler helmets.

const X = [10, 62.67, 115.33, 168, 220.67, 273.33];

const story = `In the summer of 999 or 1000 the chieftains of Iceland rode to their assembly ready to fight. The king of Norway had sent a priest to convert the country, and Iceland had split in two. Christians and heathens came to Þingvellir armed, and Ari the Learned, who wrote the story down more than a century later, says “it came mighty near to their fighting together”. Each side declared itself “out of law” with the other. Iceland was about to become two nations.
The Christians asked one of their leaders, Hallr of Síða, to speak the new law for them. He passed the task, with a payment, to the lawspeaker, Þorgeirr, though Þorgeirr was still a heathen. Þorgeirr went back to his booth, lay down and spread his cloak over himself. He lay there all that day and the night after, and said not a word.
The next morning he sat up and called everyone to the Law Rock. If the people did not all have one law, he told them, there would be fighting until the land was laid waste. By the end of his speech both sides had agreed to keep one law, whichever one he declared. He declared that everyone in Iceland should be baptised. But for the time being people might still eat horse meat, still leave unwanted babies out to die, as the old law allowed, and still sacrifice to the old gods, so long as no one saw them do it. A few years later, Ari says, those exceptions were taken away too.
The place where this happened is Þingvellir, ‘the assembly plains’, in the south-west of the island, where the river Öxará runs out of a long gorge towards a lake. Iceland had no king. According to Ari, once the land was settled, Úlfljótr, a Norwegian, brought out its first laws, and his foster-brother Grímr geitskór explored the whole island to find a place for a general assembly. Every man in the land gave Grímr a penny for it, and he gave the money to the temples. By Ari’s count the first Althing, the ‘all-assembly’, met about 930.
For two weeks each summer people came from all over Iceland, some to settle lawsuits and others to do business. Each man stayed in the booth of his chieftain. Men settled some quarrels by duelling on a little island in the river, until duels were banned soon after the conversion. At the heart of it all was the Law Rock, where anyone could step forward and speak.
The lawspeaker stood there and recited the law from memory: all of it over his three-year term, a third each summer, and the rules of the assembly every year. He was the only paid official in the country and, while the assembly sat, the most powerful man in it. The job needed a voice. One lawspeaker, Grímr of Mosfell, gave it up after two summers “because he was hoarse of speech himself”, and passed it to his nephew.
Laws could be made fast. When the wisest men noticed that “the summer was moving backward to the spring”, because their year of 364 days was too short, Þorsteinn the Black proposed at the Law Rock that a week be added every seventh summer, “and it was at once made law”.
A council of 48 chieftains, each with two advisers, made the laws. From about 960 there were courts for each quarter of the country, and early in the 11th century a fifth, for the cases they could not settle.
In 1262 Icelanders accepted the king of Norway, and the Law Rock fell silent. In 1662 its members acknowledged the absolute rule of the king of Denmark, and its last meeting at Þingvellir was in the summer of 1798. A royal order abolished it in 1800.
It came back as an idea. In the 19th century Iceland’s campaign for independence made Þingvellir its symbol, and in 1843 the king of Denmark ordered that the island should again have an assembly called the Althing. It met on 1 July 1845, in the Latin School in Reykjavík, to advise him; it had no power to make laws.
The Althing is often called the oldest parliament in the world. It is certainly one of the oldest, though it was silent for 45 years. A law of 1928 says its old home shall always belong to the Icelandic nation. No one knows exactly where the Law Rock stood; a flagpole marks one of the two likeliest places.
On 17 June 1944, at two in the afternoon, the Althing met at the Law Rock, or as near to it as anyone can tell. Its president declared the constitution of the Republic of Iceland in force, and the members elected Sveinn Björnsson the first president of an independent country, near the place where Þorgeirr had once stood up from under his cloak to keep the country whole.`;

const document = `Then the Christian men asked Hall o’ Side to speak them a law which the Christians should follow; but he got clear of this by feeing Thor-gar the Law-speaker that he should speak them, though he was still a heathen. And then when men went to the booths, he (Thor-gar) lay down and spread his rug over him, and so lay all that day and the night after, and spake never a word. But the next morning he sat up and gave the word for men to go to the Rock of Laws.
And as soon as men were come there he began his speech, and said that he thought that the condition of the people would be a sorry plight, if men were not all to have one constitution here in the land. … “And now this seems to me the best counsel, that we do not let their will prevail who are most eager against each other, but let us so umpire the cases between the two sides that each side may win part of his case, and let us all have one law and one faith. For this will be a true saying that if we break asunder the constitution we shall also break the peace.”
Then it was made law that all men should be Christians, and they should take baptism that were yet unbaptized here in the land; but that as to the exposure of children the old laws should stand, and also as to the eating of horse-flesh. Men might sacrifice secretly if they wished, but they should be under the lesser outlawry if witnesses could be brought forward thereto. But a few winters later this heathendom was taken away like the rest. This which came to pass Tait told us, how that Christendom came to Iceland.`;

const pool = `Under the Commonwealth there was no executioner at Þingvellir, and the National Park says no one was put to death or punished there in those centuries. That changed under the kings. In 1564 the Althing adopted the Stóridómur, the Great Judgment, and punishments at Þingvellir grew far harsher.
Women found guilty under it were drowned in a deep pool of the Öxará, Drekkingarhylur, the Drowning Pool. A sign beside it says that eighteen women were most likely drowned there. A guidebook of 1902 gave their crimes as “infanticide or adultery”. Other names on the plain keep the memory of those years: the Gallows Rock, the Bank of the Chopping Block and the Burning Rift.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE ASSEMBLY', sub: 'Þingvellir, about 930 to 1944: where Iceland made its laws in the open air' } },
    { add: { type: 'image', x: 10, y: 38, w: 259.33, h: 143, img: 'p06-thingvellir',
      caption: 'Þingvellir in the 1830s: the wall of the Almannagjá gorge, seen from the church, with travellers fording the river. Drawn by A. Mayer for Paul Gaimard’s Atlas historique (Paris, 1838–52).',
      credit: 'NATIONAL AND UNIVERSITY LIBRARY OF ICELAND, VIA ARCHIVE.ORG · PUBLIC DOMAIN' } },
    { add: { type: 'image', x: X[5], y: 38, w: 48.67, h: 143, img: 'p06-dates', fit: 'contain',
      caption: 'Sources: Ari, Íslendingabók; Þingvellir National Park; US State Department.', credit: 'DRAWING: THE WORLD POST' } },
    { add: { type: 'headline', x: 10, y: 186, w: 312, h: 18, size: 40, text: 'The lawspeaker who lay under his cloak' } },
    { add: { type: 'deck', x: 10, y: 205, w: 300, h: 13, text: 'For almost nine centuries Iceland made its laws in the open air, in a valley where two of the Earth’s plates pull apart. In the summer of 999 or 1000 the country nearly split in two, until one man lay down under his cloak to think.' } },
    { add: { type: 'body', x: 10, y: 221, w: 154, h: 244, columns: 3, size: 9.5, text: story } },
    { add: { type: 'rule', x: 165.5, y: 221, w: 1, h: 244, orientation: 'v', thickness: 0.3 } },
    { add: { type: 'box', x: X[3], y: 221, w: 154, h: 95, border: 0.4, borderColor: 'ink', fill: '#f3eee2' } },
    { add: { type: 'kicker', x: X[3] + 3, y: 224, w: 148, h: 7, color: 'red', text: 'THE DOCUMENT: HOW CHRISTIANITY CAME TO ICELAND' } },
    { add: { type: 'body', x: X[3] + 3, y: 231, w: 148, h: 8, columns: 1, size: 8.5, leading: 1.3, dropcap: false,
      text: 'From Ari the Learned’s Íslendingabók, the ‘Book of the Icelanders’, written in the early 12th century; the English of Vigfusson and York Powell, 1905.' } },
    { add: { type: 'body', x: X[3] + 3, y: 240, w: 148, h: 67, columns: 2, size: 8.5, leading: 1.3, dropcap: false, text: document } },
    { add: { type: 'body', x: X[3] + 3, y: 308, w: 148, h: 7, columns: 1, size: 8, leading: 1.25, dropcap: false,
      text: 'Thor-gar is Þorgeirr; Hall o’ Side is Hallr of Síða; Tait is Teitr, Ari’s foster-father, from whom he had the story.' } },
    { add: { type: 'image', x: X[3], y: 320, w: 154, h: 90, img: 'p06-rift', fit: 'contain',
      caption: 'Sources: Þingvellir National Park; US Geological Survey; Bisiker, Across Iceland (1902).', credit: 'DRAWING: THE WORLD POST' } },
    { add: { type: 'kicker', x: X[3], y: 414, w: 154, h: 7, color: 'ink', text: 'THE DROWNING POOL' } },
    { add: { type: 'body', x: X[3], y: 422, w: 154, h: 43, columns: 2, size: 9, leading: 1.3, dropcap: false, text: pool } }
  ]
};
