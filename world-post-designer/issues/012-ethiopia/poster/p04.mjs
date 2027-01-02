import { fol, flood, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: the royal chronicle of Iyasu II (Guidi, Annales regum Iyasu II et Iyo'as, 1910-12), pp. 55-80 and 99-100, page images read by us for the speech, the joke and the 380 mirrors; James Bruce, Travels, 1790, II, pp. 605-607 (Wellcome Collection, Public Domain Mark). Notes: research_notes/I, 1.
// Not to say: that the hunt for the name is history; that the mirrors made people ill (the chronicle says so); "first queen"; "thirty years" without Bruce.
const T = [
  'On the roof lay a red cloth, and on the cloth were 380 mirrors. From far off, people asked if the church was on fire. Several in the town fell ill from the glare, says the royal chronicle. The queen who put them there was Mentewab.',
  'That was not her only name. She told James Bruce, a Scottish traveller, that her husband King Bakaffa once heard a prophecy: somebody called Welleta Georgis would rule after him. So he had the name hunted for. Eleven princes died for it, says Bruce. He never found the right one. Mentewab asked him to tell her all of it again. Her answer is on the torn page.',
  'Was it true? The chronicle has no hunt in it. There she is crowned after the king is dead, because her small son asks for it. But it does say what name she was baptised with. It is the one in Bruce’s book.',
  'In December 1732 nobody was laughing. Rebels had attacked the palace at Gondar and been driven off. Now they had gone to fetch another prince from the mountain where the royal princes were kept. Some of the queen’s lords wanted to march out after them. She did not. The chronicle has her say: “I have something else, another plan, but the moment has not yet come.” And then: “I must not seem to you a weak woman. By nature I am a woman. But the gift I had from God equals that of the male of males.”',
  'So they waited. The rebels came back with their prince, and the palace grew hungry. The fighters told each other what they would like to eat. “I,” said one, called Semon, “should like some help.”',
  'It came on 31 December. She had sent for a general, and he beat the rebels. His men also burned the Muslim quarter and killed many people there. The other prince was sent back to his mountain. The bishop, who had cursed her side, was forgiven.',
  'Then the queen went back to her church. It still needed walls and a roof.',
];
export default [
  fol('Gondar, 1732'),
  flood(10, 18, 312, 447, RED),
  set(['Her church', 'was so bright', 'that people', 'fell ill from', 'looking at it'], 18, 22, 150, 124, 63, { color: CREAM, leading: 1.04 }),
  pic('e04-torn', 160, 28, 154, 61.6),
  note(['In our last issue we tore this page off just before the queen’s answer. Here is the rest of it. In 1790 “I doubt so” meant “I suspect so”, and the long f is an s.'], 163, 94, 148, 26, { size: 13.8, color: CREAM }),
  text(T, 18, 150, 296, 150, 3, { size: 15.4, leading: 1.375, color: CREAM, gutter: 8 }),
  pic('e04-mirrors', 10, 303, 312, 162),
  note(['The church’s name meant Mountain of the Sun. All 380 mirrors are here.'], 18, 298, 72, 30, { size: 13.8, color: CREAM }),
];
