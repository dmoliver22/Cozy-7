// Issue 006 · page 2 · THE LAST DAY: Pliny the Younger's two letters to Tacitus (VI.16, the uncle; VI.20, the nephew), side by side.
// Quotations: Loeb 1915 (Melmoth rev. Hutchinson; public domain) as recorded in research_notes/vesuvius-graffiti-pliny-scrolls.md §§2.3–2.5;
// the mother's plea is our translation of the Latin there. Facts fixed: the uncle 55 (Latin "anno sexto et quinquagensimo"); the nephew 17
// ("duodevicesimum annum"); "a woman called Rectina" (Bassi is a conjecture); Pliny never names Pompeii in either letter (§2.7); the letters
// written in late 107 or early 108 (Getty 2019, verify-V1 §1a). The date box: verify-V1 §§1a–1f (the oldest manuscripts unanimous for
// 24 August; the 2018 charcoal note; the 2023–24 experiment; the park's conclusion of 12 December 2024). The casts box: verify-V1 §2a
// (2–5 February 1863, the Alley of the Skeletons, four people; "just over a hundred" casts and "more than a thousand" victims, the park's
// page of 2020; Settembrini as the park quotes him, our translation); the Quarterly Review of 1864 via Dyer 1867 (§3.1).
// Map: Mau 1902 for the coast ("about a mile and a quarter" from the sea; "less than a third of a mile" in antiquity, §5.3).

const intro = `Nearly thirty years later the historian Tacitus asked Pliny the Younger how his uncle had died. Pliny answered in two letters, the only account of the eruption by someone who lived through it, and neither of them mentions Pompeii. Here they are side by side, quoted from the English translation of 1915.`;

const uncle = `About one in the afternoon, Pliny’s mother pointed out to her brother “a cloud of very unusual size and appearance”. The admiral had sunbathed, taken a cold bath and eaten his lunch, and was at his books. He called for his shoes and climbed to a high point to watch. It rose, his nephew wrote, like a pine tree, “for it shot up a great height in the form of a trunk, which extended itself at the top into several branches”.
He ordered a fast ship, to take a closer look. As he left the house, a note came from a woman called Rectina, whose villa lay at the foot of the mountain, with no escape but by sea. He changed his plan, launched the big warships, and steered straight for the danger, dictating notes as he went.
Ash fell on the ships, hot and thick, then pumice and blackened stones. The sea turned suddenly shallow, and rubble from the mountain blocked the shore. The helmsman urged him to turn back. “Fortune befriends the brave,” Pliny said; “carry me to Pomponianus.”
At Stabiae Pomponianus had loaded his boats, but the wind was against him. The same wind carried Pliny in. He bathed, and sat down to supper “with great cheerfulness, or at least (what is equally heroic) with all the appearance of it”. Then he went to bed and slept, and snored.
In the night the courtyard filled with ash and pumice until the door of his room was nearly blocked, and they woke him. The house was rocking, so they went outside. “They tied pillows upon their heads with napkins; and this was their whole defence against the showers that fell round them.” “It was now day everywhere else, but there a deeper darkness prevailed than in the most obscure night.”
On the shore the sea was still too wild to sail. He lay down on a sail and asked for cold water. Then flames and a smell of sulphur scattered the others. He stood up, leaning on two slaves, and at once fell dead. He was 55. When daylight returned, his body was found “entire and uninjured”, its posture “that of a sleeping, rather than a dead man.”`;

const nephew = `His nephew, also called Pliny, was 17, and had chosen to stay at Misenum with his books. That night the earth shook so hard “that one might think that the world was not being merely shaken, but turned topsy-turvy”. He and his mother sat out in the forecourt. “I was not quite eighteen,” he wrote, and “I called for a volume of Livy, and began to read”. A Spanish friend of his uncle’s told them both off.
At six in the morning the buildings around them were tottering, and they left the town in a frightened crowd. The carriages they had ordered slid to and fro on level ground. “We beheld the sea sucked back,” leaving “many sea animals captive on the dry sand”. Over the land a black and dreadful cloud split open on long flames, like lightning but much larger, then came down over the sea and hid Capri and the headland of Misenum.
His mother begged him to run on without her. He was young and could get away, she said; she was old and heavy, and would die content if she had not been the cause of his death. He refused, took her by the hand, and made her walk faster.
Then the dark came, “not like that of a moonless or cloudy night, but of a room when it is shut up, and the lamp put out.” You could hear women shrieking, children crying, men shouting. Many believed “that there were no gods left anywhere, and that the last and eternal night was come upon the world.” Every now and then they had to stand up and shake off the ash, or be buried under it.
At last “the sun appeared, though lurid as when an eclipse is in progress”, on a world “cover’d over with a drift of ashes, as with snow”. They went back to Misenum, and waited for news of the uncle.`;

const when = `The oldest manuscripts of Pliny’s letter, the only ancient source to give a day, all say nine days before the Kalends of September: 24 August. For many years, though, scholars argued for the autumn. Pomegranates and walnuts had been found in the ruins, and braziers, and victims in heavy clothes.
In 2018 the excavators found a note scribbled in charcoal on a wall that was being redecorated: XVI K NOV, 17 October. It gives no year, but charcoal, they argued, could not last long, so it must have been written a week before the eruption.
So on 17 October 2023 the park’s archaeologists wrote their own copy in oak charcoal on the same wall, at the same height, and photographed it once a month. Ten months later it was still “perfectly legible” (our translation). In December 2024 they concluded that 24 August could not be ruled out. The pomegranates may have been stored; braziers were used for cooking too.
The question is open. This paper says AD 79, traditionally 24 August.`;

const hollows = `The ash that buried Pompeii set hard around many of the people it killed. In time their bodies decayed, and left hollows in the shape of their last moments, with the bones lying inside.
Between 2 and 5 February 1863, digging out a lane that came to be called the Alley of the Skeletons, the archaeologist Giuseppe Fiorelli found four such hollows, and had liquid plaster poured into them. When it had set and the ash was cleared away, there were four people: a man, two women and a girl. “We have death itself moulded and cast,” a writer in the Quarterly Review said in 1864. He noticed the girl, perhaps fifteen, and “her embroidered sandals”, and a big man who seemed to have lain down “to meet death like a brave man”.
By 2020, the park says, just over a hundred casts had been made, and the remains of more than a thousand victims found. Luigi Settembrini, the writer, told Fiorelli: “You have uncovered human pain, and anyone who is human feels it.”`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE LAST DAY', sub: 'Vesuvius, AD 79, told by the only eyewitness who wrote it down' } },
    { add: { type: 'headline', x: 10, y: 38, w: 206.67, h: 21, size: 52, text: 'A cloud like a pine tree' } },
    { add: { type: 'deck', x: 10, y: 61, w: 206.67, h: 19, text: 'One afternoon in AD 79 a boy of 17 watched a strange cloud rise across the bay. His uncle, the admiral of the Roman fleet, launched his warships and sailed towards it.' } },
    { add: { type: 'image', x: 220.67, y: 38, w: 101.33, h: 196, img: 'p02-fabris', fit: 'contain',
      caption: 'The mountain did it again in 1779. On the morning of 9 August Pietro Fabris drew this column of smoke from nature at Posillipo, across the bay: the nearest thing we have to a picture of Pliny’s pine tree.',
      credit: 'PLATE III, HAND-COLOURED, IN W. HAMILTON, SUPPLEMENT TO THE CAMPI PHLEGRAEI, NAPLES, 1779 · MCGILL UNIVERSITY LIBRARY · PUBLIC DOMAIN' } },
    { add: { type: 'image', x: 10, y: 83, w: 206.67, h: 104.8, img: 'p02-bay', fit: 'contain',
      caption: 'The bay from the International Space Station, turned with north at the top. In 1902 Pompeii lay about two kilometres from the sea; in AD 79, less than half a kilometre, by the archaeologist August Mau’s reckoning.',
      credit: 'PHOTOGRAPH: NASA, ISS EXPEDITION 67, 12 APRIL 2022 · PUBLIC DOMAIN · LABELS AND COURSE: THE WORLD POST' } },
    { add: { type: 'body', x: 10, y: 192, w: 206.67, h: 14, columns: 2, dropcap: false, indent: false, text: intro } },
    { add: { type: 'kicker', x: 10, y: 209, w: 101.33, h: 7, color: 'red', text: 'THE UNCLE · AT SEA, THEN AT STABIAE' } },
    { add: { type: 'kicker', x: 115.33, y: 209, w: 101.33, h: 7, color: 'red', text: 'THE NEPHEW · AT MISENUM' } },
    { add: { type: 'body', x: 10, y: 217, w: 101.33, h: 162, columns: 2, dropcap: false, text: uncle } },
    { add: { type: 'body', x: 115.33, y: 217, w: 101.33, h: 162, columns: 2, dropcap: false, text: nephew } },
    { add: { type: 'rule', x: 112.9, y: 209, w: 1, h: 170, orientation: 'v', thickness: 0.2, color: 'ink' } },
    { add: { type: 'box', x: 220.67, y: 240, w: 101.33, h: 139, border: 0.4, borderColor: 'ink', fill: '#f3eee2' } },
    { add: { type: 'kicker', x: 224.67, y: 243, w: 93.33, h: 7, color: 'red', text: 'WHEN WAS IT?' } },
    { add: { type: 'headline', x: 224.67, y: 251, w: 93.33, h: 9, size: 17, text: 'NONVM KAL. SEPTEMBRES' } },
    { add: { type: 'deck', x: 224.67, y: 260, w: 93.33, h: 5, size: 8.5, text: 'The oldest manuscripts of the letter: 24 August' } },
    { add: { type: 'headline', x: 224.67, y: 266, w: 93.33, h: 9, size: 17, text: 'XVI K NOV' } },
    { add: { type: 'deck', x: 224.67, y: 275, w: 93.33, h: 5, size: 8.5, text: 'Charcoal on a Pompeii wall, found 2018: 17 October, no year' } },
    { add: { type: 'body', x: 224.67, y: 283, w: 93.33, h: 93, columns: 2, size: 9.2, leading: 1.44, dropcap: false, justify: false, text: when } },
    { add: { type: 'box', x: 10, y: 385, w: 312, h: 80, border: 0.4, borderColor: 'ink', fill: '#f3eee2' } },
    { add: { type: 'kicker', x: 14, y: 388, w: 150, h: 7, color: 'red', text: 'THE HOLLOWS IN THE ASH' } },
    { add: { type: 'body', x: 14, y: 396, w: 154, h: 66, columns: 3, size: 9.5, leading: 1.34, dropcap: false, text: hollows } },
    { add: { type: 'image', x: 172, y: 389, w: 146, h: 72, img: 'p02-hollows', fit: 'contain', showCaption: false,
      caption: 'How the casts were made.', credit: 'DRAWING: THE WORLD POST' } }
  ]
};
