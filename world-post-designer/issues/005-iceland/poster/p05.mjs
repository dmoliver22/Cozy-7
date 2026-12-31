import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED } from '../../../scripts/poster-kit.mjs';
import { T } from './p04.mjs';
// Sources: see page 4. The gifts: 1852, pp. 25, 29, 31-32, 39-40, 44-45, 48-49, 51.
const GIFTS = [['On the ship', 'Old shirts, for the baby, from two of the raiders'], ['Algiers', 'A cradle. New shoes, and a pot of brandy, from a Frenchman'], ['At sea', 'Crumbs of bread, from four Jewish travellers. Water, apples and cheese, from two Italians'], ['Livorno, then north', 'Five dollars in small coins, from merchants. A bed, from an old widow'], ['Marseille', 'A bed, and all his meals, from a German'], ['On a Dutch ship', 'A coat, hose, shoes, an old hat. Half a jersey: the sailor sold him the other half'], ['Helsingør', 'A dollar and a good hat, from a priest with many children'], ['Copenhagen', 'Clothes for Easter, and eighteen dollars']];
export default [
  fol('The long story, continued'),
  pic('n05-right', 0, 18, 322, 172, { fold: true }),
  set(['Then somebody', 'said in Icelandic:'], 14, 21.5, 240, 60, 66, { color: CREAM, leading: 1.045 }),
  set(['“Come with me.”'], 14, 70, 244, 40, 98, { color: CREAM, leading: 1 }),
  text([
    'On the ship from Algiers Ólafur was so thirsty that he stole the water put out for the lions and the apes. He landed at Livorno, in Italy, and set out on foot for Germany, until an old widow, who had given him a bed for the night, begged him to turn back: the soldiers ahead were killing every traveller. He walked back, and asked the townspeople for help. “Let Luther help you,” they said.',
    'And so he came to Marseille, and to all those doors.',
    '“Come with me,” said a voice in Icelandic. “I will lend you a house tonight. I am an Icelandic woman, carried off.” He went. It was a wine house, full of people. She asked him what sort of man he was. Then an English spectacle-maker, who knew him, told her: a priest, from Iceland.',
    'She ordered him out, and made to push him through the door. He does not say why.',
    'A German merchant stood up from the table. The old man would stay, he said, and he would pay. That night Ólafur lay in a good bed, and took off his clothes for the first time in sixteen weeks and a day. The merchant told them all that he did not know how it came about, but he loved him like his own father.',
    'After that, doors opened. In Copenhagen they received him “as if I had been an angel”.',
    'He came home on 6 July 1628, and the poor people who were left took him in “as if they had got their friend back from the dead”.',
    'Denmark was losing a war, and at first the King gave little. Churches in Iceland and Denmark collected, the King later added a large sum, and it took nine years. In 1633 another captive wrote home about Ásta: her tears never dry, for want of a letter from those she loves, and for her son.',
    'In 1636 the money bought thirty-four people. Ásta cost five hundred silver dollars; the cheapest cost sixty. Twenty-seven of them reached home, and Ásta was one, in 1637. None of the three children was with her. The eldest had gone to Tunis with his master. Of the two small ones nothing certain is known, not even of the one with the old shirts.',
    'They had not quite two years. Ólafur died in 1639. When he left Algiers the raiders had given him a pass in their own language. It told every ship like theirs, they said, to let this man live, for he was their messenger. “I have it still,” he wrote, “and have shown it to many.”',
  ], 10, 196, 206, 266, 2, T),
  flood(224, 196, 98, 259, CREAM),
  set(['What people gave', 'him on the way'], 231, 201, 88, 24, 29, { leading: 1.05 }),
  ...GIFTS.flatMap(([p, g], i) => { const y = 227 + [0, 21.6, 43.2, 70.4, 92, 107.6, 129.2, 150.8][i]; return [rule(231, y, 84, { thickness: .35 }), note([p], 231, y + 1.5, 84, 5, { size: 9.4, color: RED }), text([g], 231, y + 6, 84, 22, 1, { size: 13.2, leading: 1.25, indent: false, hyphens: false })]; }),
  pic('n05-page', 231, 408, 84, 84 * 428 / 980),
  rule(231 + 84 * 440 / 980, 408 + 84 * 369 / 980, 84 * 345 / 980, { thickness: .9, color: RED }),
  note(['His book, printed in Reykjavík in 1852: “gamlar skyrtur”, old shirts.'], 231, 445.6, 84, 9, { size: 8.8 }),
];
