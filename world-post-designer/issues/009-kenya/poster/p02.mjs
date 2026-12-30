// Sources: research_notes/V1; R. Press, Ripples of Hope, pp. 233-237; Ukombozi Review, 26 January 2023, reading the newspapers of March 1992 (the covered faces, the mother of seventy and her words, 52 names, June);
// The Standard, 9yrs-old piece 2001261426 (the curse; the first mothers' sons; "released by January 19, 1993"); Amnesty International AFR 32/03/93, 20 January 1993 (the four, the chain). All read.
import { fol, head, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
export default [
  fol('Three minutes. Stay to the last line.'),
  head(['When the police charged,', 'mothers took off their clothes.'], 10, 17, 312, 86, { leading: 1.08 }),
  pic('n02-candles', 10, 101, 312, 186),
  note('Fifty-two candles, one for each name on the mothers’ list. Drawn by The World Post.', 10, 287.5, 312, 6),
  text([
    'Monica Wamwere began to sing. She was standing under a borrowed canopy in Uhuru Park, in the middle of Nairobi, with a dozen or so other women, and when she smiled you could see that most of her front teeth were gone. Round the women sat a ring of young men with their arms locked together. Round the men stood the riot police. It was Tuesday 3 March 1992, and some of the women had not eaten since Friday.',
    'They wanted their sons. The sons had asked for reform in a country where, until three months before, the president’s party had been the only one allowed. Some had been tortured in the basement of a government building across the street. Three mothers had begun it, Monica Wamwere and two others, because their sons were charged with treason and might hang.',
    'On the Friday they had taken the Attorney General a list of fifty-two names. He told them to go home and wait. They walked to the park, sat down and stopped eating. When it got dark they lit a candle for each prisoner. People came just to stare, said Wangari Maathai, who sat with them: “Look at this bunch of crazy women who are sleeping outside!” Then the strangers began to stand up, one after another, and tell what had been done to them in the cells.',
    'On the Tuesday the police charged. Tear gas came into the tent. The ring of men fell back on top of the women. Maathai was taken to hospital, unconscious. And some of the mothers took off their clothes.',
    'Among the Kikuyu, when an old woman bares herself in anger at a man who has wronged her, she lays a terrible curse on him. The policemen knew it. They covered their faces, the newspapers said, and fell back.',
    'One mother of seventy was still on her feet, half dressed. Two policemen had their guns on her. She put up both her hands in a victory sign. “Shoot me, so that you are happy,” she shouted. “But know that the will to justice breaks even the sturdiest bow.”',
    'A clergyman told the papers that it was “immoral and shameful”. Late that night armed policewomen drove the women home, to towns and villages far away. Within a week they were back. They chained their hands together, and Maathai’s with them, and led a huge procession through the streets. Then they moved into the basement of the cathedral beside the park, and stayed for eleven months.',
    'In June the prisoners began to come out. The three mothers who had started it were still waiting. On 19 January 1993, without any warning, the state dropped its case, and their sons were free. One of them, Rumba Kinuthia, was ill in hospital, where he had been chained to the bed every night. They took off the chain.',
  ], 10, 297, 312, 128, 4, { size: 12.6, leading: 1.3 }),
  head('“Shoot me, so that you are happy.”', 10, 426, 312, 39, { color: RED }),
];
