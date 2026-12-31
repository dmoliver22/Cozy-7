import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Njáls saga, chs. 47-49 and 77 (ed. Valdimar Ásmundarson, Reykjavík 1894, pp. 110-116, 176-178); quotations from G. W. Dasent, The Story of Burnt Njal, Edinburgh 1861, I, pp. 149-156, 245, read. The rich farmer is Otkell at Kirkjubær; the clever man Mörður; the mould belongs to Otkell's wife Þorgerður. Egil's saga, ch. 74, tr. W. C. Green 1893, pp. 157-159, read.
// Not to say: that it happened; that hair makes a bowstring; "scholars say". The nights: our own calculation (art/n14_night.py), checked against research_notes/verify-regulars.md part 4.
const T = { size: 14.6, leading: 1.31, gap: 0 };
export default [
  fol('A dinner to remember'),
  pic('n14-cheese', 10, 18, 312, 190),
  set(['She gave away the stolen cheese.', 'The cheese gave her away.'], 10, 209, 312, 51, 65, { leading: 1.03 }),
  text(['It is a hungry year in Iceland. Gunnar, a great man with a bow, has fed all who came to him until he has nothing left himself. He rides to a rich farmer to buy hay and food. The man has both, and will sell him neither. He sells him a slave instead.',
    'Gunnar’s wife, Hallgerður, sends the slave back by night. He is to steal two horse-loads of food, butter and cheese among it, and burn the storehouse. On the way home his shoe-thong snaps. He mends it with his knife, and leaves knife and belt lying on the path.',
    'Gunnar sits down to eat with guests. Cheese is brought in, and he knows there was none in the house. He asks where it came from. “It is no man’s business to trouble himself with housekeeping,” she says. In front of them all he slaps her face. She says she will remember that slap, and pay it back if she can.',
    'Then the knife is found. A clever man sends women round the farms with small gifts, to see what they are given in return. People, he says, first give away what they have stolen. Hallgerður is the most generous of all. She gives them cheese, in great slices. He asks for the farmer’s own cheese mould, and lays them in. They fit. It is a whole cheese.',
    'Years pass, and there are killings. At last Gunnar’s enemies come to his house. He keeps them off with his bow, until one of them cuts the string. He asks Hallgerður for two locks of her hair, to twist a new one.',
    '“Does aught lie on it?” she says. “My life lies on it.” Then, she says, she will call to his mind that slap on the face. “I will ask thee no more for this,” says Gunnar. He wounds eight more men before they kill him.',
    'So it stands in Njáls saga, written more than seven hundred years ago about people who lived long before.'], 10, 264, 312, 108, 3, { ...T, gutter: 7 }),
  rule(10, 377, 312, { thickness: .8 }),
  set(['The host said he had no beer. His daughter knew better.'], 10, 380.5, 206, 12, 25, {}),
  text(['In Egil’s saga the poet Egil, on a journey to Sweden, comes over a ridge in deep snow, worn out and very thirsty. His host is sorry: there is no beer. He puts down big bowls of skyr, the curds that Iceland still eats, and Egil drinks most of it.', 'The mistress whispers to her daughter, who is ten or eleven. The girl crosses the hall and says a verse. Mother sends word: go easy on your stomach. There is much better coming. Her father hits her for it.', 'Then in comes the meat, and after it the strongest ale.'], 10, 395, 203, 70, 2, { ...T, size: 15.6, leading: 1.34, gutter: 7 }),
  note('MAY 2027, REYKJAVÍK', 229, 381.5, 93, 6, { color: RED, size: 10.6 }),
  set(['The month night goes out'], 229, 386.5, 93, 10, 23.4, {}),
  pic('n14-night', 229, 399, 93, 49),
  ...[['9 pm', 0], ['12', 15], ['3', 30], ['6 am', 45]].map(([t, y]) => note(t, 229, 399 + y - (y ? 4.1 : -.3), 10, 5, { size: 8.6 })),
  ...[['1 May', 0], ['10', 24.6], ['20', 51], ['31', 76]].map(([t, x]) => note(t, 240 + x, 444.6, x > 70 ? 6 : 14, 5, { size: 8.6 })),
  note(['Each bar is a night. Black: too dark to read outdoors. Grey: the sun is down, but it is still light. The last black ends before two in the morning on the 19th.'], 229, 450, 93, 15, { size: 9.6 }),
];
