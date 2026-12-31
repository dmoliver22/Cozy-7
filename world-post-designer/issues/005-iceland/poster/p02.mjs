import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
// Sölvi Helgason. The pass: Ný félagsrit 1849, p. 153 (transcription at is.wikisource.org), our English. The bills: Lovsamling for Island, pp. 333-334. The life: National Library of Iceland. Notes: research_notes/new-look/C, story 1.
export default [
  fol('He needed a sheriff’s signature, and wrote it himself.'),
  set(['He outran horses by turning', 'cartwheels. It says so here.'], 10, 19, 312, 66, 78, { leading: 1.03 }),
  flood(10, 90, 200, 365, CREAM),
  pic('n02-name', 18, 98, 184, 184 * 304 / 510),
  note('Sølve Helgason Sókrates Humboldt Islandus: his own name for himself, in his own lettering, from the cover of one of his notebooks. Socrates and Humboldt he borrowed.', 18, 209, 184, 9, { size: 9 }),
  rule(18, 220.5, 184, { thickness: .5, color: RED }),
  text([
    'The Sheriff of Norður-Múlasýsla makes known: that Mr Silversmith and Goldsmith, Painter and Haircutter, etc., Sölvi Helgason Guðmundsen, today requests of me a travel pass …',
    'He is greater than most craftsmen, and better endowed in soul and body … By swimming he has saved, all told, 18 people who had fallen into rivers, waters swift and still, and the sea.',
    'At cartwheels he has been tried against the ablest horses, both in the north and in the east, and has, by the account of others than himself, come out far ahead.',
    'He excels others in … outstanding honesty and calm, kindness and humility, modesty and frankness … He is loved by every man, of whatever rank, as is right.',
    'This pass is good … even if no official writes on it … to go as fast and as slowly about the country as he pleases …',
    'It is safe for any man to help him and lend to him, should he need it, even if he goes away from the one who lent him the money …',
    'Office of Norður-Múlasýsla, 1 August 1843.',
  ], 18, 226, 184, 222, 1, { size: 21, leading: 1.3, indent: false, gap: .4, hyphens: false }),
  text([
    'Sölvi Helgason was twenty-two, and he wanted to walk about Iceland. For that a man needed a pass from the sheriff. So he wrote one, and signed it with the sheriff’s name.',
    'He did not stop at the name. He gave himself four trades, eighteen rescues and a victory over horses. The pass runs to seven hundred words, and hardly one of them is needed.',
    'The law was not charmed. That winter he was carried through the north as a prisoner, from sheriff to sheriff, charged with forgery and vagrancy. Six bills for moving this one man went all the way to the King’s treasury in Copenhagen, which had to rule on who should check them, and who should pay.',
    'He was sentenced, and he walked on. He was sentenced again, for vagrancy and for theft. He was flogged. Once it was three years’ prison in Copenhagen.',
    'And from farm to farm, he made pictures. He covered sheets with flowers, faces and writing so small that it runs to the very edge of the paper. He cut the white leaves on our front page. He signed himself Sólon Islandus, after a wise man of Greece.',
    'His own name became an insult. When a newspaper compared a politician with Sölvi, many were indignant. In 1860 it was still remembered.',
    'He died in 1895, at seventy-five.',
    'In 2019 eighteen pictures of his that nobody had known came home from Denmark, as a gift. In 2026 the National Museum in Reykjavík gave him an exhibition.',
    'The man who was passed from sheriff to sheriff now has his place in the National Gallery, the National Library and the National Museum. None of them asks to see his papers.',
  ], 218, 88.6, 104, 264, 1, { size: 13.9, leading: 1.32, indent: true, hyphens: false }),
  pic('n02-man', 218, 355.3, 79.2, 79.2 * 720 / 572),
  note('A man among flowers, by Sölvi. The library that keeps the picture does not say who he is. National Library of Iceland', 300, 411, 22, 45, { size: 8.8 }),
];
