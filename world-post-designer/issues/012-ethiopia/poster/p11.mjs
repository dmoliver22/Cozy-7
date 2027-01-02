import { fol, flood, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: the Synaxarium, 11 Genbot, tr. Budge, The Book of the Saints of the Ethiopian Church, 1928, III, pp. 875-877 (the quotation is his, with his own date for the king, "(died A.D. 1344)", left out); Villoteau, Description de l'Egypte, Etat moderne I, 1809, pp. 741-742, 752-753; Semien: Budge, History of Ethiopia 1928, p. 266 ("an anchorite in the desert of Samen, where he died"), and Mondon-Vidailhet 1922, pp. 3189-3191. NASA iss016e010784. Notes: research_notes/F, 2.
// Not to say: a year; "inventor of notation"; "myth"; the chant in the past tense; seven falls (Cairo telling only). The quotation is this issue's one uninterrupted voice (house rule 28).
export default [
  fol('Aksum, as the Church tells it'),
  flood(10, 18, 312, 447, INK),
  pic('e11-semien', 10, 356, 312, 109),
  pic('e11-spear', 166, 18, 130, 332),
  pic('e11-chant', 18, 23, 296, 93.1),
  note(['Sing it: “Holy God, Holy Mighty, Holy Living One who does not die.” Ethiopian priests sang this in Cairo about 1800. A French musician wrote it down in our notes, and sang it back to them to check.'], 18, 120, 196, 13, { size: 11.6, color: CREAM }),
  set(['With a spear', 'in his foot,', 'the singer', 'finished his song'], 18, 132, 204, 90, 61, { color: CREAM, leading: 1.03 }),
  text([
    '“One day whilst Saint Yared was singing by the footstool of King Gabra Maskal, the king was so deeply absorbed in listening to his voice, that he drove his spear into the flat part of Yared’s foot with such force that much blood spurted out; but Saint Yared did not know of it until he had finished his song. And when the king saw this he was dismayed, and he drew his spear out of his foot, and said unto him, ‘Ask me whatever reward thou wishest for in return for this thy blood which hath been shed’; and Saint Yared said unto him, ‘Swear to me that thou wilt not refuse me.’ And when the king had sworn Saint Yared said unto him, ‘Send me away that I may become a monk.’ When the king heard this he was exceedingly sad, and his nobles likewise, but he was afraid to prevent him because of his oath.”',
  ], 18, 227.5, 200, 68, 2, { size: 13.8, leading: 1.3, color: CREAM, gutter: 8 }),
  note('From the Book of the Saints, in the English of 1928', 18, 293, 150, 7, { size: 11.6, weight: 700, color: CREAM }),
  set(['This music', 'began with', 'a caterpillar'], 242, 122, 76, 40, 32, { color: CREAM, leading: 1.08 }),
  text([
    'Yared could not learn. His teacher beat him, and he ran away and sat under a tree. A caterpillar was climbing it. Halfway up it fell off. It set out again, and fell again, many times. Yared went back to school, and in one day he learned the whole Bible.',
    'In those days people only murmured their hymns. Three birds came from the Garden of Eden, talked to him like human beings, and took him up to heaven. There he learned how the priests of heaven sing. Back in Aksum he cried out Hallelujah, and the king, the queen and the bishop came running and listened all day.',
  ], 242, 161, 76, 136, 1, { size: 13.8, leading: 1.3, color: CREAM, hyphens: false }),
  text(['He got his wish, and went away to live alone. One telling says that he came up here, to the Semien mountains. Nobody knows where his grave is. In Ethiopia and Eritrea they still sing his songs.'], 18, 306, 146, 40, 1, { size: 18, leading: 1.34, color: CREAM, hyphens: false }),
  note('The Semien mountains, seen from the Space Station in 2007', 18, 346, 150, 7, { size: 11, color: CREAM }),
];
