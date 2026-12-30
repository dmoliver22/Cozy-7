import { fol, flood, head, set, deck, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/T, THIRD ROUND (Tsinghua University news site, quoting Chao's Early Autobiography and Hu Shi's own memory) and SECOND ROUND (americantable.org, first edition of 1945).
// Hu Shi guessed. Say so. The recipe has not been cooked for this issue. Dates: NASA phases; Hong Kong Observatory's calendar for 2027.
const F = (x, d, t, b) => [set(d, x, 384.5, 40, 30, 92, { color: CREAM, leading: .9 }), note(t, x + (d.length > 1 ? 30 : 16), 391.5, d.length > 1 ? 40 : 54, 22, { color: CREAM, size: 13, align: 'left' }), text(b, x, 415, 69, 48, 1, { size: 13.2, leading: 1.29, color: CREAM })];
export default [
  fol('Come hungry. Bring a pen.'),
  head(['Two friends came to supper.', 'It turned out to be the wedding.'], 10, 18, 312, 62, { leading: 1.09 }),
  text([
    'Buwei Yang, a doctor, and Yuen Ren Chao, a scholar of languages, had each got out of an engagement that their families had made. Now they would marry each other, with no wedding at all. The least that the law would take, said their friend Hu Shi, was two witnesses and a forty-cent stamp.',
    'Then one day Chao rang him up. Was he free for supper tomorrow? Hu Shi had a suspicion. He took a famous novel, with his own notes in it, and wrapped it beautifully, as a present. Then he wrapped it again in plain paper, in case he was wrong.',
    'It was 1 June 1921, in Peking. The other guest was a Dr Zhu. Dr Yang had cooked four dishes herself. When they had eaten, Chao took out a sheet of paper, written by hand, and said how honoured they would be if their two guests would sign it. And so they were married.',
    'Some four hundred friends got a notice in the post. By the time this reaches you, it said, we shall have been married, at three o’clock in the afternoon. (At three o’clock they were at the post office, sending it off.) One went to Wisconsin, where an astronomer pinned it up at his observatory.'],
    10, 84, 312, 75, 4, { size: 14.4, leading: 1.31, gutter: 6 }),
  pic('n14-eggs', 10, 163, 312, 84),
  head('To break six eggs, the professor needed [red]seven.[/]', 10, 248.5, 312, 21),
  text([
    'In 1945 Dr Yang Chao, as she now was, published a cookbook in New York. In all of it she let her husband have one recipe, stirred eggs, “the only dish my husband cooks well”. He wrote it like a professor. Open the eggs, he says, by knocking one against another. But when two eggs collide only one of them breaks. So for six eggs you will need a seventh, to break the sixth.',
    'How do you know when it is good? “Observe the person served.” He should utter “a voiced bilabial nasal consonant with a slow falling intonation”. That is a linguist’s way of writing Mmm.'], 10, 271, 150, 82, 2, { size: 14.8, leading: 1.31, gutter: 6 }),
  note('How to Cook and Eat in Chinese, by Buwei Yang Chao. The eggs are drawn at their actual size.', 10, 354, 150, 5),
  set('Now you. Six eggs and tomatoes, for four', 172, 270, 150, 11, 25, {}),
  text(['7 eggs (six to eat)', '600 g of ripe tomatoes', '1 spring onion', '3 tablespoons of oil', '1 teaspoon of salt', '2 teaspoons of sugar', 'Rice'], 172, 283, 52, 60, 1, { size: 13.6, leading: 1.42, indent: false, gap: 0, weight: 600 }),
  text(['Break six eggs with the seventh. Beat them with a third of the salt. Chop the tomatoes.',
    'Heat two spoons of the oil until it shimmers. Pour in the eggs, push them about, and take them out just set.',
    'In go the last of the oil, the tomatoes (they spit), the sugar and the rest of the salt. Five minutes.',
    'Put the eggs back for half a minute. Add the onion. For anyone very young, old or pregnant, cook the eggs right through.'], 230, 283, 92, 78, 1, { size: 13.4, leading: 1.28, indent: false, gap: 0.35 }),
  flood(10, 367, 312, 98, RED),
  set('On Friday 22 October a little of Halley’s Comet will fall.', 15, 370, 302, 14, 34, { color: CREAM }),
  ...F(15, '8', 'The ninth day of the ninth month', 'Climb a hill. China has done it on this day for well over a thousand years. Wang Wei was seventeen, and far from home, when he wrote the poem below. So ring up the one who is missing.'),
  ...F(91, '15', 'The full Moon, with a friend', 'Look east at sunset, wherever you are, and it will be coming up. The bright star beside it all night is no star. It is Saturn.'),
  ...F(167, '22', 'Shooting stars, after midnight', 'They are dust from Halley’s Comet. Half a Moon will be in the way, so stand where a house or a tree hides it.'),
  ...F(243, '29', 'Winter coats for the dead', 'The first day of the tenth month. In the north of China, people burn paper clothes, so that their dead will be warm this winter.'),
  deck(['Alone, a stranger in a stranger’s land,', 'on every feast day I miss them twice as much.'].join('\n'), 91, 446, 108, 17, 15.5, { color: CREAM, leading: 1.3 }),
  deck(['Far off, I know, my brothers climb the hill.', 'Each wears a sprig of dogwood. There is one too few.'].join('\n'), 200, 446, 119, 17, 15.5, { color: CREAM, leading: 1.3 }),
];
