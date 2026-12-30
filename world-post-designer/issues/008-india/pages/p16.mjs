// Issue 008 · page 16 · NEXT MONTH, the back page: Kenya next, the two men on the island above three short columns; a clarification to Issue 007's back page;
// letters; subscribe; how the paper is made. Kenya down the left four columns, the house notes down the right, behind a rule.
// Sources, read directly (research_notes/next-kenya.md has the passages and tags):
//   Kenya: the five stories are pages 1 and 2, 6, 11, 12 and 14 of Issue 009 as rebuilt on 30 December 2026; every fact here is on those pages, whose files name the notes
//     (E, V1; M; V2; C, V5; H, V6). The pictures are that issue's own: the candles, NASA photograph iss072e421838, the rice and the beans.
//   Clarification: Issue 007, p. 16, said "Sucheta Kripalani sang the first verse of Vande Mataram. Jawaharlal Nehru rose".
//     Constituent Assembly Debates vol. V, 14 August 1947 (V1 read the order): Vande Mataram, the President's address, two
//     minutes' silence, then Nehru. Page 1 of this issue tells it in that order.
const R = 220.67, RW = 101.33;          // the house column
const LW = 206.67;                      // Kenya, columns 1-4
const small = { columns: 1, size: 9.4, leading: 1.4, gap: 0.4, dropcap: false, indent: false, justify: false };

const strips = [
  ['How to take a fort with rice', 'p16-rice',
    'Rice, laid out on the plan of Fort Jesus.',
    'DRAWING: THE WORLD POST',
    `In 1728 the Portuguese took back Fort Jesus, above the harbour of Mombasa, and before long the town wished that they had not. The town’s own chronicle says what happened next. Some of the leading people went to the garrison with a friendly warning. An army was coming from Oman, and would it not be wise to have all the rice ready? The rice in the store was still in its husk. Share it out, they said, and we will pound it for you. The soldiers shared it out. What do you suppose the town did with it? Page 12 tells you, and tells you about the Swahili prince who held the same fort when every Portuguese soldier in it was dead or dying.`],
  ['Two men set out for an empty island. A hat came back.', 'p16-island',
    'South Island in Lake Turkana, from the International Space Station, 2025.',
    'NASA',
    `In July 1934 two men took a small boat to an island in a lake in the north of Kenya. Nobody lived there. They had food until 13 August, and they had agreed on a signal. One fire on the island might be somebody’s dinner. Three fires meant: help. On 9, 10 and 11 August the leader signalled to them in the dark, and nobody answered. Then a message came by wireless. A hat had been found on the shore, nearly seventy miles to the north. Page 6 has the rest, and nobody has ever solved it.`],
  ['One of the dead was alive.', 'p16-hola',
    '“Reduced to ash”: the rules for British officials leaving the colonies.',
    'DRAWING: THE WORLD POST',
    `In March 1959 a doctor was examining the dead at a prison camp in Kenya, and found that one of them was alive. He had once driven a tractor. Fifty-three years later, at eighty-four, that man went to the High Court in London to give evidence against the British government. Where was the rest of the proof, after all that time? It had been packed up and sent to England before Kenya became independent, and there it was, in a secure government store: 294 boxes of it. On page 11 you can read what the Attorney General wrote to the Governor, in one sentence, and what one of the old men said about forgiving.`],
  ['The man with the beans', 'p16-beans',
    'Beans and maize, for githeri.',
    'DRAWING: THE WORLD POST',
    `Martin Kamotho cleaned the streets of Nairobi. On election day in 2017 he got up at midnight so as to be one of the first to vote, and because it is a long wait for the doors to open he took something to eat: maize and beans, boiled together, in a bag. Somebody took a picture of him in the queue. By the end of the week the whole country was in love with him. Page 14 says why, and then gives you the recipe. It feeds four. Also in the issue: nine riddles that are only asked after dark, and the day in September when your shadow disappears.`]
];
const also = `The rest is in Issue 009. It is in a new design: one story to a page, and one picture.`;

const clarif = `One sentence on the back page of Issue 007 ran two moments together. It said that after Sucheta Kripalani sang Vande Mataram, Jawaharlal Nehru rose. In the record of that night the President, Rajendra Prasad, spoke first, and the Assembly stood in silence for two minutes. Then Nehru rose. Page 1 tells it in that order.`;

const letters = `We read everything. If you know a true story about a country we have not yet visited, or have one to add, write to us at the address on our website. If a date, a name or a translation in this issue is wrong, we would rather hear it from you than from nobody. Letters chosen for print may be shortened, and we print a writer’s name and town unless asked not to.`;

const subscribe = `One country a month, on sixteen big pages of true stories. Subscribe, and every issue comes to you flat, with its map pages ready to pin up. The first year: Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India, Kenya, China, Australia and Ethiopia. Details, and gift subscriptions, are on our website.`;

const colophon = `Every story here is researched from the record: the documents themselves where they survive, the libraries and museums that hold them, and the newspapers of the day. Where the sources disagree, or the evidence is thin, the sentence says so. We print rumour as rumour and legend as legend. Translations not credited to a translator are our own.
The pictures are in the public domain or under open licences, chiefly from the Wellcome Collection and the Internet Archive; the newest photograph was printed in 1931. The maps and diagrams are drawn for the paper, from Natural Earth and GeoNames (CC BY).
The chief sources: the Constituent Assembly’s record of 14 August 1947; Ramanujan’s Collected Papers, 1927; Epigraphia Indica, 1892; Burrard and Hayden, 1907; Montgomerie, 1868; Caroline Dall, 1888; Hobson-Jobson, 1886 and 1903; and the Ain-i-Akbari, in Blochmann’s translation of 1873. Only the two panels on page 14 are dated. Readers who want the full notes can ask.`;

const [rice, island, hola, beans] = strips;
const bodyOf = { columns: 1, gap: 0, dropcap: false, indent: false, justify: false };
// the lead: the island, large
const PY = 208, MW = 122, MH = 76.5;
const lead = [
  { add: { type: 'rule', x: 10, y: PY - 3.5, w: LW, h: 1, orientation: 'horizontal', thickness: 0.3 } },
  { add: { type: 'headline', x: 10, y: PY, w: LW - MW - 5, h: 25, size: 22, leading: 1.02, text: island[0] } },
  { add: { type: 'body', x: 10, y: PY + 27, w: LW - MW - 5, h: 60, ...bodyOf, size: 10.4, leading: 1.44, text: island[4] } },
  { add: { type: 'image', x: 10 + LW - MW, y: PY, w: MW, h: MH + 5, img: island[1], fit: 'cover', treatment: 'none', caption: island[2], credit: island[3] } },
];
// and three across the foot
const TY = 300, TG = 5, C3 = +((LW - 2 * TG) / 3).toFixed(2), IH = 40.3;
const three = [rice, hola, beans].flatMap(([title, img, caption, credit, text], i) => {
  const x = +(10 + i * (C3 + TG)).toFixed(2);
  return [
    ...(i ? [{ add: { type: 'rule', x: x - TG / 2, y: TY, w: 1, h: 157, orientation: 'v', thickness: 0.2 } }] : []),
    { add: { type: 'image', x, y: TY, w: C3, h: IH + 12, img, fit: 'cover', treatment: 'none', caption, credit } },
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
    { add: { type: 'headline', x: 10, y: 46, w: LW, h: 14, size: 26, leading: 1.0, text: 'The police had clubs. The mothers had a curse.' } },
    { add: { type: 'deck', x: 10, y: 61, w: LW, h: 13.5, text: 'Nairobi, 1992. Riot police closed in on mothers who wanted their sons back. Then some of them did the most terrible thing they knew.' } },
    { add: { type: 'image', x: 10, y: 77, w: LW, h: 124, img: 'p16-candles', fit: 'cover', treatment: 'none',
      caption: 'Fifty-two candles, one for each name on the list that the mothers carried to the Attorney General. The story is the cover of Issue 009.',
      credit: 'DRAWING: THE WORLD POST' } },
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
