import { fol, flood, head, set, deck, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/T, THIRD ROUND (Tsinghua University news site, quoting Chao's Early Autobiography and Hu Shi's own memory) and SECOND ROUND (americantable.org, first edition of 1945).
// Hu Shi guessed. Say so. The recipe has not been cooked for this issue. Dates: NASA phases; Hong Kong Observatory's calendar for 2027.
const F = (x, d, t, b) => [set(d, x, 384.5, 40, 30, 92, { color: CREAM, leading: .9 }), note(t, x + (d.length > 1 ? 30 : 16), 391.5, d.length > 1 ? 40 : 54, 22, { color: CREAM, size: 13, align: 'left' }), text(b, x, 415, 69, 48, 1, { size: 13.2, leading: 1.29, color: CREAM })];
export default [
  fol('Come hungry. Bring a pen.'),
  head(['The guests had finished supper', 'before they heard it was a wedding.'], 10, 18, 312, 62, { leading: 1.09 }),
  text([
    'Buwei Yang, a doctor, and Yuen Ren Chao, a scholar of languages, had each got out of a marriage that their families had arranged. Now they would marry each other, with no wedding at all. The least that the law would take, said their friend Hu Shi, was two witnesses and a forty-cent stamp.',
    'Then one day Chao rang him up. Was he free for supper tomorrow? Hu Shi had a suspicion. He took a famous novel, with his own notes in it, and wrapped it beautifully, as a present. Then he wrapped it again in plain paper, in case he was wrong.',
    'It was 1 June 1921, in Peking. The other guest was a Dr Zhu. Dr Yang had cooked four dishes herself. When they had eaten, Chao took out a sheet of paper, written by hand, and said how honoured they would be if their two guests would sign it. And so they were married.',
    'Some four hundred friends got a notice in the post. By the time this reaches you, it said, we shall have been married, at three o’clock in the afternoon. (At three o’clock they were at the post office, sending it off.) One went to Wisconsin, where an astronomer pinned it up at his observatory.'],
    10, 84, 312, 75, 4, { size: 14.4, leading: 1.31, gutter: 6 }),
  pic('n14-eggs', 10, 163, 312, 84),
  head('He could cook one dish, and for six eggs he needed [red]seven.[/]', 10, 249, 312, 20),
  text([
    'In 1945 Dr Yang Chao, as she now was, published a cookbook in New York. In all of it she let her husband have one recipe, stirred eggs, “the only dish my husband cooks well”. He wrote it like a professor. Open the eggs, he says, by knocking one against another. But when two eggs collide only one of them breaks. So for six eggs you will need a seventh, to break the sixth.',
    'How do you know when it is good? “Observe the person served.” He should utter “a voiced bilabial nasal consonant with a slow falling intonation”. That is a linguist’s way of writing Mmm.'], 10, 271, 150, 82, 2, { size: 14.8, leading: 1.31, gutter: 6 }),
  note('How to Cook and Eat in Chinese, by Buwei Yang Chao. The eggs are drawn at their actual size.', 10, 354, 150, 5),
  set('Now you. Six eggs and tomatoes, for four', 172, 270, 150, 11, 25, {}),
  text([
    '7 eggs (the seventh goes back in the box) · 600 g ripe tomatoes · 1 spring onion · 3 tablespoons of oil · 1 teaspoon of salt · 2 teaspoons of sugar · rice',
    'Break six eggs with the seventh, and beat them with a third of the salt. Cut the tomatoes into wedges. Heat two tablespoons of oil until it shimmers, pour in the eggs, push them about in big soft pieces, and take them out when they are just set. In goes the last of the oil, then the tomatoes (stand back, they spit), the sugar and the rest of the salt. Give them four or five minutes, until they swim. Put the eggs back for half a minute. Scatter the onion. For the very young, the old, or anyone pregnant, cook the eggs right through.'], 172, 282, 150, 77, 2, { size: 13.6, leading: 1.3, gutter: 6 }),
  flood(10, 367, 312, 98, RED),
  set('Four reasons to go out on a Friday this October.', 15, 370, 302, 14, 34, { color: CREAM }),
  ...F(15, '8', 'The ninth day of the ninth month', 'Climb a hill. China has done it on this day for well over a thousand years. Wang Wei, a homesick boy, once pictured his brothers up there, each wearing a scented sprig, and one brother short. So ring up the one who is missing.'),
  ...F(91, '15', 'The full Moon, with a friend', 'Look east at sunset, wherever you are, and it will be coming up. The bright star beside it all night is no star. It is Saturn.'),
  ...F(167, '22', 'Shooting stars, after midnight', 'They are dust from Halley’s Comet. Half a Moon will be in the way, so stand where a house or a tree hides it.'),
  ...F(243, '29', 'Winter coats for the dead', 'The first day of the tenth month. In the north of China, people burn paper clothes, so that their dead will be warm this winter.'),
];
