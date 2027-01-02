import { fol, flood, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: the Synaxarium, 11 Genbot, tr. Budge, The Book of the Saints of the Ethiopian Church, 1928, III, pp. 875-877 (the quotation is his, with his own date for the king, "(died A.D. 1344)", left out); Villoteau, Description de l'Egypte, Etat moderne I, 1809, pp. 741-742, 752-753; Mondon-Vidailhet 1922, pp. 3189-3191 (Semien). NASA iss016e010784. Notes: research_notes/F, 2.
// Not to say: a year; "inventor of notation"; "myth"; the chant in the past tense; seven falls (Cairo telling only).
export default [
  fol('Aksum, as the Church tells it'),
  flood(10, 18, 312, 279.2, INK),
  pic('e11-spear', 218, 18, 20, 268),
  pic('e11-chant', 18, 24, 296, 93.1),
  note(['Sing it: “Holy God, Holy Mighty, Holy Living One who does not die.” Ethiopian priests sang this in Cairo about 1800. A French musician wrote it down in our notes, and sang it back to them to check.'], 18, 117, 194, 13, { size: 11.6, color: CREAM }),
  set(['With a spear', 'in his foot,', 'the singer', 'finished his song'], 18, 131, 200, 90, 60, { color: CREAM, leading: 1.03 }),
  text([
    '“One day whilst Saint Yared was singing by the footstool of King Gabra Maskal, the king was so deeply absorbed in listening to his voice, that he drove his spear into the flat part of Yared’s foot with such force that much blood spurted out; but Saint Yared did not know of it until he had finished his song. And when the king saw this he was dismayed, and he drew his spear out of his foot, and said unto him, ‘Ask me whatever reward thou wishest for in return for this thy blood which hath been shed’; and Saint Yared said unto him, ‘Swear to me that thou wilt not refuse me.’ And when the king had sworn Saint Yared said unto him, ‘Send me away that I may become a monk.’ When the king heard this he was exceedingly sad, and his nobles likewise, but he was afraid to prevent him because of his oath.”',
  ], 18, 221.5, 196, 66, 2, { size: 13.6, leading: 1.3, color: CREAM, gutter: 8 }),
  set(['This music began', 'with a caterpillar'], 242, 118.5, 78, 17, 20, { color: CREAM, leading: 1.12 }),
  text([
    'Yared could not learn. His teacher beat him, and he ran away and sat under a tree. A caterpillar was climbing it. Half way up it fell off. It set out again, and fell again, many times. Yared went back to school, and learned the whole Bible in a day.',
    'In those days people only murmured their hymns. Three birds came from the Garden of Eden, talked to him like human beings, and took him up to heaven. There he learned how the priests of heaven sing. Back in Aksum he cried out Hallelujah, and the king, the queen and the bishop came running and listened all day.',
    'So his Church tells it. He got his wish, and nobody knows where his grave is. In Ethiopia and Eritrea they sing his songs still.',
  ], 242, 137, 74, 156, 1, { size: 13.6, leading: 1.3, color: CREAM }),
  pic('e11-semien', 10, 297, 312, 168),
  note('The Semien mountains from the Space Station, 2007. In one translation he went to live down there.', 18, 288, 210, 7, { size: 11.6, color: CREAM }),
];
