import { fol, flood, set, text, note, pic, rule, RED, INK, CREAM } from '../../../scripts/poster-kit.mjs';
// New Delhi, 24 May 1971. HC = Delhi High Court, 24 Nov 1971 (indiankanoon 1463941); LS71 = Lok Sabha Debates, 26 May 1971, cols. 155-168 (checked on the page images); RC = Reddy Commission, conclusions, in Committees and Commissions in India 1977, pp. 429-447 (text layer only: nothing from it stands in quotation marks here); LS72 = Lok Sabha Debates, 30 May 1972; KP = Kidwai and Patra, extract. Notes: research_notes/new-look/A, story 1.
// Not to say: that she phoned; that it was her money; that he imitated her; that anybody was murdered; restaurant, suitcase, a trial of ten minutes; "Bar-at-law".
const T = [
  ['11.30', 'in the morning', 'Ved Prakash Malhotra, chief cashier of the State Bank of India in Parliament Street, picks up his telephone. A man says he is the Prime Minister’s secretary. She needs six million rupees, about 800,000 dollars, for Bangladesh, which is fighting for its freedom next door, and nobody may know. Malhotra hesitates. Then speak to her yourself, says the man, and a woman comes on. Malhotra believes it is Indira Gandhi. A courier will give him a code word, she says.'],
  ['12.30', 'after noon', 'Porters carry a box out of the strong room. In it are 60,000 hundred-rupee notes, some 62 kilos of them. His colleagues ask for a receipt. He will give them one soon. He takes no guard, drives the bank’s car himself, and stops for a man in the street who says the code word. The box goes off in a taxi.'],
  ['2.30', 'in the afternoon', 'Malhotra has been to the Prime Minister’s house for his receipt, and then to parliament, where he found the real secretary. Nobody had telephoned. “I’m dead! I’m robbed!” cries Malhotra. Now he is telling the police.'],
  ['8.00', 'in the evening', 'The man who took the box comes home to the rest house where he lives. He is Rustom Nagarwala, once an army captain. Since lunch he has had his face shaved and his hair dyed. He is carrying a scooter tyre, with 30,000 rupees in it, and the police are waiting. The newspapers said that he bargained for a reward before he told them where the rest was.'],
  ['10.30', 'at night', 'All the money is back, except for 57 notes.'],
];
const H = [80, 60, 48, 68, 24], Y = []; H.reduce((y, h, i) => (Y[i] = y, y + h), 84);
const P = [
  'Two days later, in parliament, the Finance Minister was asked how the cashier could have known the voice. “The Prime Minister’s voice is known to every living person in this country,” he said, “because she talks in public meetings, on the radio and so on.”',
  '“And to so many dead people also,” said Piloo Mody, from the benches opposite.',
  'The next day Nagarwala confessed. He had played a joke, he said, and done both voices. He was tried and sentenced the same day, and the sentence was thrown out. A second trial had begun when his heart failed, on his fiftieth birthday. The cashier had been arrested too, and the court let him go.',
  'In 1977 Indira Gandhi lost power, and the new government, her opponents, put a judge on the case. Some said that the money had been hers, and the call too. He looked in her own account and found 150 rupees. And he was sure of three things. She had not telephoned. Nagarwala had not confessed freely. And he could not have been the woman: he was no good at women’s voices.',
  'So there was somebody else. Who, the judge could not find out.',
];
export default [
  fol('New Delhi, Monday 24 May 1971'),
  set(['The man who confessed to the call', 'could not have done the voice.'], 10, 19, 312, 56, 62, { leading: 1.08 }),
  ...T.flatMap(([t, d, s], i) => [rule(10, Y[i] - 3, 192, { thickness: .35 }), set([t], 10, Y[i], 52, 24, 48, { color: RED }), note(d, 10.6, Y[i] + 19, 50, 7, { size: 12, color: RED, weight: 700 }), text([s], 62, Y[i] + .5, 140, H[i] - 4, 1, { size: i === 4 ? 21 : 16, leading: 1.36, gap: 0, hyphens: false })]),
  text(P, 214, 81, 108, 236, 1, { size: 16, leading: 1.36, indent: true, hyphens: false }),
  pic('n02-tyre', 214, 308, 64, 64), note(['30,000 rupees', 'came home', 'in this.'], 284, 330, 38, 20, { size: 13, color: INK, weight: 700 }),
  flood(10, 378, 312, 86.7, INK),
  set(['There was', 'another telephone', 'call that day.'], 18, 385, 146, 72, 46, { color: CREAM, leading: 1.08 }),
  text(['At seven that evening, before Nagarwala came home, the telephone rang at the rest house. A policeman picked it up. A woman asked for Nagarwala, and she would not say who she was.', 'Neither would he.'], 166, 384, 150, 79, 1, { size: 23.5, leading: 1.34, color: CREAM }),
];
