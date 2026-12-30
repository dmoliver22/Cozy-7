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

// Openings rewritten after the independent review (legend first, then the stone). Patan "now": UNESCO list entry 922 (via search,
//   30 Dec 2026): "seven levels of stairs"; "more than 500 principle sculptures and over a thousand minor ones"; "inverted temple".
//   Excavation dates differ between sources (ledger E §2.2), so no year is given. Tradition (Burgess 1903): "constructed under the
//   auspices of Udayamati, the queen of Bhimadeva I".
const STORY = `They say that the queen of Adalaj, widowed in war, promised to marry the sultan if he finished her well, and threw herself into it when he did. The stone inside the well tells a plainer story. It names her, and says that she built it: “Vîrasinha’s queen, whose name is Rûjhâ, has constructed this well.” She spent 5,00,111 tankas on it, “or over five lakhs”.
In Gujarat a well could be a building, with “a wide staircase by which the women descend to the level of the water, there to fill their water-pots”, as the 1874 album explained.
Above ground, wrote A. K. Forbes in 1856, only “a row of four or five open pavilions” could be seen. You entered by the first, and a flight of steps took you down under the second, whose roof was “now seen to be supported by two rows of columns, one over the other”. Under the third the columns stood three high. “In this manner the descent continues stage by stage, the number of the columns increasing at each pavilion, until the level of the water is at last reached.” The drawing across the top of this page shows one, cut in half.
They were built “for the thirst-suffering mortals from the four points of the heavens, for animals and for birds”, in country that suffered from drought, or where travellers passed, “at the gates of cities”.
The well at Adalaj, twelve miles or so north of Ahmedabad, is perhaps the finest of them. “Every fifth step” is “of double breadth”, and the walls carry “figures of elephants, and other animals”. In one gallery sit the nine planets of Hindu astronomy. In the niche of Budha, the planet Mercury and lord of Wednesday, the day the well was dedicated, “the sculptor has here carved a figure of Buddha”, the archaeologist James Burgess thought. Two places along, Śukra, Venus, holds up “something like three water-pots one upon another”, much as the women in the photograph carry theirs.
The story of the sultan is not in the inscription as it was translated in 1874, and Burgess does not tell it either. What the stone does say is that the work was hers.`;

const SUM = `The inscription dates itself with care: the year 1555 of the Vikrama era, the month Māgha, the bright half, the fifth day, a Wednesday. The 1874 translation made that A.D. 1498. In 1905 Burgess printed the year as 1558, A.D. 1502.
We worked the old calendar out with modern astronomical tables. In 1555 the bright fifth of Māgha fell on Wednesday 16 January 1499, by the Julian calendar then in use, and every other detail fits. In 1558 it fell on a Thursday. So the well was dedicated in January 1499, and the 1558 was probably a misprint. (A Vikrama year begins partway through one of ours, so its winter falls in our next year.)`;

const RANI = `Forbes thought the most interesting well of all was “the Rânee’s”, the Queen’s, at the old capital now called Patan, “of which, however, but little has been preserved”. Tradition says it was built by Udayamati, queen of Bhimadeva I, in the eleventh century.
In 1903 the Archaeological Survey found “nothing … except a huge pit, 285 feet in length”, part of the well-shaft, one pillar, and “still a pool of stagnant water”. “Every stone of the walls and pillars has been dug out and carried off”, much of it, by report, to build another well in the town. Water was drawn from the pool in a leather bag to irrigate the next field.
But more had survived under the silt than anyone could see. The Survey dug it out again in the second half of the 20th century and found seven levels of stairs, their walls still carrying more than 500 principal sculptures and over a thousand minor ones. In 2014 it became a World Heritage Site: a temple, as the listing puts it, turned upside down.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'WELLS YOU WALK DOWN INTO', sub: 'The stepwells of Gujarat, where the stairs go down to the water' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 18, size: 40, text: 'They built downwards, storey by storey, to the water' } },
    { add: { type: 'deck', x: 10, y: 57.5, w: 312, h: 12, size: 13, text: 'In the dry west of India, wells were stairways of carved stone that went down, past pillared galleries, to the water. One was a queen’s; another was stripped to a muddy pit, then dug out again.' } },
    // the cut, full width
    { add: { type: 'image', x: 10, y: 72, w: 312, h: 100, img: 'p07-section', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'rule', x: 10, y: 175, w: 312, h: 1, thickness: 0.6 } },
    // the photograph, under the entrance
    { add: { type: 'image', x: 10, y: 179, w: 154, h: 139, img: 'p07-adalaj', fit: 'cover',
      caption: 'Going down for water at Adalaj: women with stacked water-pots on the steps of the wâv, in a Bourne & Shepherd photograph from an album published in Calcutta in 1874.',
      credit: 'BOURNE & SHEPHERD, 1874 · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: 168, y: 179, w: 154, h: 139, columns: 3, gutter: 4, size: 9.9, leading: 1.46, dropcap: true, justify: false, text: STORY } },
    { add: { type: 'rule', x: 10, y: 321, w: 312, h: 1, thickness: 0.6 } },
    // the sum, in a box, punchline first
    { add: { type: 'box', x: 10, y: 325, w: 101.33, h: 94, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 14, y: 328, w: 93.33, h: 5, color: 'red', text: 'THE BOX · WE DID THE SUM' } },
    { add: { type: 'headline', x: 14, y: 334, w: 68, h: 15, size: 16, text: 'The stone says Wednesday. Only 1499 fits.' } },
    { add: { type: 'body', x: 14, y: 351, w: 93.33, h: 66, columns: 2, gutter: 4, size: 8.9, leading: 1.36, justify: false, dropcap: false, text: SUM } },
    // the nine planets
    { add: { type: 'image', x: 10, y: 423, w: 101.33, h: 42, img: 'p07-nava', fit: 'cover',
      caption: 'The nine planets in the Adalaj well, printed in 1905. Fourth from the left, in Budha’s place, sits the figure Burgess took for the Buddha; sixth, Śukra holds his pots.',
      credit: 'BURGESS, ARCHITECTURE OF AHMADABAD, 1905 · PUBLIC DOMAIN' } },
    // the Queen's well: the carved wall of the shaft in 1903, then and now, and the story
    { add: { type: 'image', x: 115.33, y: 325, w: 66, h: 140, img: 'p07-rani', fit: 'cover',
      caption: 'Patan, 1903: one carved wall of the well-shaft, standing out of the bushes.',
      credit: 'ARCHAEOLOGICAL SURVEY OF INDIA, 1903 · PUBLIC DOMAIN' } },
    { add: { type: 'kicker', x: 186, y: 325, w: 136, h: 5, color: 'red', text: 'THE QUEEN’S WELL AT PATAN' } },
    { add: { type: 'headline', x: 186, y: 331, w: 136, h: 9, size: 19, text: 'Stripped to a pit, then dug out again' } },
    { add: { type: 'image', x: 186, y: 342, w: 136, h: 45.8, img: 'p07-patan', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: 186, y: 391, w: 136, h: 74, columns: 2, gutter: 4, size: 9.2, leading: 1.38, justify: false, text: RANI } },
  ],
};
