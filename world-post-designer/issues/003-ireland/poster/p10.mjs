import { fol, head, set, text, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
// Source: House of Commons Debates (Hansard), 3 March 1910 vol 14 cc966-7; 10 March 1910 c1612; 20 July 1910 vol 19 c1390W (Hickie, Hickey); 13 May 1909 col 2033 (Kettle: "contained no Sarah"); National Archives of Ireland, census search forms, and "Census records 1821-1891": "almost all" the returns of 1821 to 1851 were destroyed in 1922. Notes: research_notes/new-look/E, story 1.
// The photograph: "Conflagration", National Library of Ireland on The Commons (HOG57), 30 June 1922, "no known copyright restrictions", flickr.com/photos/47290943@N03/6298688212. Dust and hairs on the old print are retouched (see checks/before-press.md); nothing else.
// Not to say: she remembered the Big Wind (too young); the storm was a test; a clerk's mistake was proved; thousands of cheats; who caused the explosion. Her age: 72 her MP, 71 the minister (1908); 73 in July 1910.
const T = { size: 15, leading: 1.31, gap: 0, indent: false };
const Y0 = 100, STEP = 26.6;
const rows = [
  ['Her face, and', 'her wedding', 'The pension officer looked at her. She had been married in 1863, and had the certificate. He wrote on the back of it that he was satisfied.', 'Believed.'],
  ['The census', 'of 1841', 'Ten months later somebody looked her up. The census had a form for her parents’ family. Her name was not on it. The pension was stopped.', 'Not found.'],
  ['Her brother', '', 'The next child above her was seventy-four. So she was about seventy-two? No, said the state. Three children had died. They might have come in between.', 'Not enough.'],
  ['Two men', 'over eighty', 'They signed to say that she was old enough. The minister for Ireland, Augustine Birrell, told the House of Commons that such papers were “worthless as evidence”.', 'Worthless.'],
  ['The census', 'of 1851', 'She claimed again. Somebody looked ten years further on, and there she was. The officer still objected. On 13 July 1910 a board in Dublin decided that she had to be paid.', 'Found.'],
];
const out = [];
rows.forEach(([a, b, p, v], i) => {
  const y = Y0 + i * STEP, c = i === 4 ? RED : INK;
  out.push(rule(10, y, 312, { thickness: .5 }), set([`${i + 1}  ${a}`, ...(b ? ['    ' + b] : [])], 10, y + 3.6, 66, 22, 25, { color: c, leading: 1.06 }), text([p], 78, y + 3.6, 142, 23, 1, T), head([v], 230, y + 2, 92, 22, { color: c, maxSize: 58 }));
});
export default [
  fol('Five proofs. Which would you have believed?'),
  head(['She was seventy-two.', 'The state said:', 'prove it.'], 10, 19, 212, 78, { leading: 1.04, maxSize: 66 }),
  text(['In 1908 Mary Hickie, a widow near Millstreet in County Cork, asked for a pension: five shillings a week for poor people over seventy.', 'Ireland began to register every birth only in 1864. Hers was not written down. On the night of the Big Wind she had been about two: too small to remember it. What could she show them?'], 230, 21, 92, 76, 1, { ...T, size: 15.4, indent: true }),
  ...out,
  pic('n10-fire', 10, 236, 312, 172),
  set(['“Family found in 1851,', 'but contained no Sarah.”'], 10, 413, 148, 32, 36, { color: RED, leading: 1.06 }),
  text(['That was what the record office in Dublin once wrote back about another woman. A helper went and looked again, and there was Sarah.'], 10, 442.5, 146, 22, 1, T),
  text(['The office stood just behind these buildings, the Four Courts. On 30 June 1922, in the civil war, they burned, and almost every page of the old census burned with them. Nobody can look up Mary Hickie’s family now. For many families, all that is left of it is what a clerk once copied onto a form, because somebody old had asked for five shillings a week.'], 170, 414.5, 152, 50, 1, { ...T, size: 15.4 }),
];
