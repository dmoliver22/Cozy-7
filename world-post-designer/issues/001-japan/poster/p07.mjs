import { fol, flood, head, set, text, note, pic, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/C, story 1. Arizono Masayo (2007), read; International Leprosy Association; the National Hansen's Disease Museum's library on tongue reading (11 October 1952); Waraku ("they say"); nippon.com on 1996.
// Not the first or only one. Never the old insult. The band did not begin with written music. Quotes: Arizono pp. 53, 54, 56 (the second as a former pupil remembers it). No free photograph of him exists.
const L = { font: 'label', size: 10.5, leading: 1.28 };
export default [
  fol('When you have read it, find something to drum on.'),
  flood(10, 18, 312, 203, RED),
  head(['A blind man read with his tongue.', 'The page turned red, they say.'], 18, 24, 296, 84, { color: CREAM, leading: .98 }),
  pic('n07-braille', 18, 101, 296, 88.4),
  set('“We are victims, but we are not the defeated.”', 18, 196, 220, 14, 32, { color: CREAM }),
  note('Kondō’s words, set by us in Japanese Braille.', 240, 198, 74, 12, { ...L, color: CREAM }),
  text(['Kondō Kōichi was twelve when he was taken to the island of Nagashima. He had leprosy, now called Hansen’s disease, and the law shut people like him away. That was in 1938. In a corner of his trunk his father had hidden a harmonica.',
    'In 1952 he went blind. The disease had already killed the feeling in his fingers, so he could not read Braille with them. But the patients of another hospital had found a way. There was still some feeling in his lips and in the tip of his tongue. He read with those. They say that his lips tore, and that the page turned red.',
    'The next year twelve patients, nearly all of them blind, started a band and called it the Blue Bird. Numb fingers cannot manage strings or keys. “In the end our bodies chose the instrument,” he said. You can hold a harmonica in your teeth. The one man who could see got the guitar, and the one with strong ankles got the drum.',
    'The drum was left over from the war and its skin was broken. They made a new skin from sugar sacks, and painted it with the fat of their own pork dinners. Cockroaches kept eating it.',
    'Only Kondō could read music. At first there was no money for scores in Braille, so he sang them every tune, four bars at a time, until they knew it. Later, they say, he read the notes with his tongue too. They had no room, so each day they walked the island road in single file, white canes tapping, folding chairs in their arms, singing the notes, to any place that was empty. The bath-house. A store. The chapel, after a memorial service.',
    'In 1967 they gave their first concert outside, for the patients of a mental hospital. In 1975 they played in Tokyo.',
    'The law was repealed in 1996. By then he had been blind for forty-four years. He died in 2009.', 'A pupil remembered something he said. It is at the top of this page, in the dots he read with his tongue.'], 10, 228, 166, 235, 2, { size: 15, leading: 1.36, gap: 8 }),
  pic('n07-drum', 186, 272, 136, 171),
  note('A pan lid.', 271, 268.5, 34, 6, { ...L, align: 'center' }), note('Worn-out white canes.', 186, 292.5, 26, 12, L),
  note('Sugar sacks, unpicked and sewn together.', 186, 444, 42, 12, L), note('The little board on which fish cake is sold.', 229, 443.5, 46, 12, { ...L, align: 'center' }),
  note('Drawn by The World Post from Kondō’s own list of parts.', 186, 461, 90, 4, { font: 'label', size: 8.4 }),
];
