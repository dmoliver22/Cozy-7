import { fol, head, set, text, note, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// Sources, read: Kuno Meyer, "The Irish Mirabilia in the Norse Speculum Regale", Ériu 4 (1910), p. 13 (Congalach at Teltown); Annals of Ulster 749, Annals of Tigernach 748, Four Masters 743 (ships with their crews in the air, nothing more); Gervase of Tilbury, Otia Imperialia, ed. Liebrecht (1856), pp. 2-3 (our English); The King's Mirror, tr. L. M. Larson (1917), pp. 116-117. Notes: research_notes/new-look/D, story 3.
// Not to say: monks recorded an anchor in 749; a UFO; the marks are still on the door; eyewitness. Seamus Heaney's poem is in copyright: not quoted.
const T = { size: 17, leading: 1.34, gap: 5 };
export default [
  fol('That line is the surface of the sea. Look down.'),
  pic('n07-ship', 10, 17, 312, 448),
  head(['He swam down from a ship', 'in the sky, and started', 'to drown in our air.'], 10, 101, 210, 92, { leading: 1.05 }),
  text(['The king of Ireland was at a fair. He looked up. A ship was sailing through the air. The king was Congalach, who died in 956.',
    'One of the crew threw a dart at a salmon. It fell among the people at the fair, and a man came out of the ship and down after it. When he took hold of the dart, somebody on the ground had hold of the other end.',
    '“I am being drowned,” said the man.',
    '“Let him go,” said the king. And he went away from them, swimming.',
    'That is how a medieval Irish book of wonders tells it. The oldest books have a single line: in the 740s, monks wrote, ships were seen in the air, with their crews. What it was that people saw, nobody knows. But the story sailed on.',
    'In another book it ends badly. About 1211 an English writer, Gervase of Tilbury, heard it told of a church in Britain. On a dark and misty feast day the people came out from mass and found an anchor, stuck fast in a heap of stones. The rope went up into the cloud. They heard sailors shouting. Then a man came down it, hand over hand. The people seized him, and he died in their hands, drowned in our thick air. The crew waited for an hour. Then they cut the rope.',
    'Some forty years later a Norwegian book told it of Clonmacnoise, in the middle of Ireland. It was a Sunday. The anchor had caught in the arch above the church door. Here too the people ran up to seize the sailor. But the bishop was there, and he forbade it. To hold the man might kill him, he said, “as when one is held under water”. So they let him go. He hurried back up, the crew cut the rope, and the ship sailed out of sight.',
    'Twice, in Ireland, somebody looks at a stranger who is fighting for breath, and understands that our air is his water.'], 10, 186, 205, 226, 2, T),
  set(['A knife dropped at sea fell through a skylight in Bristol.'], 10, 417, 205, 13, 26, { color: RED }),
  text(['To prove that there is a sea above us, Gervase adds this. A man from Bristol was far out on the way to Ireland. After dinner he washed his knife over the side of the ship, and it slipped out of his hand. That same hour it fell through the skylight of his own house, and stuck in the table in front of his wife.'], 10, 430, 205, 35, 2, { size: 13, leading: 1.32, gap: 5 }),
];
