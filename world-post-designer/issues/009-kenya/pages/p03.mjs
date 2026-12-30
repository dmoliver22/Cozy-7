// Issue 009 · page 3 · STRANGE BUT TRUE · custom: the back of a matatu. The page is the rear of a Nairobi minibus: two stories in the rear window,
// four and three stickers on the doors, the paper's own number plate, three plain coins for the fare.
// Sources:
// - Lion: J. H. Patterson, The Man-eaters of Tsavo (1907), pp. 282-288 [H, A]. Not one of the two lions of page 7.
// - Uhuru: NASA HEASARC; Astronautics and Aeronautics 1970, p. 395; Uhuru Data Analysis, Final Report, 1974 [V4]. Photograph GPN-2004-00018.
// - Honeyguide: H. A. Isack, Proc. 22 Int. Ornithol. Congr. (1999), pp. 1351-1357 [V4]. Little Rock: Gay Talese, New York Times, 10 Sept 1959, p. 8 [F, page seen].
// - Zebra: The Standard, 29 Sept 2016 [V6]; Eliot, The East Africa Protectorate (1905), p. 265 [H]. Water: our own sum (rate = Earth's turn x sine of latitude, 20 m from the line).
// - Clock: Steere, Handbook of the Swahili Language [H, C]. Matatu: K. Mutongi, Matatu (2017), pp. 5, 6, 29, 72, 217-219 [F]. Tents: C. H. Stigand, 1913, p. 153 [H, E].
// Not printed: a honeyguide that leads you to a lion; "an old oil rig"; the name of the man in the photograph; Ribeiro and the plague; Adam and Eve's name for the car.
const OX = 10, OY = 38, C = '#faf7ef';
const sticker = (x, y, w, h, head, hs, hh, text, bs = 9.3) => [
  { add: { type: 'headline', x: OX + x + 4, y: OY + y + 4, w: w - 7, h: hh, size: hs, leading: 1.04, text: head } },
  { add: { type: 'body', x: OX + x + 4, y: OY + y + 5 + hh, w: w - 8, h: h - hh - 7.5, columns: 1, size: bs, leading: 1.34, justify: false, dropcap: false, text } },
];
const LION = `One night on the new railway, a lion that had taken to eating the staff climbed on to the roof of Kimaa station and began to tear off the corrugated iron. The telegraph clerk was in the room underneath. He sat down at his instrument and sent those seven words to the Traffic Manager.
The lion cut its feet badly and gave up. Colonel Patterson, who tells the story, does not give the clerk’s name.
Next, an engine driver sat up all night for the lion in an iron water tank, with a hole in the side for his gun. The lion knocked the tank over and tried to pull him out through the top. The tank was just too deep for its paw. He fired, and it ran off.
On 6 June 1900 three men waited for it in a railway carriage, and all three fell asleep. The lion came in by the sliding door. It killed C. H. Ryall, a police superintendent, and carried him away through the window.`;
const UHURU = `Marjorie Townsend ran a project for NASA. On 12 December 1970 an Italian team launched her satellite from a platform off the coast of Kenya.
It was the country’s seventh independence day, so she named it Uhuru, the Swahili for freedom. It was the first satellite that was sent up only to look at the sky in X-rays. It counted 339 sources, and helped to find what its team called “probably the first black hole”.`;
const HONEY = `A small bird, the honeyguide, calls to people and leads them to the nests of wild bees. They take the honey and leave the bird some comb.
The Boran of northern Kenya can tell you why. Hussein Isack, of Marsabit, wrote it down. When the honeyguide’s mother died it went for help with the burial, and the bees said that they were in too much of a hurry. So the bird swore that they would never have a safe home again. The safari ant, the kind that marches in columns, stayed to guard the body, and that is why it “now stinks!”`;
const ROCK = `On 9 September 1959 a plane from Kenya brought eighty-one students to New York. Three were on their way to a college in Little Rock, Arkansas. Two years before, it had taken soldiers to get nine black children into school there.
A reporter asked them why. “Because I want to experience what is there,” said Frank H. Nabutete, 24.
His friends had warned him of danger. It would be no great change, he said: in Kenya, too, Africans and Europeans did not go to school together.`;
const ZEBRA = `There was once a tame zebra in Kenya that followed its owner into the house and jumped on the bed. The governor, Sir Charles Eliot, thought that “somewhat embarrassing in a hoofed animal”. It showed you, he wrote, “what horse-play means”.
Another one went to work. Dr Rosendo Ayres Ribeiro came from India in 1899 and began with a surgery in a tent. In 1907, says The Standard of Nairobi, he bought a tame zebra and rode it to see his patients. Later he sold it to a zoo in India, for 800 rupees.`;
const WATER = `At Nanyuki, on the equator, somebody will pour water through a hole in a bowl for you. Twenty paces north of the line it spins one way. Twenty paces south it spins the other way. On the line it goes straight down.
It is a good trick, and it is a trick. So near the line, the turning of the Earth would need about 870 years to take that water round once. It turns because of the way that it is poured. Try it in the kitchen sink: you can send it round whichever way you like.`;
const CLOCK = `In Swahili you count the hours from sunrise and from sunset, so the first hour of the day is seven in the morning. Noon is six o’clock, and so is midnight.
Look straight across the dial. When the hand is on 9, say 3. It always works.`;
const BUS = `What you are looking at is a matatu. The first ones were put together in Nairobi out of old cars and lorries, and the fare was three ten-cent coins. People say that the name comes from that: it is from the Kikuyu word for three. They were against the law until 1 June 1973, when President Kenyatta let them go free, and a stadium cheered for several minutes. They have been called See You in Heaven, Psalm 23 and Daddy Barack.`;
const TENT = `In Lamu, about 1910, a lady of rank did not go out in a veil. She went out in a tent: two cloths on four sticks, with a slave in front, a slave behind, and the lady walking in the middle, where nobody could see her. C. H. Stigand, an Englishman, thought that it looked like “a party of children playing at elephants under the tablecloth”.`;
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'STRANGE BUT TRUE', sub: 'Please read before overtaking' } },
    { add: { type: 'image', x: OX, y: OY, w: 312, h: 427, img: 'p03-matatu', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'kicker', x: 30, y: 77, w: 156, h: 5, color: '#B5121B', style: 'plain', text: 'KIMAA STATION, UGANDA RAILWAY, ABOUT 1900' } },
    { add: { type: 'headline', x: 30, y: 83, w: 158, h: 33, size: 40, leading: 1.02, text: '“Lion fighting with station.\nSend urgent succour.”' } },
    { add: { type: 'body', x: 30, y: 118, w: 156, h: 73, columns: 3, gutter: 4, size: 11, leading: 1.36, justify: false, dropcap: false, text: LION } },
    { add: { type: 'headline', x: 202, y: 77, w: 104, h: 12, size: 27, leading: 1.02, text: 'A satellite called Freedom' } },
    { add: { type: 'image', x: 202, y: 92, w: 58, h: 84, img: 'p03-uhuru', fit: 'cover', caption: 'Marjorie Townsend and a colleague with the satellite, in Maryland.', credit: 'NASA · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: 264, y: 91, w: 42, h: 102, columns: 1, size: 10.6, leading: 1.34, justify: false, dropcap: false, text: UHURU } },
    ...sticker(12, 178, 68, 96, 'The bird that told on the bees', 21, 17, HONEY, 9.5),
    ...sticker(84, 178, 68, 96, '“But why\nLittle Rock?”', 21, 17, ROCK, 9.5),
    ...sticker(160, 178, 68, 96, 'The doctor came by zebra', 21, 17, ZEBRA, 9.5),
    ...sticker(232, 178, 68, 96, 'The water that does not swirl', 21, 17, WATER, 9.5),
    ...sticker(12, 279, 92, 92, 'Seven in the morning is one o’clock', 22, 18, '', 9.5).slice(0, 1),
    { add: { type: 'image', x: 26, y: 342, w: 38, h: 38, img: 'p03-clock', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 67, y: 340, w: 43, h: 66, columns: 1, size: 9.7, leading: 1.38, justify: false, dropcap: false, text: CLOCK } },
    { add: { type: 'body', x: 26, y: 384, w: 38, h: 22, columns: 1, size: 8.4, leading: 1.28, justify: false, dropcap: false, color: '#6b665c', text: 'Black for the clock on the wall, red for the time in Swahili' } },
    ...sticker(108, 279, 96, 92, 'A bus called three', 24, 11, '', 9.3).slice(0, 1),
    { add: { type: 'image', x: 136, y: 333, w: 60, h: 18, img: 'p03-coins', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 122, y: 354, w: 88, h: 52, columns: 2, gutter: 4, size: 9.7, leading: 1.33, justify: false, dropcap: false, text: BUS } },
    ...sticker(208, 279, 92, 92, 'There is a lady in the tent', 22, 11, '', 9.3).slice(0, 1),
    { add: { type: 'image', x: 222, y: 334, w: 84, h: 27, img: 'p03-tent', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 222, y: 363, w: 84, h: 43, columns: 2, gutter: 4, size: 9.7, leading: 1.36, justify: false, dropcap: false, text: TENT } },
  ],
};
