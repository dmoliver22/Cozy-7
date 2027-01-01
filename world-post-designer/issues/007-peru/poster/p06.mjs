import { fol, head, set, text, note, pic, rule, flood, RED, INK } from '../../../scripts/poster-kit.mjs';
// THE LONG STORY, left half. Juan Bautista Tupac Amaru and Fray Marcos Duran Martel. M = his memoir, El dilatado cautiverio, Buenos Aires 1824 or 1825, 38 pp. (archive.org, el-dilatado-cautiverio-tupac-amaru-el-otro-en-bajas); V4 = Nueva Coleccion Documental de la Independencia del Peru, Tupac Amaru II, vol. 4, 2017 (the judge p. 660; the mother's certificate; the captain's list pp. 764-765; the survivors pp. 846-849; the letter to Bolivar pp. 942-943); T = the same, vol. 7, pp. 1027-1053 (the trial); H = La rebelion de Huanuco, vols. 1 and 5 (the friar). Notes: research_notes/new-look/C, story 1.
// Not to say: "last of the Incas"; rebel leader, or simply innocent; that he wrote alone (in 1781 he could not sign); that Bolivar did not answer (we found no answer); that the landing picture shows them; more than "like brothers".
const P = [
  'In the town of Ceuta, on the African side of the Strait of Gibraltar, an old man lived alone and grew his own vegetables. He had rented the garden so that he would not have to meet anybody. Spain had sent him there, a prisoner, in 1788. On 1 June 1813, twenty-five years to the day after he had landed, a stranger came to him: a friar, a prisoner too, and a Peruvian like himself.',
  'The old man was Juan Bautista Túpac Amaru. He was about sixty-six, and his crime was his brother.',
  'In 1780 that brother, José Gabriel, had raised the Andes against the king of Spain. Juan Bautista went with him. He carried his brother’s bed, and witnesses swore that he never gave an order. An old neighbour remembered him as a baby, being carried about on José Gabriel’s back. In May 1781 José Gabriel was put to death in the square of Cusco, with his wife and their eldest son. In July Juan Bautista was given two hundred lashes, in the streets, and ten years.',
  'He was let go, and taken again. In 1783 the judge in Cusco wanted the whole family out of Peru, and he told the viceroy why. “In truth,” he wrote, “they have no other crime than to bear the ill-omened name of Túpamaro, or to be connected with it.”',
  'Seventy-eight prisoners set out in chains for the coast. Some were small children. His mother, Ventura Monxarras, begged for water for three days and died on the road. At Callao the family was put on two warships. His wife, Susana Aguirre, was on his, in chains like him, and he could not get to her. She died a week after they had sailed. Of the twenty-nine prisoners on that ship, eighteen never saw Spain.',
  'When the rudder broke, a French prisoner said that he could mend it if they took off the chains. They took off the chains. He mended it. They put the chains back on.',
  'At Cádiz Juan Bautista was led to a castle with a chain on him that weighed more than eleven kilos, and he was there three years. Then came Ceuta, where he first lived in a house, until he spat on the wrong part of the floor. The landlady gave him such a scolding that he asked to live alone. So he had the garden. “To that kind of death,” he says, “I owe my survival.”',
  'The friar’s name was Marcos Durán Martel. He had once been a carpenter. In 1812 he had led a rising in the town of Huánuco, and they had pulled him out of a cave. He had been given ten years abroad, and was forbidden ever to see Peru again.',
  'The old man offered him his house. “We held everything in common,” he says, “like brothers.” The friar took over the digging. And Juan Bautista had, he says, “new and sweet sensations that I had not had for forty years”.',
];
export default [
  fol('Ceuta, 1813. A friendship'),
  set(['He carried his brother’s bed to war,', 'and lost forty years for it.'], 10, 18, 312, 48, 57, { leading: 1.06 }),
  text(P, 10, 67, 312, 207, 3, { size: 16.2, leading: 1.36, indent: true, gutter: 7.5 }),
  pic('n06-strokes', 10, 288.5, 312, 170),
  note('1781', 10, 284.2, 24, 7, { size: 13, weight: 700, align: 'center' }), note('1813', 10 + 4.5 * 312 / 14 - 12, 455, 24, 7, { size: 13, weight: 700, align: 'center' }), note('1822', 322 - 312 / 28 - 11, 455, 22, 7, { size: 13, weight: 700, align: 'center' }),
note('One stroke for every year from 1781 to 1822. In 1813 a friend arrives.', 10, 273, 312, 10, { size: 15, weight: 700 }),
  pic('n-bead', 197.4, 364.5, 4, 4),      // one of the ten lost beads (page 15)
];
