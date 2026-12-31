import { fol, head, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Source: WS 783, pp. 16-18, 34-39 (see page 4). Fourteen dead at Croke Park, the youngest, Jerome O'Leary, ten: gaa.ie/bloodysunday. The plan and "not one of the many witnesses examined corroborated it": Report of the Labour Commission to Ireland (1921), pp. 41-42.
// The other side: Dublin Castle said the police were fired on first; the military inquiry said "civilians unknown" had begun, and also that the police fired without orders.
// The naked player in the newspapers: his words. We have not found the report: say so on page 16. Black and Tans or Auxiliaries: he did not know which; we write "police".
// Not to say: that Conway died under Ryan's name; that he took it as thanks. "Kit Ryan" in Dublin, about 1922-24: Ua Cearnaigh, 1987, from his father, Conway's best friend. Jarama: Jim Prendergast, who was beside him; hit on 12 February, dead by the next morning.
const T = { size: 15.3, leading: 1.31, gap: 5 };
export default [
  fol('“Take him out and shoot him!”'),
  head(['Then the footballer was marched', 'out naked, to be shot.'], 10, 19, 312, 56, { leading: 1.05, maxSize: 70 }),
  pic('n04-wall-R', 0, 78, 322, 176, { fold: true }),
  note(['The man in red had no clothes on. His name was Thomas Ryan.'], 10, 257, 312, 6, { size: 10 }),
  text(['Ryan was a wanted man. He got over the wall and into a house, and the police broke in the door. “There is one of the … Tipperary assassins!” somebody said. “Take him out and shoot him!” They cut his shorts and stockings off him with bayonets.',
    'An officer stopped them. Shoot him in the football ground, he ordered, with the rest of the team. It was not mercy, Ryan thought. The man “wanted to be tidy”.',
    'So they marched him back along the road, through the running people, naked. A man with his hands up threw him a coat. He was hit with a rifle butt for it, and Ryan was not allowed to keep the coat. In the ground they stood him against the wall with his team, and a firing party took its place in front of them.',
    'An officer told them the terms. For every shot or struggle while the crowd was searched, two of them would be shot. So their lives hung on how thousands of frightened people behaved. The search ended, and they were still alive. The police found no weapon in the players’ clothes. They took their money, and let them go.',
    'That winter Ryan’s men attacked a police barracks. He put Conway in the most dangerous place, with men behind him who would shoot him if he played false. Conway showed them, Ryan said, “how a man should behave under fire”. After that he was the one who taught the others to shoot.',
    'In December 1936 Conway went to Spain, to fight against Franco. He was killed the next February, on a hill near Madrid, at the head of three companies.',
    'Ryan told most of this in 1953, to an officer who was collecting memories for the State.', 'There is one thing more. Once, in the 1920s, Conway had to hide in Dublin, and needed a false name. He called himself Kit Ryan.'], 10, 269, 180, 196, 2, T),
  pic('n05-plan', 199, 269, 123, 104.6),
  note(['The ground, from the Labour commission’s report, 1921. The red line is the railway wall. 1, a man was shot here. 2, a boy, out of a tree. 3, somebody else was killed here.'], 199, 375, 123, 15, { size: 9.6 }),
  set(['“The newspapers …', 'made reference to', 'a naked player.', 'I was the one they', 'referred to.”'], 199, 392, 123, 73, 38, { color: RED, leading: 1.07 }),
];
