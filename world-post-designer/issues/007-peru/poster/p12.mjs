import { fol, flood, set, text, note, pic, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Francisca Zubiaga de Gamarra, la Mariscala, 1834. F2 = Flora Tristan, Peregrinations d'une paria II, 1838, pp. 425-449 (pp. 428, 436, 448 checked on the scans), 462; M = Clorinda Matto de Turner, "Francisca Zubiaga de Gamarra", Peru: tradiciones cuzquenas; N = Nemesio Vargas VII, 1916, pp. 39-41; K = Markham 1892, pp. 294-295 (La Fuente on the roof, 1831); V = Valdelomar 1915. Notes: research_notes/new-look/D, stories 2 and 3.
// Not to say: first woman president; the priest's clothes as plain fact; what killed her; that La Fuente forgave her; a likeness of her.
const P = [
  'Her name was Francisca Zubiaga. Her husband, General Agustín Gamarra, had been president of Peru, and everybody knew who gave the orders. One night in 1831, while he was away, soldiers of her party had come for the vice-president, General La Fuente. His wife kept the officer talking, and La Fuente got away over the roof.',
  'Three years later it was her turn. There was civil war, and she was in Arequipa, without her husband, in a city that had paid too much for his army. On Sunday 18 May 1834 the crowd turned on the house where she was staying.',
  'She jumped, says her first biographer, from the flat roof into the yard next door. In that house she found a priest’s hat and cloak. She put them on, and although the people there begged her not to, she walked out of the front door, into the street, and across it. Then she sat down in the house opposite and watched them look for her, “with the greatest coolness”.',
  'That is how Peru tells it. It was written down some forty years afterwards, by Clorinda Matto de Turner, whom you will meet on page 14. A French traveller, Flora Tristan, had it much sooner from letters, and she has no priest: only a woman hiding in the house next door. All agree that the crowd did not find her, and that some days later she was gone.',
  'Flora met her. It was in the harbour of Callao, on an English ship, and the terrible doña Pancha was sitting on deck, smoking a cigar. She was a prisoner now, thrown out of the country by the very men whom she had commanded for three years. “It is because I could not bend my untameable pride to brute force,” she said, “that you see me a prisoner here.” Then she threw the cigar into the sea and clenched her teeth.',
  'The next day, on the ship for Chile, Flora began to cry. “You are young,” the prisoner told her. “There is still life in you. Weep for me, who have no more tears; for me, who am nothing now; for me, who am dead.”',
  'They put her ashore in Chile, at Valparaíso, where hardly anyone came to call. When she fell very ill, somebody had a doctor fetched from a warship. She asked him to tell her the truth. A very few days, he said, and she thanked him. The man who had sent the doctor was General La Fuente.',
  'She asked not to be disturbed until the next afternoon. Then she put on a white dress, combed her hair and scented the room. It was May 1835. She was about thirty-one.',
  'And Flora? She sailed for Europe in July 1834 on that same English ship, in the prisoner’s cabin. She wrote a book about it, and became one of the great fighters for the rights of women. On its last page the visitors have gone, and she is alone “between two immensities, the water and the sky”.',
];
export default [
  fol('Arequipa, 1834. A Sunday in May'),
  flood(10, 18, 312, 447, RED),
  set(['The mob was hunting for a woman.', 'Nobody looked twice at the priest.'], 18, 24, 296, 46, 52, { color: CREAM, leading: 1.1, align: 'center' }),
  pic('n12-hat', 10, 74, 312, 391),
  text(P, 46, 213, 240, 248, 3, { size: 15.4, leading: 1.35, indent: true, color: CREAM, gutter: 7 }),
  pic('n-bead', 163.9, 203.0, 4, 4),      // one of the ten lost beads (page 15)
];
