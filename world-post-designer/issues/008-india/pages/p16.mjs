// Issue 008 · page 16 · NEXT MONTH, the back page: Kenya next, the pilot's crossing above three short columns; a clarification to Issue 007's back page;
// letters; subscribe; how the paper is made. Kenya down the left four columns, the house notes down the right, behind a rule.
// Sources, read directly (research_notes/next-kenya.md has the passages and tags):
//   Snow: J. L. Krapf, Travels, Researches, and Missionary Labors (Boston, 1860), p. 442, page image: Kivoi, "the chief"; "on
//     leaving Kitui on the 3d of December, 1849, I could see the Kegnia most distinctly, and observed two large horns or
//     pillars, as it were, rising over an enormous mountain to the northwest of the Kilimanjaro, covered with a white
//     substance." W. D. Cooley, Inner Africa Laid Open (London, 1852), pp. 108-109: "there is no mention whatever of the snow
//     on Kenia, bating the pre-conceived title 'snow mountain,' which begs the question"; "The wretchedly jejune account just
//     quoted". H. J. Mackinder, Geographical Journal 15 (1900), pp. 454, 472-473: "Cesar Ollier, an Alpine guide from
//     Courmayeur; and Joseph Brocherel, a porter from the same village"; crossing the glacier from the Gate of the Mist,
//     "three hours were consumed in cutting steps"; "the summit of Batian precisely at noon on September 13"; "There was no
//     snow there".
//   Pilot: Ravenstein, A Journal of the First Voyage of Vasco da Gama (1898; Gutenberg #46440), pp. 40-48: anchored off
//     Melinde 14 April; "cloves, cumin, ginger, nutmeg and pepper"; the king came out to them; "two trumpets of ivory, richly
//     carved, and of the size of a man"; the pilot; sailed 24 April; "after having seen no land for twenty-three days, we
//     sighted lofty mountains"; the pilot said "they were above Calecut". Ravenstein's note: the pilot "was a native of
//     Gujarat (Barros ... Goes ... Castanheda)".
//   Fort: J. H. Patterson, The Man-Eaters of Tsavo (London, 1907), pp. 8-9: "built about 1593"; "piously named it 'Jesus
//     Fort'"; "From March 15, 1696 ... besieged for thirty-three consecutive months by a large fleet of Arab dhows, which
//     completely surrounded the island. In spite of plague, treachery and famine, the little garrison held out valiantly in
//     Jesus Fort ... until December 12, 1698"; "It is pathetic to read that only two days later a large Portuguese fleet
//     appeared off the harbour, bringing the long-looked-for reinforcements." Guillain (Paris, 1856), pp. 521-522: the imam of
//     Oman, Sif ben Soultan; the citadel fell on Thursday 14 December 1698. So: "December 1698".
//   Bowl: Patterson 1907: "for over nine months waged an intermittent warfare against the railway"; "a perfect reign of
//     terror in December, 1898"; the men "had come from India"; the first lion shot on December 9, the second after the night
//     of December 27; "no less than twenty-eight Indian coolies, in addition to scores of unfortunate African natives of whom
//     no official record was kept"; "as a token of their gratitude they presented me with a beautiful silver bowl"; the
//     inscription: "We, your Overseer, Timekeepers, Mistaris and Workmen, present you with this bowl as a token of our
//     gratitude to you ... these terrible monsters who nightly broke into our tents and took our fellow-workers from our
//     side". Patterson, The Man-Eating Lions of Tsavo, Field Museum leaflet 7 (Chicago, 1926), p. 1: "When the visitor to the
//     Field Museum pauses before the life-like forms of the Tsavo man-eaters"; "one hundred and thirty-five Indian and
//     African artisans and laborers".
//   Pictures: Wellcome Collection V0038020, "Kenya: Mombasa. Photograph by Hon. Geoffrey L. Parsons, 1905", lettering
//     "Mombasa. Hon. Geoffrey L. Parsons.", Public Domain Mark. Krapf 1860, p. 442 (archive.org travelsresearche00krap; the
//     red bar is ours). Patterson 1907, p. 23 (archive.org maneatersoftsavo00pattiala), "The tent from which Jemadar Ungan
//     Singh was carried off." The map and the calendar are drawn (drawings/p16_crossing.py, p16_siege.py).
//   Clarification: Issue 007, p. 16, said "Sucheta Kripalani sang the first verse of Vande Mataram. Jawaharlal Nehru rose".
//     Constituent Assembly Debates vol. V, 14 August 1947 (V1 read the order): Vande Mataram, the President's address, two
//     minutes' silence, then Nehru. Page 1 of this issue tells it in that order.
const R = 220.67, RW = 101.33;          // the house column
const LW = 206.67;                      // Kenya, columns 1-4
const small = { columns: 1, size: 9.4, leading: 1.4, gap: 0.4, dropcap: false, indent: false, justify: false };

const strips = [
  ['Snow on the equator', 'p16-krapf',
    'Krapf’s own account of 3 December 1849, in his Travels, Boston, 1860, page 442. The red bar is ours.',
    'PUBLIC DOMAIN',
    `On 3 December 1849, leaving Kitui, the missionary Johann Ludwig Krapf saw the mountain the chief Kivoi had told him of: “two large horns or pillars, as it were, rising over an enormous mountain … covered with a white substance.” Snow, so near the equator? In London, W. D. Cooley, who doubted it, dismissed Krapf’s “wretchedly jejune account”. Fifty years later Halford Mackinder, with an Alpine guide and a porter from Courmayeur, cut steps across a glacier for three hours, and at noon on 13 September 1899 stood on the summit. “There was no snow there,” he wrote.`],
  ['The pilot from Malindi', 'p16-crossing',
    'The crossing of 1498, after the journal and its editor E. G. Ravenstein.',
    'DRAWING: THE WORLD POST',
    `In April 1498 Vasco da Gama’s ships anchored off Malindi, on what is now the coast of Kenya. The king sent cloves, cumin, ginger, nutmeg and pepper, and came out to see them, seated beneath a round sunshade of crimson satin, to the music of “two trumpets of ivory, richly carved, and of the size of a man”. He also gave them a pilot. On 24 April the fleet sailed; five days out, they saw the North Star again. After twenty-three days with no land in sight, lofty mountains rose ahead, and the pilot knew them: they stood above Calicut. He was, the old chroniclers say, a man from Gujarat.`],
  ['Two days too late', 'p16-siege',
    'The siege month by month, drawn for the paper from Patterson, 1907, and Guillain, 1856.',
    'DRAWING: THE WORLD POST',
    `About 1593 the Portuguese built a fortress above the harbour of Mombasa, a town on an island, and named it for Jesus; in 1907 the inscription that says so was still over the main entrance. From 15 March 1696 a fleet from Oman closed round the island, and the little garrison held out in the fort for thirty-three months, through plague, treachery and famine, until the last defenders fell in December 1698. “It is pathetic to read,” wrote the railway engineer J. H. Patterson in 1907, “that only two days later a large Portuguese fleet appeared off the harbour, bringing the long-looked-for reinforcements.”`],
  ['A bowl from Tsavo', 'p16-tent',
    '“The tent from which Jemadar Ungan Singh was carried off”: Tsavo, as Patterson printed it in 1907.',
    'J. H. PATTERSON, 1907 · PUBLIC DOMAIN',
    `In 1898 the Uganda Railway was being built through Tsavo, many of its workmen from India. For over nine months, in the workmen’s own words, two lions “nightly broke into our tents and took our fellow-workers from our side”. That December they brought the works to a standstill for about three weeks, until that same Patterson shot both. He counted twenty-eight Indian workers killed, and “scores” of Africans “of whom no official record was kept”; in 1926 he put the dead at 135. The men gave him a silver bowl: “We, your Overseer, Timekeepers, Mistaris and Workmen, present you with this bowl as a token of our gratitude”.`]
];
const also = `Also in Issue 009: the map, and what things cost in Kenyan shillings.`;

const clarif = `One sentence on the back page of Issue 007 ran two moments together. It said that after Sucheta Kripalani sang Vande Mataram, Jawaharlal Nehru rose. In the record of that night the President, Rajendra Prasad, spoke first, and the Assembly stood in silence for two minutes. Then Nehru rose. Page 1 tells it in that order.`;

const letters = `We read everything. If you know a true story about a country we have not yet visited, or have one to add, write to us at the address on our website. If a date, a name or a translation in this issue is wrong, we would rather hear it from you than from nobody. Letters chosen for print may be shortened, and we print a writer’s name and town unless asked not to.`;

const subscribe = `One country a month, on sixteen big pages of true stories. Subscribe, and every issue comes to you flat, with its map pages ready to pin up. The first year: Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India, Kenya, China, Australia and Ethiopia. Details, and gift subscriptions, are on our website.`;

const colophon = `Every story here is researched from the record: the documents themselves where they survive, the libraries and museums that hold them, and the newspapers of the day. Where the sources disagree, or the evidence is thin, the sentence says so. We print rumour as rumour and legend as legend. Translations not credited to a translator are our own.
The pictures are in the public domain or under open licences, chiefly from the Wellcome Collection and the Internet Archive; the newest photograph was printed in 1931. The maps and diagrams are drawn for the paper, from Natural Earth and GeoNames (CC BY).
The chief sources: the Constituent Assembly’s record of 14 August 1947; Ramanujan’s Collected Papers, 1927; Epigraphia Indica, 1892; Burrard and Hayden, 1907; Montgomerie, 1868; Caroline Dall, 1888; Hobson-Jobson, 1886 and 1903; and the Ain-i-Akbari, in Blochmann’s translation of 1873. Only the two panels on page 14 are dated. Readers who want the full notes can ask.`;

const [snow, pilot, fort, bowl] = strips;
const bodyOf = { columns: 1, gap: 0, dropcap: false, indent: false, justify: false };
// the lead: the pilot, with the crossing drawn large
const PY = 208, MW = 122, MH = 76.5;
const lead = [
  { add: { type: 'rule', x: 10, y: PY - 3.5, w: LW, h: 1, orientation: 'horizontal', thickness: 0.3 } },
  { add: { type: 'headline', x: 10, y: PY, w: LW - MW - 5, h: 9, size: 21, leading: 1.0, text: pilot[0] } },
  { add: { type: 'body', x: 10, y: PY + 11, w: LW - MW - 5, h: 76, ...bodyOf, size: 10.4, leading: 1.44, text: pilot[4] } },
  { add: { type: 'image', x: 10 + LW - MW, y: PY, w: MW, h: MH + 5, img: pilot[1], fit: 'cover', treatment: 'none', caption: pilot[2], credit: pilot[3] } },
];
// and three across the foot
const TY = 300, TG = 5, C3 = +((LW - 2 * TG) / 3).toFixed(2), IH = 40.3;
const three = [snow, fort, bowl].flatMap(([title, img, caption, credit, text], i) => {
  const x = +(10 + i * (C3 + TG)).toFixed(2);
  return [
    ...(i ? [{ add: { type: 'rule', x: x - TG / 2, y: TY, w: 1, h: 157, orientation: 'v', thickness: 0.2 } }] : []),
    { add: { type: 'image', x, y: TY, w: C3, h: IH + 12.6, img, fit: 'contain', treatment: 'none', caption, credit } },
    { add: { type: 'headline', x, y: TY + 55, w: C3, h: 8, size: 16, leading: 1.0, text: title } },
    { add: { type: 'body', x, y: TY + 64, w: C3, h: 93, ...bodyOf, size: 9.9, leading: 1.42, text } },
  ];
});

const CY = 38;
const FW = 29.8, FG = (RW - 6 - 3 * 29.8) / 2, FH = +(29.8 * 475 / 332).toFixed(2);
const FRONTS = [['001', 'JAPAN'], ['002', 'EGYPT'], ['003', 'IRELAND'], ['004', 'MEXICO'], ['005', 'ICELAND'], ['006', 'ITALY'],
  ['007', 'PERU'], ['008', 'INDIA'], ['009', 'KENYA']];
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'NEXT MONTH', sub: 'Kenya next, a clarification, the collection so far, and how this paper is made' } },

    // A · Kenya, Issue 009, down the left four columns
    { add: { type: 'kicker', x: 10, y: 38, w: LW, h: 7, text: 'NEXT MONTH · ISSUE 009 · KENYA', color: 'ink' } },
    { add: { type: 'headline', x: 10, y: 46, w: LW, h: 14, size: 32, leading: 1.0, text: 'Kenya, from the coast to the snow' } },
    { add: { type: 'deck', x: 10, y: 61, w: LW, h: 13.5, text: 'Issue 009 goes to Kenya: snow almost on the equator, a pilot who knew the way to India, a fort that waited for a fleet, and a silver bowl.' } },
    { add: { type: 'image', x: 10, y: 77, w: LW, h: 124, img: 'p16-mombasa', fit: 'cover', treatment: 'none',
      caption: 'Mombasa in 1905: an old wall with a small domed turret above the water, and a leafless baobab on the slope below. The photographer’s album calls it simply “Mombasa”. Photograph by the Hon. Geoffrey L. Parsons.',
      credit: 'WELLCOME COLLECTION · PUBLIC DOMAIN' } },
    ...lead,
    { add: { type: 'rule', x: 10, y: TY - 3.5, w: LW, h: 1, orientation: 'horizontal', thickness: 0.3 } },
    ...three,
    { add: { type: 'body', x: 10, y: 459.5, w: LW, h: 5.5, columns: 1, size: 9.5, gap: 0, dropcap: false, indent: false, justify: false, italic: true, text: also } },

    // the rule between Kenya and the house column
    { add: { type: 'rule', x: R - 2.5, y: 38, w: 1, h: 427, orientation: 'v', thickness: 0.3 } },

    // B · the house column: clarification, letters, subscribe, how the paper is made
    { add: { type: 'kicker', x: R, y: CY, w: RW, h: 7, text: 'A CLARIFICATION', color: '#B5121B' } },
    { add: { type: 'body', x: R, y: CY + 8, w: RW, h: 33, ...small, text: clarif } },
    { add: { type: 'rule', x: R, y: CY + 43, w: RW, h: 1, orientation: 'horizontal', thickness: 0.3 } },
    { add: { type: 'kicker', x: R, y: CY + 46, w: RW, h: 7, text: 'LETTERS', color: 'ink' } },
    { add: { type: 'body', x: R, y: CY + 54, w: RW, h: 32, ...small, text: letters } },
    // subscribe, with the collection so far: eight front pages and the next
    { add: { type: 'box', x: R, y: CY + 90, w: RW, h: 217, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: R + 3, y: CY + 94, w: RW - 6, h: 7, text: 'SUBSCRIBE, AND COLLECT EVERY EDITION', color: 'ink' } },
    { add: { type: 'body', x: R + 3, y: CY + 102, w: RW - 6, h: 38, columns: 1, size: 10.4, leading: 1.42, gap: 0, dropcap: false, indent: false, justify: false, text: subscribe } },
    ...FRONTS.flatMap(([n, country], i) => {
      const cx = R + 3 + (i % 3) * (FW + FG), cy = CY + 142 + Math.floor(i / 3) * (FH + 9);
      const label = { type: 'kicker', x: cx, y: cy + FH + 1.2, w: FW, h: 5, size: 7.5, style: 'plain', align: 'center', color: 'ink', text: `${n} · ${country}` };
      if (n === '009') return [
        { add: { type: 'box', x: cx, y: cy, w: FW, h: FH, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
        { add: { type: 'kicker', x: cx, y: cy + FH / 2 - 9, w: FW, h: 10, size: 22, style: 'plain', align: 'center', color: '#B5121B', text: '009' } },
        { add: { type: 'kicker', x: cx, y: cy + FH / 2 + 2, w: FW, h: 5, size: 7.5, style: 'plain', align: 'center', color: 'ink', text: 'NEXT MONTH' } },
        { add: { ...label, color: '#B5121B' } },
      ];
      return [
        { add: { type: 'image', x: cx, y: cy, w: FW, h: FH, img: `p16-f${n}`, fit: 'cover', treatment: 'none', showCaption: false, caption: '', credit: '' } },
        { add: label },
      ];
    }),
    { add: { type: 'kicker', x: R, y: CY + 313, w: RW, h: 7, text: 'HOW THIS PAPER IS MADE', color: 'ink' } },
    { add: { type: 'body', x: R, y: CY + 321, w: RW, h: 106, ...small, size: 9.8, text: colophon } }
  ]
};
