import { fol, head, text, note, pic, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/D, story 3. Kinoshita Naoe, who held him as he died: 臨終の田中正造 (1933), 政治の破産者・田中正造, 大野人 (all aozora.gr.jp, read). The government's answer: June 1892, printed there.
// One night in custody. The forty days were for the yawn. Nobody knows that the Emperor read the paper. The mine paid some villages from 1893 and undertook to fit collectors: not on the page, but do not deny it.
const F = { font: 'label', size: 10.5, leading: 1.32, color: CREAM };
export default [
  fol('Three minutes. Look at him first.'),
  pic('n13-tanaka', 10, 18, 312, 447),
  pic('n13-mad', 15, 25, 60, 60), note('Mad. The writer who drafted his petition put this word in. He crossed it out.', 16, 88, 48, 26, F),
  pic('n13-utter', 257, 25, 60, 60), note('Utter. He wrote this over it, so that he begged pardon for his “utter foolishness”.', 266, 88, 50, 26, F),
  head(['He ran at the Emperor’s carriage, ready to die.', 'They sent him home.'], 18, 296, 296, 66, { color: CREAM, leading: .96 }),
  text(['For ten years Tanaka Shōzō had stood up in Japan’s first parliament and said the same thing. The copper mine at Ashio was poisoning the river Watarase, and killing the fields beside it. The government agreed that the mine was one cause. It did not think that a reason to close it.',
    'In October 1901 he gave up his seat. On 10 December he sat in a room near the parliament with a petition to the Emperor. A journalist had written it for him overnight. It said that the whole land was now a waste of yellow reeds.',
    '“You mustn’t tell lies,” said Tanaka, and picked up a brush. Some places were a waste, he wrote. Others were not so bad.',
    'He was still correcting when a boy opened the door. The Emperor was coming. Tanaka ran out and into the road, holding up the paper. “I have a request!” A guard turned his lance on him. Tanaka’s bad legs gave way, the horse went down as well, and the carriage drove on.',
    'They kept him for one night and let him go. The government had decided that he was mad, and nobody has to listen to a madman.',
    'Eight days later he wrote to his wife, Katsu. “I was to have died on the 10th,” he told her. “That I am alive today is a mistake.” If the horse had not fallen, he said, there would have been no mistake.',
    'So he used it. The next summer a court gave him forty days in prison, for yawning while the prosecutor spoke. He went to live in Yanaka, a village that was to be cleared to hold back the floods. When the last houses there were pulled down, somebody asked him to write on a fan. “Hardship enters its finest stretch,” he wrote, and roared with laughter.',
    'He died on 4 September 1913, in a farmer’s house. All he had with him was a straw hat and a beggar’s bag. The next night his family sat in a circle and untied the string. A small New Testament. A diary. A few paper handkerchiefs.'], 18, 366, 296, 92, 4, { size: 12.8, leading: 1.31, gap: 7, color: CREAM }),
];
