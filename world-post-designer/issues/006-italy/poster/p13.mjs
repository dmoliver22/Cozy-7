import { fol, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Primorski dnevnik, Trieste (the Slovene daily), seventy years on, quoting its own report of 14 August 1950 (telegrams, half past eight, the sea of heads, butter and eggs, police cars, "quiet and desolate"); euro-go.eu in Italian, Slovene and English (the border of 1947, 6 August, shutters, sorghum brooms, brooms on shoulders, 1955); A. Cattunar, Storicamente 5 (2009), art. 26, pp. 14 and 54 (A. M., born in Gorizia in 1930: the move along via San Gabriele, "la frontiera l'hanno fatta gli altri"). Notes: research_notes/new-look/C, story 1.
// Not to say: a number of people; anything about what the guards felt; that the brooms were the only thing; the cemetery with heads and feet.
const P = [
  'It was half past eight on a Sunday morning, at a barrier on the edge of Gorizia, in the far north-east of Italy. On each side stood a crowd, loaded with presents. The guards began to read names from a list. Then the barrier opened, and the crowd did not wait for its names.',
  '“In a moment nobody saw the border or the border guards any more,” wrote a Slovene newspaper in Trieste. “The whole crowd flowed into one single sea of heads and bodies.” They cried and shouted and kissed.',
  'Three years before, after the war, a new border had been drawn here. The town stayed in Italy. The country round it, and half of many a family, was now in Yugoslavia, and almost nobody was allowed across. One girl’s family moved house along their own street, and lived in another country. “The border,” she said sixty years later, “was made by others.”',
  'Then, for one Sunday in August, people were let up to the barrier to meet. Not many came. But all the next week letters and telegrams poured into the post office, mostly with the same words: “Come on Sunday, 13 August, to the block at the Red House.” They came from as far away as Rome, and on the other side from as far as Vojvodina.',
  'And since they were there, they went shopping. It was a Sunday, but all over town the shutters flew up. One of the things that people wanted most was a plain broom, because at home brooms were hard to get. They did not have enough lire, so they paid with what they had carried over: butter, chickens, brandy, eggs. Some dealers asked a whole kilo of butter for one broom, though it was worth half of that.',
  'But most of them hurried to the houses of friends and relatives, or sat down at an inn with a cold beer, until police cars drove round and saw them back to the barrier. Seventy years on, some old people still remembered how the guests marched back, with the brooms on their shoulders.',
  'The border closed. That evening, the paper wrote, the town was quiet and desolate again. It was five years before the neighbours could come and go, with a pass. But on both sides the day still has the same name. It is the Sunday of the Brooms.',
];
export default [
  fol('Gorizia, 13 August 1950. A Sunday.'),
  pic('n13-brooms', 10, 82, 312, 262),
  set(['One Sunday a crowd from Yugoslavia', 'burst into Italy, hugged their', 'families and bought brooms.'], 10, 20.5, 312, 76, 58.5, { leading: 1.07 }),
  text(P, 10, 348.5, 312, 116.5, 4, { size: 13.75, leading: 1.3, indent: true, gutter: 6 }),
];
