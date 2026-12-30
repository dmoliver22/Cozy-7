// Issue 008 · page 10 · SIX TOWERS · custom: six rays. The story opens the page in four columns; under it the paper's drawing of
// six towers sighting one peak, and Schlagintweit's famous painting of "Everest", which is not Everest. Down the right: the six
// answers on one height scale, Waugh's letter naming the mountain, and the theodolite that hit a temple.
// Sources (ledger C stories 1–2; V2 Q2):
// - Burrard and Hayden, A Sketch of the Geography and Geology of the Himalaya Mountains and Tibet (Calcutta, 1907) [page images
//   seen: pp. 7, 20, 21, 26 (Table IX), 27]: "first observed in 1849 … not computed till 1852"; "within 80 miles"; the chief computer
//   "informed the Superintendent"; "on no occasion had the observer suspected…"; refraction "tends to elevate a peak…"; footnote
//   "By using selected values of refraction we can make all values of height identical"; 29141 "still probably too small"; "we do
//   not propose to substitute 29141…"; Hodgson "mistook another peak"; Wood 1903, "different peaks 36 miles apart"; "Mont" never
//   came into vogue; Schlagintweit's picture "is clearly Makalu and not Mount Everest".
// - Waugh's letter, Dehra, 1 March 1856, Proc. RGS 1 (1857) pp. 345–347 [OCR of archive.org dli.pahar.0484, clean on these lines]:
//   "I am now in possession of the final values…", "most probably it is the highest in the whole world", "without any local name
//   that we can discover", "I have determined to name this noble peak of the Himalayas 'Mont Everest'", "closer than could have
//   been anticipated"; the six tower stations in his table.
// - Waugh's report, HC paper 219 (1851), para. 67 [OCR of dli.pahar.0417, clean]: Sikdar's "mathematical acquirements are of a high
//   order". Sikdar as chief computer and his service since the early 1830s: ledger C §4 (19th-century papers quoted in 1933; the
//   GTS Account vol. I, 1870) [OCR]. The 1928 first telling of the "rushed in" story: ledger C myth check.
// - Markham, A Memoir on the Indian Surveys, 2nd edn (1878) pp. 63, 66–68 [OCR of memoirontheindia025502mbp]: the theodolite captured
//   by the "Piémontaise" and sent on by De Caen "with a complimentary letter"; Tanjore 1808, "one of the guys carried away", "dashed
//   with great force against the wall", "shut himself up in his tent", "wedges, screws, and pullies", used "up to 1830"; the first
//   base near Madras, 1802.
// - Everest's other names: GeoNames (CC BY 4.0), feature 1283416, alternate names Chomolungma and Sagarmatha.
// Not printed: the 2020 height (no source readable from here); the observers' names; the towers' positions; Lambton's age.

const STORY = `In 1849 and 1850 survey parties on six towers on the plains of northern India turned their telescopes north and took sights on a distant snow peak. They could get no nearer. Nepal would not let the surveyors in, and the mountain, the Survey’s Sidney Burrard wrote, “cannot be approached by surveyors from the side of India within 80 miles”. In the survey’s books it was simply peak XV.
The angles went to the survey’s computing office, where a staff of trained calculators turned them into positions and heights. It was slow, careful work. “The elevation of Mount Everest was first observed in 1849,” Burrard wrote, “but its height was not computed till 1852.” That year the chief computer told Andrew Waugh, who ran the survey, that peak XV had been found from the computations “to be higher than any other hitherto measured in the world”. Nobody at the towers had known. “On no occasion,” Burrard wrote, “had the observer suspected that he was viewing through his telescope the highest point of the earth.” Seen from the south, a survey colonel reported later, Everest “has all the appearance of a very moderate hill, not in the least imposing and hardly picturesque”.
Burrard did not name the chief computer. The head of the computing office in those years was Radhanath Sikdar, a mathematician from Calcutta who had worked for the survey since the early 1830s, first measuring base lines in the field. Waugh himself, reporting to Parliament in 1851, praised him as a man “whose mathematical acquirements are of a high order”. The story that a computer rushed into Waugh’s room to announce the highest mountain on earth was first told, as far as we can find, in 1928, seventy-six years later.
The hardest part of the sum was the air. Light bends on its way through it, and the thick air of the plains lifts a distant peak above where it really stands. With no allowance for that, every one of the six towers would have put peak XV above 30,000 feet. Waugh made his allowance tower by tower, and the six answers came out between 28,990 and 29,026 feet. Their average, 29,002, was the height he published. Half a century later, Burrard noted, “no second peak of 29000 feet has been found”.
He thought the agreement “closer than could have been anticipated”. Fifty years on, Burrard was less impressed. Waugh had used a different allowance at different towers, and “by using selected values of refraction”, Burrard warned, “we can make all values of height identical”. Worked out again with one allowance for all six, the towers still agreed within 43 feet, at about 29,141. Burrard thought even that “still probably too small”, and kept the old figure on the survey’s maps all the same: “we do not propose to substitute 29141 for the long adopted and well-known value 29002”.
You may have heard that the surveyors added two feet to 29,000 so that it would not look like a guess. The six answers say otherwise: 29,002 is simply their average.`;

const LETTER = `“I am now in possession of the final values for the peak designated XV,” Andrew Waugh, the Surveyor General of India, wrote from Dehra on 1 March 1856. “Most probably it is the highest in the whole world.”
The survey’s rule, which he had learned from his old chief George Everest, was to give every place its local name. But here was a mountain “without any local name that we can discover”. So Waugh chose one, “in testimony of my affectionate respect for a revered chief”: “I have determined to name this noble peak of the Himalayas ‘Mont Everest.’”
Brian Hodgson, who had been the British political officer in Nepal, insisted it was called Devadhunga; the traveller Hermann de Schlagintweit called it Gaurisankar. Both, Burrard concluded in 1907, had the wrong peak: an officer sent in 1903 found Gaurisankar to be a different mountain, 36 miles away. Waugh’s “Mont” never caught on; “Mount” did. Today the mountain also goes by Chomolungma in Tibet and Sagarmatha in Nepal.`;

const THEO = `Every height on this page rested on a chain of triangles that William Lambton began near Madras in 1802. On its way out, his three-foot theodolite was captured at sea by a French frigate; the French governor of Mauritius sent it on “with a complimentary letter”. His measuring chain had been sent as a present to the Emperor of China, who refused it. In 1808, as it was hoisted up a temple tower at Tanjore, “one of the guys carried away” and it was “dashed with great force against the wall”. Lambton “shut himself up in his tent” at Bangalore and in six weeks drew the bent circle back into shape “by using wedges, screws, and pullies”. It was used until 1830. Lambton died on the road in 1823, still at work, with “three generations” of his assistants and servants in his camp.`;

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'SIX TOWERS', sub: 'How the highest mountain on earth was found, by arithmetic' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 18, size: 40, text: 'The highest mountain on earth was found at a desk' } },
    { add: { type: 'deck', x: 10, y: 57.5, w: 312, h: 12, size: 13, text: 'In 1849 and 1850 surveyors on six towers took sights on a distant snow peak they knew only as XV. Nobody at the telescopes guessed what it was. In 1852 the sums gave the answer: higher than any mountain ever measured.' } },
    // the story, opening the page
    { add: { type: 'body', x: 10, y: 72, w: 206.67, h: 128, columns: 4, gutter: 4, size: 9.5, leading: 1.4, dropcap: true, text: STORY } },
    { add: { type: 'rule', x: 10, y: 203, w: 206.67, h: 1, thickness: 0.6 } },
    // the six towers
    { add: { type: 'image', x: 10, y: 206, w: 206.67, h: 86, img: 'p10-fan', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    // the painting
    { add: { type: 'image', x: 10, y: 296, w: 206.67, h: 110, img: 'p10-schl', fit: 'cover',
      caption: '“Gaurisánkar, or Mount Everest”, from Hermann de Schlagintweit’s watercolour of June 1855, printed in colour in Berlin. Burrard wrote in 1907 that this well-known picture, painted from the Singalila ridge, shows another mountain: it “is clearly Makalu and not Mount Everest”.',
      credit: 'HERMANN DE SCHLAGINTWEIT, 1855 · WELLCOME COLLECTION · PUBLIC DOMAIN' } },
    { add: { type: 'image', x: 10, y: 410, w: 206.67, h: 55, img: 'p10-strip', fit: 'cover',
      caption: 'A surveyor’s outline of the same two mountains, as seen from Sandakphu: Captain Harman’s drawing of 1882. From there Makalu, 27,790 feet, stands above Everest.',
      credit: 'BURRARD AND HAYDEN, 1907, CHART VI · PUBLIC DOMAIN' } },
    // down the right: the six answers
    { add: { type: 'image', x: 220.67, y: 72, w: 101.33, h: 128, img: 'p10-answers', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'rule', x: 220.67, y: 203, w: 101.33, h: 1, thickness: 0.6 } },
    // the letter
    { add: { type: 'box', x: 220.67, y: 206, w: 101.33, h: 112, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 224.67, y: 209, w: 93.33, h: 5, color: 'red', text: 'THE LETTER · DEHRA, 1 MARCH 1856' } },
    { add: { type: 'headline', x: 224.67, y: 215, w: 93.33, h: 8, size: 18, text: 'A name for a mountain' } },
    { add: { type: 'body', x: 224.67, y: 225, w: 93.33, h: 90, columns: 2, gutter: 4, size: 9, leading: 1.38, justify: false, dropcap: false, text: LETTER } },
    // the theodolite
    { add: { type: 'kicker', x: 220.67, y: 322, w: 101.33, h: 5, color: 'red', text: 'BEFORE THE MOUNTAIN' } },
    { add: { type: 'headline', x: 220.67, y: 328, w: 101.33, h: 8, size: 17, text: 'The theodolite that hit a temple' } },
    { add: { type: 'image', x: 220.67, y: 338, w: 101.33, h: 60, img: 'p10-theo', fit: 'cover',
      caption: 'The great circle of a theodolite of the kind Lambton used, by Ramsden, engraved in 1819. It was a circle like this that he bent back.',
      credit: 'FAREY AND LOWRY, 1819 · WELLCOME COLLECTION · PUBLIC DOMAIN' } },
    { add: { type: 'body', x: 220.67, y: 402, w: 101.33, h: 63, columns: 2, gutter: 4, size: 9, leading: 1.38, justify: false, dropcap: false, text: THEO } },
  ],
};
