import { fol, flood, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Notes: research_notes/P, part 4 (numbers 2-7). Sources read: Vanderheym 1896, pp. 82-83, 110-111; Le Roux 1902, pp. 171-172; Cerulli 1922, pp. 15-16 (the two title pages; notes C, 3); Pearce 1831, II, pp. 140-142; Harris, American ed., p. 237; Alvares (1881), pp. 311-312.
// Abate's umbrella belongs to war; the twin costume at receptions is another thing and stays out. One priest's ruling about twins, never "Ethiopians believed". Keep the enslaved people in the dowry list.
const H = (t, x, y, w, h = 18) => set(t, x, y, w, h, 21.5, { leading: 1.07 });
const B = (t, x, y, w, h) => text(t, x, y, w, h, 1, { size: 13.9, leading: 1.345, indent: false });
export default [
  fol('Seven short true things'),
  pic('e03-umbrella', 10, 17, 312, 160),
  set(['He stood under', 'this umbrella so that the', 'enemy would aim at him'], 36, 45, 260, 66, 56, { color: CREAM, align: 'center', leading: 1.04 }),
  flood(165.2, 158, 1.6, 12, INK),
  pic('e03-abate', 104.75, 168, 98, 181.3),
  text('His name was Abate, and he was chamberlain to Emperor Menelik. On campaign he stood under a scarlet umbrella, embroidered with gold, the kind that an emperor rides under. The enemy knew that kind of umbrella, and aimed at it. The Emperor was somewhere else, lost among his generals. “Not a post to be envied,” wrote a Frenchman at court in the 1890s. He printed Abate’s picture, and here he is.', 117, 347, 93, 116, 1, { size: 16.4, leading: 1.345, indent: false }),

  pic('e03-buh', 10, 162, 100, 52),
  H('This man was the post', 10, 215.5, 100, 9),
  B('In 1901 Buh tied the letters into his blanket and set off for the sea, alone.', 10, 224.5, 97, 18),
  H(['Freed from a slave boat, she', 'wrote down her people’s riddles'], 10, 243.5, 106),
  B('In 1886 the Italian navy stopped a boat bound for Arabia. One of the slaves on board was a girl. Set free, sent to school and baptised, she became Aster Ganno. By 1894 she and Onesimos Nesib, once a slave too, had printed a book of songs and riddles in Oromo, their own language. Its English title page names only him. The one in Oromo names both. Five riddles are on page 15.', 10, 261, 97, 64),
  H(['Five hundred jars of honey', 'and twelve cats'], 10, 326, 102),
  B('About 1840 Queen Chamie sent a daughter to the king of Shewa, with two hundred cows, a hundred teams of oxen, horses, enslaved people and five hundred jars of honey. Honey brings mice. So she added twelve cats. The Englishman who wrote this counted the cats, but he did not give the daughter’s name.', 10, 343.5, 100, 51.5),
  H(['The emperor told the Portuguese', 'that their land was too small'], 10, 395.5, 104),
  B('About 1524 Emperor Lebna Dengel had his guests from Portugal explain a map of the world. Next day he sent them word. Their king had so little land. Could he really guard the Red Sea? Portugal is small on the map, they said, because it is well known. Ethiopia is large because it is not.', 10, 413, 100, 51),

  pic('e03-taytu', 222, 162, 100, 132.74),
  H(['She thanked the photographer', 'with pepper'], 222, 297, 100),
  B('Hardly anybody had seen the face of Empress Taytu. When she rode out, she was veiled and the road was cleared. Then she sent for a Frenchman with a camera. He spent a whole morning posing her and her ladies, and she gave him lunch. He thought they had doubled the red pepper that day, to thank him.', 222, 315, 100, 54),
  H(['She sent everyone out, then', 'asked about the twins'], 222, 375, 100),
  B('Adwa, 1817. Only Walatta Rufael, her two daughters and an English sailor, Nathaniel Pearce, are left in the room. He has to promise secrecy. In his country, do the priests call it a sin to have two children at one birth? No, he says, they think her blessed. She points at her girls: both at once. Her own priest had ordered four months of fasting. She had paid him in gold instead.', 222, 393, 100, 66),
];
