import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// Sölvi Helgason. The pass: Ný félagsrit 1849, p. 153 (transcription at is.wikisource.org), our English; it ends "F.Ch. Valsnöe (l.s)", the sheriff's name and the place of his seal. The bills: Lovsamling for Island, pp. 333-334. The life: National Library of Iceland. Notes: research_notes/new-look/C, story 1.
// Not to say: that he was mad; that the man among flowers is Sölvi; how many strokes.
const S = 20.4, LH = S * .3528 * 1.3, X = 18, W = 184; let y = 226;
const para = (t, o = {}, gap = .5) => { const h = lines(t, W, S) * LH, b = text([t], X, y, W, h + 1.5, 1, { size: S, leading: 1.3, indent: false, gap: 0, hyphens: false, ...o }); y += h + gap * S * .3528; return b; };
export default [
  fol('He needed a sheriff’s signature, and wrote it himself.'),
  set(['His passport says he can cartwheel', 'faster than a horse can run.'], 10, 19.5, 312, 66, 62.5, { leading: 1.2 }),
  flood(10, 90, 200, 372, CREAM),
  pic('n02-name', 18, 98, 184, 184 * 304 / 510),
  note('Sølve Helgason Sókrates Humboldt Islandus: his name for himself, in his own lettering, from the cover of one of his notebooks.', 18, 209, 184, 9, { size: 9 }),
  rule(18, 220.5, 184, { thickness: .5, color: RED }),
  para('The Sheriff of Norður-Múlasýsla makes known: that Mr Silversmith and Goldsmith, Painter and Haircutter, etc., Sölvi Helgason Guðmundsen, today requests of me a travel pass …'),
  para('He is greater than most craftsmen, and better endowed in soul and body … By swimming he has saved, all told, 18 people who had fallen into rivers, waters swift and still, and the sea.'),
  para('At cartwheels he has been tried against the ablest horses, both in the north and in the east, and has,', {}, 0),
  para('by the account of others than himself,', { color: RED, weight: 700 }, 0),
  para('come out far ahead.'),
  para('He excels others in … outstanding honesty and calm, kindness and humility, modesty and frankness. He is loved by every man, of whatever rank, as is right.'),
  para('This pass is good … to go as fast and as slowly about the country as he pleases.'),
  para('It is safe for any man to help him and lend to him, should he need it, even if he goes away from the one who lent him the money …'),
  para('Office of Norður-Múlasýsla, 1 August 1843.', {}, 0),
  set(['[red]F. Ch. Valsnöe[/]  (place of the seal)'], X, y - 1, W, 12, 27),
  note('Our translation. The dots stand for what we left out: the whole pass runs to seven hundred words.', 18, 455.5, 184, 5, { size: 9 }),
  text([
    'Sölvi Helgason was twenty-two, and he wanted to walk about Iceland. For that a man needed a pass from the sheriff. So he wrote one, and signed it with the sheriff’s name. Where the seal should be he put two letters, as a copying clerk does: here was the seal.',
    'He did not stop at the name. He gave himself four trades, eighteen rescues and a victory over horses. Hardly one word in the pass is needed.',
    'The law was not charmed. That winter he was carried through the north as a prisoner, from sheriff to sheriff, charged with forgery and vagrancy. Six bills for moving this one man went all the way to the King’s treasury in Copenhagen, which had to rule on who should check them, and who should pay.',
    'He was sentenced, and he walked on. He was sentenced again, for vagrancy and for theft. He was flogged. Once he got three years in a Copenhagen prison.',
    'And from farm to farm he made pictures: sheets covered with flowers and faces, and with writing so small that it runs to the very edge of the paper. He signed them with other men’s names added to his own. Socrates was one, and Humboldt, and Solon, the wise man of Greece.',
    'He died in 1895, at seventy-five. Now he is in the National Gallery, the National Library and the National Museum, and none of them asks to see his papers.',
  ], 218, 88.6, 104, 238, 1, { size: 15, leading: 1.33, indent: true, hyphens: false }),
  flood(218, 330.2, 104, 128.6, CREAM), pic('n02-man', 222, 334.1, 96, 96 * 720 / 572),
  note('He drew the man on our front page too. National Library of Iceland', 218, 460, 104, 5, { size: 9 }),
];
