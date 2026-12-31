import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Málfríður Sveinsdóttir. The boy, his name and the father she named: notes to Rit eftir Jónas Hallgrímsson II, p. 344; the letter of 8 August 1837, p. 18. Her father Sveinn, "fairest", the Club: Bishop Jón Helgason 1916, pp. 13-14, 80-82. The doll and the ball: Méquet, Journal du voyage (1852), pp. 166-168; Robert, Histoire du voyage II (1850), pp. 203, 219, 295-302. The dress: atlas I, table of plates. Marmier, Lettres sur l'Islande (1837). Notes: research_notes/new-look/G, story 1.
// The geysers: Gaimard's atlas I, pl. 42, "Éruption du grand Geysir et du Strockur", archive.org VoyageenIslandee000129738v10GaimReyk.
// Not to say: that Marmier was the father (she named him); that he knew, refused or abandoned; that it was love or force; "most famous picture".
const GH = 312 * 2000 / 3200, PW = 100, PH = PW * 1220 / 895, PY = 201;
export default [
  fol('Drawn from life, Iceland 1836'),
  pic('n06-geysir', 10, 18, 312, GH),
  flood(15.5, PY - 2.5, PW + 5, PH + 5, WHITE), pic('n06-malfridur', 18, PY, PW, PH),
  note(['What the French took home: the great Geysir and Strokkur, from the expedition’s atlas.'], 126, 18 + GH + 1.6, 196, 5, { size: 9.2 }),
  set(['She named her son', 'after a Frenchman', 'who had already', 'sailed home.'], 126, 223, 196, 106, 67.5, { leading: 1.05 }),
  note(['Málfríður Sveinsdóttir. Lithograph by Bayot after Auguste Mayer, from the same atlas, Paris, between 1838 and 1852.'], 126, 332.5, 196, 5, { size: 9.2 }),
  text([
    'On 21 April 1837 a maid in Reykjavík had a son, and she called him Sveinn Xavier. Sveinn was for her own father. Xavier was for his. He was Xavier Marmier, she said, the writer of the French expedition, which had sailed in September.',
    'The King of France had sent them, scholars and a painter. While most of them rode on round the country Marmier came back to town in July, for the libraries. Málfríður Sveinsdóttir worked at the Club, the town’s inn and ballroom. She came from a poor farm at the edge of Reykjavík, and the town had once thought her its fairest woman.',
    'When the French gave a farewell ball there, an officer put the price in his journal, 240 francs, and under it a smaller sum. The maid had made a doll of a woman in full Icelandic dress, and had sold it to the expedition’s doctor for sixty. The painter, Auguste Mayer, drew her in the dress that the doll wore: gold and silver braid, a silver collar, a silver belt, shoes of calfskin. In Paris the drawing was printed on a sheet half a metre high, with her name under it, and a copy went to the library in Reykjavík. If she still lived there, she could have gone to look at herself.',
    'That year Marmier brought out his letters from Iceland. He praised its women, and named neither her nor a child. No answer from him has been found.',
    'There was a joke about it. In August Jónas Hallgrímsson, whom Iceland now reads as its great poet, wrote to a friend in Copenhagen, where Marmier was expected. Go and see him, he said. “Little Xavier Svend, etc., sends him his fond greetings.” The baby was fifteen weeks old.',
    'We found not one word of her own. We know what she could make, and what she could get for it. And we have her face. She is not looking at the painter.',
  ], 10, 344, 312, 119, 3, { size: 15.1, leading: 1.31, gutter: 7 }),
];
