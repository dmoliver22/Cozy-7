// Walks every path of the oracle on page 15.   node checks/oracle.mjs
import { Q, SUM, LIST } from '../poster/p15.mjs';
const kind = { 17: /go|Do not go/, 19: /luck/i, 21: /marry|marriage|inherit/i, 23: /moved/, 25: /loan|borrow|get it/i, 26: /pay/i, 27: /traveller/ }; let ok = 0; const used = new Set();
for (const [q] of Q) for (let n = 1; n <= 10; n++) { const l = SUM[q + n], a = LIST[l]?.[n]; used.add(l + ':' + n); if (a && kind[q].test(a)) ok++; else console.log('WRONG', q, n, l, a); }
const all = Object.entries(LIST).flatMap(([l, o]) => Object.keys(o).map(n => l + ':' + n)); console.log(ok, 'of', Q.length * 10, 'paths right; lines never used:', all.filter(k => !used.has(k)).length);
