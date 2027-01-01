import { fol, flood, set, text, note, pic, RED, INK, CREAM } from '../../../scripts/poster-kit.mjs';
// Santiago de Cardenas, Lima 1761. His own words as printed by R. Palma, Tradiciones peruanas, Barcelona 1894, pp. 117-122 (pp. 118-120 checked on the scans); Cosme Bueno, Disertacion, in Odriozola, Documentos literarios III, 1872, pp. 260-280 (pp. 273, 277-280); Resolucion Viceministerial 000145-2023; El Comercio 2018 and 2019 (the 66 condors, playing dead, the Stucchis' book). Notes: research_notes/new-look/E, story 1. The picture: his own drawing of himself, traced line by line (art/n05_wings.py).
// The sum is ours: weight x 5, so surface x 5, so length x sqrt 5: 4 varas x 2.236 = 8.9 varas = 7.5 m.
// Not to say: that he flew, jumped or built the wings; that stones were thrown; that the Inquisition persecuted him; that he died in 1766; "first aviator".
const P = [
  'On 22 November 1761 word went round Lima that at four in the afternoon Santiago de Cárdenas would fly from the hill of San Cristóbal to the main square. “Not a noble or a commoner was left,” he wrote, “who did not go up to the hill or fill the balconies, the roofs and the church towers.”',
  'He had promised it to nobody.',
  'Cárdenas made hats and gloves. As a boy he had worked on ships, where he watched the frigatebirds hang on the wind. Later, for years, he climbed the hills around Lima to study the condor. He lay on his back with meat around him and played dead, so that the great birds would come down to look at him, and he could look at them. He dissected sixty-six. What he learned was that a big bird does not flap its way across the sky. It holds still. All that matters is how much wing it has for its weight.',
  'So he asked the viceroy to help him build wings for a man. The viceroy sent the letter to a professor. And somebody, out of idleness or malice, told the town that it was today.',
  'At four o’clock nobody flew. When the crowd found out, it surrounded him outside the cathedral. “Fly,” they said, “or we kill you with stones.” The viceroy had to send soldiers to walk him to the palace.',
  'The professor, Cosme Bueno, did his sum. A condor’s wings are more than three metres across. A man weighs as much as five condors. So a man needs five times the wing, almost seventeen metres. Impossible. And whoever did find out how to fly, he wrote, ought to be thrown out of this world before he could teach it, because thieves would use it.',
  'But a wing carries by its surface, not by its length. On the professor’s own figures seven and a half metres would do. The hatter had been trying to tell them that.',
  'He asked again. In one day he would fly from Lima to Portobelo, he wrote, in another to Havana, and on the third he would be in Madrid, with the post. The answer came on 6 February 1763: refused.',
  'They put him into a rude song, and made a puppet of him. In 1943 the National Library of Peru burned. The book he had written came out of the fire. In it a condor is the teacher, and he is the pupil.',
];
const T = { size: 14.2, leading: 1.32, indent: true, color: CREAM }, LN = 14.2 * .3528 * 1.32, CUT = P.findIndex((p) => p.startsWith('The professor, Cosme'));
export default [
  fol('Lima, 1761. Four in the afternoon'),
  flood(10, 18, 312, 447, RED),
  set(['All Lima climbed onto the roofs to see', 'him fly. He had never promised he would.'], 18, 25, 296, 46, 50, { color: CREAM, leading: 1.08, align: 'center' }),
  text(P.slice(0, CUT), 18, 76, 92, 32 * LN + 2, 1, T), text(P.slice(CUT), 18, 76 + 33 * LN, 92, 462 - 76 - 33 * LN, 1, T),      // one empty line before the professor: the first part is 32 lines long
  pic('n05-wings', 114, 76, 202, 307),
  set(['“By my wit I could have flown over the heights,', 'if envious poverty did not hold me down.”'], 118, 394, 196, 32, 27, { color: CREAM, leading: 1.14 }),
  note('He copied that, in Latin, from a famous book of emblems, and set it under this picture of himself. One hand lifts a pair of wings. The other holds a stone.', 118, 424, 192, 30, { size: 15, color: CREAM, leading: 1.34 }),
  pic('n-bead', 186.0, 305.0, 4, 4),      // one of the ten lost beads (page 15)
];
