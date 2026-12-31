// Pages 8 and 9: letters on the map. The base (art/n08_ink.py): sea and Nile in red ink, land is paper, no borders and no names of countries.
// Sources, all read (research_notes/new-look/D, section 2, table and list 3b): P. Oxy. I 119; IV 744; III 528; X 1299; XIV 1765; II 294; BGU 423 and 846 and P. Lond. 42 in Milligan, Selections (1910); P. Fay. 111; P. Hibeh 54; Karabacek, Führer (1894) no. 767; Griffith, Kahun Papyri VI. 8; Epiphanius II 297; Crum, Coptic Ostraca 254; Winlock 1922 (Gunn);
// Copies of Original Letters (1798) XX; Geniza T-S 13J23.5, T-S 10J14.20, CUL Or.1081 J1; Qasr Ibrim, Khan 37. Our own English where the free translations stop: the mother, the sister, Jami', David, the eight letters, the trousers (from the German).
// "At least twenty times", never "in every century". Theon's age is not given. Hilarion's sentence never without the rest. David Maimonides: the ship was lost in the Indian Ocean. The smell of the shirt is not in the letter.
import { fol, set, text, note, pic, RED, INK, WHITE } from '../../../scripts/poster-kit.mjs';
const mm = (s, w, size) => { let n = 1, l = 0; for (const t of s.split(' ')) { const k = [...t].length + 1; if ((l + k) * size * .3528 * .405 > w + size * .14) { n++; l = 0; } l += k; } return n; };
// place and date (red), the words, who wrote to whom
const letter = (x, y, w, place, quote, size, who, o = {}) => {
  const c = o.color, h = (o.n || mm(quote, w, size)) * size * .3528 * 1.07 + 2.2;
  return [note(place, x, y, w, 5, { size: 10.2, color: c === WHITE ? WHITE : RED, weight: 700 }), set(quote, x, y + 4.4, w, h, size, { leading: 1.07, ...(c ? { color: c } : {}) }),
    note(who, x, y + 5.4 + h, w, o.who || 11, { size: 10.6, leading: 1.36, gap: 0, ...(c === WHITE ? { color: WHITE } : {}) })];
};
export const dot = (t, x, y, o = {}) => note(t, x, y, o.w || 40, 5, { size: 9.4, weight: 700, ...o });
export function page(side) {
  if (side === 'L') return [
    fol('People complain about the post. They always have.'), pic('n08-ink-L', 10, 18, 322, 447, { fold: true }),
    set(['Why don’t you', 'write to me?'], 104, 21, 216, 74, 99, { color: WHITE, align: 'right', leading: .98 }),
    text(['Dry sand keeps papyrus and paper. So we can still read what ordinary people here wrote home, up to four thousand years ago. One complaint keeps coming back. We counted it twenty times.'], 16, 23, 84, 46, 1, { size: 13.2, leading: 1.28, color: WHITE }),
    ...letter(16, 102, 88, 'From Tripoli to Cairo, about 1065', '“All year, my brother, I waited for a letter to come to me from you.”', 24, 'A sister in Libya to her brother Yeshua, a merchant.'),
    ...letter(16, 166, 88, 'Oxyrhynchus, about AD 200', '“If you won’t take me with you to Alexandria I won’t write you a letter or speak to you. Send me a lyre, I implore you. If you don’t, I won’t eat, I won’t drink; there now!”', 25, 'Theon to his father, who is also called Theon. Nobody knows whether he got the lyre.', { n: 7 }),
    ...letter(16, 270, 88, 'Fayum, AD 95', '“I blame you greatly for the loss of two pigs.”', 24, 'Gemellus, an old farmer, to his man Epagathus. They died of the journey.'),
    ...letter(16, 332, 88, 'Oxyrhynchus, 4th century', '“On your account we have not salted any fish.”', 24, 'Psais and Syra to their son Ision.'),
    ...letter(16, 392, 88, 'Alexandria, AD 22', '“Let me hear about our bald friend, how his hair is growing again on the top.”', 24, 'Sarapion to his brother.'),
    ...letter(118, 124, 92, 'Karanis, 2nd century', '“I am going about in rags. I beseech you, mother, be reconciled to me.”', 24, 'Antonius Longus to his mother Nilous. He was ashamed to come home, he wrote.'),
    ...letter(118, 190, 92, 'Oxyrhynchus, 2nd century', '“You sent me letters which would have shaken a stone.”', 31, 'Serenus to his wife Isidora. She had left him.'),
    ...letter(118, 262, 92, 'El-Hiba, about 245 BC', '“Send me as many cheeses as you can.”', 29, 'Demophon to Ptolemaeus. He was after a flute player too.'),
    ...letter(118, 326, 92, 'Thebes, about 1950 BC', '“Have the housemaid Senen turned out of my house at once.”', 27, 'Hekanakht, a farmer on his travels, to his eldest son.'),
    ...letter(118, 398, 92, 'Oxyrhynchus, 2nd century', '“Do not sell the young pigs without me.”', 27, 'Thais, giving orders by post.'),
    ...letter(224, 150, 98, 'Alexandria, 17 June 1 BC', '“How can I forget you?”', 34, ['Hilarion, a worker, to his wife Alis. She was pregnant. If it is a boy, he goes on, let it live. If it is a girl, leave it outside.'], { who: 17 }),
    ...letter(224, 218, 98, 'Fayum, 9th century', '“Truly, none of us has any trousers!”', 40, 'Haitham, in the main mosque, asking for cloth.'),
    ...letter(224, 302, 98, 'El-Lahun, about 1800 BC', '“Ill may be thine hearing, and a plague.”', 33, 'An answer to a rude letter. The writer took red ink for it. So have we.', { color: RED }),
    ...letter(224, 384, 98, 'Kharga oasis, about 304', '“I have handed her over to the grave-diggers, until her son Nilus arrives.”', 27, 'Psenosiris, a priest, about a woman who was banished to the desert.', { n: 3 }),
  ];
  return [
    fol('Eight letters, and not one answer'), pic('n08-ink-R', 0, 18, 322, 447, { fold: true }),
    ...letter(14, 32, 128, 'From Italy to Philadelphia, 2nd century', '“I received my travelling money from Caesar, three gold pieces. And I am well.”', 33, 'Apion, a new recruit in the Roman fleet near Naples, to his father.', { color: WHITE, n: 3 }),
    ...letter(190, 24, 130, 'From Raqqa, on the Euphrates, to Cairo, 11th century', '“By God, send me some of your worn shirts, in their dirt, so that with them I may bring back my soul.”', 37, 'A mother to her son Dosa. “I am weary of writing to you, my son,” she says, “and no answer reaches me from you.” She adds: beware of drink.', { who: 16 }),
    ...letter(190, 132, 126, 'Cairo, 28 July 1798', '“I have not received a single line from you.”', 29, 'Le Turcq, an officer in Napoleon’s army, to his father. The British navy caught the ship and read it first.'),
    ...letter(202, 194, 118, 'To Memphis, 168 BC', '“You have never even thought of returning.”', 27, 'Isias to her husband Hephaestion, who was living shut up in a temple. She was alone with their child, and corn had become too dear.', { who: 17 }),
    ...letter(222, 258, 96, 'Oxyrhynchus, 3rd century', '“I put it off until I learn whether Isas is in love or not.”', 25.5, 'Sarapammon explains why he has not come home.'),
    ...letter(250, 322, 70, 'Fayum, 9th century', '“Excuse the papyrus!”', 27, 'Polite people were already writing on paper.'),
    ...letter(28, 236, 74, 'Oxyrhynchus, 3rd century', '“Eight letters I sent you, and not once were you willing to write to me.”', 22, 'A man called Kousenna to a weaver.', { n: 3 }),
    ...letter(63, 283, 62, 'Thebes, about 600', '“Tell not the young brethren at all that I am sick.”', 19.5, 'One monk to another.'),
    ...letter(94, 338, 54, 'Thebes, about 600', '“If I can find two loaves a day, I shall not die.”', 18, 'Someone with six children.', { n: 3 }),
    ...letter(98, 388, 66, 'Aswan, 11th or 12th century', '“Come quickly, quickly, even if you have a thousand things to do.”', 24, 'Jami’ to his three brothers. His horse was worn out.'),
    ...letter(192, 396, 66, 'Aydhab, on this coast, 1170', '“What is gone is gone.”', 30, ['David Maimonides to his brother Moses. He had crossed the desert to trade, and found only indigo. So he took a ship for India. It sank.'], { color: WHITE, who: 28 }),
    dot('Cairo', 38, 170), dot('The Fayum', 38, 196), dot('El-Hiba', 27, 217), dot('Oxyrhynchus', 24, 228), dot('Thebes', 36, 337, { align: 'right' }), dot('Aswan', 78, 401), dot('Kharga', 18, 382),
  ];
}
