import { fol, flood, head, set, text, note, pic, INK, RED, CREAM } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/P, section 4 and its SECOND ROUND. 1: McKnight, The Washing Away of Wrongs (1981), pp. 69-70. 2: Giles, Proc. Royal Soc. Med., 1924, p. 77. 3: Stein, Ancient Khotan (1907), I, 229-230, 259-260: a legend.
// 4: Legge, The Chinese Classics, V, i (1872), p. 374 (the Zuo zhuan). 5: Guangming Daily, 30 January 2026; the rhyme is our translation; he "wrote" it, nobody knows whether he made it up. 6: The Paper, 29276917 and 29047549; 27237425.
const T = { size: 14.6, leading: 1.3, gutter: 5 };
const s = (x, y, w, h, lines, size, ind, ty, th, body, o = {}) => [set(lines, x + ind, y, w - ind, h, size, { leading: 1.05, ...o }), text(body, x, ty, w, th, 2, T)];
export default [
  fol('Learn to count to six in Chinese. Then tell somebody these.'),
  flood(10, 18, 142, 224, RED), pic('n03-bones', 14, 22, 134, 206.29),
  note('A chart for examining bones, from a Chinese surgeon’s book of 1818. Wellcome Collection.', 14, 231, 134, 8, { color: CREAM }),
  ...[['yī', 156, 40, 24], ['èr', 156, 164, 24], ['sān', 10, 273, 18], ['sì', 166, 273, 18], ['wǔ', 10, 384, 18], ['liù', 166, 384, 18]].map(([t, x, y, z]) => set(t, x, y, z > 20 ? 34 : 30, z * .42, z, { color: RED, align: 'center' })),
  pic('n03-count', 10, 18, 312, 447),
  ...s(158, 18, 164, 52, ['Seventy sickles lay', 'on the ground. The', 'flies chose one.'], 45, 32, 70, 66, [
    'A man was found dead beside a road, with a sickle’s wounds all over him. Nothing had been stolen. Had he an enemy? No, said his wife. But a neighbour had come to borrow money, and had been refused.',
    'The official told the whole neighbourhood to bring in their sickles, and had them laid on the ground, seventy or eighty of them. The day was hot. The flies flew about, and then they settled on one sickle. Whose is this? he asked. “The sickles of the others in the crowd had no flies.” So says a coroner’s handbook of about 1247.']),
  ...s(158, 139, 164, 52, ['To find the killer,', 'the coroner gave', 'them all dinner.'], 45, 31, 191, 51, [
    'Two boats’ crews had been in a fight, and a man was dead. The coroner made every one of them sit down and eat in front of him. When they had finished he let them all go, except for one.',
    '“You are the man!” he shouted. The dead man had been struck on his right side, “and you alone ate your rice with your left hand”. The man confessed.']),
  ...s(10, 249, 153, 34, ['The guards were afraid', 'of the princess’s hat.'], 34.5, 30, 281, 74, [
    'Nobody was allowed to take silkworms out of China. So, says an old tale, when a Chinese princess was to marry the king of Khotan, he sent her a message. If she wanted silk robes in her new home, she had better bring the worms.',
    'She hid them in the lining of her headdress, which the chief of the frontier guards “did not dare to examine”. As queen she had a law cut in stone: no cocoon might be used until the moth had flown out of it. It is a legend. But somebody painted it on a board, and there a servant is still pointing at the hat.']),
  ...s(169, 249, 153, 34, ['He killed the witch for', 'being wrong. Was she?'], 34.5, 30, 281, 74, [
    'In 581 BC the Duke of Jin dreamt of a demon, and sent for a witch. You will not live, she said, to taste the new wheat. In the sixth month they cooked him the new wheat. He called for the witch, showed her the bowl, and had her put to death.',
    'He was about to eat when “he felt it necessary to go to the privy, into which he fell, and so died”. That morning a servant had dreamt of carrying him up to heaven. At noon he carried him out of the privy. Then, says the chronicle, they buried the servant with him, alive.']),
  ...s(10, 360, 153, 34, ['Homework, AD 710:', '“Please let us go home.”'], 34.5, 30, 392, 73, [
    'In 710, in the desert oasis of Turfan, a boy of twelve called Bu Tianshou copied out five metres of Confucius. At the end he wrote a rhyme. “My writing is done today, sir, so do not call me slow. Tomorrow is a holiday. Please let us go home.”',
    'The notes that he copied with his Confucius had been lost for centuries, and scholars are very grateful to him. But he could not spell. For two of his words he put others that sound the same, so what the teacher read was this. Sir, do not salt pond. Tomorrow is merchant day.']),
  ...s(169, 360, 153, 34, ['Soldier to family, 223 BC:', '“Urgent, urgent, urgent.”'], 34.5, 30, 392, 73, [
    'Heifu and Jing were brothers, and soldiers in the army that was making the first empire of China. In about 223 BC they wrote home from Huaiyang, on strips of wood. Was Mother well? The letters turned up in 1975, at Yunmeng, in a grave. The man in it may have been the brother they wrote to.',
    'Heifu wanted summer clothes. If cloth was dear at home, he said, Mother could just send the money. Jing needed good cloth, and five or six hundred coins. He had spent Yuan Bai’s money. “If the family sends nothing, I am dead,” he wrote. “Urgent, urgent, urgent.”']),
];
