import { fol, head, set, deck, text, note, pic, RED } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/P, 3a with its SECOND ROUND: Jiang Aihua, The Paper, 3 May 2024, from 大唐谜案 (2024), who quotes two passages of the file (Turfan, 762; dug in 1973). The file does not say whether the children lived.
// The numbers are counted from the file's own dates, 4th to 22nd. Do not write "speeding": he said the ox bolted. The story's words are in the drawing: art/n13_spokes.py.
export default [
  fol('Two minutes. Turn the paper as you read.'),
  head(['His cart ran over two children.', 'He had fifty days to keep them alive.'], 10, 18, 312, 66),
  pic('n13-spokes', 10, 84, 312, 381),
  deck(['Start at spoke 1,', 'and turn the paper.'].join('\n'), 246, 92, 76, 22, 19, { align: 'right', leading: 1.2 }),
  set(['Here the', 'papers stop.'], 270, 408, 52, 21, 24.5, { color: RED, align: 'right', leading: 1.05 }),
  text('They were dug out of a grave in 1973. For more than twelve hundred years those two children have been getting better, or not.', 264, 431, 58, 33.5, 1, { size: 12.4, leading: 1.29 }),
];
