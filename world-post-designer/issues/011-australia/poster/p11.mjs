import { fol, head, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// State Library of Queensland (OM81-120 and its story page), Queensland Museum (tank H43028, through the Queensland Historical Atlas), Queensland Heritage Register 600421 (wording by search). Notes: research_notes/F, story 1, and R, hole 2.
// Not to say: that anyone killed her; a number of dead in the reprisals; "near dead with thirst"; days at sea (the sources differ); what the diary says of Ah Sam's death; why the men attacked.
const T = [
  'At the end of September 1881 Mary Watson, about 21 years old, was on Lizard Island, off the north of Queensland. With her were her son Ferrier, who was four months old, and two Chinese workmen, Ah Leong and Ah Sam. Her husband had sailed away to fish for sea cucumbers. There was no boat.',
  'The island already belonged to somebody. To the Dingaal people it is Jiigurru, a sacred place. Aboriginal men from the mainland killed Ah Leong and wounded Ah Sam with spears. Mary Watson fired a gun at them. Then she had to find something that would float.',
  'She found the iron tank that sea cucumbers were boiled in. It was half of a ship’s water tank, 130 centimetres long. All three got in and rowed it out to sea.',
  'For days they drifted over the Great Barrier Reef. They landed on one island after another, and on none of them could they find water. She had left her diary in the house, so she wrote on loose sheets. This is the last one. Even the month is wrong. It is October, and she writes September.',
  'All three died of thirst.',
  'The colonists took revenge. In the words of the State Library of Queensland, there were attacks “on Aboriginal people in the area, resulting in numerous deaths”. No official count is known. So people were killed for the death of a woman whom nobody had killed.',
  'The tank is in a museum now. In 1886 the town of Cooktown put up a monument to Mary Watson. It is a drinking fountain.',
];
export default [
  fol('The Great Barrier Reef, October 1881'),
  head(['Mary Watson went to sea in a cooking pot', 'with her baby and a wounded man.'], 10, 20, 312, 60, { leading: 1.04 }),
  text(T, 10, 77, 166, 237, 2, { size: 17, leading: 1.4, gutter: 7 }),
  pic('k11-diary', 182, 79, 140, 224.6),
  pic('k11-tank', 10, 318.6, 312, 146.4),
  pic('k11-watson', 21, 333, 81, 116.7),
  set(['“Still all alive. Ferrier much better', 'this morning, self feeling very weak.', 'I think it will rain today …', 'Ferrier more cheerful …', 'Have not seen any boat …', 'No water. Nearly dead with thirst.”'], 112, 329, 204, 92, 35.5, { color: CREAM, leading: 1.15 }),
  note(['We have left out some words. One line, almost rubbed out, is about Ah Sam. We think that it says: “Ah … to die, have not … since 9”.', 'The black shape is the tank, drawn at about a quarter of its real size. Three people sat in it. Mary Watson’s last page and her portrait by Louis Buderus: State Library of Queensland.'], 112, 421, 200, 28, { size: 11, color: CREAM }),
];
