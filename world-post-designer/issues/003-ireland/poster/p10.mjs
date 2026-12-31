import { fol, flood, head, set, text, note, pic, rule, INK, RED } from '../../../scripts/poster-kit.mjs';
// Source: House of Commons Debates (Hansard), 3 March 1910 vol 14 cc966-7; 10 March 1910 c1612; 20 July 1910 vol 19 c1390W (Hickie, Hickey); 13 May 1909 col 2033 (Kettle: "contained no Sarah"); National Archives of Ireland, census search forms (the census burned in 1922). Notes: research_notes/new-look/E, story 1.
// Not to say: she remembered the Big Wind (too young, and no source); the storm was a test; a clerk's mistake was proved; thousands of cheats. Her age: 72 her MP, 71 the minister (1908); 73 in July 1910.
const T = { size: 16.2, leading: 1.31, gap: 0, indent: false }, W = { ...T, color: '#ffffff' };
const Y0 = 127, STEP = 50.2;
const rows = [
  ['Her face', 'The pension officer looked at her, and was satisfied.', 'Believed.'],
  ['Her wedding', 'She had been married in 1863, and had the certificate. The officer wrote on the back of it that he was satisfied. For ten months she was paid.', 'Believed.'],
  ['The census of 1841', 'Then somebody looked her up. The census had a form for her parents’ family. Her name was not on it. The pension was stopped.', 'Not found.'],
  ['Her brother', 'The next child above her was seventy-four. That made her about seventy-two. But three children had died, said the state. They might have come in between.', 'Not enough.'],
  ['Two men over eighty', 'They signed to say that she was old enough. The minister for Ireland, Augustine Birrell, told the House of Commons that such papers were “worthless as evidence”.', 'Worthless.'],
  ['The census of 1851', 'She claimed again. Somebody looked ten years further on, and there she was. The pension officer still objected. On 13 July 1910 the Local Government Board decided that she had to be paid.', 'Found.'],
];
const out = [];
rows.forEach(([t, p, v], i) => {
  const y = Y0 + i * STEP, last = i === 5, c = last ? '#ffffff' : INK, dx = last ? 7 : 0;
  if (last) out.push(flood(10, y - 3.2, 312, STEP + 1.6, RED)); else out.push(rule(10, y - 3.2, 312, { thickness: .5 }));
  out.push(set([`${i + 1}  ${t}`], 10 + dx, y + .5, 182 - dx, 14, 31, { color: last ? '#ffffff' : RED }), text([p], 10 + dx, y + 14.5, 178 - dx, STEP - 17, 1, last ? W : T), head([v], 200, y + 4, 122 - dx, 40, { color: c, maxSize: 86 }));
});
export default [
  fol('Six proofs. Which would you have believed?'),
  head(['A census missed', '=Mary Hickie, so she', 'had to prove that she', '=was over seventy.'], 10, 19, 214, 100, { leading: 1.05, maxSize: 65 }),
  text(['In November 1908 a widow from Inches, near Millstreet in County Cork, asked for one of the new old-age pensions: five shillings a week for poor people over seventy.', 'She was about seventy-two. But nobody had written down her birth. Ireland began to register every birth only in 1864. So Mary Hickie had to find something else.'], 232, 21, 90, 100, 1, { ...T, indent: true }),
  ...out,
  pic('n10-coins', 10, 440, 136.4, 23.6),
  note(['One week’s pension, about the size it was. The office in Dublin that searched the old census once answered about another woman: “No trace of family in 1841. Family found in 1851, but contained no Sarah.” A helper went and looked again, and found her. In 1922 the old census burned. For many families the pension forms are all that is left of it.'], 156, 440.5, 166, 24, { size: 10.4, leading: 1.36 }),
];
