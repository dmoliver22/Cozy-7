import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Málfríður Sveinsdóttir. The doll and the ball: Méquet, Journal du voyage (1852), pp. 166-167; Robert, Histoire du voyage II (1850), pp. 300-301. Arnarhóll, "fairest": Bishop Jón Helgason 1916, p. 14. The boy: notes to Rit eftir Jónas Hallgrímsson II, p. 344; the letter of 8 August 1837, p. 18. The dress: atlas I, table of plates. Marmier, Lettres sur l'Islande (1837). Notes: research_notes/new-look/G, story 1.
// Not to say: that Marmier was the father (she named him); that he knew, refused or abandoned; that it was love or force; "most famous picture".
const PW = 192, PH = PW * 1219 / 895;
export default [
  fol('Drawn from life, Reykjavík 1836'),
  pic('n06-malfridur', 10, 18, PW, PH),
  set(['The French', 'sailed home', 'with her', 'portrait. In', 'spring she', 'had a son.'], 210, 17, 112, 150, 61, { leading: 1.06 }),
  rule(210, 192, 112, { thickness: .8 }),
  note(['Reykjavík, 30 August 1836'], 210, 195, 112, 5, { size: 10.4 }),
  set(['A whole ball,', '240 francs'], 210, 203, 112, 26, 32, { leading: 1.04 }), flood(210, 228.5, 112, 9, INK),
  set(['One doll,', '60 francs'], 210, 244, 112, 26, 32, { leading: 1.04 }), flood(210, 269.5, 28, 9, RED),
  note(['Málfríður Sveinsdóttir in the dress for great occasions. Lithograph by Bayot after Auguste Mayer, from the atlas of the French expedition, Paris, between 1838 and 1852.'], 10, 18 + PH + 1.5, PW, 9, { size: 9.4 }),
  text([
    'A French naval officer has come to the Club, the town’s inn and ballroom, to pay for the ball. In his journal he puts down the sum, and then a smaller one. There is a maid here named Fríða, he writes, “who is very pretty”. She has made a doll of a woman in full Icelandic dress, and has sold it to the expedition’s doctor for sixty francs. That is a quarter of the price of the ball.',
    'Fríða was Málfríður Sveinsdóttir. She came from a poor farm at the edge of Reykjavík, and about 1830 the town had thought her its fairest woman. The King of France had sent scholars to Iceland that summer, and a painter, Auguste Mayer. He drew her in the dress that the doll wore: gold and silver braid, a silver collar, a silver belt, shoes of calfskin. In Paris the drawing was printed on a sheet half a metre high, with her name under it. A copy went to the library in Reykjavík. If she still lived there, she could have gone to look at herself.',
    'On 21 April 1837 she had a son. She called him Sveinn Xavier, and said that the father was Xavier Marmier, the expedition’s writer. While most of the others rode on round the country, he had come back to town in July, for the libraries.',
    'By then he was long gone. That year he brought out his letters from Iceland. He praised its women, and named neither her nor a child. No answer from him has been found.',
    'There was a joke about it. In August Jónas Hallgrímsson, whom Iceland now reads as its great poet, wrote to a friend in Copenhagen, where Marmier was expected. Go and see him, he said. “Little Xavier Svend, etc., sends him his fond greetings.” The baby was fifteen weeks old.',
    'We found not one word of her own. We know what she could make, and what she could get for it. And we have her face. She is not looking at the painter.',
  ], 10, 18 + PH + 13, 312, 462 - 31 - PH, 3, { size: 17.7, leading: 1.32, gutter: 7 }),
];
