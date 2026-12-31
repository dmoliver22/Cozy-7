import { fol, flood, head, set, text, note, pic, INK, RED, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
// Sources: research_notes/new-look/D, section 3: the will, T-S Ar.4.5 (geniza.princeton.edu/documents/1259), the testimony, T-S 10J7.10 (…/1562), the summons over five qirats, Add.3420.2 (…/36492). Our own translations; no image of the documents (Cambridge University Library, all rights reserved). Her nickname: "the desirable one or the one pined for" (Encyclopaedia Judaica, jewishvirtuallibrary.org), "Desirée or Untamed" (jwa.org, Wuhsha the Broker), both by web search, 31 December 2026.
// "The synagogues in Old Cairo", not "that very synagogue". The notes for 80 dinars go back to him only if the boy dies, with ten dinars. Nothing about his religion or about another wife. "Born outside marriage" if at all. No grand total (the sums we read make 669, Princeton counts 689).
const T = { size: 16.2, leading: 1.29, gap: 5, color: WHITE, weight: 500 };
const X = 184, row = (y, name, more, sum, o = {}) => [note([name], X, y, 92, 7, { size: 15, leading: 1.2, weight: 700, ...o.n }), ...(more ? [note([more], X, y + 7, 92, o.h || 7, { size: 12, leading: 1.34 })] : []), set(sum, X + 82, y - 2.6, 38, 14, 33, { align: 'right', ...o.s })];
export default [
  fol('Read the will to the last line.'),
  flood(10, 18, 312, 447, RED),
  pic('n13-receipt', 175, 18, 140, 447),
  head(['She invited', 'the neighbours', 'upstairs to', 'catch her with', 'her lover.'], 18, 26, 146, 178, { color: WHITE, leading: 1.02 }),
  text(['She went down the stairs and asked the cantor who lived below, and a man from Jerusalem, to come up “for something”. They followed her to the top floor. There sat Hassun of Ascalon, with wine and perfume before him.',
    'That was what she wanted them to see. She was Jewish, she was pregnant by him, and it was no Jewish marriage. “Our contract is with the Muslims,” she had told another cantor, “and I am afraid that he will deny me the child.” His advice was: “Go, gather people to surprise you with him, so that your word is proved.”',
    'In Old Cairo they called her al-Wuhsha: the one you pine for, say some scholars, or the untamed one. Her name was Karima, and she was a broker. She lent money on pledges and went to law with a merchant of the India trade. When a judge once summoned her for a fraction of a dinar, she said, more or less: such a fuss, for that?',
    'She paid for the evening upstairs. One Day of Atonement the head of the Jewish community saw her in the synagogue and put her out.',
    'She had a boy. When she made her will, about the year 1100, more than half of the gold was for him, and a teacher to live in the house. She also held notes for eighty dinars that the boy’s father owed. He was to have them back, with ten dinars, only if the boy died. The will survived among the waste paper of a synagogue.',
    'Years after her death, two men went to court and told what had happened on the top floor: the boy was Hassun’s. Her plan was still working.'], 18, 208, 146, 252, 2, T),
  set(['The will', 'of a broker'], X, 28, 122, 32, 38, { leading: 1.02 }),
  note(['Old Cairo, about 1100. In gold dinars.'], X, 61, 122, 8, { size: 12.4 }),
  ...row(80, 'Her brother', 'and two rings, and a robe', '100'),
  ...row(101, 'Her sister', 'and clothes to mourn in', '50'),
  ...row(122, 'Another sister', '', '10'),
  ...row(137, 'A cousin', 'and her bed, but not the carpets', '5'),
  ...row(158, 'The cemetery', '', '25'),
  ...row(173, 'The synagogues of Old Cairo', '', '20'),
  ...row(188, 'Oil, so that people can study', '', '5'),
  ...row(203, 'The poor of Old Cairo', '', '20'),
  ...row(218, 'An orphan girl', '', '2'),
  ...row(233, 'The boy’s teacher, a week', 'and a blanket and a sleeping carpet', '5*'),
  ...row(263, 'Her own funeral', 'A robe 6, a cloak 6, a hood 6, a cap 2, a veil 2, a kerchief 2, a wrap, a coffin, bearers, a tomb. The rest is for the cantors who walk behind her, each by his rank', '50', { h: 34 }),
  ...row(307, 'Her son', '300 in hand, 67 left with a lady', '367'),
  note(['The boy’s father'], X, 334, 92, 8, { size: 15, leading: 1.2, weight: 700 }),
  set(['“not one', 'grain”'], X, 345, 126, 80, 98, { color: RED, leading: 1.0 }),
  note(['* silver dirhams, not dinars. Three gifts of five dinars are left out.'], X, 436, 122, 12, { size: 11 }),
];
