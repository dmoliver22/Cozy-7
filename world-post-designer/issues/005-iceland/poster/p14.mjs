import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Njáls saga, chs. 47-49 and 77 (ed. Valdimar Ásmundarson, Reykjavík 1894, pp. 110-116, 176-178); the talk about the bowstring is our own English of p. 177-178 („Liggr þér nakkvat við?“ „Líf mitt liggr við“ … „ok skal þik þessa eigi lengi biðja“). The rich farmer is Otkell at Kirkjubær; the clever man Mörður; the mould belongs to Otkell's wife Þorgerður. Egil's saga, ch. 74, tr. W. C. Green 1893, pp. 157-159, read, against the Icelandic of Valdimar Ásmundarson's edition, 1910, pp. 221-225 (our translation where Green softens it).
// Not to say: that it happened; that hair makes a bowstring; "scholars say". The nights: our own calculation (art/n14_night.py), checked against research_notes/verify-regulars.md part 4.
const T = { size: 14.6, leading: 1.31, gap: 0, hyphens: false }, CY = 378, B = (d) => 222.7 + 11 + (d - .5) * 88.3 / 31;
export default [
  fol('Two dinners from the sagas'),
  pic('n14-cheese', 10, 18, 312, 177),
  set(['She gave away the stolen cheese.', 'The cheese gave her away.'], 10, 197, 312, 51, 65, { leading: 1.03 }),
  text(['It is a hungry year in Iceland, says Njáls saga, written more than seven hundred years ago. Gunnar, a great man with a bow, has fed all who came to him until nothing is left. He rides to a rich farmer to buy hay and food. The man will sell him neither. He sells him a slave.',
    'Gunnar’s wife, Hallgerður, sends the slave back by night to steal butter and cheese and burn the storehouse. On the way home his shoe-thong snaps. He mends it with his knife, and leaves the knife lying there with his belt.',
    'Gunnar sits down to eat with guests. Cheese is brought in, and he knows there was none in the house. He slaps his wife in front of them all. She will remember that, she says, and pay it back if she can.',
    'Then the knife is found. A clever man sends women round the farms with small gifts. People, he says, first give away what they have stolen. Hallgerður gives them cheese, in great slices. The clever man lays them in the farmer’s own mould. It is a whole cheese.'], 10, 251.5, 205.7, 100, 2, { ...T, gutter: 7 }),
  text(['Years pass, and there are killings. At last Gunnar’s enemies come to his house. He keeps them off with his bow, until one of them cuts the string. He asks Hallgerður for two locks of her hair, to twist a new one.'], 222.7, 251.5, 99.3, 36, 1, T),
  set(['“Does anything', 'depend on it?”', '“My life depends on it.”'], 222.7, 286, 99.3, 33, 26, { color: RED, leading: 1.1 }),
  text(['Then she will remind him of that slap, she says, and she does not care how long he holds out. “I shall not beg you for it long,” says Gunnar. He wounds eight more men before they kill him.'], 222.7, 318, 99.3, 34.5, 1, T),
  rule(10, 353, 312, { thickness: .8 }),
  set(['The host lied about the beer. It cost him his beard.'], 10, 357, 210, 13, 26.5, {}),
  text(['The poet Egil, on the road to Sweden, comes over a ridge in deep snow, worn out and thirsty. A farmer called Ármóður Beard takes him in. He is sorry, he says: no beer. He puts down big bowls of skyr instead, the curds that Iceland still eats. Then the daughter, who is ten or eleven, comes over with a verse from her mother: go easy on your stomach, there is much better coming. Her father hits her.', 'In comes the meat, and after it the strongest ale. Every horn must be emptied. Egil drinks his friends’ share as well. Then he walks across the floor, takes the farmer by the shoulders, and is sick in his eyes, his nose and his mouth. For that, they tell him, a man should go outside. He is only doing as the farmer does, says Egil: “He is spewing with all his might, no less than I.” He sits down and asks for more.', 'In the morning he comes with his sword. Wife and daughter beg for the man’s life. For their sakes Egil takes only the beard. And an eye.', 'So it stands in the saga. The English of 1893 says only that he “spat in his face”.'], 10, 372, 205.7, 92, 2, { ...T, gutter: 7 }),
  note('MAY 2027, REYKJAVÍK', 222.7, 358.5, 99, 6, { color: RED, size: 10.6 }),
  set(['The last dark night ends on 19 May'], 222.7, 364, 99.3, 10, 19.8, {}),
  pic('n14-night', 222.7, CY - 1, 99.3, 71),
  ...[['9 pm', 0], ['12', 22], ['3', 44], ['6 am', 66]].map(([t, y]) => note(t, 222.7, CY + y - 4.1, 10, 5, { size: 8.6 })),
  ...[['1 May', 1], ['10', 10], ['20', 20], ['31', 31]].map(([t, d]) => note(t, d === 1 ? 233.7 : d === 31 ? 313 : B(d) - 4.5, CY + 66.4, d === 1 ? 14 : 9, 5, { size: 8.6, align: d === 1 ? 'left' : d === 31 ? 'right' : 'center' })),
  note(['Each bar is a night. Black: too dark to read outdoors. Grey: the sun is down, but it is still light. The last black ends before two in the morning on the 19th.'], 222.7, 450, 99, 14.8, { size: 9.4 }),
];
