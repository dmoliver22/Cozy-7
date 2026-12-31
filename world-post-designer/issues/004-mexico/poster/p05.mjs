import { fol, head, set, text, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
// Sources: as page 4. Leonila Vázquez Alvízar died on 13 April 2025, aged 89 (Crónica, N+, El Siglo de Torreón, Animal Político: seen as search summaries, all agreeing). Fewer than twenty at a time, and milk, biscuits and tuna: Norma Romero in El Buen Tono, June 2026 (search summary). National Human Rights Award 2013 (Wikipedia). "Never stops": a kind driver slows down (thesis p. 24); we do not say "never".
const T = { size: 16.2, leading: 1.34, gutter: 7 };
export default [
  fol('How to feed a train'),
  set(['She gave it to a train.'], 10, 17, 312, 41, 82),
  pic('m04-reach-R', 0, 58, 322, 206, { fold: true }),
  set(['“They were hungrier', 'than I was.”'], 150, 152, 172, 40, 47, { color: '#ffffff', leading: 1.0 }),
  text(['So another daughter, Norma, went to the market in Córdoba with some photographs from an old camera, and asked for what it was going to throw away. Not one stall said no. The supermarket gave its old bread twice a week, if the women washed the baking trays and swept the storerooms.',
    'The train has no timetable. The women listen for it. María Guadalupe Vázquez Meza, a student who came to write down their story, once watched Leonila’s granddaughter Sandra, who was about twelve, run to the line to feel it tremble under her feet. Then she ran back shouting. A train from the north carries nobody. This one was coming from the south.',
    'They stood along the track, five or six metres apart, with crates of bread, rice and cactus, and with water bottles tied by the necks in pairs. The first wagons went by, and nobody took anything. The men did not understand.'], 10, 273, 99.3, 191, 1, T),
  text(['Then the arms came down, all along the train. “Thank you, mother!” The women shouted back: “Don’t get down! There is more ahead!”',
    'On the last wagon was the last man. Leonila had the last crate. He stretched, and she stretched. Their fingers just touched. He had it. It had all taken less than three minutes.',
    'In 2013 Norma was given Mexico’s National Human Rights Award. Leonila died in 2025. Fewer people come on the trains now, Norma said in 2026, sometimes not even twenty. Nobody can know beforehand. So they pack milk and biscuits, things that keep, and they listen for the whistle.',
    'Once a priest came to see them, and they asked him for a Mass, beside the track. He was on his knees when Norma and her mother heard a whistle, far away, and looked at each other. It came again, nearer. The priest stopped. Was there any food for the travellers? Then he got up. “Everything must stop,” he said, “because Jesus is coming on that train, and he is hungry.”'], 116.3, 273, 205.7, 108, 2, T),
  pic('m05-bottles', 116.3, 382, 205.7, 72),
  note(['Water for the train, tied by the necks in pairs. We tell this story after María Guadalupe Vázquez Meza, who wrote it down for her degree at the National University of Mexico in 2010.'], 116.3, 455, 205.7, 9, { size: 9.2, leading: 1.3 }),
];
