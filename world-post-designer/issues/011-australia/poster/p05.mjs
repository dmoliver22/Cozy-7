import { fol, flood, head, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Van der Graeff's journal: WA Museum Report 316 (Dutch text) and 315 (English); Steijns's journal: Report 319, spread 13, read on the scan. Notes: research_notes/D, story 1. The English here is the paper's own, from the Dutch.
// Not to say: sentenced to death; thirst; lovers; ages; names of islands; "first ship built in Australia"; 82 or 88 "survivors" beyond "88 aboard". The figures on the islands are only a mark.
const T = [
  'On a June night in 1727 the Dutch ship Zeewijk broke on a reef off Western Australia. The crew lived for months on a low island, and built a new ship out of the wreck.',
  'One of the ship’s boys, Pieter Engelse of Ghent, had been nearly lost already. He would not get into the boat, and stayed out on the reef. Then, for a week of bad weather, no boat could reach him. At last an officer’s journal says: “find the boy still alive”.',
  'On 30 November he was found with another boy, Adriaan Spoor of Sint Maartensdijk. Their accusers called it “the gruesome sin of Sodom and Gomorrah”. The boys would not confess. The officers had burning cord put between their fingers. They still would not confess.',
  'So the officers chose two of the farthest islands, one for each. They asked the crew. All the men answered together that it was good. Twenty people signed the sentence. Two of them were the boys’ accusers.',
  'On 2 December, at about four in the afternoon, a boat left each boy on an island by himself. The officer’s journal does not say that they were given food or water. It never mentions them again.',
  'Sixteen weeks later the new ship was ready. The officers read out the roll, “to see whether we were complete”. They wrote: “have found nobody absent”. They were 88. Two days later they sailed.',
  'The skipper, Jan Steijns, was tried for losing his ship and for false records. This is his journal, in a clerk’s copy. It stops on the night of the wreck. He swears that he kept no other. Then it begins again, with 88 souls on board. He left out nine and a half months, and two boys.',
];
export default [
  fol('The Abrolhos Islands, Western Australia, 1727 and 1728'),
  flood(10, 18, 312, 447, INK),
  head(['The skipper left two boys on two islands,', 'and left them out of his journal.'], 18, 20, 296, 50, { color: CREAM, leading: 1.04 }),
  pic('k05-sea', 18, 72, 296, 116),
  set(['Pieter Engelse'], 30, 171, 70, 13, 25, { color: CREAM }),
  set(['Adriaan Spoor'], 245, 121, 69, 13, 25, { color: CREAM, align: 'right' }),
  text(T, 18, 194, 147, 268, 2, { size: 16, leading: 1.37, color: CREAM, gutter: 7 }),
  pic('k05-journal', 172, 196, 142, 229.54),
  pic('k05-mark', 172, 375.5, 34, 8),
  set(['Nine and a half months are missing here.'], 172, 430.5, 142, 13, 23.5, { color: CREAM }),
  note('The skipper’s journal. National Archives of the Netherlands. Our translations.', 172, 446, 142, 7, { size: 11, color: CREAM }),
];
