import { fol, set, text, note, pic } from '../../../scripts/poster-kit.mjs';
// Málfríður Sveinsdóttir. The boy, his name and the father she named: notes to Rit eftir Jónas Hallgrímsson II, p. 344; the letter of 8 August 1837, p. 18. Her father Sveinn, "fairest", the Club: Bishop Jón Helgason 1916, pp. 13-14, 80-82. The doll and the ball: Méquet, Journal du voyage (1852), pp. 166-168; Robert, Histoire du voyage II (1850), pp. 203, 219, 295-302. Marmier, Lettres sur l'Islande (1837). Notes: research_notes/new-look/G, story 1.
// The portrait: Gaimard's atlas historique I, pl. 10, archive.org VoyageenIslandee000129738v10GaimReyk, the original scan (2684 × 2790 of it, 219 dots to the inch at this size), in grey, its paper lifted to white.
// Not to say: that Marmier was the father (she named him); that he knew, refused or abandoned; that it was love or force; "most famous picture".
const PH = 312 * 2790 / 2684;
export default [
  fol('Drawn from life, Iceland 1836'),
  pic('n06-malfridur', 10, 18, 312, PH),
  set(['The maid', 'called her baby', 'Xavier, after a', 'Frenchman', 'who had already', 'sailed home.'], 16, 23.5, 150, 140, 59, { leading: 1.06 }),
  text([
    'On 21 April 1837 a maid in Reykjavík had a son, and she called him Sveinn Xavier. Sveinn was for her own father. Xavier was for his. He was Xavier Marmier, she said, the writer of the French expedition, which had sailed home in September.',
    'There was a joke about it. That August Jónas Hallgrímsson, whom Iceland now reads as its great poet, wrote to a friend in Copenhagen, where Marmier was expected. Go and see him, he said. “Little Xavier Svend … sends him his fond greetings.” The baby was fifteen weeks old.',
    'The King of France had sent the expedition: scholars, and a painter. Málfríður Sveinsdóttir worked at the Club, the town’s inn and ballroom. She came from a poor farm at the edge of Reykjavík, and the town had once thought her its fairest woman.',
    'She was good with her hands, and with a price. She made a doll of a woman in full Icelandic dress and sold it to the expedition’s geologist for sixty francs. That was a quarter of what the French paid for their farewell ball.',
    'The painter, Auguste Mayer, drew her in the dress that the doll wore. In Paris the drawing was printed, with her name under it.',
    'Marmier’s letters from Iceland came out in 1837. They praise the country’s women, and name neither her nor a child. Whether he had heard by then, we do not know. What became of little Xavier we could not find out.',
    'We found not one word of her own. But we have her face. She is not looking at the painter.',
  ], 10, 18 + PH + 8.6, 312, 464.8 - 18 - PH - 8.6, 3, { size: 16.4, leading: 1.31, gutter: 7, hyphens: false }),
  note(['The maid herself, in Icelandic dress: Málfríður Sveinsdóttir. Lithograph by Bayot after Auguste Mayer, from the expedition’s atlas, Paris, between 1838 and 1852.'], 10, 18 + PH + 1.1, 312, 5, { size: 9.2 }),
];
