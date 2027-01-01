import { fol, set, text, note, pic, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Petrarch, Epistolae de rebus familiaribus V, 4, ed. Fracassetti, vol. 1, Florence 1859, pp. 259-265 (checked on the scan; our English, shortened). Foresti, De plurimis claris selectisque mulieribus, Ferrara 1497, ch. 151, leaf 139. Notes: research_notes/new-look/D, story 2.
// Not to say: a weight, a distance, a number; virago; that the king came to see her; how she died; that she stood alone against an army.
const P = [
  'Above everything that this day has shown me stands the strength, of mind and of body, of a woman of Pozzuoli. They call her Maria. Her mind is not on cloth but on spears, not on needles and mirrors but on bows and arrows. She carries on an inherited war with her neighbours, in which many have already died on both sides.',
  'I had seen her once unarmed. Today, when she came up to greet me, armed and with armed men about her, I returned her greeting as one does to a man one does not know; until she laughed, and I looked more closely, and at last, with difficulty, recognised her under the helmet.',
  'Many things are told of her that are like fables. I shall report what I saw.',
  'Strong men had come together from different parts of the world, hardened by the use of arms. Chance had set them down there. They had heard the woman’s fame, and wished to try their strength. So we climbed to the stronghold of Pozzuoli. She was alone, walking up and down before the church door, thinking about I do not know what. Our coming did not move her at all.',
  'We begged her to give us some proof of her strength. For a long time she excused herself: her arm was not well. At last she ordered a heavy stone and an iron beam to be brought, flung the beam into their midst, and told them to lift it and try. There was a long contest, as between equals, while she looked on and in silence weighed the strength of each.',
  'Last of all, with an easy throw, she proved herself so far above them that great amazement seized the others, and me shame as well.',
  'And so we went away, hardly trusting our eyes, and thinking there must be some trick in it.',
];
const N = 'Francesco Petrarca to Cardinal Giovanni Colonna, 23 November 1343; shortened. He had been crowned as a poet in Rome two years before. In 1497 Maria was given a chapter of her own in a printed book of famous women. Even that book did not know how she had died. It tells it in two ways.';
export default [
  fol('Pozzuoli, near Naples, 1343. A woman called Maria.'),
  pic('n07-stone', 10, 18, 312, 447),
  set(['The soldiers wanted to see', 'how strong she was.', 'She let them try first.'], 18, 198, 296, 77, 66, { color: CREAM, leading: 1.07 }),
  set(['The poet Petrarch climbed the hill with them. This is what he wrote.'], 18, 275, 296, 9, 20, { color: CREAM }),
  text(P, 18, 288, 296, 98, 4, { size: 13.5, leading: 1.3, indent: true, color: CREAM, gutter: 6 }),
  note(N, 18, 25, 64, 66, { size: 10.5, color: CREAM }),
];
