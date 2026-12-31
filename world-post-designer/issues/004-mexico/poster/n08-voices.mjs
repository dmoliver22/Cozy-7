import { readFileSync } from 'node:fs';
import { lines } from './read-widths.mjs';
import { set, text, RED, INK } from '../../../scripts/poster-kit.mjs';
// Voices of the Relaciones geograficas, 1579-1585: answers to the king's fifty questions of 1577. English ours, slightly compressed; "we" for the clerks' "they" (said on the page). Spanish, volume and page of each: research_notes/new-look/D, item 1, by the same names.
// Spaniards who speak are named as Spaniards: Fresnillo, Queretaro (a scribe), Tetela, Dzonot, Kampocolche. Human sacrifice is kept where the same sentence has it (Tamazula). Nobody in 1580 knew how the epidemics came.
// Not to say: every town got a map; the first chocolate; "Tarascan" as their name; Farfan a democrat.
const T = JSON.parse(readFileSync(new URL('./n08-towns.json', import.meta.url)));
export const V = [
  ['Fresnillo', 'Two peoples here used to fight over their borders and their food. Then we came, wrote the Spanish miners. “Since the Spaniards entered they are friends, and have joined together to do us harm.”'],
  ['Tlaltenango', 'In the old days we lived longer, and healthier, because we were not worked as we are worked now. In that time people went about their own pleasures.'],
  ['Tamazula', 'On the hills the priests gave boys’ hearts to a voice. It told them to be strong. People were coming with heads of iron, and horses. Then it would go, and it would be another world.'],
  ['Pátzcuaro', 'When Cortés came, our king went to see him dressed in rags, with a hundred men behind him carrying gold and silver. The Mexicans, his old enemies, looked at his feet and named him Old Sandal.'],
  ['Cuitzeo', 'We were Purépecha. But in a battle one of us lost his father-in-law, and shouted that word: “Tarasco! Tarasco!” The Spaniards took it for our name. They have called us Tarascans ever since.'],
  ['Querétaro', 'When the women cut a maguey they sprinkle its first juice on the fire and on the hinges of the door, a scribe wrote, and say: “Let my husband not weary me, let my husband not weary me.”'],
  ['Huejutla', 'People came to our chief from twenty and thirty leagues away to ask on what day it would rain. He named the day, and told them to sow. He was never wrong.'],
  ['Tetela', 'Why do so many die? “It is a secret of God,” wrote the Spaniard who had to ask. Others blamed the work: the sick were too tired to resist. Beside thirteen questions, one after another, he wrote the same word: blank.'],
  ['Tepoztlán', 'If three or four of us died, we used to call it a great plague. We went naked, slept on the ground and bathed twice a day. Now we wear shirts and sleep in beds, and the wind touches us, and we die.'],
  ['Ajuchitlán', 'God made a man and a woman of clay. They went to bathe, and came apart in the water. So he made them again, of ash and metals, and sent them back to the river, and they held. From those two the world began.'],
  ['Ayutla', 'A man who disobeyed his captain was sent to the war. If he fought badly he was killed. If he fought well they said: “He is right not to obey, for he is a very brave man.”'],
  ['San Pablo Coatlán', 'The first sickness came of fear, because the people from the sky had come. Before that this town had as many people as three deer have hairs.'],
  ['Huatulco', 'We all began to die because they parted us from our gods, who used to tell us what to do to get well. No map was sent. Nobody in all that land could make one, wrote the Spaniard.'],
  ['Santa María', 'Sickness took most of us. Why do we not grow again? Before, a man had ten or twelve wives. Now he has one. We drink a very healthy thing, hot, made of maize and cacao. The Spaniards drink it too, and call it chocolate.'],
  ['Tekit', 'We had a god for everything. When a hunter killed a deer he smeared the god’s face with the blood. When he killed nothing he went home, broke the god and kicked it, “saying that it was not a good god”.'],
  ['Tulum', 'The village is called Tomorrow, or Morning. There is a building like a fortress, of well-cut stone, and nobody living can say who made it, or for what. They fish, wrote the Spaniard who answered, and there is never enough bread.'],
  ['Dzonot', 'Before the Spaniards came we lived as we pleased, always in feasts, dances and weddings. Then they burned our houses and cut down our fruit trees, to make us move, and we died of sorrow. “I believe it,” wrote the Spaniard, “for I saw it.”'],
  ['Kampocolché', 'They have been made so sad by the loss of their feasts, their many wives and their gods that they let themselves die of the thought. That is the reason they give, wrote Juan Farfán, who had helped to conquer them. And it may be so, “for freedom is a great thing”.'],
];
const S = 14, LD = 1.29, HH = 18.5;
// columns: x, y, width, voices, gap, size
const COLS = [[18, 184, 74, [1, 2, 3, 4, 5], 5.6], [99, 255, 74, [6, 7, 8, 11], 6], [180, 272, 69, [9, 10], 9, 16.4], [257, 371, 63, [12], 5], [342, 405, 74, [13], 5],
  [447, 137, 64, [14, 15], 7], [518, 125, 63, [16, 17], 7], [588, 125, 60, [18], 6, 16.4]];
export const place = () => { const o = [], b = []; for (const [x, y0, w, vs, gap, size = S] of COLS) { let y = y0; for (const n of vs) { const [name, t] = V[n - 1], k = size / S, h = lines(t, w, size) * size * .3528 * LD, hh = 7.6 * k;
  o.push({ x, it: [set([`[red]${n}[/] ${name}`], x, y, w, hh, HH * k, {}), text([t], x, y + hh, w, h + 2, 1, { size, leading: LD, gap: 0, indent: false })] }); b.push([n, x, y, x + w, y + hh + h]); y += hh + h + gap; } } return [o, b]; };
export const nums = side => Object.entries(T).map(([n, [x, y]], i) => [x, y, i + 1]).filter(([x]) => (x < 332) === (side === 8)).map(([x, y, i]) => set([String(i)], x - 6 - (side === 9 ? 332 : 0), y - 12.4, 12, 8, 20, { color: INK, align: 'center' }));
export const side = s => { const [o] = place(); return o.filter(v => (v.x < 332) === (s === 8)).flatMap(v => v.it.map(([k, p]) => [k, { ...p, x: p.x - (s === 9 ? 332 : 0) }])); };
if (process.argv[1]?.endsWith('n08-voices.mjs')) console.log(JSON.stringify(place()[1]));
