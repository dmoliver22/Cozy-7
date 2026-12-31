import { fol, head, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/B, story 2 and R4. 雪華図説 (1832, with the snow of January 1833 added), NDL 2536975, every frame read; Nakaya Ukichirō's essay of 1939; NDL on Doi; Kōda pp. 334–335.
// 86 crystals counted on the pages. Not "the first in the world"; not "a Dutch microscope". The cold years were the famine years (NDL); the snow did not cause the famine. "Eight of his men": Kōda's list.
export default [
  fol('Two minutes, and hold your breath.'),
  head(['After twenty years of catching snowflakes,', 'the lord had to catch a rebel.'], 10, 283, 312, 90, { leading: .98 }),
  pic('n11-snow', 10, 18, 312, 261.9),
  text(['He leans over the snow with a lens, and he does not breathe. It is 4 February 1832, the third day of the New Year. Doi Toshitsura is lord of the castle town of Koga, and he has put a piece of black satin out in the cold.',
    'The instructions are in his book. “As the flakes fall, catch them on it.” Then: “While you look, hold back your breath, keep off the warmth of your hand, and lift them with fine tweezers.”',
    'He caught five kinds that day. Between his duties, whenever it snowed, he had been doing this for almost twenty years. Here is every crystal he drew for the book, all eighty-six, in his own order. The last thirty-one, after the note in red, all fell on one day. “The flowers were very clear,” it says.',
    'In 1939 the snow scientist Nakaya Ukichirō held twenty-two of the drawings against his own photographs. Most, he found, were extremely true to life.',
    'Those cold years were hungry years. In 1837 a rebel called Ōshio set fire to Osaka (page 10), and the governor of Osaka castle was the lord of Koga. He sent eight of his men to the house where Ōshio was hiding, with an order: if at all possible, take him alive. They could not.',
    'Three years later he brought out ninety-seven more snowflakes.',
    'The last page of the first book has six frames. He filled three, and left three empty.'], 10, 343, 312, 116, 4, { size: 16.8, leading: 1.35, gap: 7 }),
  note('From Sekka zusetsu, National Diet Library, Japan. The book also has twelve crystals copied from a Dutch one, which are left out here.', 10, 460, 312, 5),
];
