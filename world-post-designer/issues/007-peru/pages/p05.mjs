// Issue 007 · page 5 · THE NEWS ON FOOT · custom: the bridge engraving in the middle, the runners either side, the bridge measured.
// Sources, read at source: Cieza, Crónica del Perú (1553), tr. Markham 1864 (issue006/dl-F/cieza_pg48770.txt): ch. XLII "Every
// half-league…", "from Quito to Cuzco in eight days"; ch. XCI the sack and rope, Gonzalo Pizarro. Garcilaso, Royal Commentaries (1609),
// tr. Markham: vol. II VI.VII (dl-F/garcilaso2.txt) the quarter league, high ground, the cry, the postman's horn, "two, three, or four
// times", Chasqui = to exchange, "few, very curt", knots for "the number of men, arms, clothes, provisions"; vol. I III.VII
// (issue007/dl/B/garcilaso1.txt) 3 → 9 → 27 osiers, five cables, "about two hundred paces", "at a gallop", renewed every year.
// Acosta, tr. Grimston 1604, Hakluyt 1880 p. 423 (verify-V2 Q4, page image seen): the fish; the viceroy's posts. Squier, Peru (1877)
// (dl/B/squier.txt) pp. 540–554: the measurement paragraph, the artist H., the letter; p. 559 the Pampas bridge. UNESCO element 00594
// page (verify-V2 Q5, read at source): 2013, 8.COM, the four communities, three days, 70 m ropes, six great ropes, stone bases.
// No speeds beyond the chroniclers' own words; no June date and no length for Q'eswachaka (not on UNESCO's page).

const story = `The Inca had no horses and no writing, so his news ran. Along the royal roads stood small huts, and in them waited runners called chasquis. A runner shouted as he came, so that by the time he arrived the next man had the message, and was off.
“Every half-league along the road there was a small house, where there were always two Indians with their wives,” wrote the Spanish chronicler Pedro de Cieza de León in 1553. “One of these ran with the news that had to be transmitted, and, before reaching the next house, he called it out to the other runner, who at once set off running the other half-league, and this is done with such swiftness that neither mules nor horses could go over such rocky ground in a shorter time.” News went from Quito to Cusco in eight days.
Garcilaso de la Vega put the huts closer, a quarter of a league apart, “because that was the distance that an Indian was said to be able to run at full speed, without being tired”. The runner “began to cry out as soon as he caught sight of the hut”, “just as the postman blows his horn”, and shouted his message “two, three, or four times until it was understood”.
The writers do not agree on the distances, as the drawing on the right shows. They agree on the shouting. And the runners carried more than words. José de Acosta wrote in 1590 that they “served also to carry such things as the Ynca desired to have with speede”.`;

const word = `Chasqui, says Garcilaso, means “to exchange, give, or take”, because the runners exchanged the messages, one to the next. The messages were spoken, and short: “The words were few, very curt, and to the point.” Numbers went as knots, a khipu giving “the number of men, arms, clothes, provisions”.
Later the Spanish viceroy set up a post of his own, with stations every four leagues. Its runners, Acosta admitted, “run not so swiftly as the auntients did”.`;

const bridge = `Where the road met a gorge, the Incas hung a bridge of rope. The greatest crossed the Apurímac, on the high road from Cusco to Lima, and everybody who crossed it came away with a story.
Garcilaso explained how such bridges were made. Osiers, a supple shrub, were laid up in threes: “With three of these strands they lay up a rope formed of nine osiers, and of three of these they make another composed of twenty-seven osiers”, and so on, “until it is as large or larger than a man’s body”. Five such cables were hauled across the river, three for the floor and two for the rails. The Apurímac bridge was “about two hundred paces across”, he wrote, though “I did not measure it myself”.
Cieza came back that way after his side had defeated the rebel Gonzalo Pizarro, and found the bridge destroyed. He and more than fifty others crossed the river “each man in a sack fastened to a rope”. “It is no small terror,” he wrote, “that is caused by seeing what men pass through in these Indies.”
Three hundred years on, the guesses went wild. A Mr Markham, who crossed in 1855, put the bridge at 90 feet long and 300 feet above the river. Lieutenant Gibbon, in 1857, made it 324 feet long and 150 high. Then the American E. George Squier arrived with measuring tapes and sounding lines. “We carefully measured the length and altitude of the bridge,” he wrote in 1877, “and found it to be, from fastening to fastening, 148 feet long, and at its lowest part 118 feet above the river.” He could not resist adding: “Our measurements, however, are exact.”
Squier’s artist, whom he calls only H., had refused to cross at all. He swam the river instead, left his clothes on a rock and stayed in for a longer bath, until “a sudden gust of wind tumbled his bundle of clothing, containing also his shoes, into the river”. He came out “naked as our father Adam” and wandered for three days before he found a hut. The people there dreaded the valley’s fever, took the naked stranger for the fever itself, and picked up stones, though in the end they took him in. It was months before he could move about. A friend wrote to Squier: “I venture the prediction that he will never again flinch from the imaginary dangers of the swinging bridges of Peru.”`;

const renewA = `“In the time of the Yncas these bridges were renewed every year by the people of the neighbouring provinces,” wrote Garcilaso in 1609, “among whom the supply of material was divided according to their proximity to the work and their means. The same system is followed at the present day.”`;

const renewB = `In Squier’s day such a bridge needed “renewal every two or three years”, he wrote, and the people nearby were “obliged at stated periods” to bring the materials.
Today it still happens every year, at one bridge. The Q’eswachaka is a rope suspension bridge over a gorge of the Apurímac in the southern Andes, “renewed every year, using traditional Inca techniques and raw materials”, in UNESCO’s words, by four Quechua-speaking communities: Huinchiri, Chaupibanda, Choccayhua and Ccollana Quehue. In 2013 UNESCO added the knowledge, skills and rituals of its renewal to its list of the world’s intangible cultural heritage.
“Although the renewal lasts only three days,” UNESCO says, “it structures the life of the participating communities all year round.” Families cut and twist straw into thin ropes about 70 metres long. Two bridge-builders guide the twisting of these into middle-sized ropes, which are braided into six great ropes. The men tie them tightly to ancient stone bases, and the builders weave the new bridge, each starting from opposite ends.`;

const X = [10, 62.67, 115.33, 168, 220.67, 273.33], W1 = 48.67, W2 = 101.33, W4 = 206.67;
const BX = X[4], BW = W2;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE NEWS ON FOOT', sub: 'The runners who shouted the news down the Inca road, and the rope bridges that carried it over the gorges' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 20, size: 48, text: 'Sea fish in the mountains, two days old' } },
    { add: { type: 'deck', x: 10, y: 59, w: 312, h: 12, size: 13,
      text: 'The Incas ran an empire from the Andes with no horses and no writing. Their news went by runners, who shouted it ahead from hut to hut, and over gorges on bridges of twisted rope.' } },
    // row A
    { add: { type: 'body', x: 10, y: 74, w: W2, h: 129, columns: 2, size: 9.4, leading: 1.36, dropcap: true, text: story } },
    { add: { type: 'pullquote', x: 10, y: 206, w: W2, h: 38, size: 15,
      text: '“Therefore they had always sea-fish in Cusco, of two dayes old or little more, although it were above a hundred leagues off.”', attribution: 'José de Acosta, 1590, in Edward Grimston’s English of 1604' } },
    { add: { type: 'image', x: X[2], y: 74, w: W2, h: 166, img: 'p05-apurimac', fit: 'cover',
      caption: 'The bridge over the Apurímac, engraved for Squier’s book of 1877. The path to it runs along the cliff on the left. His tape made the drop to the river 118 feet; the engraving makes it look a great deal deeper.',
      credit: 'ENGRAVING: E. G. SQUIER, PERU, 1877 · WELLCOME COLLECTION · PUBLIC DOMAIN' } },
    { add: { type: 'image', x: X[4], y: 74, w: W1, h: 96, img: 'p05-chasqui', fit: 'cover',
      caption: 'A runner blowing a conch-shell trumpet, drawn by Guaman Poma around 1615. The Royal Danish Library translates one rank in his heading as “the courier who carries a trumpet shell”.',
      credit: 'DRAWING 138 · ROYAL DANISH LIBRARY · PUBLIC DOMAIN' } },
    { add: { type: 'kicker', x: X[5], y: 74, w: W1, h: 7, color: 'red', text: 'THE WORD' } },
    { add: { type: 'body', x: X[5], y: 82, w: W1, h: 88, columns: 1, size: 9, leading: 1.36, dropcap: false, justify: false, text: word } },
    { add: { type: 'image', x: X[4], y: 176, w: W2, h: 64, img: 'p05-huts', fit: 'cover',
      caption: 'After Garcilaso (1609), Cieza (1553) and Acosta (1590).', credit: 'DRAWING: THE WORLD POST' } },
    // row B
    { add: { type: 'rule', x: 10, y: 247, w: 312, h: 1, thickness: 0.4 } },
    { add: { type: 'kicker', x: 10, y: 251, w: W4, h: 7, color: 'red', text: 'THE BRIDGES' } },
    { add: { type: 'headline', x: 10, y: 258.5, w: W4, h: 14, size: 28, text: 'How long was the bridge? Nobody agreed' } },
    { add: { type: 'body', x: 10, y: 276, w: W2, h: 189, columns: 2, size: 9.4, leading: 1.36, dropcap: false, text: bridge } },
    { add: { type: 'image', x: X[2], y: 276, w: W2, h: 81, img: 'p05-bridges', fit: 'cover',
      caption: 'The three reports, drawn to one scale, from Squier’s book of 1877.', credit: 'DRAWING: THE WORLD POST' } },
    { add: { type: 'image', x: X[2], y: 361, w: W2, h: 104, img: 'p05-pampas', fit: 'cover',
      caption: 'Looking across the bridge over the Pampas River, which Squier measured at 135 feet long. “Carrying the photographic apparatus across this frail structure swaying in the wind was by no means an easy matter,” he wrote.',
      credit: 'ENGRAVING: E. G. SQUIER, PERU, 1877 · WELLCOME COLLECTION · PUBLIC DOMAIN' } },
    { add: { type: 'box', x: BX, y: 251, w: BW, h: 214, border: 0.4, borderColor: 'ink', fill: '#f3eee2' } },
    { add: { type: 'kicker', x: BX + 4, y: 254, w: BW - 8, h: 7, color: 'red', text: 'STILL REBUILT EVERY YEAR' } },
    { add: { type: 'headline', x: BX + 4, y: 261.5, w: BW - 8, h: 11, size: 22, text: 'The bridge of Q’eswachaka' } },
    { add: { type: 'image', x: BX + 4, y: 275, w: 46, h: 88, img: 'p05-governor', fit: 'cover',
      caption: '“Governor of the bridges of this kingdom”, drawn by Guaman Poma around 1615.', credit: 'DRAWING 141 · ROYAL DANISH LIBRARY · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: BX + 53, y: 275, w: BW - 57, h: 88, columns: 1, size: 10.5, leading: 1.36, dropcap: false, justify: false, color: 'ink', text: renewA } },
    { add: { type: 'body', x: BX + 4, y: 367, w: BW - 8, h: 95, columns: 1, size: 9.3, leading: 1.38, dropcap: false, justify: false, text: renewB } }
  ]
};
