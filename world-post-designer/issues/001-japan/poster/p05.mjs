import { fol, set, text, note, pic, INK } from '../../../scripts/poster-kit.mjs';
export default [
  fol('It is still 2 March 1657.'),
  pic('n04-gate-R', 0, 18, 322, 306.1, { fold: true }),
  set(['Then somebody shouted', 'that they had escaped.'], 10, 327, 312, 62, 83, { leading: 1.05 }),
  text(['Crowds were pushing carts and chests to the Asakusa gate. Beyond it lay open ground, and safety.',
    '“By what devil’s work we cannot tell,” says a book of 1661, there was a cry: “The prisoners have broken out! Do not let them escape!” And the great gate was slammed shut.',
    'Those in front tried to pull out the bar. But the baggage was heaped against the doors, and behind it the crowd pressed on. So people climbed the wall and jumped, until the moat was “like level ground”. The book says that 23,000 died there. It is the only one that counted.',
    'And the prisoners? When the fire was out, they came to the temple, as they had promised. “You are truly men of honour,” said Ishide. “How could I kill men who keep faith?” He went to the shogun’s councillors, and their lives were spared.',
    'All but one. A man with a grave crime behind him had thought it a stroke of luck, and run home. His neighbours wondered why such a man was free. They took him back to Edo, and he was put to death.'], 10, 393, 312, 62, 4, { size: 14, leading: 1.27, gap: 7 }),
  note('Pictures: Asai Ryōi, Musashi abumi, 1661. National Diet Library, Japan. The flames are printed in red by The World Post. The man with the staff is not named; he is probably Ishide.', 10, 456, 312, 6),
];
