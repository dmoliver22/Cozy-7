import { fol, flood, head, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: W. R. Wilde, Narrative of a Voyage (1844), p. 204, read on the page; E. W. Lane, Modern Egyptians I (1836), p. 246; Clot Bey, Apercu II (1840), pp. 239-245; J. A. St John, Egypt and Mohammed Ali (1834), I p. 191, II p. 175; Khaled Fahmy, "The Nation and Its Deserters", IRSH 43 (1998), pp. 431-432, from the state archives. Notes: research_notes/new-look/B, story 3.
// "Ordered" drowned (6 May 1830), not drowned. 1848 was about a school. Who made the joke, and which finger the boy lost, is not said. No wound is drawn. No single picture of "all Egypt".
const T = { size: 17, leading: 1.31, gap: 5, color: CREAM, weight: 500 };
export default [
  fol('The hand is drawn at its real size.'),
  flood(10, 18, 312, 447, INK),
  head(['To keep their sons,', 'mothers cut off'], 18, 26, 296, 98, { color: CREAM, leading: 1.0 }),
  head(['this finger.'], 18, 124, 146, 44, { color: RED, leading: 1.0 }),
  pic('n12-hand', 166, 118, 150, 347),
  note(['Lay your right hand here.'], 196, 440, 96, 10, { size: 12, color: INK, align: 'center' }),
  text(['Early in 1838 a boy was working in the garden of a hotel in Cairo. He was ten at most. As a joke, somebody told him that the Pasha’s officers were coming. He ran for a trowel and set it on his finger, and his sister, who was younger still, chopped it off with a stone. He held it up like a trophy. He never made a sound, wrote a guest at the hotel, William Wilde, later the father of Oscar.',
    'Even children knew what officers came for. Muhammad Ali Pasha, who ruled Egypt, was building a new army out of peasants. Soldiers fell on a village and led the men away tied, their mothers walking behind them, wailing.',
    'A soldier needed a forefinger for the trigger, front teeth to bite the cartridge open and an eye to aim. So those were what the villages destroyed. Many men did it to themselves. Old women did it for a living. Often, wrote the Pasha’s own French doctor, it was the mothers.',
    'In 1828 the Pasha ordered that wives and mothers who helped should hang at the entrance to their village. In 1830 a woman put out the eyes of two men, a deserter and her own son. The Pasha ordered her drowned in the Nile. The deserter went to prison. The son was pardoned.',
    'Then maiming stopped helping. Men without fingers were sent to a gunpowder store. Men without front teeth were taken anyway: the manual, said the Pasha, did not say which teeth must bite the cartridge.',
    'In 1848 one more mother cut off her son’s finger. This time it was not the army that wanted him. He was to go back to one of the Pasha’s schools. She was given two hundred lashes.'], 18, 178, 146, 282, 2, T),
];
