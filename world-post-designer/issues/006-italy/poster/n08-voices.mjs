import { set, text, note, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
import { readFileSync } from 'node:fs';
// The sentences: Giovanni Papanti, I parlari italiani in Certaldo (Livorno 1875), each compared with the printed page (pp. 697, 496, 654, 519, 693, 690, 173-174, 680, 675, 150, 437). The king: Boccaccio, Decameron I, 9. The law: no. 482 of 15 December 1999, art. 2, read in the Gazzetta Ufficiale. Gressoney: S. W. King, 1858, pp. 271-272. Oc: Enciclopedia Dantesca, Oc (Treccani). Cividale: arlef.it, Literature (the back of a notary's deed of 1380). Na-nasu: Treccani, Comunita serbocroata. The gravestone of 1960: books.openedition.org/pupvd/34409. Spano: Dizionario Biografico degli Italiani 93. Carloforte: Treccani, Comunita tabarchina. Notes: research_notes/new-look/M, part 2.
// Not to say: that people talk like this today; that the king's words are the same at Piana (the canon changed them); "Italy's twelve languages"; that Celle speaks French.
export const V = [
  ['Gressoney, in German', 'als wenn er vom Schluaf erwachte', 'The old people said that the ice had closed off a green valley for ever. In the 1770s seven men climbed the glacier to find it, and looked down on meadows. It was only the next valley, in Switzerland. Three expeditions could not convince the village.'],
  ['Melezet, by Bardonecchia, in Occitan', 'coume so se revegliesse de dieurmi', 'Dante sorted languages by how people said yes. Some said sì, some said oïl, and some said oc: hence Occitan.'],
  ['Ortisei, in Ladin', 'šchęl sę dešędåssa\ndål suęn', 'In 1833 a priest wrote one grammar for all the Ladin valleys. It was printed in 1995.'],
  ['Cividale, in Friulian', 'come se al si foss\nsvejâd da un siùm', 'About 1380 somebody here turned over a legal deed and wrote a love song on the back: to “my sweet rosy pear”. It is one of the oldest poems in the language.'],
  ['San Pietro al Natisone, in Slovene', 'kokar de bi se biu\niz sna prebudiu', 'Five kilometres on, and nothing is the same but the King.'],
  ['Acquaviva, in Croatian', 'ako do san bi\nsa probudio', 'Their forefathers crossed the sea five hundred years ago. They had a simple name for their language: na-našu, “in ours”. Professor De Rubertis woke the King in it, and then added ten footnotes, mostly to argue with himself.'],
  ['Celle, in Franco-Provençal', 'cumm se fiss\nruveglià de lu suonne', 'The first were probably soldiers of a French king of Naples, about 1270. In 1875 the lawyer Perrini wrote that hardly “a light shade” of their language was left. It is still spoken here today.'],
  ['Calimera, in Greek', 'sia ti fzunnise a pu ston ipuno', 'Look at the last word. It is the sleep that you know from “hypnotist”. In 1960 Athens gave the town a carved stone, more than two thousand years old. It stands in the public gardens. On its little shelter they carved, in their own Greek: “You are no stranger here in Calimera.”'],
  ['Piana degli Albanesi, in Albanian', 'mé siit ’mbughiim,\nu-sgjua', 'They came here fleeing the Turks. The canon who woke the King for them left out the “as if”. His king has had “his eyes shut for a long time”, and wakes.'],
  ['Cagliari, in Sardinian', 's’iscidesit comenti\ndai su sonnu', 'Canon Giovanni Spano woke the King. In 1871 another king, Italy’s, had made him a senator. He did not say yes, and he did not say no. He did not answer.'],
  ['Alghero, in Catalan', 'com se sa despertessi de durmir', 'In the 1300s a king of Aragon turned the people out and filled their houses with Catalans. Barcelona is five hundred kilometres away over the sea. Its language is still here.'],
  ['Carloforte, in Tabarchino', '', 'They are Genoese who fished for coral off Tunisia for almost two hundred years, and settled on this island in 1738. Sixty years later raiders from Tunis carried off 850 of them. (Two are on page 3.) They still speak their own Genoese. But nobody sent Papanti a sentence from here. So how does their king wake up? You will have to go and ask.'],
];
export const T = { size: 14, leading: 1.28, color: INK, indent: false, hyphens: false };
// where the words stand on the spread, in mm: x, y, width, size of the sentence, lines of the sentence, size of the text
const AT = [[18, 171, 152, 32, 1, 14.8], [18, 225, 156, 32, 1, 14.8], [342, 58, 97, 34, 2, 15], [446, 58, 97, 34, 2, 15], [550, 58, 95, 34, 2, 15], [446, 133, 97, 31, 2, 15], [550, 133, 95, 31, 2, 15], [446, 219, 198, 46, 1, 15.6], [172, 389, 98, 25.5, 2, 14], [228, 281, 92, 25.5, 2, 14], [18, 277, 148, 32, 1, 14.8], [18, 340, 134, 27, 1, 17]];
const mine = (X, page) => (X < 332) === (page === 8);
export const voices = (page) => V.flatMap(([h, s, t], i) => {
  const [X, y, w, z, n, q] = AT[i]; if (!mine(X, page)) return []; const x = X < 332 ? X : X - 332, sh = n * z * .3528 * 1.08 + 1.5, H = (lines(t, w, q) + 1) * q * .3528 * T.leading + 1; console.log('label', i + 1, 'ends', (y + 6.6 + sh + H - q * .3528 * T.leading).toFixed(1));
  return [note([(i + 1) + '   ' + h], x, y, w, 6, { size: 11.5, color: INK, weight: 700 }), ...(s ? [set(s.split('\n'), x, y + 5.6, w + 2, sh + 1, z, { color: RED, leading: 1.08 })] : [set(['. . . . . . . . . . . . . . . . . . . . . . . . . . .'], x, y + 5.6, w, sh + 1, z, { color: RED })]), text([t], x, y + 6.6 + sh, w, H, 1, { ...T, size: q })];
});
const ST = JSON.parse(readFileSync(new URL('./n08-stops.json', import.meta.url)));
// number and name beside each crown: nx, ny from the town itself; al = l, r or c
export const nums = (page) => ST.flatMap((q) => { const X = 138 + (q.lon - 6.6) * 25.4 + q.nx, y = 59.5 + (47.1 - q.lat) * 34.2 + q.ny; if (!mine(X, page)) return []; const x = X < 332 ? X : X - 332, W = q.al === 'c' ? 28 : 44; return [note([q.n + '  ' + q.name], q.al === 'r' ? x - W : q.al === 'c' ? x - W / 2 : x, y - 2.3, W, 6.6, { size: 11.5, weight: 700, color: q.sea ? INK : CREAM, align: { l: 'left', r: 'right', c: 'center' }[q.al] })]; });
