// Pages 8 and 9: letters on the map. The base (art/n08_ink.py): sea and Nile in red ink, land is paper, no borders and no names of countries. The complaints "you never write" are red, all other letters black.
// Sources, all read (research_notes/new-look/D, section 2, table and list 3b): P. Oxy. I 119, I 123; II 294; III 528; IV 744; VII 1070; IX 1216; XII 1488; XIV 1757, 1765; BGU 423, 530, 846, P. Lond. 42 and P. Grenf. II 73 in Milligan, Selections (1910); P. Hibeh 54; Karabacek, Führer (1894) no. 767; Griffith, Kahun Papyri VI. 8; Crum, Coptic Ostraca 254, 335; Winlock 1922 (Gunn);
// Copies of Original Letters (1798) XX; Geniza T-S 13J23.5, T-S 10J14.20, CUL Or.1081 J1; Qasr Ibrim, Khan 37. Our own English where the free translations stop: the mother, the sister, Jami', David, the eight letters, the second letter, the trousers (from the German), Hilarion's sentence about the child.
// "At least twenty times", never "in every century" (nineteen in real letters read). Theon's age is not given. Hilarion's sentence about the girl never without the boy. David Maimonides: the ship was lost in the Indian Ocean. The smell of the shirt is not in the letter.
import { fol, set, text, note, pic, RED, INK, WHITE } from '../../../scripts/poster-kit.mjs';
const mm = (s, w, size) => { let n = 1, l = 0; for (const t of s.split(' ')) { const k = [...t].length + 1; if ((l + k) * size * .3528 * .405 > w + size * .14) { n++; l = 0; } l += k; } return n; };
// Every letter carries a number; its place on the map carries the same number.
let N = 0; const AT = {};
const letter = (x, y, w, at, place, quote, size, who, o = {}) => {
  N++; for (const a of [at].flat()) (AT[a] ??= []).push(N);
  const c = o.color, h = (o.n || mm(quote, w, size)) * size * .3528 * 1.07 + 2.2;
  return [note(`${N}. ${place}`, x, y, w, 5, { size: 10.2, weight: 700, ...(c === WHITE ? { color: WHITE } : {}) }), set(quote, x, y + 4.6, w, h, size, { leading: 1.07, ...(c ? { color: c } : {}) }),
    note(who, x, y + 5.8 + h, w, o.who || 11, { size: 10.8, leading: 1.36, gap: 0, ...(c === WHITE ? { color: WHITE } : {}) })];
};
const C = { color: RED };
const L = [
  ...letter(16, 98, 88, 'Tripoli', 'From Tripoli, in Libya, to Cairo, about 1065', '“All year, my brother, I waited for a letter to come to me from you.”', 25, 'A sister to her brother Yeshua, a merchant.', { ...C, n: 3 }),
  ...letter(16, 150, 88, 'Oxyrhynchus', 'Oxyrhynchus, about AD 200', '“If you won’t take me with you to Alexandria I won’t write you a letter or speak to you. Send me a lyre, I implore you. If you don’t, I won’t eat, I won’t drink; there now!”', 25, 'Theon to his father, who is also called Theon. Nobody knows whether he got the lyre.', { n: 7 }),
  ...letter(16, 245, 88, 'Oxyrhynchus', 'Oxyrhynchus, 2nd century', '“This is the second letter I write you, and you have not written me one back. I always love you, and you treat me as nothing.”', 25, 'Horeis to Horion.', { ...C, n: 6 }),
  ...letter(16, 324, 88, 'Alexandria', 'Alexandria, AD 22', '“Let me hear about our bald friend, how his hair is growing again on the top.”', 24, 'Sarapion to his brother.', { n: 4 }),
  ...letter(16, 384, 88, 'The Fayum', 'The Fayum, 1st century', '“You neither answered nor came.”', 36, 'Hermocrates to his son Chaeras. He was about to lose his piece of land.', { ...C, n: 3 }),
  ...letter(118, 124, 92, 'Karanis', 'Karanis, 2nd century', '“I am going about in rags. I beseech you, mother, be reconciled to me.”', 24, 'Antonius Longus to his mother Nilous. He was ashamed to come home, he wrote.', { n: 3 }),
  ...letter(118, 183, 92, 'Oxyrhynchus', 'Oxyrhynchus, about AD 300', '“I have been much surprised, my son, at not receiving hitherto a letter from you to tell me how you are.”', 25, 'A father to his son Dionysotheon.', { ...C, n: 5 }),
  ...letter(118, 254, 92, 'Oxyrhynchus', 'Oxyrhynchus, 2nd century', '“You sent me letters which would have shaken a stone.”', 31, 'Serenus to his wife Isidora. She had left him.', { n: 3 }),
  ...letter(118, 319, 92, 'El-Hiba', 'El-Hiba, about 245 BC', '“Send me as many cheeses as you can.”', 29, 'Demophon to Ptolemaeus. He was after a flute player too.'),
  ...letter(118, 374, 92, 'Thebes', 'Thebes, about 1950 BC', '“Have the housemaid Senen turned out of my house at once.”', 27, 'Hekanakht, a farmer on his travels, to his eldest son. It is the oldest letter here.', { n: 3 }),
  ...letter(224, 146, 98, 'Alexandria', 'Alexandria, 17 June 1 BC', '“If it is a boy, let it live. If it is a girl, leave it outside. How can I forget you?”', 33, 'Hilarion, a worker, to his wife Alis, who was pregnant. A baby left outside died, unless a stranger took it.', { n: 4 }),
  ...letter(224, 230, 98, 'The Fayum', 'The Fayum, 9th century', '“Truly, none of us has any trousers!”', 38, 'Haitham, asking two men for cloth. The letter was to be handed over in the main mosque.', { n: 2 }),
  ...letter(224, 294, 98, 'El-Lahun', 'El-Lahun, about 1800 BC', '“Ill may be thine hearing, and a plague.”', 33, 'An answer to a rude letter. The writer took red ink for it.', { n: 3 }),
  ...letter(224, 360, 98, 'Kharga', 'Kharga oasis, about 300', '“I have handed her over to the good and true men among the grave-diggers, that they may take care of her, until her son Nilus arrives.”', 26, 'Psenosiris, a priest, about a woman who was banished to the desert.', { n: 6 }),
];
const R = [
  ...letter(14, 30, 124, 'Philadelphia', 'From Italy to Philadelphia, in the Fayum, 2nd century', '“I received my travelling money from Caesar, three gold pieces. And I am well.”', 32, 'Apion, a new recruit in the Roman fleet near Naples, to his father.', { color: WHITE, n: 3 }),
  ...letter(190, 24, 130, 'Cairo', 'From Raqqa, on the Euphrates, to Cairo, 11th century', '“By God, send me some of your worn shirts, in their dirt, so that with them I may bring back my soul.”', 34.5, 'A mother to her son Dosa. Beware of drink, she adds.', { who: 6, n: 4 }),
  set('“I am weary of writing to you, my son, and no answer reaches me from you.”', 190, 98, 130, 22, 23.5, { leading: 1.07, color: RED }),
  ...letter(190, 132, 126, 'Cairo', 'Cairo, 28 July 1798', '“I have not received a single line from you.”', 29, 'Le Turcq, an officer in Napoleon’s army, to his father. The British navy took the ship, and read the letter first.', { ...C, n: 2 }),
  ...letter(202, 196, 118, 'Memphis', 'To Memphis, 168 BC', '“You have never even thought of returning.”', 27, 'Isias to her husband Hephaestion, who was living shut up in a temple. She was alone with their child, and corn had become too dear.', { who: 17, n: 2 }),
  ...letter(222, 258, 98, 'Oxyrhynchus', 'Oxyrhynchus, 3rd century', '“I put it off until I learn whether Isas is in love or not.”', 25.5, 'Sarapammon explains why he has not come home.', { n: 3 }),
  ...letter(252, 318, 69, 'Oxyrhynchus', 'Oxyrhynchus, about AD 200', '“A year today I have been away from you, and all the time you have not thought proper to give me tidings.”', 22, 'Sarapas to his sister Diogenis. He asked if she had a son yet.', { ...C, n: 6 }),
  ...letter(28, 238, 74, 'Oxyrhynchus', 'Oxyrhynchus, 3rd century', '“Eight letters I sent you, and not once were you willing to write to me.”', 22, 'A man called Kousenna to a weaver.', { ...C, n: 3 }),
  ...letter(66, 284, 62, 'Thebes', 'Thebes, about 600', ['“You have not', 'enquired for me', 'while I have been ill.”'], 18.5, 'A sick man to a holy father.', { ...C, n: 3 }),
  ...letter(94, 338, 54, 'Thebes', 'Thebes, about 600', '“If I can find two loaves a day, I shall not die.”', 18, 'Someone with six children. The reading is partly a guess.', { n: 3 }),
  ...letter(98, 388, 66, 'Aswan', 'Aswan, 11th or 12th century', '“Come quickly, quickly, even if you have a thousand things to do.”', 24, 'Jami’ to his three brothers. His horse was worn out.', { n: 4 }),
  ...letter(197, 400, 65, 'Aydhab', 'Aydhab, farther south, 1170', '“What is gone is gone.”', 30, 'David Maimonides, a merchant, had found nothing to buy but indigo, so he took a ship for India. It sank. His brother, the philosopher Moses Maimonides, lay ill for about a year.', { color: WHITE, who: 28, n: 2 }),
];
export const LETTERS = N;
const nos = a => `${a} ${AT[a].join(', ')}`;
export const dot = (t, x, y, o = {}) => note(t, x, y, o.w || 40, o.h || 5, { size: 9.8, weight: 700, ...o });
export function page(side) {
  if (side === 'L') return [
    fol('People complain about the post. They always have.'), pic('n08-ink-L', 10, 18, 322, 447, { fold: true }),
    set(['Why don’t you', 'write to me?'], 118, 21, 202, 74, 99, { color: WHITE, align: 'right', leading: .98 }),
    text(['Dry sand kept the papyri. A synagogue in Old Cairo kept its waste paper. One ship was captured. So we can still read what ordinary people wrote home. One complaint comes back at least twenty times in the letters we read. We print it in red.'], 16, 22.5, 96, 36, 1, { size: 12.8, leading: 1.26, color: WHITE }),
    ...L, dot(nos('Alexandria'), 264, 123.4, { w: 52, align: 'right', color: WHITE }),
  ];
  return [
    fol('The Red Sea is red, for once'), pic('n08-ink-R', 0, 18, 322, 447, { fold: true }), ...R,
    note('THE MEDITERRANEAN', 14, 21, 80, 5, { size: 9.4, color: WHITE }), note(['THE', 'RED', 'SEA'], 146, 290, 30, 16, { size: 9.4, color: WHITE, align: 'center' }),
    dot(nos('Cairo'), 38, 170), dot(nos('Memphis'), 38, 175.5), dot(nos('Karanis'), 40, 186), dot(nos('Philadelphia'), 40, 191), dot(nos('The Fayum'), 40, 196), dot(nos('El-Lahun'), 40, 201), dot(nos('El-Hiba'), 27, 217),
    dot(nos('Oxyrhynchus'), 24, 227, { w: 60 }), dot(nos('Thebes'), 36, 337, { align: 'right' }), dot(nos('Aswan'), 48, 401, { align: 'right' }), dot(nos('Kharga'), 18, 382),
    note(['We have shortened the letters, and put some of them into today’s English. The number of each letter stands on the map, where it was written or where it was going.'], 14, 410, 42, 44, { size: 10.2, leading: 1.36 }),
  ];
}
