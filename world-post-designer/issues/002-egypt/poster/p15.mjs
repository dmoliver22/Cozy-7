import { fol, flood, head, set, text, note, rule, RED, INK, CREAM } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
// The Sortes Astrampsychi. Questions: P. Oxy. XII 1477 (Grenfell and Hunt 1916, pp. 235-236). The working part: Hercher 1863, our English; seven questions and all their seventy answers, tested by computer (checks/oracle.mjs reads this file and walks all seventy paths).
// For amusement. Not said: that these answers were read at Oxyrhynchus (only the questions are proved there); that Pythagoras or Alexander had to do with it. The questions of enslaved people are named plainly and not made into a game. The first answer of list 46 is the copyist's own slip.
export const Q = [[17, 'Shall I go abroad?'], [19, 'Am I lucky?'], [21, 'Shall I marry, and will it do me good?'], [23, 'Shall I be moved from my place?'], [25, 'Shall I find a loan now?'], [26, 'Shall I pay back what I owe?'], [27, 'Will the one who is away come home?']];
export const SUM = { 18: 93, 19: 79, 20: 35, 21: 8, 22: 46, 23: 24, 24: 27, 25: 71, 26: 18, 27: 15, 28: 37, 29: 56, 30: 102, 31: 38, 32: 34, 33: 3, 34: 68, 35: 76, 36: 50, 37: 53 };
export const LIST = {
  3: { 6: 'The traveller will come, in good health.', 7: 'You will pay now, and be glad.', 8: 'You will not get it now from the one you hope for.', 10: 'You will not be moved now. Do not be afraid.' },
  8: { 2: 'You will be lucky at the last, when very old.', 4: 'Do not go. It will do you no good.' },
  15: { 1: 'You will not pay what you owe.', 2: 'You will not borrow on a pledge.', 4: 'You will be moved, for the worse.', 6: 'You will marry, but you will end it.', 8: 'Your luck comes late. Do not fret.', 10: 'You will go suddenly, and for the good.' },
  18: { 1: 'You will find no loan.', 3: 'You will not be moved now.', 5: 'You will marry, and end it out of jealousy.', 7: 'You will be lucky by your own toil.', 9: 'You will not go now. Wait.' },
  24: { 2: 'You will marry and regret it, with nothing gained.', 4: 'You will be lucky with other people’s goods: you will inherit.', 6: 'You will go, and regret it.' },
  27: { 1: 'You will not be moved.', 3: 'You will marry the one you know, soon, if you want to.', 5: 'You will be lucky by your own toil.', 7: 'You will go far.' },
  34: { 5: 'The traveller will not come: he has married.', 6: 'You will not pay what you owe.', 7: 'You will borrow it and spend it at once.', 9: 'You will be moved. Pack.' },
  35: { 1: 'You are not lucky.', 3: 'You will not go far.' },
  37: { 1: 'The traveller will not come.', 2: 'You will pay now what you owe.', 3: 'You will borrow and be harmed: it will not last.', 5: 'You will not be moved yet.', 7: 'You will marry the one you see every day.', 9: 'You will be lucky in everything.' },
  38: { 4: 'The traveller will not come now. Do not expect him.', 5: 'You will pay now, and be glad.', 6: 'You must not borrow now. Wait.', 8: 'You will soon be moved, for the better.', 10: 'The first marriage will do you harm. Be patient.' },
  46: { 1: 'You will inherit from your parents.', 3: 'You will be lucky, by much hard labour.', 5: 'You will go suddenly and gain much.' },
  50: { 9: 'The traveller will come, in good health.', 10: 'Do not pay now. Wait.' },
  53: { 10: 'The traveller will not come: he is busy.' },
  56: { 2: 'The traveller will not come now.', 3: 'Pay now what you owe, if you really want to.', 4: 'You cannot borrow now. Wait.', 6: 'You will be moved, for the better.', 8: 'You will not marry now. Wait: it is better so.', 10: 'You will soon be lucky, and better off.' },
  68: { 7: 'The traveller will come, late. Be glad.', 8: 'You will not pay now, but in time.', 9: 'You will get it, slowly, from the one you want.' },
  71: { 2: 'You will be moved suddenly, for the better.', 4: 'You can marry well, if you hurry.', 6: 'You will be lucky at the last, and master of a house.', 8: 'You will go suddenly and make a profit.' },
  76: { 8: 'The traveller will not come: he is busy.', 9: 'You will pay now, by your own toil.', 10: 'You cannot borrow now, for nobody will trust you.' },
  79: { 2: 'You will go suddenly, and far.' },
  93: { 1: 'You will not go now.' },
  102: { 3: 'The traveller will not come: he has fallen for a woman.', 4: 'You will not pay now.', 5: 'Borrow. You will not lose by it, you will gain.', 7: 'You will not be moved. Do not fret.', 9: 'You will marry, and grieve, and be sorry.' },
};
const b = [];
// the questions
Q.forEach(([n, q], i) => { const y = 157 + i * 11.4; b.push(set(String(n), 10, y, 15, 12, 24, {}), set(q, 26, y, 130, 12, 24, {})); });
// black sum, red list
Object.entries(SUM).forEach(([s, l], i) => { const x = 163 + (i % 5) * 32.3, y = 157 + Math.floor(i / 5) * 20; b.push(flood(x, y, 29.8, 17.6, CREAM), set(s, x + 1.5, y + 3.1, 12.6, 13, 27, { align: 'center' }), set(String(l), x + 13, y + 3.1, 16, 13, 27, { align: 'center', color: RED })); });
// the lists, five columns
const S = 11.8, LH = S * .3528 * 1.27, CW = 59.5, GX = 3.6, NW = 14.5, est = t => lines(t, CW - NW - 5.5, S);
const cols = [[3, 8, 15], [18, 24, 27, 34], [35, 37, 38, 46], [50, 53, 56, 68], [71, 76, 79, 93, 102]];
cols.forEach((c, i) => {
  const x = 10 + i * (CW + GX), hs = c.map(k => Object.values(LIST[k]).reduce((a, t) => a + est(t) * LH + .8, 0)), free = 464 - 249 - hs.reduce((a, v) => a + v, 0), gap = Math.min(30, free / Math.max(1, c.length - 1)); let y = 249;
  if (free < 4) console.log('p15 column', i + 1, 'too full', free.toFixed(1));
  c.forEach((k, j) => {
    if (j) b.push(rule(x, y - 1.8, CW, { weight: .5 })); b.push(set(String(k), x, y - .4, NW + 1, 13, k > 99 ? 24 : 30, { color: RED }));
    let yy = y; for (const [n, t] of Object.entries(LIST[k])) { const h = est(t) * LH; b.push(note(n, x + NW - .5, yy, 6, LH + .6, { size: S - .6, leading: 1.27, weight: 700 }), text([t], x + NW + 5.5, yy, CW - NW - 5.5, h + 1, 1, { size: S, leading: 1.27, hyphens: false })); yy += h + .8; }
    y = yy + gap;
  });
});
export default [
  fol('For your amusement, though its owner would never have said so'),
  head(['Say a number from one to ten.', 'This book will answer.'], 10, 19, 312, 66, { leading: 1.0 }),
  text(['In about AD 300 somebody in Oxyrhynchus turned over an old list of payments and copied out, by number, the things that people were afraid to ask. The scholars who first printed the scrap could not say what it was for. It was a page of a fortune-teller’s book. The whole book survived elsewhere, in medieval copies, and it still works. These are seven of its 92 questions, with their answers.'], 10, 92, 98, 57, 1, { size: 13, leading: 1.29 }),
  set(['“Is the person abroad alive?”', '“Am I to be sold?”', '“Shall I take to flight?”', '“Have I been poisoned?”'], 116, 92, 106, 56, 25.4, { color: RED, leading: 1.3 }),
  text(['1. Choose a question on the left. Keep its number.', '2. Say aloud the first number from one to ten that comes into your mouth.', '3. Add the two. Find the sum in black. Beside it is a number in red.', '4. Go to the red list below, and read the line with the number you said.', 'One of the seventy answers makes no sense. A copyist slipped, centuries ago. Can you catch it?'], 226, 92, 96, 59, 1, { size: 12.4, leading: 1.25, gap: .3, indent: false }),
  rule(10, 152.5, 312, { weight: 1.2 }), rule(10, 243, 312, { weight: 1.2 }),
  ...b,
];
