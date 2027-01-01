import { set, text, note, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
import { readFileSync } from 'node:fs';
// The sentences: Giovanni Papanti, I parlari italiani in Certaldo (Livorno 1875), each compared with the printed page (pp. 697, 496, 654, 519, 693, 690, 173-174, 680, 675, 150, 437). The king: Boccaccio, Decameron I, 9. The law: no. 482 of 15 December 1999, art. 2, read in the Gazzetta Ufficiale. Gressoney: S. W. King, 1858, pp. 271-272. Spano: Dizionario Biografico degli Italiani 93. Carloforte: Treccani, Comunita tabarchina. Notes: research_notes/new-look/M, part 2.
// Not to say: that people talk like this today; that the king's words are the same at Piana (the canon changed them); "Italy's twelve languages"; that Celle speaks French.
export const V = [
  ['Gressoney, in German', 'als wenn er vom Schluaf erwachte', 'The old people said that the ice had closed off a green valley for ever. In the 1770s seven men climbed the glacier to find it, and looked down on meadows. It was only the next valley, in Switzerland. Three expeditions could not convince them.'],
  ['Melezet, by Bardonecchia, in Occitan', 'coume so se\nrevegliesse de dieurmi', 'Giuseppe Médail, born in Bardonecchia, knew the mountain well. He sent his king a plan: a train could go straight through it. He died in 1844. In 1871 the trains came out of the rock, beside his own village.'],
  ['Ortisei, in Ladin', 'šchęl sę dešędåssa\ndål suęn', 'Every valley here speaks Ladin in its own way. So the priest Micurà de Rü wrote a grammar for all of them together. That was in 1833. It was printed in 1995.'],
  ['Cividale, in Friulian', 'come se al si foss\nsvejâd da un siùm', 'About 1380 somebody here turned over a legal deed and wrote a love song on the back: to “my sweet rosy pear”. It is one of the oldest poems in the language.'],
  ['San Pietro, in Slovene', 'kokar de bi se biu\niz sna prebudiu', 'Five kilometres on, and nothing is the same but the King. This is a Slavic language. The priest, Pietro Podrecca, added a table to show Italians how to pronounce it.'],
  ['Acquaviva, in Croatian', 'ako do san bi\nsa probudio', 'Their forefathers crossed the sea five hundred years ago. They call their language na-našu, “in our way”. Professor De Rubertis woke the King in it, and then added ten footnotes, mostly to argue with himself.'],
  ['Celle, in Franco-Provençal', 'cumm se fiss\nruveglià de lu suonne', 'The first were probably soldiers of a French king of Naples, about 1270. In 1875 the lawyer Perrini wrote that hardly “a light shade” of their language was left. It is still spoken here today.'],
  ['Calimera, in Greek', 'sia ti fzunnise a pu ston ipuno', 'Look at the last word. It is the sleep that you know from “hypnotist”. The name of the town sounds like the Greek for good morning. The song that everybody knows here says the opposite: Kalinifta, good night.'],
  ['Piana degli Albanesi, in Albanian', 'mé siit ’mbughiim,\nu-sgjua', 'They came here fleeing the Turks. The canon who woke the King for them left out the “as if”. His king has had “his eyes shut for a long time”, and wakes.'],
  ['Cagliari, in Sardinian', 's’iscidesit comenti\ndai su sonnu', 'Canon Giovanni Spano woke the King. In 1871 another king, Italy’s, had made him a senator. He did not say yes, and he did not say no. He did not answer.'],
  ['Alghero, in Catalan', 'com se sa despertessi de durmir', 'In the 1300s a king of Aragon turned the people out and filled their houses with Catalans. Barcelona is five hundred kilometres away over the sea. Its language is still here.'],
  ['Carloforte, in Tabarchino', '', 'The people are Genoese who fished for coral off Tunisia for almost two hundred years, and came to this island in 1738. They still speak their own Genoese. But nobody sent Papanti a sentence from Carloforte. In 1999 Italy passed a law to protect twelve languages of its minorities, and this one was not on the list. So how does their king wake up? You will have to go and ask.'],
];
export const T = { size: 14, leading: 1.28, color: INK, indent: false, hyphens: false };
const LH = T.size * .3528 * T.leading;
// where the words stand on the spread, in mm: x, y, width, size of the sentence, lines of the sentence
const AT = [[18, 54, 146, 27, 1], [18, 106, 110, 24, 2], [342, 110, 92, 24, 2], [446, 110, 92, 24, 2], [550, 110, 94, 24, 2], [446, 176, 92, 24, 2], [550, 176, 94, 24, 2], [446, 247, 198, 31, 1], [172, 386, 98, 24, 2], [228, 281, 92, 24, 2], [18, 249, 140, 27, 1], [18, 312, 138, 27, 1]];
const mine = (X, page) => (X < 332) === (page === 8);
export const voices = (page) => V.flatMap(([h, s, t], i) => {
  const [X, y, w, z, n] = AT[i]; if (!mine(X, page)) return []; const x = X < 332 ? X : X - 332, sh = n * z * .3528 * 1.08 + 1.5;
  return [note([(i + 1) + '   ' + h], x, y, w, 6, { size: 11.5, color: INK, weight: 700 }), ...(s ? [set(s.split('\n'), x, y + 5.6, w + 2, sh + 1, z, { color: RED, leading: 1.08 })] : [set(['. . . . . . . . . . . . . . . . . . . . . . . . . . .'], x, y + 5.6, w, sh + 1, z, { color: RED })]), text([t], x, y + 6.6 + sh, w, (lines(t, w, s ? T.size : 17) + 1) * LH * (s ? 1 : 17 / T.size) + 1, 1, s ? T : { ...T, size: 17 })];
});
const ST = JSON.parse(readFileSync(new URL('./n08-stops.json', import.meta.url)));
export const nums = (page) => ST.flatMap((q) => { const X = 138 + (q.lon - 6.6) * 25.4 + q.nx, y = 59.5 + (47.1 - q.lat) * 34.2 + q.ny; if (!mine(X, page)) return []; return [set([String(q.n)], (X < 332 ? X : X - 332) - 6, y - 3.2, 12, 7, 17, { color: q.sea ? INK : CREAM, align: 'center' })]; });
