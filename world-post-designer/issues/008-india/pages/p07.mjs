// Issue 008 · page 7 · WELLS YOU WALK DOWN INTO · custom: the cut. The paper's long section of the Adalaj well runs the full width
// under the headline, to scale; the 1874 photograph of women carrying water-pots up the steps sits beneath its entrance; below, a
// sum in a box (the inscription's date, worked out), the nine planets, and the Queen's well at Patan as it was photographed in 1903.
// Sources (ledger E story 2; V3 Q3):
// - Photographs of Architecture and Scenery in Gujarat and Rajputana (Calcutta 1874), text to Photograph III [page image seen]: the
//   wâv described; the cold-season water; "figures of elephants, and other animals"; Bhandarkar's outline translation, "Rûjhâ",
//   "Samvat 1555 (A.D. 1498)", "5,00,111 ṭankas, or over five lakhs".
// - Forbes, Rás Málá I (1856) pp. 256–257 [page images seen, ledger E]: the pavilions, the descent, "for the thirst-suffering
//   mortals…", "at the gates of cities", "the Rânee's" at Unhilpoor.
// - Burgess, Muhammadan Architecture of Ahmadabad I (1905) pp. 10–13 and Plate XXII [page images seen]: "perhaps the finest",
//   "every fifth step being of double breadth", the Navagraha and "a figure of Buddha", Śukra's "three water-pots", "Samvat 1558".
// - The date: our calculation, V3 Q3b (PyEphem, Lahiri ayanamsa): VS 1555 Māgha śukla 5 = Wednesday 16 January 1499 (Julian), all
//   elements match; VS 1558 śukla 5 = Thursday 13 January 1502.
// - Burgess and Cousens, Northern Gujarat (1903) pp. 37–38 and Plate III [page images seen]: the Rani Wav quotations.
// - ASI, World Heritage list (asi.nic.in, read at source): "Rani-ki-Vav (the Queen's Stepwell) at Patan, Gujarat (2014)".
// Not printed: the excavation years (sources disagree), Chand Baori, modern sizes and sculpture counts, the queen's modern name.

const STORY = `In Gujarat a well could be a building. An album of photographs published in Calcutta in 1874 explained the kind called a wâv. It had two parts: a well “from which the water is drawn up in skins, by bullocks, the ropes passing over rude pulleys on the upper edge of the well”, and “a wide staircase by which the women descend to the level of the water, there to fill their water-pots”.
Above ground, A. K. Forbes wrote in 1856, only “a row of four or five open pavilions” could be seen. You entered by the first, and a flight of steps took you down under the second, whose roof was “now seen to be supported by two rows of columns, one over the other”. Under the third the columns stood three high. “In this manner the descent continues stage by stage, the number of the columns increasing at each pavilion, until the level of the water is at last reached.” The drawing across the top of this page shows one, cut in half.
They were built, Forbes wrote, “for the thirst-suffering mortals from the four points of the heavens, for animals and for birds”, in country that suffered from drought, or where travellers passed, “at the gates of cities”.
The archaeologist James Burgess thought the wâv at Adalaj, twelve miles or so north of Ahmedabad, “perhaps the finest” in Gujarat. An inscription in a niche of its upper gallery says who made it. It was translated for the 1874 album by Professor R. G. Bhandarkar. It names a line of chiefs down to Virasinha, and then says: “Vîrasinha’s queen, whose name is Rûjhâ, has constructed this well.” She spent 5,00,111 tankas on it, “or over five lakhs”.
Inside, “every fifth step” is “of double breadth”, and the walls carry “figures of elephants, and other animals”. In one gallery sit the nine planets of Hindu astronomy. Burgess thought the carver had muddled two names. In the niche of Budha, the planet Mercury and lord of Wednesday, the day the well was dedicated, “the sculptor has here carved a figure of Buddha”. Two places along, Śukra, Venus, holds up “something like three water-pots one upon another”, much as the women in the photograph carry theirs.
A story told at the well today says that the queen, widowed in war, promised to marry the sultan if he finished the well, and threw herself into it when it was done. The inscription, as translated in 1874, says nothing of it, and nor does Burgess. What the stone does say is that the work was hers.`;

const SUM = `The Adalaj inscription dates itself with care: the year 1555 of the Vikrama era, the month Māgha, the bright half, the fifth day, a Wednesday. The 1874 translation made that A.D. 1498. In 1905 Burgess printed the year as 1558, A.D. 1502.
The weekday settles it. We worked the old calendar out with modern astronomical tables. In 1555 the bright fifth of Māgha fell on Wednesday 16 January 1499, by the Julian calendar, and every other detail in the stone fits. In 1558 it fell on a Thursday.
So the well was dedicated in January 1499. A Vikrama year begins partway through one of ours, so its winter falls in our next year; and the 1558 was probably a misprint. Wednesday, as it happens, is Budha’s day: the planet whose niche in the well holds a Buddha.`;

const RANI = `Forbes thought the most interesting well of all was “the Rânee’s”, the Queen’s, at Unhilpoor, the old capital now called Patan, “of which, however, but little has been preserved”. Tradition says it was made for Udayamati, queen of Bhimadeva I, in the eleventh century.
A sketch by Arthur Malet, printed in a book by Colonel Tod, showed “the ruins of a bauri”. Malet wrote: “The steps and the galleries have fallen in, and the only part remaining is one side of the well, finely sculptured.”
In 1903 the Archaeological Survey photographed what was left: “nothing … except a huge pit, 285 feet in length”, part of the well-shaft at one end, a pillar at the other, and “still a pool of stagnant water”. “Every stone of the walls and pillars has been dug out and carried off”, much of it, by report, to build another well in the town. The survey dated the plundering to 1805. In 1887 the one pillar left still had a piece of cornice on top; by 1890 that had been thrown down. Water was drawn from the pool in a leather bag to irrigate the next field.
Even so, the survey judged that the well, “when intact, must have been second to none in Gujarât”. More had survived under the silt than anyone could see. The Archaeological Survey dug it out again in the second half of the 20th century, and in 2014 it was named a World Heritage Site.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'WELLS YOU WALK DOWN INTO', sub: 'The stepwells of Gujarat, where the stairs go down to the water' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 18, size: 40, text: 'They built downwards, storey by storey, to the water' } },
    { add: { type: 'deck', x: 10, y: 57.5, w: 312, h: 12, size: 13, text: 'In the dry west of India, wells were stairways of carved stone that went down, past pillared galleries, to the water. One was built by a queen in 1499. Another was stripped to a muddy pit, and then dug out again.' } },
    // the cut, full width
    { add: { type: 'image', x: 10, y: 72, w: 312, h: 100, img: 'p07-section', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'rule', x: 10, y: 175, w: 312, h: 1, thickness: 0.6 } },
    // the photograph, under the entrance
    { add: { type: 'image', x: 10, y: 179, w: 154, h: 139, img: 'p07-adalaj', fit: 'cover',
      caption: 'Going down for water at Adalaj: women with stacked water-pots on the steps of the wâv, in a Bourne & Shepherd photograph from an album published in Calcutta in 1874.',
      credit: 'BOURNE & SHEPHERD, 1874 · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: 168, y: 179, w: 154, h: 139, columns: 3, gutter: 4, size: 9.5, leading: 1.4, dropcap: true, text: STORY } },
    { add: { type: 'rule', x: 10, y: 321, w: 312, h: 1, thickness: 0.6 } },
    // the sum, in a box
    { add: { type: 'box', x: 10, y: 325, w: 101.33, h: 94, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 14, y: 328, w: 93.33, h: 5, color: 'red', text: 'THE BOX · WE DID THE SUM' } },
    { add: { type: 'headline', x: 14, y: 334, w: 93.33, h: 8, size: 18, text: 'Which year? Ask the weekday' } },
    { add: { type: 'body', x: 14, y: 344, w: 93.33, h: 72, columns: 2, gutter: 4, size: 9, leading: 1.38, justify: false, dropcap: false, text: SUM } },
    // the nine planets
    { add: { type: 'image', x: 10, y: 423, w: 101.33, h: 42, img: 'p07-nava', fit: 'cover',
      caption: 'The nine planets in the Adalaj well, printed in 1905. Fourth from the left, in Budha’s place, sits the figure Burgess took for the Buddha; sixth, Śukra holds his pots.',
      credit: 'BURGESS, ARCHITECTURE OF AHMADABAD, 1905 · PUBLIC DOMAIN' } },
    // the Queen's well
    { add: { type: 'image', x: 115.33, y: 325, w: 101.33, h: 140, img: 'p07-rani', fit: 'cover',
      caption: 'The Queen’s well at Patan in 1903: one wall of the well-shaft standing out of the bushes, its carved pillars going down into a pool.',
      credit: 'ARCHAEOLOGICAL SURVEY OF INDIA, 1903 · PUBLIC DOMAIN' } },
    { add: { type: 'kicker', x: 220.67, y: 325, w: 101.33, h: 5, color: 'red', text: 'THE QUEEN’S WELL AT PATAN' } },
    { add: { type: 'headline', x: 220.67, y: 331, w: 101.33, h: 9, size: 20, text: 'Stripped to a pit, then dug out again' } },
    { add: { type: 'body', x: 220.67, y: 343, w: 101.33, h: 122, columns: 2, gutter: 4, size: 9.3, leading: 1.4, text: RANI } },
  ],
};
