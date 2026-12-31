import { fol, flood, head, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/C, story 2, and F. P. Paris 22 and 23 (UPZ I 19 and 18), Greek in Brunet de Presle, 1865, pp. 265-268, our translation; P. Lond. 18, 22, 35 in Kenyon, Greek Papyri in the British Museum I (1893), pp. 1-5, 20-26; P. Paris 26 in Milligan, Selections (1912), pp. 12-18, his words for "wasting away ..." and "by nature ...".
// That twins stood for Isis and Nephthys at the bull's funeral: oudegeschiedenis.be, 23 January 2019. 2,745 is ours: 91 1/2 artabas (Kenyon p. 23), 8 artabas to 8 loaves a day for a month (p. 20).
// Only the daughters' side: "they wrote". Kenyon thinks Nephoris was their stepmother; the draft says "our mother". The end of the bread is not known: Kenyon "we do not know", Milligan "most, if not all".
const T = { size: 15.2, leading: 1.3, gap: 5, color: CREAM, weight: 500 };
export default [
  fol('This page is twins too.'),
  flood(10, 18, 312, 447, INK),
  pic('n07-isis', 16, 24, 148, 189.6),
  pic('n07-nephthys', 168, 24, 148, 189.6),
  set('2,745', 126, 96, 80, 27, 64, { align: 'center', color: CREAM }),
  note(['loaves of bread', 'the temple owed them:', 'nearly a year’s pay,', 'by our count'], 126, 122, 80, 28, { size: 14, leading: 1.24, align: 'center', color: CREAM }),
  note(['Isis and Nephthys,', 'whom the twins played'], 136, 158, 60, 14, { size: 11, leading: 1.3, align: 'center', color: CREAM }),
  head(['They were hired to mourn', 'a bull, while their own', '=father lay unburied.'], 18, 217, 296, 100, { color: CREAM, align: 'center', leading: 1.02 }),
  text(['Their father came out of his front door and saw his wife’s lover sitting beside it, with a sword. He ran to the Nile and jumped in.',
    'It was about 165 BC, in Memphis, near today’s Cairo. The wife, Nephoris, “did not have the face of a woman who has done wrong”, the twins wrote afterwards. They called her their mother; one scholar thinks she was their stepmother. Theirs is the only side we have.',
    'Their father swam under water to an island, and a passing boat picked him up. He never dared to go home. In another town, because his girls were not with him, they wrote, he died of despair. His brothers brought the body back to the cemetery. Nephoris did not bury it. She kept the house, rented it out, and put the twins, Thaues and Taous, out of the door.',
    'Hungry, they walked up to the temple of the god Serapis, to an old friend of their father’s who lived shut up inside. Then the holy bull died.',
    'When Egypt’s sacred Apis bull died, it was mourned like a king, and the mourning called for twins, to weep as the goddesses Isis and Nephthys had wept for a god. The girls got the work, and stayed. The pay was oil, and eight loaves a day.',
    'Friends of Nephoris talked them into taking her son as a servant. He robbed them, collected their oil and went home to his mother. Then the temple stopped the oil and the bread.',
    'The king and queen came to Memphis, and the twins handed in a petition, and another. The king said yes. His order went from the governor to his deputy, to the head clerk, to the overseer, to a clerk. They petitioned again, “wasting away as we are through starvation”. The official who had promised to help was, they wrote, “by nature the most unfeeling of all mankind”.',
    'In the end the oil came. About the bread the scholars do not agree. And their father? “Even now,” says the draft of their petition, “he is unburied.”'], 20, 320, 292, 126.5, 4, { ...T, gutter: 6 }),
];
