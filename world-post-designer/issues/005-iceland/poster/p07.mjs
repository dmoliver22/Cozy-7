import { fol, flood, set, text, note, pic, rule, INK, CREAM, RED, WHITE } from '../../../scripts/poster-kit.mjs';
// Þuríður Einarsdóttir. Brynjúlfur Jónsson, Sagan af Þuríði formanni og Kambsránsmönnum, Reykjavík 1893-97, pp. 2-4, 135-218, 234, 241, 245, written from her own telling and the court books; Ida Pfeiffer, Visit to Iceland, ch. III. Notes: research_notes/new-look/D, story 1.
// Not to say: that she solved it alone; that she never lost a man; what she said on p. 144 (missing in the only scan); that the leader murdered a guard. Our drawing: which two of the eight they were is not recorded.
const ROW = [132, 206, 280, 354].map((y) => 18 + y), T = { size: 14.4, leading: 1.27, color: WHITE, indent: false, hyphens: true };
const STEP = [
  ['1', 'The robbery', 'February 1827, a winter night. Four masked men break into the farm of Kambur. They tie up the farmer, two women and a boy of five, and heap bedding, a chest and the frame of a hand-mill on two of them. They take his silver. One of them wants to burn the house.'],
  ['2', 'The shoe', 'They leave behind a rag of a hat, an iron rod and one shoe. Whose? Ask Captain Þuríður, says the headman. “I know nobody like her.” She is forty-nine, has gone to sea since she was eleven, and wears men’s clothes. For that a woman needs a permit.'],
  ['3', 'The bargain', 'The sheriff will get her the permit, he says, if she gives him a clue. She looks at the shoe. “She knew her work, the woman who made this shoe; there is a hand of its own in it.” She gives him two names. Then she asks to be questioned with all the others. If one of the two heard of it, he might kill her.'],
  ['4', 'The foot', 'In court the shoe is put on the foot of Jón Geirmundsson, a smith. It fits. He weeps, and denies it. The woman who sews his shoes is his wife.'],
  ['5', 'The anvil', 'Two smiths have studied the iron rod, and seen only hammer marks like those on Jón’s. Þuríður calls at Jón’s forge. In his anvil is a small mark left by a chisel, and it has printed itself on his iron. It is on the robbers’ rod too. “The smiths did not look closely!” she says.'],
  ['6', 'The mitten', 'A blue-striped mitten has also been found at the farm. It is talked of in the hut where her crew sleeps. Soon one of them, Jón Kolbeinsson, needs butter, and buys it at Kambur. When he has gone, so has the mitten. She asks for his arrest.'],
  ['7', 'The beach', 'His brother Hafliði rows with her as well. The sheriff is waiting on the shore when she brings the boat in. She walks up to the sheriff. “As this man’s captain I demand that he be fed before he goes!”'],
  ['8', 'The end', 'The four are flogged, and sent to hard labour in Denmark. The leader, Sigurður Gottsvinsson, attacks somebody in the prison, and is beheaded. The farmer gets back so much silver, it is said, that he falls down under the sack. She gets her permit. She never puts on a woman’s garment again.'],
];
export default [
  fol('A detective story in eight strokes'),
  flood(10, 18, 312, 447, RED),
  pic('n07-boat', 10, 18, 312, 446),
  set(['She was asked to help find four robbers.', 'Two of them were rowing in her boat.'], 18, 22, 298, 46, 51.5, { color: WHITE, leading: 1.03 }),
  ...STEP.flatMap(([n, h, t], i) => { const j = i % 4, x = i < 4 ? 18 : 220, y = ROW[j] + 3.6; return [set([n + '  ' + h], x, y, 94, 9, 20, { color: WHITE }), text([t], x, y + 8.4, 96, 60, 1, T)]; }),
  text(['Stokkseyri, a fishing place on the south coast of Iceland. On a Sunday evening the sheriff sends for a captain who is tarring her boat. Come at once, says the messenger; no, you may not change. Her name is Þuríður Einarsdóttir. Read down this side, then down the other.'], 18, 76, 98, 54, 1, T),
  text(['The boat is our drawing. The two in black are the robbers. In red, at the helm, is the captain.'], 220, 76, 94, 40, 1, T),
  text(['In 1845 the traveller Ida Pfeiffer had to whip her horse to keep up with her guide, who went on foot, in men’s clothes: Þuríður, in her late sixties.'], 220, 437.5, 95, 27.5, 1, { ...T, size: 13 }),
  text(['Told from the book that Brynjúlfur Jónsson wrote in the 1890s from what she had told him herself, and from the papers of the court.'], 18, 438, 94, 26, 1, { ...T, size: 13 }),
];
