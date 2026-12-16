// Issue 004 · page 4 · UNDER THE CITY · I: the lake city of 1519, and what the capital has dug up from under itself.
// Facts: research_notes/city-metro-temple-sinking-tenochtitlan.md (C2 Bernal Díaz, Lockhart 1844 and the Madrid 1862 Spanish; D1–D3),
// research_notes/read-directly.md §3 (INAH, Jiménez García: the Pino Suárez shrine, 140 tonnes, 10.7 × 7.6 × 3.7 m, 88 m², the offering box,
// Wyman's pictogram), research_notes/verify-p4-p5.md (Coatlicue: August 1790, levelling and paving, about 2.5 m, flowers and candles,
// Humboldt 1803–04, the 1820s; Sun Stone: 17 December 1790, 3.6 m, about 24 t, at the west tower July 1791 to August 1885, Avenida Juárez
// June 1964; Coyolxauhqui: small hours of 21 February 1978, Luz y Fuerza workers, Guatemala and Argentina, 3.25 m, about 8 t; Templo Mayor
// Project 1978–82, more than 7,000 objects, museum opened 12 October 1987; Line 1 opened 4 September 1969).
// Mayer 1853 and Calderón 1843 quoted from the Gutenberg texts. The Bernal box is our translation of the 1862 Spanish (cap. LXXXVII).
// Layout: the Uppsala map across the top; the story in four columns; the document, the cathedral and the scale drawing down the right.

const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W4 = 206.67;

const story = `They came over the mountains in November 1519, about four hundred and fifty Spaniards by Bernal Díaz’s count, with their allies from Tlaxcala, and what they saw from the causeway was a city standing in a lake. Tenochtitlan, the capital of the Mexica, was an island of perhaps two hundred thousand people. Three causeways joined it to the shore, canals ran between its streets, an aqueduct brought fresh water from the hill of Chapultepec, and its market was so big and so orderly that soldiers who had been to Rome and Constantinople said they had never seen anything like it.
Within two years it was gone. Cortés and his allies besieged the city in 1521, and when it fell the Spaniards pulled down what was left and built their own capital on the rubble. The cathedral and the viceroy’s palace went up round a great square, the Zócalo, over the sacred precinct of the Mexica, and the lake was drained, bit by bit, over the next four centuries. That story is overleaf.
The old city did not stay buried. In August 1790 men levelling and paving the main square for the viceroy, the Count of Revillagigedo, dug up a stone figure about two and a half metres tall. She was Coatlicue, “serpent skirt”, the mother of the Mexica’s war god: her head is two snakes facing each other, and she wears a necklace of hands and hearts. She was carried to the courtyard of the university, and soon people were bringing her flowers and lighting candles in front of her. The clergy did not like it. As the American writer Brantz Mayer put it in 1853, “the priests feared that it might again tempt the Indians to their ancient worship”, and she was buried again in the courtyard. She was dug up when the naturalist Alexander von Humboldt visited in 1803 and 1804, and buried once more when he had gone. She came up for good in the 1820s, to go on show in the new national museum.
On 17 December 1790 the same works turned up a carved disc 3.6 metres across and weighing about 24 tonnes: the stone now called the Sun Stone, or the Aztec Calendar. This one was luckier. The astronomer Antonio de León y Gama wrote a book about the two stones, published in 1792, and the disc was set up at the foot of the cathedral’s west tower, in the open, for everyone to see. It stayed there for almost a century. Frances Calderón de la Barca saw it in 1840, “fastened on the outside of the cathedral”, and it is there in the photograph on this page. In August 1885 it was taken indoors to the national museum, and in June 1964 it was hauled along Avenida Juárez to the new Museo Nacional de Antropología.
Then came the Metro. When the city dug its first underground railway, archaeologists went down with the engineers. The rescue dig, run by the architect and archaeologist Jordi Gussinyer from 1967 to 1970, brought up about 140 tonnes of broken pottery and almost ten thousand objects, and under Avenida Izazaga, at Pino Suárez, it found a ceremonial centre of small shrines. The best preserved was kept where it stood. It is round, which suggests it was built for Ehécatl, the god of the wind, and it is really six structures, built one over another at different times; the whole thing is 10.7 metres long and 3.7 metres high. It once stood in the middle of a large sunken courtyard. Now it has 88 square metres to itself, in the passage where passengers change between Lines 1 and 2. In a stone box buried inside it as an offering were a knife made from the saw of a sawfish, vessels made of rubber and a carved stone frog. Line 1 opened on 4 September 1969, and when the designer Lance Wyman drew a small picture for every station, the picture for Pino Suárez was the temple.
The greatest find came by accident, in the small hours of 21 February 1978. Workers from the city’s power company, digging on the corner of Guatemala and Argentina streets, just north-east of the cathedral, struck a carved stone. Cleared, it was a disc about 3.25 metres across and weighing about eight tonnes, and on it was a woman whose head, arms and legs had been cut from her body: Coyolxauhqui, the moon goddess. In the Mexica story she was Coatlicue’s daughter. When her mother was found to be pregnant, she led her four hundred brothers to kill her; but the war god Huitzilopochtli was born at that moment, fully armed, and he cut his sister to pieces and threw her down the hill. The stone lay where the Mexica had put it, at the foot of the stairs of their great temple.
This time the city dug. From 1978 to 1982 the Templo Mayor Project, led by the archaeologist Eduardo Matos Moctezuma, took down the buildings on top and uncovered the great temple of Tenochtitlan, and more than seven thousand objects with it. The museum built beside it opened on 12 October 1987.
Bernal Díaz wrote his book in old age, long after the conquest. Of the lakeside town where the soldiers slept the night they first saw the city, he wrote: “Now this whole town lies fallen and lost, and nothing is left standing.” He might have said the same of Tenochtitlan, and he would have been wrong. It was only underneath.`;

const bernal = `And the next morning we came to the broad causeway, on our way to Iztapalapa; and when we saw so many cities and towns built in the water, and other great towns on dry land, and that causeway running so straight and level to Mexico, we were struck with wonder, and said that it was like the enchanted places they tell of in the book of Amadís, because of the great towers and temples and buildings standing in the water, all of stone and mortar; and some of our soldiers even asked whether what they were seeing was a dream.
And it is no wonder that I write it down like this, for there is so much in it to ponder that I do not know how to tell it: to see things never heard of, never seen, never even dreamed, as we saw them.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'UNDER THE CITY · I', sub: 'What the capital is built on top of' } },

    // the map, across the top
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 171, img: 'p04-uppsala',
      caption: 'Mexico City and its lake about thirty years after the conquest: the island city with its grid of streets, the causeways crossing the water, and canoes everywhere. A detail of a map painted on two joined sheets of parchment about 1550, 75 by 144 centimetres.',
      credit: 'MAP: ABOUT 1550 · UPPSALA UNIVERSITY LIBRARY, VIA THE LIBRARY OF CONGRESS' } },

    // the story
    { add: { type: 'headline', x: 10, y: 214, w: W4, h: 25, size: 32, leading: 1.0, text: 'Wherever Mexico City digs, the city it buried is waiting' } },
    { add: { type: 'deck', x: 10, y: 240, w: W4, h: 13, size: 12, text: 'In 1519 Spanish soldiers looked across a lake at a city of towers and wondered if they were dreaming. Then they knocked it down and built on top of it. It has been coming back up ever since.' } },
    { add: { type: 'body', x: 10, y: 255, w: W4, h: 210, columns: 4, size: 9.5, dropcap: true, text: story } },

    // the document
    { add: { type: 'box', x: X[4], y: 214, w: W2, h: 101, border: 0.3, borderColor: 'ink', fill: '#f3eee2' } },
    { add: { type: 'kicker', x: X[4] + 3, y: 217, w: W2 - 6, h: 7, color: 'ink', size: 8.5, text: 'THE DOCUMENT · NOVEMBER 1519' } },
    { add: { type: 'headline', x: X[4] + 3, y: 225, w: W2 - 6, h: 12, size: 14, leading: 1.05, text: '“Some of our soldiers even asked whether it was a dream”' } },
    { add: { type: 'body', x: X[4] + 3, y: 238, w: W2 - 6, h: 63, columns: 1, size: 9, dropcap: false, text: bernal } },
    { add: { type: 'body', x: X[4] + 3, y: 302, w: W2 - 6, h: 10, columns: 1, size: 8, italic: true, dropcap: false,
      text: 'Bernal Díaz del Castillo, one of the soldiers, wrote this down in old age. Our translation, from the Spanish edition printed in Madrid in 1862.' } },

    // the cathedral with the stone
    { add: { type: 'image', x: X[4], y: 319, w: W2, h: 83, img: 'p04-cathedral',
      caption: 'The cathedral before 1885, with the Sun Stone at the foot of the west tower, on the left.',
      credit: 'PHOTOGRAPH: W. H. JACKSON · LIBRARY OF CONGRESS' } },

    // drawn to one scale
    { add: { type: 'image', x: X[4], y: 406, w: W2, h: 59, img: 'p04-scale', fit: 'contain',
      caption: 'The three great stones, drawn to one scale.',
      credit: 'DRAWING: THE WORLD POST' } },

    { add: { type: 'rule', x: X[4] - 2.5, y: 214, w: 1, h: 251, orientation: 'v', thickness: 0.3 } }
  ]
};
