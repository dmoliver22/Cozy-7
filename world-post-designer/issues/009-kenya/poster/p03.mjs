import { fol, flood, head, set, text, rule, RED, WHITE } from '../../../scripts/poster-kit.mjs';
const T = { size: 11, leading: 1.31 }, X = 214, W = 108;
export default [
  fol('Six things. All true.'),
  head('You will tell someone one of these tonight.', 10, 17, 312, 28, { color: RED }),
  rule(10, 47, 312),
  set('A lion was tearing off the roof. The clerk below sent this.', 10, 49.5, 196, 66, 63),
  flood(X, 50.5, W, 26, RED),
  set('Lion fighting with station. Send urgent succour.', X + 4, 53, W - 8, 22, 25, { color: WHITE, leading: 1 }),
  text(['One night on the new railway, a lion that had taken to eating the staff climbed on to the roof of Kimaa station and began to tear off the corrugated iron. The telegraph clerk was in the room underneath. He sat down at his instrument and sent those seven words to the Traffic Manager.',
    'The lion cut its feet badly and gave up. Colonel Patterson, who tells the story, does not give the clerk’s name.'], X, 80, W, 50, 1, T),
];
