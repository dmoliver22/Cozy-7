import { readFileSync } from 'node:fs';
import { lines } from './read-widths.mjs';
import { set, text, RED, INK, CREAM } from '../../../scripts/poster-kit.mjs';
// Voices of the Relaciones geograficas, 1579-1585: answers to the king's fifty questions of 1577. English ours, slightly compressed; "we" for the clerks' "they" (said on the page). Spanish, volume and page of each: research_notes/new-look/D, item 1, by the same names.
// Spaniards who speak are named as Spaniards: Fresnillo, Queretaro (a scribe), Tetela, Dzonot, Kampocolche. Eighteen voices were chosen first; six left the page after the first review (Tlaltenango, Huejutla, Ayutla, Huatulco, Santa Maria, Tulum). Human sacrifice is kept where the same sentence has it (Tamazula). Nobody in 1580 knew how the epidemics came.
// Not to say: every town got a map; the first chocolate; "Tarascan" as their name; Farfan a democrat.
const T = JSON.parse(readFileSync(new URL('./n08-towns.json', import.meta.url)));
export const V = [
  ['Fresnillo', 'Two peoples here used to fight over their borders and their food. Then we came, wrote the Spanish miners. “Since the Spaniards entered they are friends, and have joined together to do us harm.”'],
  ['Tamazula', 'On the hills the priests gave boys’ hearts to a voice. It told them to be strong. People were coming with heads of iron, and horses. Then it would go, and it would be another world.'],
  ['Pátzcuaro', 'When Cortés came, our king went to see him dressed in rags, with a hundred men behind him carrying gold and silver. The Mexicans, his old enemies, looked at his feet and named him Old Sandal.'],
  ['Cuitzeo', 'We were Purépecha. But in a battle one of us lost his father-in-law, and shouted the word for one: “Tarasco! Tarasco!” The Spaniards took it for our name. They have called us Tarascans ever since.'],
  ['Querétaro', 'When the women cut a maguey they sprinkle its first juice on the fire and on the hinges of the door, a scribe wrote, and say: “Let my husband not weary me, let my husband not weary me.”'],
  ['Tetela', 'Why do so many die? “It is a secret of God,” wrote the Spaniard who had to ask. Beside thirteen questions, one after another, he wrote the same word: blank.'],
  ['Tepoztlán', 'If three or four of us died, we used to call it a great plague. We went naked, slept on the ground and bathed twice a day.', ['Now we wear', 'shirts and sleep', 'in beds, and', 'the wind', 'touches us,', 'and we die.']],
  ['Ajuchitlán', 'God made a man and a woman of clay. They went to bathe, and came apart in the water. So he made them again, of ash and metals, and sent them back to the river, and they held. From those two the world began.'],
  ['San Pablo Coatlán', 'The first sickness came of fear, because the people from the sky had come. Before that this town had as many people as three deer have hairs.'],
  ['Tekit', 'We had a god for everything. When a hunter killed a deer he smeared the god’s face with the blood. When he killed nothing he went home, broke the god and kicked it, “saying that it was not a good god”.'],
  ['Dzonot', 'Before the Spaniards came we lived as we pleased, always in feasts, dances and weddings. Then they burned our houses and cut down our fruit trees, to make us move, and we died of sorrow. “I believe it,” wrote the Spaniard, “for I saw it.”'],
  ['Kampocolché', 'They have been made so sad by the loss of their feasts, their many wives and their gods that they let themselves die of the thought. That is the reason they give, wrote Juan Farfán, who had helped to conquer them. And it may be so, “for freedom is a great thing”.'],
];
const S = 16.4, LD = 1.29, HH = 21.5, HM = 9;
// columns: x, y, width, voices, gap
const COLS = [[239, 160, 80, [1], 8], [190, 255, 57, [2], 8], [18, 262, 78, [3, 4], 8], [104, 274, 76, [5, 6], 8], [190, 351, 66, [8], 6], [262, 386, 59, [9], 5], [342, 120, 72, [7], 5], [450, 138, 60, [10], 6], [517, 138, 63, [11], 6], [587, 138, 61, [12], 6]];
export const place = () => { const o = [], b = []; for (const [x, y0, w, vs, gap] of COLS) { let y = y0; for (const n of vs) { const [name, t, big] = V[n - 1], h = lines(t, w, S) * S * .3528 * LD;
  o.push({ x, it: [set([`[red]${n}[/] ${name}`], x, y, Math.min(w + 4, (x < 332 ? 322 : 646) - x), HM, HH, {}), text([t], x, y + HM, w, h + 2, 1, { size: S, leading: LD, gap: 0, indent: false }), ...(big ? [set(big, x, y + HM + h + 3, w + 8, 80, 35, { color: RED, leading: 1.04 })] : [])] }); const e = y + HM + h + (big ? 80 : 0); b.push([n, x, y, x + w, e]); y = e + gap; } } return [o, b]; };
const N9 = 332, here = (x, s) => (x < 332) === (s === 8);
export const nums = s => Object.entries(T).map(([n, [x, y]], i) => [n, x, y, i + 1]).filter(([, x]) => here(x, s)).flatMap(([n, x, y, i]) => { const X = x - (s === 9 ? N9 : 0); return [set([String(i)], X - 6, y - 13.7, 12, 9, 22, { color: i === 7 ? CREAM : INK, align: 'center' }), ((q) => set([n], X - q, y + 1.2, 2 * q, 7, 15, { color: INK, align: 'center' }))(n.length * 1.3 + 2)]; });
export const side = s => place()[0].filter(v => here(v.x, s)).flatMap(v => v.it.map(([k, p]) => [k, { ...p, x: p.x - (s === 9 ? N9 : 0) }]));
if (process.argv[1]?.endsWith('n08-voices.mjs')) console.log(JSON.stringify(place()[1]));
