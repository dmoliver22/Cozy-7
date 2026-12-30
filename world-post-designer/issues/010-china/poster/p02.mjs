import { fol, flood, head, set, text, note, pic, RED, INK, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/R, story 1 with its SECOND ROUND: the Peking Gazette (Translation, North-China Herald, Shanghai), 3 September 1881; 14 January, 25 October 1882; 21 March, 6 April, 2, 4 and 29 May 1883.
// The cuttings are the printed columns themselves: 1881, p. 108 (scan 135); 1883, p. 46 (scan 73). The red lines are ours.
// What he shouted, and Zhu Guangdi's words: a book of 1917 (Qing bai lei chao), read only through search: called "a later telling". No age, no day, no fate: the file has none.
export default [
  fol('Three minutes. Stay to the last line.'),
  head(['Say you are the robber, they told', 'the boy, and you will walk free.'], 10, 18, 312, 58, { leading: 1.03 }),
  pic('n02-names', 10, 77, 312, 130),
  note(['The robber’s name, Hu Ti’an.', 'They burnt the boy until he said that it was his.'], 90, 84, 110, 11, { size: 11 }),
  note(['Below, his own name, Wang Shuwen.'], 246, 88.5, 76, 6, { size: 11 }),
  text(['Late in the summer of 1881, in the city of Kaifeng, a robber called Hu Ti’an was being tied up to have his head cut off. He began to shout. He was not Hu Ti’an, he said. He never had been.',
    'He was a farmer’s boy called Wang Shuwen, and he had run away from home. A man had taken him on as a servant. His chief duty was to carry the man’s pipe. Two nights later some men took off their coats in a lonely place and told him to mind them. Nobody told him, he said, that they were off to rob a house.',
    'The police were waiting. At dawn, out of a heavy mist, came three men running. The last was “a lad”, with a sack on his back. In it were a water pipe and a few hundred small coins. All three were seized.',
    'The same day another constable caught the real Hu Ti’an, loaded with loot. The constable wanted the loot. So the robber must go free, and somebody else must be the robber. The constable’s brother was guarding the boy, and saw that he “could be imposed upon”. When the magistrate asks, he told him, say you are Hu Ti’an, and you will get off without any trouble.',
    'The boy agreed. Then they let the robber go.',
    'In court he said the name. They beat him, and he said his own. That enraged the magistrate, who had him burnt along the spine with a stick of incense until he was Hu Ti’an again. The sentence was death.',
    'His shouting stopped the execution. Now either the great men of the province were wrong, or the boy was. For a year and a half they tried to make him Hu Ti’an. They kept him kneeling on an instrument of torture, day after day, until late in the evening.',
    'His father could tell them who he was. The magistrate of his home district, Zhu Guangdi, was told not to send him. It might cost him his post. “A life is the heaviest thing there is,” Zhu says in a later telling. He sent the father.',
    'At last Peking sent for the boy. In April 1883 the emperor’s decree was printed for all to read. The governor lost his post, and so did the director of the Yellow River. The magistrate who had burnt the boy was sent to labour on the post roads.',
    'And the boy? He had minded the robbers’ coats. A hundred blows, said the decree, and three years’ banishment. “No remission or reduction of the sentence will be allowed.”',
    'The real Hu Ti’an was still free. The police had even heard where to find him. He was in another county, “now serving under a different name”.'], 10, 216, 186, 249, 3, { size: 14.4, leading: 1.33, gap: 6 }),
  flood(202, 216, 120, 249, INK),
  note('Peking Gazette, 3 September 1881', 209, 220.5, 106, 5, { color: CREAM, size: 9.6 }),
  pic('n02-shout', 205, 225.5, 114, 76.94),
  note('6 April 1883', 209, 305.5, 106, 5, { color: CREAM, size: 9.6 }),
  pic('n02-different', 205, 310.5, 114, 78.59),
  set('“A life is the heaviest thing there is.”', 209, 393, 108, 58, 50, { color: CREAM, leading: 1.02 }),
  note('Zhu Guangdi, who sent the father. So a later book tells it.', 209, 453, 108, 6, { color: CREAM, size: 9.6 }),
];
