// Issue 009 · page 16 · NEXT MONTH: China. A painted board across the page and one question under it; four stories on a paper roll, with the woodcut that
// opens the oldest dated printed book at its end; the ten fronts in a row; corrections to Issue 008's back page, letters, and how this paper is made.
// Sources (research_notes/next-china.md and V6, 6):
// - A. Stein, Ancient Khotan (Oxford, 1907), vol. I, pp. 229-230, 259-260; vol. II, pl. LXIII [page seen]: a legend, and Stein calls it one.
// - J. Milne, Earthquakes and Other Earth Movements (1883), pp. 13-15 [p. 15 seen]: eight dragons, eight frogs, "thought the instrument of no use".
// - L. Giles, Ch'iu Chin, a Chinese Heroine (London, 1917), pp. 5-18 [scan's text]: short quotations, credited here. She was a revolutionary in earnest.
// - T. F. Carter, The Invention of Printing in China (1925), pp. 39-42 [scan's text]. A. Stein, Serindia, vol. IV (1921), pl. C [page seen].
// - Corrections: C. R. Boxer and C. de Azevedo, 1960 (page 12 of this issue). Issue 008 followed Patterson, 1907, pp. 8-9.
// Not printed: Rosei's modern name; "the oldest printed book" without "that carries its own date"; that the princess was searched; dates of the
// championships in Beijing. The front of 009 in the row must be made again whenever page 1 changes (scratch: fronts/thumbs/009-01.jpg).
const PRINCESS = `Nobody was allowed to carry silkworms out of China. So when the king of Khotan was to marry a Chinese princess, he sent her a private message. If she wanted silk robes in her new home, she had better bring the silkworms with her. At the frontier there was one thing that the chief of the guards “did not dare to examine”. It is a legend, and an old one. On a painted board, found in the desert sand, a servant is still pointing at the hat.`;
const DRAGON = `Nearly nineteen hundred years ago Zhang Heng gave the Chinese court a great metal jar. Round it hung eight dragons, each with a ball in its mouth. Below sat eight frogs, looking up. One day a dragon let go. Nobody had felt the earth move, and people “thought the instrument of no use”. Two or three days later a message came. There had been an earthquake, far away. How did the jar know? It is lost, and nobody can say.`;
const PROMISE = `In March 1907 two friends walked up and down beside a hero’s tomb at Hangzhou until it was dark. I suppose you would like to be buried here, teased Xu Zihua. That “would be too much happiness”, said Qiu Jin, who was a poet, a teacher and a rebel. “If you die,” said Xu, “I will see to your funeral.” Four months later Qiu Jin was beheaded, and her family did not dare to claim her. One night in January, Xu set out in secret to keep her word.`;
const BOOK = `The oldest printed book that carries its own date was made to be given away. Its last line says that Wang Jie had it made on 11 May 868, “for free general distribution”, for his parents. Of him “nothing is known except this statement”. It is a roll sixteen feet long. For almost nine hundred years it lay walled up in a cave at the edge of the desert, with thousands of others. Then, in 1900, a priest noticed bricks behind a painting.`;
const WRONG = `Last month’s back page took the story of Fort Jesus from a railway engineer’s book of 1907, and we should have looked further. We said that the siege began on 15 March 1696. The ships came in on the 13th. We said that the fleet was “two days too late”. One old record makes it a day, and another a week. We wrote of a little Portuguese garrison whose last defenders fell. Most of the people who held the fort were Swahili, and not all of the last ones died. Page 12 tells it again from the beginning.`;
const LETTERS = `We read everything. If you know a true story about a country that we have not yet visited, or can add to one that we have, write to us at the address on our website. If a date, a name or a translation in this issue is wrong, we would rather hear it from you than from nobody. We may shorten the letters that we print, and we give a writer’s name and town unless asked not to.`;
const SUB = `One country a month, on sixteen big pages of true stories. Every issue comes to you flat, with its map pages ready to pin up. The first year: Japan, Egypt, Ireland, Mexico, Iceland, Italy, Peru, India, Kenya, China, Australia and Ethiopia. Details, and gift subscriptions, are on our website.`;
const MADE = `Every story here is researched from the record: the documents themselves where they survive, the libraries and museums that hold them, and the newspapers of the day. Where the sources disagree, or the evidence is thin, the sentence says so. We print legend as legend. Translations that are not credited are our own.
The pictures are in the public domain or under open licences. One was taken from the space station in January 2025. The maps, the diagrams and the cloth are drawn for the paper.
The chief sources: Robert Press’s Ripples of Hope, 2015; the Ming court’s own record, in Geoff Wade’s translation; Ludwig Krapf, 1860; J. H. Patterson, 1907; Felice Benuzzi’s No Picnic on Mount Kenya; the judgment of the High Court in London of 5 October 2012; Boxer and Azevedo on Fort Jesus, 1960; Stampa Sera of Turin, October 1968; and W. E. Taylor’s African Aphorisms, 1891. Only page 14 is dated. Readers who want the full notes can ask.`;
const FRONTS = ['JAPAN', 'EGYPT', 'IRELAND', 'MEXICO', 'ICELAND', 'ITALY', 'PERU', 'INDIA', 'KENYA', 'CHINA'];
const SY = 176, SH = 126, CW = 53, CG = 5.6, SX = 26;
const col = (i, head, text) => [
  { add: { type: 'headline', x: SX + i * (CW + CG), y: SY + 10.5, w: CW, h: 17, size: 18.5, leading: 1.06, text: head } },
  { add: { type: 'body', x: SX + i * (CW + CG), y: SY + 29, w: CW, h: 88, columns: 1, size: 10.8, leading: 1.36, justify: false, dropcap: false, text } },
];
const BY = 307, FW = 27.8, FH = 39.77, FG = 3;
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'NEXT MONTH', sub: 'Issue 010 goes to China' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 86, img: 'p16-princess', fit: 'cover', treatment: 'none', caption: 'A servant, a basket of cocoons, a princess, a god with four arms, and a woman at a loom: a board painted at Dandan-Uiliq, in the desert near Khotan.', credit: 'A. STEIN, ANCIENT KHOTAN, 1907 · PUBLIC DOMAIN' } },
    { add: { type: 'headline', x: 10, y: 128, w: 312, h: 36, size: 84, leading: 1, align: 'center', color: '#B5121B', text: 'What is she pointing at?' } },
    { add: { type: 'deck', x: 10, y: 165, w: 312, h: 9, size: 13.5, align: 'center', text: 'A princess who smuggled, a dragon that knew first, a promise kept at night, and a book that was never for sale.' } },
    { add: { type: 'image', x: 10, y: SY, w: 312, h: SH, img: 'p16-scroll', fit: 'cover', treatment: 'none', showCaption: false, caption: '', credit: '' } },
    ...col(0, 'The princess with\nsilk in her hat', PRINCESS),
    ...col(1, 'The dragon that\ndropped a ball', DRAGON),
    ...col(2, 'The promise\nat the tomb', PROMISE),
    ...col(3, 'For his father\nand mother', BOOK),
    { add: { type: 'image', x: SX + 4 * (CW + CG), y: SY + 11, w: 46.5, h: 76, img: 'p16-sutra', fit: 'cover', treatment: 'none', caption: 'The Buddha speaks to an old disciple: the picture at the head of the roll of 868.', credit: 'SERINDIA, 1921 · PUBLIC DOMAIN' } },
    { add: { type: 'box', x: 10, y: BY, w: 312, h: 76, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 13, y: BY + 4, w: 306, h: 7, text: 'SUBSCRIBE, AND COLLECT EVERY EDITION', color: 'ink', style: 'plain' } },
    ...FRONTS.flatMap((c, i) => {
      const n = String(i + 1).padStart(3, '0'), x = +(13.5 + i * (FW + FG)).toFixed(2), y = BY + 11.5;
      const lab = { add: { type: 'kicker', x, y: y + FH + 1, w: FW, h: 5, size: 7.2, style: 'plain', align: 'center', color: i === 9 ? '#B5121B' : 'ink', text: `${n} · ${c}` } };
      return i < 9 ? [{ add: { type: 'image', x, y, w: FW, h: FH, img: `p16-f${n}`, fit: 'cover', treatment: 'none', showCaption: false, caption: '', credit: '' } }, lab]
        : [{ add: { type: 'box', x, y, w: FW, h: FH, fill: '#ffffff', border: 0.4, borderColor: 'ink' } }, { add: { type: 'kicker', x, y: y + 13, w: FW, h: 10, size: 22, style: 'plain', align: 'center', color: '#B5121B', text: '010' } },
          { add: { type: 'kicker', x, y: y + 23, w: FW, h: 5, size: 7.2, style: 'plain', align: 'center', color: 'ink', text: 'NEXT MONTH' } }, lab];
    }),
    { add: { type: 'body', x: 13.5, y: BY + 60, w: 305, h: 14, columns: 2, gutter: 6, size: 10, leading: 1.34, justify: false, dropcap: false, text: SUB } },
    { add: { type: 'kicker', x: 10, y: 388, w: 101.33, h: 5, color: '#B5121B', text: 'WE WERE WRONG' } },
    { add: { type: 'body', x: 10, y: 395, w: 101.33, h: 70, columns: 2, gutter: 4, size: 11, leading: 1.36, justify: false, dropcap: false, text: WRONG } },
    { add: { type: 'kicker', x: 115.33, y: 388, w: 48.67, h: 5, color: 'ink', text: 'LETTERS' } },
    { add: { type: 'body', x: 115.33, y: 395, w: 48.67, h: 70, columns: 1, size: 9.8, leading: 1.35, justify: false, dropcap: false, text: LETTERS } },
    { add: { type: 'kicker', x: 168, y: 388, w: 154, h: 5, color: 'ink', text: 'HOW THIS PAPER IS MADE' } },
    { add: { type: 'body', x: 168, y: 395, w: 154, h: 70, columns: 3, gutter: 4, size: 10.3, leading: 1.35, justify: false, dropcap: false, text: MADE } },
  ],
};
