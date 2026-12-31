import { fol, head, text, note, pic, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/D, story 3. Kinoshita Naoe, who held him as he died: 臨終の田中正造 (1933), 政治の破産者・田中正造, 大野人 (all aozora.gr.jp, read). The government's answer: June 1892, printed there.
// One night in custody. The forty days were for the yawn. Nobody knows that the Emperor read the paper. The mine paid some villages from 1893 and undertook to fit collectors: not on the page, but do not deny it.
const F = { font: 'label', size: 10.5, leading: 1.32, color: CREAM };
export default [
  fol('Look at him first.'),
  pic('n13-tanaka', 10, 18, 312, 447),
  pic('n13-mad', 15, 25, 60, 60), note('Mad. The journalist who wrote the petition put this word in. Tanaka crossed it out.', 16, 88, 48, 26, F),
  pic('n13-utter', 257, 25, 60, 60), note('Utter. Tanaka wrote this over it. Now he asked the Emperor to pity his “utter foolishness”.', 266, 88, 50, 26, F),
  head(['One night in jail for running at the Emperor.', 'Forty days for a yawn.'], 18, 289.5, 296, 64, { color: CREAM, leading: .975 }),
  text(['“I have a request!” An old man with bad legs ran out in front of the Emperor’s carriage, holding up a sheet of paper. A guard turned his lance on him. The old man fell, the guard’s horse fell too, and the carriage drove on. It was 10 December 1901.',
    'His name was Tanaka Shōzō. For ten years he had told Japan’s new parliament that the copper mine at Ashio was poisoning the river Watarase, and killing the fields beside it. The government agreed that the mine was one cause. It did not think that a reason to close it.',
    'So he gave up his seat, and turned to the Emperor. A journalist wrote the petition for him overnight. It said that the whole land was now a waste of yellow reeds. “You mustn’t tell lies,” said Tanaka, and picked up a brush. Some places had become a waste, he wrote. Others, he said, were not so bad. He was still correcting when a boy opened the door. The Emperor was coming.',
    'They kept him for one night and let him go. The government had decided that he was mad, and nobody has to listen to a madman. It was a word he had crossed out himself.',
    'Eight days later he wrote to his wife, Katsu. “I was to have died on the 10th. That I am alive today is a mistake.” If the horse had not fallen, he said, there would have been no mistake.',
    'He used the life he had left. The next summer a court gave him forty days in prison, for yawning while the prosecutor spoke. He went to live in Yanaka, a village that was to be cleared to hold back the floods. The summer its last houses were pulled down, somebody held out a fan for him to write on. “The hardship is just getting to the good part,” he wrote, and roared with laughter.',
    'He died on 4 September 1913, in a farmer’s house. All he had with him was a straw hat and a beggar’s bag. The next night his family sat in a circle and untied the string. A small New Testament. A diary. A few paper handkerchiefs.'], 18, 354.5, 296, 107, 4, { size: 13.5, leading: 1.31, gap: 7, color: CREAM, weight: 500 }),
];
