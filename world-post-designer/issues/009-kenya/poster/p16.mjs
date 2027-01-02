// Next month: what Issue 010 prints on pages 1, 2, 3, 4 and 12. The boy and the paper men: 010-china/research_notes/R; the letter: P; the silkworms: A. Stein, Ancient Khotan, 1907, a legend, and Stein calls it one.
import { fol, flood, head, set, text, note, pic, rule, RED, CREAM } from '../../../scripts/poster-kit.mjs';
import { lines } from './read-widths.mjs';
const HK = [
  ['1, 2', 'Robert Press, Ripples of Hope; Ukombozi Review, 2023, reading the newspapers of 1992.'],
  ['3', 'J. H. Patterson, The Man-Eaters of Tsavo, 1907; C. H. Stigand, The Land of Zinj, 1913; The Standard of Nairobi; PLOS ONE, 2018; the Kenya Land Commission, 1934; Hansard, 1935.'],
  ['4', 'Hugh Tracey’s notes, International Library of African Music.'],
  ['5', 'María Martinón-Torres and others, Nature, 2021.'],
  ['6', 'V. E. Fuchs, The Geographical Journal, 1935.'],
  ['7', 'Africa Digest and Hansard, 1959.'],
  ['8, 9', 'Patterson and Stigand, and Sir Charles Eliot, The East Africa Protectorate, 1905. Each tells it in his own way.'],
  ['10', 'Felice Benuzzi, No Picnic on Mount Kenya.'],
  ['11', 'The High Court in London, 5 October 2012.'],
  ['12', 'The Mombasa chronicle, in W. F. W. Owen, 1833; Boxer and Azevedo, Fort Jesus.'],
  ['13', 'Peter Fullerton, Daily Nation, 2007; The Standard of Nairobi.'],
  ['14', 'The Standard, 2017; Citizen Digital, 2022. The sky: our own sums. We have not cooked the recipe.'],
  ['15', 'The riddles of M. W. H. Beech, 1918, and A. C. Hollis, 1905 and 1909.'],
  ['16', 'The Peking Gazette, 1881 to 1883. The silkworms are a legend.'],
];
const S = 13, LD = 1.3, L = S * .3528 * LD, W = 98, IN = 13, Y0 = 347, YB = 464, n = (t) => lines(t, W - IN, S);
const LIST = (() => { const o = []; let c = 0, y = Y0; for (const [p, t] of HK) { const h = n(t) * L; if (y + h > YB) { c++; y = Y0; } const x = 10 + c * 107; o.push(text([p], x, y, IN, L + 2, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }), text([t], x + IN, y, W - IN, h + 2, 1, { size: S, leading: LD, gap: 0, indent: false, hyphens: false })); y += h + 2; } o.end = [c, y]; console.log('p16 list ends', c, y.toFixed(1)); return o; })();
const [EC, EY] = LIST.end;
export default [
  fol('Next month: China'),
  flood(10, 18, 312, 226, RED),
  pic('n16-name', 186, 20, 132, 224),
  set(['They had', 'tied him up', 'to be', 'beheaded.', 'Then he', 'began to', 'shout.'], 18, 21, 176, 176, 63, { color: CREAM, leading: 1.03 }),
  text(['Kaifeng, 1881. The court had his confession. What he shouted was the last thing that the governor wanted to hear.'], 18, 203, 150, 36, 1, { size: 20, leading: 1.32, color: CREAM, indent: false }),
  head('China', 10, 246.5, 90, 40, {}),
  set('Issue 10', 10, 289, 60, 11, 25, { color: RED }),
  set(['All night they beat', 'gongs, to keep off men', 'made of paper.'], 112, 250, 100, 32, 25, { leading: 1.07 }),
  set(['What did the guards', 'not dare to search?', 'The princess knew.'], 222, 250, 100, 32, 25, { leading: 1.07 }),
  text(['She wrote to her husband that she would sooner be married to a pig. After China come Australia and Ethiopia. Ask where you found this one.'], 112, 283, 210, 16, 1, { size: 14.4, leading: 1.33, gap: 0, indent: false }),
  rule(10, 305, 312, { thickness: .8 }),
  set(['How we know'], 10, 308.5, 98, 14, 32, { leading: 1.0 }),
  text(['Every story comes from a record that you can look up. Where the sources disagree, or only one side speaks, we say so.'], 10, 324, 312, 14, 1, { size: 14.4, leading: 1.32, gap: 0, indent: false }),
  ...LIST,
  text(['Pictures'], 10 + EC * 107, EY + 1, W, 7, 1, { size: S, leading: LD, gap: 0, indent: false, weight: 700, color: RED }),
  text(['6: NASA. 8, 9: Natural Earth; GeoNames. 3: Lion Lights, from WIPO Magazine. 10: after J. D. Melhuish. 12: Public Library of Évora. The other drawings are ours.'], 10 + EC * 107, EY + 7, W, 464 - EY - 7, 1, { size: S, leading: LD, gap: 0, indent: false, hyphens: false }),
];
