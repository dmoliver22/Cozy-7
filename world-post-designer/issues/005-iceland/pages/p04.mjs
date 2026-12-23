// Issue 005 · page 4 · THE HAZE: the Laki eruption of 1783–84, the fire mass, the famine, and the fog over Europe.
// Facts: Jón Steingrímsson, "Fullkomið skrif um Síðueld" (1788), Safn til sögu Íslands IV (1907–15), §§ 2, 8, 11–12, and his
// autobiography (Sögufélag 1913–16); all quotations are our translations from those PD texts, re-read against the scans
// (research_notes/fire-laki-surtsey-hekla.md A2–A6). Provost, living at Prestsbakki, serving Kirkjubæjarklaustur: 1907 editor's note.
// Eruption: 8 June 1783 – 7 February 1784; 27 km, about 140 craters, ten stretches; 14.7 km³ over about 600 km²; livestock 79/76/50%;
// "eldmessan" and "eldklerkur": K. Kleemann, A Mist Connection (De Gruyter 2023, CC BY 4.0), pp. 2, 69, 280–284, 115.
// SO2 about 120 Mt; deaths (Table 1); about 11,000 dead in 1784–85 against an ordinary 1,500 a year; hunger and disease, not poison;
// "almost 20%": Wieners & Hálfdanarson, NHESS 24 (2024) 2971–2994 (CC BY 4.0). Haze dates: Kleemann pp. 115, 310–311.
// Map dates "reconstructed according to descriptions given by Reverend Jón Steingrímsson": Thordarson et al. 1996, Fig. 1.
// Nýey: Henderson, Iceland (1818), vol. 1 (PD). White: Letter LXV (Gutenberg #1408). Franklin: Smyth ed., Writings IX (1906), 217–218.
// The King's Mirror: Larson's translation (1917), ch. XIII (PD). Hekla 1750: Eggert Ólafsson & Bjarni Pálsson, Travels in Iceland (1805).

const story = `On Whit Sunday, 8 June 1783, the morning was clear and still in Síða, a farming district in the south of Iceland. At about nine o’clock a black cloud of sand and smoke rose behind the mountains to the north. “In a short time it spread over the whole of Síða,” wrote the provost of the district, Jón Steingrímsson, “so thick that it grew dark indoors and footprints showed on the ground.”
That night the earth shook. Next day the Skaftá, a river so wide at the ferry that horses had to swim it, began to run dry: upstream, lava was filling its gorge. On 10 June a rain fell that stung the eyes, holed the dock leaves and left burn marks on newly shorn sheep. On 12 June the lava came out of the gorge, and where it met the water “there were cracks as sharp as if many cannon were fired at once”. The sun, when it could be seen, “looked like a red ball of fire, and the moon as red as blood”.
In the empty highlands a crack 27 kilometres long had opened beside the mountain called Laki. In eight months it built about 140 craters and poured out nearly 15 cubic kilometres of lava, enough to cover some 600 square kilometres. It breathed out about 120 million tonnes of sulphur dioxide, and its ash carried fluorine.
The haze did not stay in Iceland. It reached the Faroe Islands within two days and mainland Europe within a week (map, below). By 30 June the dry fog was over Aleppo, and on 1 July over Baghdad and the Altai mountains of Central Asia, some 7,000 kilometres away.
Jón watched the grass turn pale and fall. People beat the ash off it with sticks so the cattle could graze, or cut it and washed it, “all in vain”. The muzzles and feet of the animals turned yellow and raw. By modern estimates, about four in five of Iceland’s sheep died, three in four of its horses and half of its cattle.
By the middle of July the lava was coming east down the Skaftá channel towards Jón’s church at Kirkjubæjar­klaustur. Other priests had fled, and Jón’s people begged him in God’s name to stay.
On Sunday 20 July, in thunder and lightning, with the earth shaking and a hot reek coming down the river so thick that the church could scarcely be seen, he held the service, afraid that it would be the last one ever held there. Lightning flashed into the church and the bells rang with the echo. No one left. He made the service longer than usual: “now the time did not seem too long to speak with God.”
When they went out to look, the lava “had not moved a foot’s breadth”. It had piled up on itself in the river bed, about two kilometres above the church, and two rivers, the Holtsá and the Fjaðará, burst over the dams it had made and quenched its front. “So we went home from the church more joyful than I can tell.” Jón took no credit: “No, not to us, but to your name, Lord, we give the glory.” Icelanders remember the service as the eld­messa, the fire mass, and him as the fire priest.
The worst was still to come, and it came quietly. With the grass poisoned there was little hay for the winter, and the animals that survived gave little milk. From 12 August until the next June, Jón wrote, there was no milk food at all in his house. “The pestilence in the air was so thick that I never dared draw a full breath.”
That winter people began to die of hunger and disease, 76 in his parish that year. He lent his only horse to carry the dead to church. They were kept until Sunday and buried eight or ten at a time, because so few were left to dig graves in the frozen ground. By his register, more than one in three people in his parishes died between 1783 and 1785.
In the whole country about 11,000 people died in 1784 and 1785, in a country where 1,500 deaths was an ordinary year. There had been 49,609 Icelanders when 1783 began; when 1786 began there were 40,381. Hunger and disease killed them, historians now think, more than the poison itself. Icelanders still call those years Móðu­harðindin, the haze hardships.`;

const priest = `“This past week, like the two before it, more poison fell on the earth here than can be told: from the ash, the hairs, and the rain of brimstone and saltpetre, which never came without sand mixed in. The muzzles, nostrils and feet of the livestock that grazed the grass or walked on it turned bright yellow and raw; all the water turned pale blue and warm; the crags and screes turned grey; all the grasses of the earth began to pale, wither and burn away one after another, as the fire grew and drew nearer the settlement.”
From his “Full account of the Síða fire”, finished in 1788. Our translation.`;

const white = `“The summer of the year 1783 was an amazing and portentous one, and full of horrible phaenomena … the peculiar haze, or smokey fog, that prevailed for many weeks in this island, and in every part of Europe, and even beyond its limits, was a most extraordinary appearance, unlike anything known within the memory of man. … The sun, at noon, looked as blank as a clouded moon, and shed a rust-coloured ferruginous light on the ground, and floors of rooms; but was particularly lurid and blood-coloured at rising and setting. All the time the heat was so intense that butchers’ meat could hardly be eaten on the day after it was killed … The country people began to look with a superstitious awe, at the red, louring aspect of the sun.”
His journal records the haze from 23 June to 20 July inclusive: its last day at Selborne was the day of the fire mass.`;

const franklin = `“During several of the Summer Months of the Year 1783 … there existed a constant Fog over all Europe. This Fog was of a permanent Nature; it was dry, and the Rays of the Sun seem’d to have little Effect towards dissipating it … They were indeed rend’red so faint in passing thro’ it, that, when collected in the Focus of a Burning-Glass, they would scarce kindle brown Paper. … Hence perhaps the Winter of 1783-4, was more severe than any that had happened for many years.”
He wondered if it came from “the vast Quantity of Smoke … from Hecla, in Iceland, and that other Volcano which arose out of the Sea near that Island”. It was Laki, not Hekla. The other was Nýey, the New Island, which rose off Reykjanes a month before Laki and was gone within a year. Page 5: the island that stayed.`;

const hell = `For centuries Europe thought Iceland’s fires might be the fires of hell. The King’s Mirror, a Norwegian book of about 1250, says the fire of Iceland “feeds upon stone and hard rock”, and so “it seems most likely that it is the fire of hell, for in hell all things are dead.”
In June 1750 the farmers below Hekla warned two young Icelanders that its summit was guarded by birds like ravens, “armed with beaks of iron”. Their guide pleaded “a violent head-ach”. Eggert Ólafsson and Bjarni Pálsson climbed on, up to their knees in snow, and reached the top at midnight. It was “as light as at noon-day”. They found no ravens and no fire: only ice and silence.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE HAZE', sub: 'Laki, 1783: the eruption that darkened a summer' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 30, size: 42, text: 'The summer of the red sun: a crack in Iceland and a fog over Europe' } },
    { add: { type: 'deck', x: 10, y: 70, w: 300, h: 15, text: 'For eight months in 1783 and 1784 a 27-kilometre crack in the highlands poured out lava, and a country priest wrote it all down. The haze reached Baghdad in three weeks. At home, Iceland lost nearly one person in five.' } },
    { add: { type: 'image', x: 10, y: 90, w: 154, h: 205, img: 'p04-laki-map', fit: 'contain',
      caption: 'The lava of 1783–84 and where its front stood on each date, worked out by geologists from the priest’s account.',
      credit: 'DRAWING: THE WORLD POST, AFTER THORDARSON ET AL. (1996) · COAST © OPENSTREETMAP CONTRIBUTORS (ODBL)' } },
    { add: { type: 'body', x: 168, y: 90, w: 154, h: 216, columns: 3, dropcap: true, text: story } },
    { add: { type: 'image', x: 10, y: 301, w: 154, h: 101, img: 'p04-haze-map', fit: 'contain',
      caption: 'The first day the dry fog was noted in each place, as collected by the historian Katrin Kleemann.',
      credit: 'DRAWING: THE WORLD POST · DATES: KLEEMANN, A MIST CONNECTION (2023, CC BY 4.0) · LAND: NATURAL EARTH' } },
    { add: { type: 'box', x: 10, y: 408, w: 101.33, h: 57, border: 0.4, borderColor: 'ink', fill: '#f3eee2' } },
    { add: { type: 'kicker', x: 13, y: 410.5, w: 95, h: 6, color: 'red', text: 'THE MOUTH OF HELL?' } },
    { add: { type: 'body', x: 13, y: 417, w: 95.33, h: 46, columns: 2, size: 8.5, leading: 1.3, dropcap: false, text: hell } },
    { add: { type: 'image', x: 115.33, y: 408, w: 48.67, h: 57, img: 'p04-deaths', fit: 'contain',
      caption: 'Figures: Wieners and Hálfdanarson (2024).', credit: 'DRAWING: THE WORLD POST' } },
    { add: { type: 'box', x: 168, y: 312, w: 154, h: 153, border: 0.4, borderColor: 'ink', fill: '#f3eee2' } },
    { add: { type: 'kicker', x: 172, y: 315, w: 146, h: 6, color: 'ink', text: 'THREE WITNESSES IN THREE COUNTRIES' } },
    { add: { type: 'kicker', x: 172, y: 323, w: 146, h: 6, color: 'red', text: 'THE PRIEST · JÓN STEINGRÍMSSON, SÍÐA, ICELAND, JUNE 1783' } },
    { add: { type: 'body', x: 172, y: 330, w: 146, h: 32, columns: 2, size: 8.5, leading: 1.3, dropcap: false, text: priest } },
    { add: { type: 'kicker', x: 172, y: 367.5, w: 146, h: 6, color: 'red', text: 'THE NATURALIST · GILBERT WHITE, SELBORNE, ENGLAND, 1783' } },
    { add: { type: 'body', x: 172, y: 374.5, w: 146, h: 40, columns: 2, size: 8.5, leading: 1.3, dropcap: false, text: white } },
    { add: { type: 'kicker', x: 172, y: 420, w: 146, h: 6, color: 'red', text: 'THE SCIENTIST · BENJAMIN FRANKLIN, PASSY, NEAR PARIS, MAY 1784' } },
    { add: { type: 'body', x: 172, y: 427, w: 146, h: 36, columns: 2, size: 8.5, leading: 1.3, dropcap: false, text: franklin } }
  ]
};
