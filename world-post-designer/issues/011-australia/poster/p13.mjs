import { fol, flood, head, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Ganter 2018, pp. 255-264, and La Trobe Journal 89, pp. 59-60; Macassan History and Heritage, 2013, chs 1, 2, 3, 6, 10, 12; Spillett, The Beagle 6(1), 1989, p. 242 (he was on board); McIntosh (he was on the beach); Cleland, Muslims in Australia (the newspaper, 1985).
// Notes: research_notes/D, story 2, and R, hole 4. Not to say: what the captain said on hearing; who waited on the beach in 1907; "golden age"; that one law in one day ended the trade; that she had never met any of them; what was said in 1988; 16 January; Garngarr's story.
const A = 124, o = { size: 15, leading: 1.33, gap: 0, indent: false, hyphens: false };
const step = (y, dx, year, l, r) => [set(year[0], 10 + dx, y, A, 9.5, 21, { color: RED, leading: 1 }), text(l, 10 + dx, y + 8.6, A, 29, 1, o), set(year[1], 198 - dx, y, A, 9.5, 21, { color: RED, leading: 1 }), text(r, 198 - dx, y + 8.6, A, 29, 1, o)];
export default [
  fol('Makassar and Arnhem Land, 1906 to 1997. Read it to somebody'),
  head(['Her father had two families. At 81', 'she went looking for the other one.'], 10, 20, 312, 58, { leading: 1.04 }),
  pic('k13-boat', 10, 75, 312, 131),
  text('For more than a century boats came every year from Makassar, now in Indonesia, to Arnhem Land in the north of Australia. The crews gathered sea cucumbers and dried them for China. Some of them married Yolngu women, of the people who live there. Captain Husein Daeng Rangka had children on both sides of the sea.', 10, 207, 312, 27, 1, { size: 16.6, leading: 1.36, gap: 0, indent: false, hyphens: false }),
  ...step(238, 0, ['In Makassar, 1906', 'In Arnhem Land, 1907'],
    'The Australians decided to stop the boats. “I cannot believe it is really true,” wrote a merchant. He sent one boat to find out. Its captain was Husein.',
    'It was true. Before the captain sailed home he and his friend Dayngmangu exchanged gifts, so that they “would remember each other”.'),
  ...step(276, 12, ['1927', 'The years between'],
    'The captain died. His daughter Saribanong knew that she had brothers and sisters in Australia. At 81 she could still name two of them.',
    'The captain’s children had children, and so did they. Old stories told of the Mangatharra, the people who used to come in boats.'),
  ...step(314, 24, ['1985', '1986'],
    'Saribanong appealed through the Northern Territory News, a newspaper in Darwin. Did anybody know her relatives?',
    'A group of Yolngu students crossed the sea to Makassar. They heard words and names like their own, and they met her.'),
  flood(10, 354, 312, 111, RED),
  set('January 1988', 20, 357, 292, 31, 74, { color: CREAM, leading: 1 }),
  text([
    'A wooden boat, built in the old way, came in to a beach in Arnhem Land. On board was Mansyur, the captain’s grandson. On the beach was Matjuwi, the captain’s great-grandson. Mansyur had brought a bag of rice, as the boats used to.',
    'At Elcho Island, the next stop, a scholar saw the sailors welcomed “as if they were coming home after a long absence”.',
    'Then artists from both shores made an opera about it. In 1997 they performed it in Makassar, in front of about 9,000 people.',
  ], 20, 388, 292, 66, 2, { size: 17, leading: 1.36, color: CREAM, gutter: 8 }),
  note('The picture: a boat from Makassar off Arnhem Land. William Westall, pencil, 1803. National Library of Australia.', 20, 455, 292, 7, { size: 11, color: CREAM }),
];
