import { fol, set, text, pic, INK, RED } from '../../../scripts/poster-kit.mjs';
// The Gentleman's Magazine, December 1786, pp. 1138-1140 (read on the page); Rev. Richard Johnson to Evan Nepean, 12 July 1788, Historical Records of New South Wales I/2, p. 181. Notes: research_notes/C, story 1.
// The report names nobody but Simpson; Susannah Holmes and Henry Kable are known from the Sydney court case of 1788 (Johnson: "A verdict was found in their favor"; the same letter says that he married them and that a charitable gift was lost; what became of the son rests on sources we could not open, so it is not printed). The staircase is drawn by the paper.
// Not to say: her words or his; "saved from suicide"; married before they sailed; "first court case"; £20 and £15.
const A = ['In the autumn of 1786 John Simpson, a jailer at Norwich in the east of England, took three women to the port of Plymouth. They were to be sent to Botany Bay, to start a prison colony on the far side of the world. One of them, Susannah Holmes, had a son five months old, and he went with her. His father, Henry Kable, was a prisoner too. He had asked to marry her, and to go as well. He was told no.'];
const B = ['At Plymouth the captain of the prison ship kept them waiting for three hours in an open boat. Then he saw the baby. He had no orders to take children, he said. Simpson begged him to keep the boy just until somebody could ask the minister. The captain would not.',
  'The mother was led to her cell. She vowed to end her life as soon as she had the means.',
  'Simpson had done what he was paid to do. He took the first coach to London, with the baby on his knee, and fed him at the inns on the way “as well as he could”. In London he found a careful woman to mind him.'];
const C = ['Simpson went straight to the office of the minister, Lord Sydney. He was told that he could not come in. He pushed his way in. A secretary listened, but feared that Lord Sydney could not be seen for several days.',
  'Simpson asked the man to write out the order all the same. Then he went to wait in the hall.',
  'Lord Sydney came down the stairs. Simpson ran to him.',
  'The great man did not want to listen. Then he did listen, and was greatly moved. The child would go back to his mother, he promised at once.',
  'So Simpson asked for the father as well.',
  'He got him too. The couple should marry, said Lord Sydney, and he would pay the fees himself.',
  'Simpson had travelled three days and nights without sleep.'];
const D = ['He went home to Norwich, told the father, and took him and the baby to Plymouth. From there he wrote to a gentleman in Bath:'];
const E = ['“… it would take an abler pen than mine to describe the joy that the mother received her infant and her intended husband with … the tears which flowed from their eyes, with the innocent smiles of the babe, on sight of the mother, who had saved her milk for it, drew the tears likewise from my eyes; and it was with the utmost regret that I parted with the child, after having travelled with it on my lap for upwards of 700 miles backwards and forwards. But the blessings I received at the different inns on the road have amply paid me.”'];
const F = ['In July 1788 the chaplain who had married them wrote from a new town called Sydney, after the man on the stairs. Kind people had sent the couple off with a parcel. It was lost, so they took a ship’s captain to court, and won. “The child is still living,” he added, “of a weakly constitution, but a fine boy.”'];
const o = { size: 15.4, leading: 1.38, gap: 0 };
export default [
  fol('Norwich, Plymouth, London, 1786'),
  pic('k04-stairs', 10, 114, 312, 222),
  set(['A jailer carried a convict’s', 'baby 700 miles, to give it', 'back to her.'], 10, 18, 312, 100, 83, { leading: 1.04 }),
  text(A, 10, 339.5, 72, 125.5, 1, { ...o, indent: false }),
  text(B, 91.4, 288.5, 70.6, 176.5, 1, o),
  text(C, 171.4, 237.5, 70.6, 227.5, 1, o),
  text(D, 251.4, 186.5, 70.6, 40, 1, { ...o, indent: false }),
  text(E, 251.4, 224.5, 70.6, 157, 1, { ...o, color: RED, indent: false }),
  text(F, 251.4, 378, 70.6, 87, 1, { ...o, indent: false }),
];
