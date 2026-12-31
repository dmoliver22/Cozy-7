// Pages 8 and 9, the board. Places of stops and cards: art/n08_board.json (written by art/n08_board.py). Coordinates run over both pages, 644 x 447 mm.
// Sources: Inoue Enryo, おばけの正体 (Tokyo, 5 July 1914), aozora.gr.jp, items 27, 52, 87, 18, 116, 42, 53, 126, 56, 82, 34, 26, 103, 109, 74, 117, 81, 62, 104, 123, 67, 20, 60, 37, in the order of the board; every one read.
// The rule of the finish: Hiroshige, 浮世道中膝栗毛滑稽双六, 1855, National Diet Library 1310717, read twice. He saw some, was told most, cut some from newspapers. "Tanuki", never badger. No names of countries or seas, no borders, no flag, no crest.
import { readFileSync } from 'node:fs';
import { fol, set, head, text, note, pic, RED, CREAM } from '../../../scripts/poster-kit.mjs';
const B = JSON.parse(readFileSync(new URL('../art/n08_board.json', import.meta.url)));
const G = [
  ['Tano', 'Miyazaki. Something squeaks upstairs every night. The mayor hides. A rat climbs on to the spinning wheel and drives it round, for fun.', 'Round again: throw once more.'],
  ['Ōita', 'The unborn child is a demon, says a faith healer. The husband brings rice cakes, full of horse dung. “You see into my wife, and not into these?”', 'Thrown out. Back to the start.'],
  ['Kumamoto', '1878. A soldier has his picture taken, and a stranger stands in it like mist. Old glass plates, a photographer explains, were not always properly cleaned.', 'Hold still. Miss a turn.'],
  ['Yanagawa', 'A headmaster has himself rowed out to the ghost fires on the sea. Then he hears the fires talking. It is men and women, gathering food at low tide.', 'Row. Forward three.'],
  ['Chikugo', 'A stone lands behind an angler. A fox! He throws it a fish. Another stone, another fish. The third time he turns round. It is a young man.', 'Greedy. Throw again.'],
  ['Saga', 'Firewood falls from heaven. The servant saw it, and he should know. He is the one who throws it up there.', 'Look innocent. Miss a turn.'],
  ['Hiroshima', 'A ghost in white wants ten yen buried in the graveyard, or it will come every night. Relatives hide there in the dark and wait. It is a burglar.', 'Caught. Back three.'],
  ['Izumo', 'A man leaves his best fishing rod on the beach, 12 kilometres away over the hills. In the morning it is in the house. He had fetched it in his sleep.', 'Shut your eyes and throw again.'],
  ['Echi, Shiga', 'A headmaster meets a giant face on the road at night. There is no way round it, so he charges. It is the end of a pine log, on a cart.', 'Be brave. Forward two.'],
  ['Azai, Aichi', 'Again and again, in the morning, the track of one wheel runs all over the village. It is a cat, dragging an iron bar, tied on to keep it at home.', 'One square, forward or back.'],
  ['Suwa', '“Oi! Oi!” the holy tree shouts at night. One morning smoke comes out of it. A servant empties a bucket into the hole, and out jumps a man.', 'You run. Back two.'],
  ['Echigo', 'When the snow begins to melt, somebody beats wooden clappers behind the house every night. It is the roof, dripping into a piece of bamboo.', 'One word this round? Back one.'],
  ['Izumozaki', 'Crowds come to see the souls of the drowned burning on the coast. It is the first lighthouse there. After that they call it the Ghost Lighthouse.', 'It lights your way. Forward two.', 15],
  ['Shōnai', 'From three to five, on clear autumn mornings, a tanuki, a raccoon dog, drums on its belly. It is the blacksmith, up early, blowing on his fire.', 'Up early. Forward one.'],
  ['Told in Aomori', 'A crash in a temple at midnight. The abbot goes looking with a spear, the monks with a rolling pin and fire tongs. A guest had fallen off the veranda.', 'Say nothing. Forward one.', 13.6],
  ['Mito', '“Sir!” calls a fox in the dark wood. A man throws it his party food, bit by bit, until it is gone. It is a woman he knows, afraid to walk alone.', 'Fetch the next player behind you.'],
  ['Gunma', 'An umbrella rolls about the school yard, and there is no wind. Nobody dares go near it. The headmaster looks inside. A snake.', 'Jump. Forward two.'],
  ['Hanzawa', 'It has no head. It comes only in the afternoon, and only in fine weather, and people bring their lunch. It is sunlight through pines, on a white wall.', 'Wait for the sun. Miss a turn.'],
  ['Hachiōji', 'A man takes a pheasant out of a hunter’s net and leaves his fish instead. The hunter finds a fish in the woods. A miracle! Build it a shrine, says the medium.', 'Swap places with anybody.'],
  ['Hakone', 'A goblin on the mountain top waves a red cloth, and a whole hunting party runs home. He is a robber. He thought that the guns had come for him.', 'Everybody else goes back one.'],
  ['Yokohama', 'A night watchman walks through the dark shop and meets a ghost. He faints. It is himself, in the glass.', 'Lie down. Miss a turn.'],
  ['Kujūkuri', 'A giant stands on the sea. When you walk, he walks. When you lift your arm, he lifts his. He is you, thrown on the fog by your own lantern.', 'All copy you till your next turn.'],
  ['Yotsuya', 'A ball of fire hangs in the top of the temple tree. At three in the morning two detectives catch a man who has a lit watermelon on a pole.', 'Told off. Back one.'],
  ['Ginza, Tokyo', 'Gold chinks in the dark, all night, every night. Did somebody die for money here? No. It is a miser, counting his. He does it until dawn.', 'You have won.'],
];
export function board(side) {
  const L = side === 'L', ox = L ? 10 : -322, oy = 18, here = x => (L ? x < 322 : x >= 322), b = [];
  b.push(fol(L ? 'The youngest begins.' : 'One die, and one small button each'), pic(`n08-board-${side}`, L ? 10 : 0, 18, 322, 447, { fold: true }));
  const num = (n, x, y, big) => set(String(n), x + ox - 3.8, y + oy - (big ? 5.1 : 4.25), 7.6, 10, big ? 23 : 18.5, { color: CREAM, align: 'center', leading: 1 });
  B.stop.forEach(([x, y], i) => here(x) && b.push(num(i + 1, x, y, i === 23)));
  B.card.forEach(([x, y, w], i) => {
    if (!here(x)) return;
    const X = x + ox, Y = y + oy, [p, t, r, z] = G[i];
    b.push(num(i + 1, x + 7.2, y + 7.2), set(p, X + 13.4, Y + (z ? 3.8 : 3.2), w - 28, 8, z || 16.5, {}));
    if (i < 23) b.push(text(t, X + 2.6, Y + 14.6, w - 4.6, 24.5, 1, { size: 10.9, leading: 1.22, hyphens: true }), note(r, X + 2.6, Y + 39.2, w - 4.6, 5, { size: 9.2, color: RED, weight: 700 }));
    else b.push(text(t, X + 2.6, Y + 14.6, 66, 29, 1, { size: 12.6, leading: 1.24 }), note(r, X + 74, Y + 4.4, 60, 6, { size: 12, color: RED, weight: 700 }),
      text('But only if you land on it exactly. One too many: go back to 23. Two: 22. Three: 21. Four: 20. Five too many: right back to 11. This rule is not ours. Hiroshige printed it on a board in 1855.', X + 74, Y + 14.6, 98, 29, 1, { size: 12.6, leading: 1.24 }));
  });
  if (L) b.push(
    head(['Twenty-four ghosts', 'haunt this map.', 'One is a watermelon.'], 18, 20, 220, 98, { color: CREAM, leading: .985 }),
    set('Start', 182 + ox - 8, 396 + oy - 2.7, 16, 6, 11.5, { align: 'center', color: RED }),
    set('How to play', 21, 374, 90, 10, 24, {}),
    text(['Two to six players, one die, and a small button or a grain of rice each. The youngest begins.', 'Throw, move, and read the ghost aloud. Then do what the red line says. If a red line or the finish sent you there, read, but stay where you are. Nobody to fetch? Nothing happens.', 'In Japan a game like this is called a sugoroku. It comes out at New Year.', 'The black islands are the board. Okinawa lies off the sheet.'], 21, 385, 92, 76, 1, { size: 13, leading: 1.28, gap: .35, indent: false }));
  else b.push(
    pic('n08-watchman', 516 - 322 + 5, 18 + 66, 114, 122.59),
    text(['Inoue Enryō was a philosopher, and people called him Doctor Monster. He went all over Japan collecting ghosts, to find out what they were. In 1914 he put 130 items into a book for children who were “lost among ghosts”. A few he had seen himself. Most he was told, or had from newspapers.',
      'This is the watchman of Yokohama (21), from the book. “The ordinary ghosts of this world,” Inoue wrote, “are mostly, I think, of this kind.”'], 452 - 322 + 4, 18 + 204, 180, 49, 2, { size: 15.6, leading: 1.27, gap: 6 }));
  return b;
}
