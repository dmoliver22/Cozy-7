import { fol, flood, head, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// The last paper of the twelve (the user's decision of 2 January 2027: no Issue 013): one stamp for each country. The pictures are cut from the front pages (Australia: the cloud guns of Charleville, page 3 of Issue 011, State Library of Queensland, no known copyright). Each line has been printed and checked in its own issue.
// Answers: riddles, Cerulli 1922, pp. 198-199; the gebeta puzzle by machine (4 pick-ups, 31 beans, ends in the hole at the top left).
const S = [
  ['01', 'Japan', 'The crowd said it was poison. He drank it in front of them.'],
  ['02', 'Egypt', '“Father, is it true that you were president?”'],
  ['03', 'Ireland', 'An innocent man said this on the scaffold. The hangman did not understand.'],
  ['04', 'Mexico', 'Luis de Carvajal wrote this in prison. What is it written on?'],
  ['05', 'Iceland', 'The man who drew this forged his own passport. It said everybody loved him.'],
  ['06', 'Italy', 'She hoped her kidnapped son hated her.'],
  ['07', 'Peru', 'They carried the coffin past the enemy. It had no body in it.'],
  ['08', 'India', 'A cashier gave six million rupees to a voice on the telephone.'],
  ['09', 'Kenya', 'The police had clubs. The mothers had a curse.'],
  ['10', 'China', 'They were about to behead him. This is not his name.'],
  ['11', 'Australia', 'Why did a town shoot at a cloud?'],
  ['12', 'Ethiopia', 'This demon was caught to keep babies alive.'],
];
const X0 = 14, Y0 = 72, PX = 76, PY = 88;
export default [
  fol('The last of the twelve'),
  flood(10, 18, 312, 322, INK),
  set(['Who wrote to his sister', 'on an avocado stone?'], 12, 20, 308, 52, 65, { color: CREAM, leading: 1.03, align: 'center' }),
  pic('e16-sheet', X0, Y0, PX * 4, PY * 3),
  ...S.flatMap(([n, c, t], i) => {
    const x = X0 + (i % 4) * PX + 2, y = Y0 + Math.floor(i / 4) * PY + 2;
    return [
      pic('e16-s' + n, x + 4, y + 4, 64, 48),
      set(c, x + 4, y + 54, 50, 10, 23, { color: RED, leading: 1 }),
      set(String(+n), x + 50, y + 54, 18, 10, 23, { leading: 1, align: 'right' }),
      text([t], x + 4, y + 64, 65, 19.5, 1, { size: 13, leading: 1.25, gap: 0, indent: false, hyphens: false }),
    ];
  }),
  set(['Arrah', 'thawmay', 'glimmacht'], X0 + 2 * PX + 8, Y0 + 11, 60, 42, 35, { color: CREAM, leading: 1.03, align: 'center' }),
  set('The year is full.', 10, 346, 92, 12, 27),
  text(['Ōkawa Tsunekichi drank from the “poisoned” bottles in front of the crowd. Angela Casella sat in chains in a village street to ask for her son. Gregoria Laínez crossed an occupied city with two rifles under her dress. Myles Joyce said “I am going” in a language his hangman did not know. Aster Ganno wrote down the riddles of the people she had been taken from.', 'A year ago they were strangers. Now you can tell their stories at supper. That is all we wanted.', 'Thank you for reading. Goodbye.'], 10, 360, 90, 105, 1, { size: 14.3, leading: 1.33, hyphens: false }),
  set('The answers to page 15', 106, 346, 84, 12, 21),
  text(['The riddles. 1: a hen, which sleeps up under the roof. 2: the earth. 3: somebody in bed, between two hides. 4: fire. 5: the light of the Sun.', 'The ten-minute one: the fifth hole from the left, with the two beans. You pick up 2, then 11, 7 and 11: 31 beans. The last falls in the hole at the top left, and makes four. Wegg!', 'Have you read it all? 1: twelve cats. 2: a caterpillar. 3: 380. 4: in walking sticks. 5: he chews quietly.', 'The rules come from Marcel Cohen, who watched the game. We left one of them out. The shout is ours, and so is rule 7.'], 106, 360, 80, 105, 1, { size: 13, leading: 1.31, gap: .4, indent: false, hyphens: false }),
  set('How we know', 196, 346, 118, 12, 21),
  text(['Our stories come from the record, and we print legend as legend. Translations are ours, or from these books.',
    '1, 2: two prayer scrolls in the Wellcome Collection, London; E. A. W. Budge, 1930. 3: J. G. Vanderheym, 1896; H. Le Roux, 1902; N. Pearce, 1831; W. C. Harris, 1844; F. Alvares, 1540; E. Cerulli, 1922. 4: James Bruce, 1790; the royal chronicle (I. Guidi, 1912). 5: J. M. and Pauline Flad; H. A. Stern, 1868; Illustrated London News, 1868; R. Clark, 1904; P. H. G. Powell-Cotton, 1902; P. Garretson, 2012. 6, 7: F. Costantino, 2025; Heruy Welde Selassie, 1932; Manchuria Daily News, 1934. 8, 9: Budge, 1906 and 1928; C. G. and B. Z. Seligman, 1932; Cerulli, 1922; A. Donaldson Smith, 1897; R. F. Burton, 1856. We have not read the Life of Krestos Samra, only what others say of it. We also looked in the Somali country, in Afar and in the far south, and found no such journey in the books we could open. 10: F. M. Esteves Pereira, 1888; R. Basset, 1881; M. Castanhoso, 1564; Burton. 11: Budge, 1928; G. A. Villoteau, 1809; C. Mondon-Vidailhet, 1922. 12: hearings of the US Senate, 2007 and 2009; Wikipedia. 13: results tables; Wikipedia; AFP, 2008. 14: Bruce; Pearce; the sky is our own calculation. 15: M. Cohen, 1911; Cerulli.',
    'Pictures. 1, 2, 4: Wellcome Collection. 5: Illustrated London News. 6, 7: from Heruy’s book (collection of Fesseha Atlaw) and F. Costantino’s article. 11: NASA. The Australian stamp: State Library of Queensland. The rest we drew. Ge’ez letters: Noto Serif Ethiopic.'], 196, 359, 126, 106, 1, { size: 11, leading: 1.2 }),
];
