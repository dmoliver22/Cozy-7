import { fol, head, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/B, story 2 and R4. 雪華図説 (1832, with the snow of January 1833 added), NDL 2536975, every frame read; Nakaya Ukichirō's essay of 1939; NDL on Doi; Kōda pp. 334–335.
// 86 crystals counted on the pages. Not "the first in the world"; not "a Dutch microscope". The cold years were the famine years (NDL); the snow did not cause the famine. "Eight of his men": Kōda's list.
export default [
  fol('Two minutes, and hold your breath.'),
  head(['The lord who hunted the rebel', 'had spent twenty winters catching snow.'], 10, 283, 312, 90, { leading: .98 }),
  pic('n11-snow', 10, 18, 312, 261.9),
  text(['On 4 February 1832, the third day of the New Year, it is snowing, and Doi Toshitsura, lord of Koga, has put something black out in the cold. He leans over it with a lens. He does not breathe.',
    'The instructions are in his book. “First lay a black satin out in the air and let it grow cold. As the flakes fall, catch them on it.” Then: “While you look, hold back your breath, keep off the warmth of your hand, and lift them with fine tweezers.”',
    'He caught five kinds that day. Between his duties, whenever it snowed, he had been doing this for almost twenty years. Here is every crystal he drew for the book, all eighty-six, in his own order. The last thirty-one, after the note in red, all fell on one day. “The flowers were very clear,” it says.',
    'In 1939 a scientist held twenty-two of the drawings against his own photographs of snow. Most were very true to life.',
    'Those cold years were also the years of the hunger on the page beside this one. By 1837 the lord of Koga was governor of Osaka castle. The maid had talked in a town that was his, and he sent eight of his men with an order: if at all possible, take him alive. They could not.',
    'Three years later he brought out ninety-seven more snowflakes.',
    'The last page of this book has six frames. He filled three, and left three empty.'], 10, 343, 312, 116, 4, { size: 16.8, leading: 1.35, gap: 7 }),
  note('From Sekka zusetsu, National Diet Library, Japan. The book also has twelve crystals copied from a Dutch one, which are left out here.', 10, 460, 312, 5),
];
