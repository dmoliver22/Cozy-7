// Issue 005 · page 11 · THE HOUSE BY THE SEA: Reagan and Gorbachev at Höfði, 10-12 October 1986, as a contact sheet.
// Checks: research_notes/modern-women-hofdi-1940-codwars.md (story B) and verify-hofdi-dayoff-1940.md (1a-1e, 2), with the documents
//   re-read this session from the scratchpad (v4/, r5/, v8/):
// FRUS 1981-88 vol. V (history.state.gov; US federal work, public domain): doc 280 and its note (Gorbachev's letter of 15 Sept 1986;
//   his memoir, quoted in the note, for "England or Iceland" and the Geneva talks "in danger of becoming an empty rite": paraphrased
//   only); doc 292's note (the announcement planned for 30 Sept, "Reykjavik on October 10-12"); doc 306 (Sunday morning, the Bible
//   joke, third person); doc 308 (3.25-4.30 and 5.30-6.50 p.m.; all quotations in the box and the story are its words, in its third
//   person; the notetaker Simons drafted it on 15 Oct; "Secret; Sensitive").
// Weekly Compilation of Presidential Documents vol. 22 no. 42 (archive.org; public domain): the daily digest (Keflavík Thursday
//   evening, Bessastaðir Friday afternoon, two meetings Saturday, two Sunday); Keflavík remarks of 12 Oct, 8.11 p.m. (the Nancy line,
//   checked against the Reagan Library's text, which prints "6 1/2"; "most far-reaching arms control proposal in history"; "would
//   have killed our defensive shield"); Address of 13 Oct ("worked through the night"); remarks to State Department and ACDA
//   officials, 14 Oct ("Good ideas, after all, have a life of their own"); network briefing of 14 Oct ("base camp" before a summit
//   "to be held here in the United States").
// Reagan Library, Remarks on Signing the INF Treaty, 8 Dec 1987 (read this session): the East Room, "an entire class", "Dovorey no
//   provorey -- trust, but verify", "You repeat that at every meeting. [Laughter]".
// Reagan's diary, 12 Oct (Brinkley ed., 2007; in copyright, quoted in FRUS doc 308's note): one short sentence.
// The house: built 1909 for the French consul, owned by the city since 1958, used for receptions: Visit Reykjavík and the hmdb
//   markers via search only, so printed as "the city says". The ghost: legend, no names. The British-sale story: no source found.
// Photographs: Reagan Library White House Photo Collection, frames C37391-18, C37401-8A, C37409-29, C37428-18 (roll C37428:
//   photographer Souza). C37391-18 is at Bessastaðir by its own caption, not Höfði as the gallery says.
// Not printed: the storm, the architect, the ghost's name, the "White Lady", Reagan's memoir, times for frames 1-3, the overnight
//   group's hours (FRUS 8 p.m.-4 a.m. against Reagan's "till 6:30 a.m."), INF figures not read.

const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const FW = (312 - 7 - 10.5) / 4;                // the frame width in the strip drawing
const fx = (i) => 10 + 3.5 + i * (FW + 3.5);

const story = `In September 1986 the leaders of the two great nuclear powers were stuck. In Moscow an American reporter, Nicholas Daniloff, had been arrested and accused of spying, and the arms talks in Geneva were becoming, in the Soviet leader’s view, an empty ritual. So Mikhail Gorbachev wrote to Ronald Reagan and proposed that they meet at once, before the full summit already planned for America. He was thinking, he recalled later, of England or Iceland. At the end of the month the meeting was announced, for Reykjavík, from 10 to 12 October. Iceland had less than a fortnight to get ready.
The meetings were at Höfði, a white wooden house on the shore of the bay. The city, which owns it and holds its receptions there, says it was built in 1909 for France’s consul. It is also said to be haunted, by a young woman whose story changes with the teller.
Reagan landed at Keflavík on the Thursday evening, and President Vig­dís Finn­boga­dóttir of Iceland, whose own story is overleaf, was there to meet him. On the Friday he called on her at Bessastaðir. On Saturday the two leaders talked at Höfði for four hours, in a small room with a window on the sea, and that night their experts worked on until morning.
On Sunday Gorbachev opened with a joke, the American record says. The Bible had the first day, then the second; they were only on their second, with a long way to go to the seventh. Reagan said they ought to be resting. Gorbachev agreed, as it was Sunday.
The talks were meant to end at noon. They did not. “I called Nancy and told her I wouldn’t be home for dinner,” Reagan told the American base at Keflavík that night. “She said she understood; in about 6½ hours, I’ll find out.”
The last meeting began at 3.25 in the afternoon, with the foreign ministers, George Shultz and Eduard Shev­ard­nadze, at the table. After a break Reagan read out what he called the most far-reaching arms control proposal in history. For ten years neither side would walk out of the ABM Treaty, which limited defences against missiles. In the first five years each would halve its strategic nuclear arms, and by the end of 1996 every offensive ballistic missile on both sides would be gone.
Gorbachev objected that the second five years covered only one kind of weapon. So Reagan went further. Did Gorbachev mean all nuclear weapons, he asked: cruise missiles, battlefield weapons, all of them? It would be fine with him, he said, if they got rid of every one. Gorbachev said they could. Shultz said, “Let’s do it.” The record of that moment is printed on the right.
Then they came to the laboratory. Reagan’s great hope was SDI, a shield in space against missiles, which its critics called Star Wars. Even with the missiles gone, he argued, a shield would be like keeping gas masks after poison gas had been outlawed. Gorbachev wanted its work kept in the laboratory for the ten years. Reagan would not give way: that, he said later, “would have killed our defensive shield”. They went round and round. If he went home and let the testing leave the laboratory, said Gorbachev, he would be called “a dummy (durak) and not a leader”.
At 6.50 Reagan stood up. Gorbachev asked to be remembered to Nancy, and on the steps they shook hands. A White House photographer, Pete Souza, caught them walking out to the cars in the dusk (marked in red above). Neither man is smiling. In his diary Reagan wrote: “The price was high but I wouldn’t sell & that’s how the day ended.”
Nothing was signed in Reykjavík. But the offers had been made, and two days later Reagan told State Department officials that they would not go away: “Good ideas, after all, have a life of their own.” Fourteen months later the two men met again, at the White House, and signed a treaty: “for the first time in history”, said Reagan, “the complete elimination of an entire class of U.S. and Soviet nuclear missiles”, the intermediate-range ones. That day, 8 December 1987, he quoted a Russian proverb he was fond of: trust, but verify. “You repeat that at every meeting,” said Gorbachev, and the room laughed.`;

const recIntro = `The American record of the last meeting, written up three days later by the notetaker, Tom Simons, and marked Secret. It is in the third person: “he” is whoever is speaking. The State Department has since published it in full. These are extracts.`;

const rec1 = `Ten years from now he would be a very old man. He and Gorbachev would come to Iceland and each of them would bring the last nuclear missile from each country with them. Then they would give a tremendous party for the whole world. … The President would say, “Hello, Mikhail.” And Gorbachev would say, “Ron, is it you?” And then they would destroy the last missiles.
Gorbachev replied that he did not know if we would live another ten years. The President said he was counting on living that long. Gorbachev said that the President had gotten past the dangerous period and would now live to be 100, but in his case he was in the most dangerous period of a man’s life, especially after negotiating with the President, who was sapping all the strength he had.`;

const rec2 = `He asked whether Gorbachev was saying that beginning in the first five-year period and then going on in the second we would be reducing all nuclear weapons—cruise missiles, battlefield weapons, sub-launched and the like. It would be fine with him if we eliminated all nuclear weapons.
Gorbachev said we can do that. We can eliminate them.
The Secretary said, “Let’s do it.”`;

const rec3 = `Shevardnadze said he wanted to say just one thing. The two sides were so close to accomplishing a historic task, to decisions of such historic significance, that if future generations read the minutes of these meetings, and saw how close we had come but how we did not use these opportunities, they would never forgive us. …
The President asked Gorbachev to listen once again to what he had proposed … It is a question of one word. This should not be turned down over a word. …
Gorbachev commented that he could also say the President was using one word to frustrate a meeting that had promised to be historic. But he would speak seriously. It is not just a question of a word, but a question of principle.`;

const recLab = `The Soviet side is for strict observance of the Treaty, and only laboratory research and testing. He could not do without the word “laboratory.” …
The President said that from the beginning of the Treaty there had been this difference. … But we had gone a long way, and what the hell difference did it make. Ten years down the road some country might come along with a madman who wanted to build nuclear weapons again. … But he had promised the American people he would not give up SDI.`;

const rec4 = `(At that point the President stood, and both leaders gathered up their papers and left the room. As they stood together before departing, Gorbachev asked the President to pass on his regards to Nancy Reagan. The President replied that she had decided to keep to her schedule rather than come to Iceland. On the steps outside, they shook hands and parted.)`;

const myths = `“They agreed to scrap all their nuclear weapons.” They talked of it, and in the record Gorbachev said they could. Nothing was agreed, because of the laboratory.
“That is Reagan and President Vigdís at Höfði.” The Reagan Library’s online gallery captions the first frame above so. The photograph’s own record says Bessastaðir, on the Friday.
“The British sold Höfði because of its ghost.” A favourite story; we could find no record of it.`;

const notes = [
  ['FRIDAY 10 OCTOBER', 'Reagan with President Vigdís Finn­boga­dóttir at Bessa­staðir.'],
  ['SATURDAY 11 OCTOBER', 'Gorbachev arrives at Höfði. Both men are smiling.'],
  ['SATURDAY 11 OCTOBER', 'At the table, with the interpreters. Behind them, the sea.'],
  ['SUNDAY 12 OCTOBER, EVENING', 'After the last meeting, walking out to the cars.'],
];

const sheet = [];
notes.forEach(([k, t], i) => {
  sheet.push({ add: { type: 'kicker', x: fx(i), y: 105.5, w: FW, h: 5, color: 'red', text: k } });
  sheet.push({ add: { type: 'body', x: fx(i), y: 110.5, w: FW, h: 11, columns: 1, size: 8.5, leading: 1.3, dropcap: false, indent: false, justify: false, text: t } });
});

const RX = X[4] + 3, RW = 95.33;
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE HOUSE BY THE SEA', sub: 'Reykjavík, October 1986: two leaders, a small white house, and the Sunday they talked of scrapping all their nuclear weapons' } },
    { add: { type: 'image', x: 10, y: 38, w: 312, h: 66.7, img: 'p11-strip', fit: 'contain', caption: '',
      credit: 'WHITE HOUSE PHOTOGRAPHS · RONALD REAGAN PRESIDENTIAL LIBRARY · NO. 4 BY PETE SOUZA · PUBLIC DOMAIN' } },
    ...sheet,
    { add: { type: 'rule', x: 10, y: 123.5, w: 312, h: 1, orientation: 'h', thickness: 0.3 } },
    { add: { type: 'headline', x: 10, y: 126, w: 206.67, h: 22, size: 44, leading: 0.95, text: 'It came down to one word' } },
    { add: { type: 'deck', x: 10, y: 149, w: 206.67, h: 19.5, text: 'For two days in 1986 the leaders of the United States and the Soviet Union met in a small white house by the sea. On the Sunday they talked of scrapping all their nuclear weapons. Then they argued about a laboratory.' } },
    { add: { type: 'body', x: 10, y: 170.5, w: 206.67, h: 177.5, columns: 4, size: 9.5, text: story } },
    { add: { type: 'pullquote', x: 10, y: 350.5, w: 206.67, h: 15, size: 17, text: '“It is a question of one word. This should not be turned down over a word.”', attribution: 'Reagan to Gorbachev, as the American record has it' } },
    { add: { type: 'image', x: 10, y: 368.3, w: 206.67, h: 96.7, img: 'p11-offer', fit: 'contain',
      caption: 'The wedge shows the order of the cuts, not numbers of weapons. Strategic arms are the long-range weapons that each side aimed at the other’s homeland.',
      credit: 'DRAWING: THE WORLD POST · SOURCE: FOREIGN RELATIONS OF THE UNITED STATES' } },
    { add: { type: 'rule', x: 217.67, y: 126, w: 1, h: 339, orientation: 'v', thickness: 0.3 } },
    { add: { type: 'box', x: X[4], y: 126, w: 101.33, h: 288, border: 0.4, borderColor: 'ink', fill: '#f3eee2' } },
    { add: { type: 'kicker', x: RX, y: 129, w: RW, h: 6, color: 'red', text: 'FROM THE RECORD' } },
    { add: { type: 'body', x: RX, y: 135.5, w: RW, h: 19, columns: 1, size: 8.5, leading: 1.3, dropcap: false, indent: false, justify: false, text: recIntro } },
    ...[['BEFORE THE BREAK', rec1, 63], ['AFTER THE BREAK', rec2, 35], ['THE WORD', recLab, 42], ['ONE WORD', rec3, 60], ['6.50 P.M.', rec4, 28]].reduce((acc, [k, t, h]) => {
      const y = acc.y;
      acc.ops.push({ add: { type: 'kicker', x: RX, y, w: RW, h: 5, color: 'ink', text: k } });
      acc.ops.push({ add: { type: 'body', x: RX, y: y + 5, w: RW, h, columns: 1, size: 9, leading: 1.3, dropcap: false, indent: false, justify: false, gap: 0.45, text: t } });
      acc.y = y + 5 + h + 1.5; return acc;
    }, { y: 156.5, ops: [] }).ops,
    { add: { type: 'box', x: X[4], y: 417, w: 101.33, h: 48, border: 0.4, borderColor: 'ink', fill: '#ffffff' } },
    { add: { type: 'kicker', x: RX, y: 420, w: RW, h: 6, color: 'red', text: 'NOT QUITE TRUE' } },
    { add: { type: 'body', x: RX, y: 426.5, w: RW, h: 36, columns: 1, size: 8.5, leading: 1.3, dropcap: false, indent: false, justify: false, gap: 0.45, text: myths } },
  ],
};
