import { fol, flood, set, text, note, pic, rule, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// The officer: Adriaen van der Graeff's journal, WA Museum Report 316 (Dutch) and 315 (English), 23 and 30 June, 30 November to 3 December 1727, 24 March 1728; he was in the boat. The skipper: Jan Steijns's journal as handed in at his trial, Report 317 (A. de Jong, 2014; National Archives of the Netherlands, 1.04.02, 9353), 1 to 3 December 1727 and the "List of the Crew", p. 101.
// The June muster (f. 61v) has both among the ship's boys; on 3 December they are "young sailors" (research_notes/D, line 36 and 68). The twelve left on 10 July 1727 (Report 298, p. 223). "Never heard of again": Report 298, p. 223. No trace of the boys: Report 298, entries Engelsen and Spoors ("Human remains in Australia: Unlikely [marooned]").
// Not to say: that the skipper kept silent about them (a shorter copy, Report 319, misses the months on the island); sentenced to death; thirst; lovers; ages; names of islands; "first ship built in Australia"; "survivors". The figures on the islands are only a mark.
const T = [
  'On 2 December 1727, at about four in the afternoon, a boat left a young sailor on an island off Western Australia and rowed away. Then it left another on another island.',
  'They were Pieter Engelse of Ghent and Adriaan Spoor of Sint Maartensdijk, still ship’s boys in June, when the Zeewijk broke on a reef. The crew lived on a low island nearby and were building a new ship out of the wreck.',
  'On 1 December three men said that they had found the two together the day before. One of the ship’s journals calls it “the gruesome sin of Sodom and Gomorrah”. The boys would not confess. The officers had burning cord put between their fingers. They still would not confess.',
  'So the officers chose two of the farthest islands, one for each, and asked the crew. All the men answered together that it was good. Twenty people signed the sentence. Two of them were accusers.',
  'We know this from two men. One of the officers, van der Graeff, wrote that journal, and he was in the boat that took them. The skipper, Jan Steijns, wrote another. Neither says that the boys were given food or water.',
  'Pieter had been left behind once already. In June he would not get into the boat, and for a week no boat could reach him on the reef. Then one did, and found him alive. This time nobody wrote of going back.',
  'Sixteen weeks later the new ship was ready. The officers read out the roll, to see if everybody was there, and found nobody absent. Two days later they sailed.',
  'Nobody has found out what became of the boys. But the skipper made a list of his crew, and they are in it. He put them after the dead and before the living, in a line of their own.',
];
const row = (y, l, n, o = {}) => [set(l, 176, y, 106, 12, 25, { color: CREAM, leading: 1.1, ...o }), set(String(n), 276, y, 34, 12, 25, { color: CREAM, leading: 1.1, align: 'right', ...o })];
const R = [['Died before the wreck', 16], ['Drowned', 11], ['Lost', 3], ['Died on the island', 19], ['Died on the wreck', 2], ['Banished in the islands', 2], ['In the boat', 12], ['In the new ship', 88]];
export default [
  fol('The Abrolhos Islands, Western Australia, 1727 and 1728'),
  flood(10, 18, 312, 447, INK),
  pic('k05-sea', 18, 20, 296, 172),
  set(['Two boys were left', 'on two islands. The', 'skipper listed them', 'between dead and living.'], 18, 20, 270, 112, 72, { color: CREAM, leading: 1.04 }),
  set(['Pieter Engelse'], 35.4, 177.5, 80, 13, 25, { color: CREAM }),
  set(['Adriaan Spoor'], 232.5, 87, 79, 13, 25, { color: CREAM, align: 'right' }),
  text(T, 18, 200, 147, 263, 2, { size: 15.7, leading: 1.36, color: CREAM, gutter: 7 }),
  note('The skipper’s list', 176, 201, 134, 7, { size: 12, weight: 700, color: CREAM }),
  rule(176, 210, 134, { color: CREAM, thickness: .5 }),
  ...row(213, 'Left the Cape of Good Hope', 153),
  rule(176, 228, 134, { color: CREAM, thickness: .5 }),
  flood(172, 231 + 5 * 20 + .4, 142, 17, RED),
  ...R.flatMap(([l, n], i) => row(231 + i * 20 + 4, l, n)),
  rule(176, 394, 134, { color: CREAM, thickness: .5 }),
  ...row(398, 'Together', 153),
  note('From the journal that Jan Steijns handed in when he was tried for the loss of his ship, 1728 and 1729. The twelve in the boat had gone for help in July 1727. They were never heard of again. National Archives of the Netherlands; both journals translated by Adriaan de Jong, Western Australian Museum.', 176, 416, 134, 44, { size: 11.6, leading: 1.36, color: CREAM }),
];
