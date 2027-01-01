import { fol, flood, set, text, note, pic, INK, CREAM } from '../../../scripts/poster-kit.mjs';
// Samanta Chandrasekhar of Khandapara, Orissa, about 1895. J. C. Ray, introduction to Siddhanta-Darpana, Calcutta 1899, pp. 16-25 (pp. 19, 20, 21 on the scan); W. E. P., Nature 59, 9 March 1899, pp. 436-437. Notes: research_notes/new-look/P, story 1.
// The moon: 80 x, half a degree: tan(20 degrees) twice = .7234 of the reading distance; 290 mm at 40 cm. The dot: .00904 x 400 = 3.6 mm. NASA's picture GSFC_20171208_Archive_e001861 is 2,400 px, cut to 2,260; the disc 2,251 px = 290 mm in a box of 291.2.
// Not to say: that the power was a hundred; the date of the evening as a fact; that the moon was full; that he foretold an eclipse; that he was right about everything (he held that the earth stands still).
const C = { color: CREAM };
export default [
  fol('Orissa, about 1895. Look up'),
  flood(10, 18, 312, 447, INK),
  set(['An astronomer measured the sky with', 'a stick for 45 years before he saw this.'], 18, 325, 296, 46, 49, { ...C, leading: 1.07 }),
  pic('n05-moon', 20.4, 21.4, 291.2, 291.2),
  pic('n05-dot', 18, 281, 3.6, 3.6),
  note(['Hold the page 40 centimetres', 'from your eyes. This dot is', 'the moon as he had always', 'known it.'], 18, 289, 60, 26, { ...C, size: 11, leading: 1.32 }),
  note(['And this is how large', 'it was in the telescope', '(here a full moon,', 'pictured by NASA).'], 254, 289, 60, 26, { ...C, size: 11, leading: 1.32, align: 'right' }),
  text([
    'One evening in Orissa a professor’s friends decided to test a visitor from the hills. Samanta Chandrasekhar was about sixty, and was said to know the sky. Mars and Venus were shining in the west. Could he measure how far apart they were, with anything he liked?',
    'He thought for a moment, made one of his T’s out of a stick and a short piece of wood, did the sines and cosines in his head, and was ready in a few minutes.',
    'He had begun at fifteen, when he saw that the planets did not stand where the old books put them. Nobody near him made instruments, so he made his own. The one he always used was a thin stick with a crosspiece, like a T. He fell ill, and into debt, and the raja, his cousin’s son, was ashamed of him. But the great temple at Puri kept its calendar by him, and in London the journal Nature would soon place him above Tycho Brahe, the great Danish astronomer.',
    'That evening he saw a telescope for the first time. He looked at the moon, and went on looking. How strong was it? he asked. Find out for yourself, if you can, said the professor, Joges Chandra Ray, who did not expect an answer. About a hundred times, said the visitor. He had compared this moon with the moon he knew. The telescope was set to eighty.',
    'Then he himself turned it to Jupiter, and followed the planet until he had seen its belts and its moons “to his heart’s content”. “It was at this moment,” Ray wrote, “that he gave vent to his bitter regret that he had not had the advantage of such instruments in his younger days.”',
  ], 18, 371, 296, 92, 3, { size: 13.6, leading: 1.36, indent: true, color: CREAM, gutter: 7 }),
];
