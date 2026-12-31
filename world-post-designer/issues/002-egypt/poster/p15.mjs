import { fol, flood, head, set, text, note, pic, rule, RED, INK, CREAM, WHITE } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// The Sortes Astrampsychi. Questions: P. Oxy. XII 1477 (Grenfell and Hunt 1916, pp. 235-236). The working part: Hercher 1863, our English; five questions and all their fifty answers, tested by computer (checks/oracle.mjs reads this file and walks every path). In the red panel: questions 74, 80 and 91 with answers from the same edition (lists 85, 88; 80 of the 40s; 91), our English; the 1916 editors print "am I to be sold up?".
// For amusement. Not said: that these answers were read at Oxyrhynchus (only the questions are proved there); that Pythagoras or Alexander had to do with it. The questions of enslaved people are named plainly and not made into a game. The first answer of list 46 is the copyist's own slip.
export const Q = [[17, 'Shall I go abroad?'], [19, 'Am I lucky?'], [21, 'Shall I marry, and will it do me good?'], [26, 'Shall I pay back what I owe?'], [27, 'Will the one who is away come home?']];
export const SUM = { 18: 93, 19: 79, 20: 35, 21: 8, 22: 46, 23: 24, 24: 27, 25: 71, 26: 18, 27: 15, 28: 37, 29: 56, 30: 102, 31: 38, 32: 34, 33: 3, 34: 68, 35: 76, 36: 50, 37: 53 };
export const LIST = {
  3: { 6: 'The traveller will come, in good health.', 7: 'You will pay now, and be glad.' },
  8: { 2: 'You will be lucky at the last, when very old.', 4: 'Do not go. It will do you no good.' },
  15: { 1: 'You will not pay what you owe.', 6: 'You will marry, but you will end it.', 8: 'Your luck comes late. Do not fret.', 10: 'You will go suddenly, and for the good.' },
  18: { 5: 'You will marry, and end it out of jealousy.', 7: 'You will be lucky by your own toil.', 9: 'You will not go now. Wait.' },
  24: { 2: 'You will marry and regret it, with nothing gained.', 4: 'You will be lucky with other people’s goods: you will inherit.', 6: 'You will go, and regret it.' },
  27: { 3: 'You will marry the one you know, soon, if you want to.', 5: 'You will be lucky by your own toil.', 7: 'You will go far.' },
  34: { 5: 'The traveller will not come: he has married.', 6: 'You will not pay what you owe.' },
  35: { 1: 'You are not lucky.', 3: 'You will not go far.' },
  37: { 1: 'The traveller will not come.', 2: 'You will pay now what you owe.', 7: 'You will marry the one you see every day.', 9: 'You will be lucky in everything.' },
  38: { 4: 'The traveller will not come now. Do not expect him.', 5: 'You will pay now, and be glad.', 10: 'The first marriage will do you harm. Be patient.' },
  46: { 1: 'You will inherit from your parents.', 3: 'You will be lucky, by much hard labour.', 5: 'You will go suddenly and gain much.' },
  50: { 9: 'The traveller will come, in good health.', 10: 'Do not pay now. Wait.' },
  53: { 10: 'The traveller will not come: he is busy.' },
  56: { 2: 'The traveller will not come now.', 3: 'Pay now what you owe, if you really want to.', 8: 'You will not marry now. Wait: it is better so.', 10: 'You will soon be lucky, and better off.' },
  68: { 7: 'The traveller will come, late. Be glad.', 8: 'You will not pay now, but in time.' },
  71: { 4: 'You can marry well, if you hurry.', 6: 'You will be lucky at the last, and master of a house.', 8: 'You will go suddenly and make a profit.' },
  76: { 8: 'The traveller will not come: he is busy.', 9: 'You will pay now, by your own toil.' },
  79: { 2: 'You will go suddenly, and far.' },
  93: { 1: 'You will not go now.' },
  102: { 3: 'The traveller will not come: he has fallen for a woman.', 4: 'You will not pay now.', 9: 'You will marry, and grieve, and be sorry.' },
};
const b = [];
const step = (n, s, x, y, w) => [set(n, x, y - 2.2, 9, 13, 27, { color: RED }), note([s], x + 9, y, w - 9, 12.6, { size: 12.6, leading: 1.32, weight: 700 })];
// 1: the questions
Q.forEach(([n, q], i) => { const y = 173 + i * 12; b.push(set(String(n), 10, y, 15, 12, 24.5, {}), set(q, 26, y, 136, 12, 24.5, {})); });
// 3: black sum, red list
Object.entries(SUM).forEach(([s, l], i) => { const x = 165 + (i % 5) * 31.8, y = 174.5 + Math.floor(i / 5) * 14.8; b.push(flood(x, y, 29.8, 13.6, CREAM), set(s, x + 1.5, y + 1.3, 12.6, 12, 26, { align: 'center' }), set(String(l), x + 13, y + 1.3, 16, 12, 26, { align: 'center', color: RED })); });
// 4: the lists, five columns, every list set close: a red number, then its lines
const S = 12.2, LH = S * .3528 * 1.25, CW = 59.5, GX = 3.6, NW = 15.5, est = t => lines(t, CW - NW - 5.8, S), Y0 = 252, Y1 = 406.5;
const cols = [[3, 8, 15, 18], [24, 27, 34, 35], [37, 38, 46], [50, 53, 56, 68], [71, 76, 79, 93, 102]];
cols.forEach((c, i) => {
  const x = 10 + i * (CW + GX), hs = c.map(k => Math.max(11.4, Object.values(LIST[k]).reduce((a, t) => a + est(t) * LH + .7, 0))), free = Y1 - Y0 - hs.reduce((a, v) => a + v, 0), gap = free / Math.max(1, c.length - 1); let y = Y0;
  console.log('p15 column', i + 1, 'gap', gap.toFixed(1));
  c.forEach((k, j) => {
    if (j) b.push(rule(x, y - gap / 2 - .6, CW, { weight: .5 })); b.push(set(String(k), x, y - .6, NW + 1, 13, k > 99 ? 25 : 31, { color: RED }));
    let yy = y; for (const [n, t] of Object.entries(LIST[k])) { const h = est(t) * LH; b.push(note(n, x + NW - .3, yy + .1, 6, LH + .6, { size: S - .6, leading: 1.25, weight: 700 }), text([t], x + NW + 5.8, yy, CW - NW - 5.8, h + 1, 1, { size: S, leading: 1.25, hyphens: false })); yy += h + .7; }
    y += hs[j] + gap;
  });
});
const ask = (x, w, q, a) => [set(q, x, 87, w, 26, 27, { color: WHITE, leading: 1.09 }), ...a.map((s, i) => set(s, x, 116.5 + i * 15.4, w, 21, 16.4, { color: WHITE, leading: 1.12 }))];
export default [
  fol('For your amusement, though its owner would never have said so.'),
  head(['Say a number, and this book', 'will tell your fortune.'], 10, 19, 312, 62, { leading: 1.03, maxSize: 84 }),
  // the questions that were no game, with answers from the same book
  flood(10, 82, 312, 73, RED),
  text(['About the year 300 somebody in the town of Oxyrhynchus turned over an old list of payments and copied out, by number, the things that people asked the gods. It was a page of a fortune-teller’s book. The whole book survived in medieval copies, with its answers.', 'Some who asked were enslaved. We have left their questions out of the game, which has five of the ninety-two.'], 16, 87, 90, 66, 1, { size: 13, leading: 1.28, gap: .5, indent: false, color: WHITE }),
  ...ask(114, 62, ['“Am I to', 'be sold?”'], ['You will not be sold. You will be set free.', 'You will be sold, and not set free.']),
  ...ask(183, 66, ['“Is the person', 'abroad alive?”'], ['He is alive, and he is coming. Do not worry.', 'He is not alive. He was poisoned.']),
  ...ask(256, 62, ['“Have I been', 'poisoned?”'], ['You have been poisoned. Help yourself.', 'You have not been poisoned. You have been bewitched.']),
  ...step('1', 'Choose a question. Keep its number.', 10, 161, 146),
  ...step('2', 'Say a number from one to ten, the first that comes.', 165, 161, 78), ...step('3', 'Add the two. Find the sum in black, and its red number.', 245, 161, 77),
  rule(10, 236.5, 312, { weight: 1.2 }),
  ...step('4', 'Find that red number below, and read the line with the number you said. So: question 21, and you say 3. That makes 24. Go to list 27, line 3.', 10, 241.5, 312),
  ...b,
  rule(10, 410, 312, { weight: 1.2 }),
  set('Which was written first?', 10, 414, 130, 14, 29, {}),
  text(['Four lines from pages 8 and 9. Put them in order of age, and do not turn back.', 'And one of the fifty answers above answers the wrong question. A copyist slipped, centuries ago. Which?'], 10, 428, 78, 37, 1, { size: 12.6, leading: 1.26, gap: 5 }),
  set(['A. “How can I forget you?”', 'B. “Send me as many cheeses as you can.”', 'C. “I have not received a single line from you.”', 'D. “Truly, none of us has any trousers!”'], 96, 427.5, 146, 37, 20, { leading: 1.28 }),
  set('The answers', 248, 414, 74, 14, 29, { color: RED }),
  pic('n15-frame', 248, 428, 74, 30), note('Hold this page up to the light.', 248, 459, 74, 5.8, { size: 11.4, weight: 700 }),
];
