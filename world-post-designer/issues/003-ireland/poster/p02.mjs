import { fol, head, set, text, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
// Sources: Freeman's Journal, 18 and 20 November 1882, as reprinted by T. Harrington, The Maamtrasna Massacre (1884), appendix pp. 28-46 (read on the page); Irish Times, 16 December 1882; Margaret Kelleher, "Ta me ag imeacht" (UCD repository). Notes: research_notes/new-look/A, story 1.
// "Arrah thawmay glimmacht": Galway Express, 16 December 1882, as printed by Kelleher; the newspaper page itself not seen.
// Not to say: no interpreter; understood nothing; the judge refused him an interpreter; the kick; "his last words were"; all eight innocent. The man who planned it was never tried: not named. That he answered "yes" to the question he had been asked in Irish: Kelleher's reading, so "perhaps".
const T = { size: 15.8, leading: 1.34, gap: 5 };
export default [
  fol('It takes about four minutes to read this page. The jury took six.'),
  head(['He was asked, in Irish, if he understood', 'the English. He said yes. They hanged him.'], 10, 19, 312, 62, { leading: 1.05 }),
  pic('n02-asked', 10, 74, 312, 73.4),
  set(['Arrah thawmay', 'glimmacht'], 250, 160, 72, 32, 31, { leading: 1.05 }),
  set(['Ara, tá mé', 'ag imeacht'], 250, 189, 72, 32, 31, { leading: 1.05 }),
  set(['“I am going.”'], 250, 219, 72, 18, 31, { color: RED, leading: 1.05 }),
  note(['Top: what the reporter of the Galway Express heard, printed on 16 December 1882. Below it: the same words in Irish spelling. “Arrah” is something like “Ah, now”.'], 250, 235, 72, 22, { size: 9.4, leading: 1.36 }),
  rule(250, 274, 72, { weight: 1 }),
  set(['“I was not', 'there at all.”', '“I am as', 'innocent as', 'a child in', 'the cradle.”'], 250, 283, 72, 104, 39.5, { leading: 1.06 }),
  note(['Myles Joyce on the scaffold, put into English for a reporter: Irish Times, 16 December 1882.'], 250, 390, 72, 20, { size: 9.4, leading: 1.36 }),
  text(['At the foot of the scaffold in Galway jail, on the morning of 15 December 1882, Myles Joyce was still talking. He spoke Irish. A reporter wrote it down by ear, as it might sound in English: “Arrah thawmay glimmacht.” Say it aloud and it turns back into Irish: Ara, tá mé ag imeacht. It means “I am going.”',
    'Four months before, on an August night, men had broken into a house at Maamtrasna, in the mountains of the west. They killed John Joyce, his wife Bridget, his mother Margaret, his daughter Peggy and his son Michael. A younger boy, Patsy, lived. The men had soot on their faces, he told a magistrate. “I would tell if I knew.”',
    'Three neighbours, relations of his own, swore that they had followed ten men through the dark that night, and knew every one of them. Myles Joyce was on their list. The lawyers for the Crown had the boy’s words in print. They did not tell the defence.',
    'He was tried in Dublin, in English. He “did not appear to have the slightest knowledge of the language”, a reporter noted. There was an interpreter, a policeman, who put the neighbours’ Irish into English for the court. While the lawyers, the police and the judge spoke, the interpreter was silent. On the second morning somebody at last asked whether the prisoner understood. It was the Attorney-General, the man who was trying to hang him. The reporter’s note is printed above.',
    'The answer was yes, said the interpreter. Perhaps Joyce meant only that he had understood the question. It had been put to him in Irish. The next witness was one of the ten, who had saved his own neck by accusing the rest. He spoke English.',
    'When the verdict was put into Irish for him, he gripped the bar of the dock, looked up, and spoke for a long time. “He slept in his bed with his wife that night,” said the interpreter, “and he had no knowledge about it whatever.” Then he went down to the cells, “with a step, lingering and sorrowful, and a heavy sigh”.',
    'Four other innocent men pleaded guilty, on the advice of their priest, to save their lives. Two guilty ones were to hang with him. In the last two days each of them told a magistrate that he himself was guilty, and Myles Joyce was not.', 'The Lord Lieutenant, who ruled Ireland for the queen, read their statements. The “Law must take its course”, he answered. Joyce’s wife, Bridget, who was expecting a child, begged in a newspaper for “an innocent man, which leaves a widow and five orphans”.',
    'On the scaffold he kept turning his head to speak, and the knot slipped. The hangman set it three times. The other two men died at once. The rope caught Joyce’s arm, and he was strangled. The hangman had not understood a word of what he was saying, he told a reporter.',
    'In April 2018 the president of Ireland signed a pardon. It had taken 135 years.'], 10, 160, 232, 266, 3, T),
  pic('n02-guilty', 10, 433.6, 312, 29.4),
];
