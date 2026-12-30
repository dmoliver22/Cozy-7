// Sources. Lion: J. H. Patterson, The Man-Eaters of Tsavo (1907). Runner: research_notes/N, story 3 (kenyans.co.ke, 20 January 2019; en.wikipedia.org), read; accounts differ on
// the year and the distance, and the page says so. Lights: V4, 3.1-3.3: his TED talk, 27 February 2013; Lesilau and others, PLOS ONE, 31 January 2018; WIPO Magazine, 3 August 2023.
// Porters: N, story 1: Report of the Kenya Land Commission (1934), ss. 2048-2068; Hansard, 6 November 1934 and 25 March 1935. Zebra, tent: V6, H.
import { fol, flood, head, set, text, note, pic, rule, RED, CREAM } from '../../../scripts/poster-kit.mjs';
const T = { size: 12.4, leading: 1.31 }, X = 214, W = 108, L = 1.06;
const band = (y, h, t, b, i, dy = 0) => [rule(10, y - 2, 312), set(t, 10, y - .5, 198, h - 2, 56, { weight: i ? 400 : 700, leading: L }), text(b, X, y + 1 + dy, W, h - 4 - dy, 1, T)];
export default [
  fol('Tell somebody these tonight.'),
  set('A lion was tearing at the roof. The telegraph clerk underneath sent this:', 10, 18, 312, 12, 27, { weight: 400 }),
  flood(10, 31, 312, 59, RED),
  head(['Lion fighting with station.', 'Send urgent succour.'], 14, 32, 304, 57, { color: CREAM, maxSize: 78, leading: 1.0 }),
  text([
    'It happened one night on the new railway. A lion that had taken to eating the staff climbed on to the roof of Kimaa station and tried to tear off the corrugated iron. The clerk sat down at his instrument and sent those seven words to the Traffic Manager. The lion cut its feet badly and gave up.'], 10, 92.5, 312, 16, 3, { ...T, gutter: 6 }),
  ...band(111, 63, 'The race started without him. He won it anyway.', [
    'Nyandika Maiyoro, a runner from Kisii, had an interpreter to tell him when his race was called. In Madagascar in 1953 the gun went while the interpreter was in the lavatory. He came back to find the 3,000 metres under way and Maiyoro still standing by the seats. Why aren’t you running? he shouted. This is your race!',
    'Maiyoro walked to the line. The others had run more than 100 metres. He caught them all. (Accounts differ on the year and the distance. They agree that he started late, and won.)'], 1),
  rule(10, 173, 312), pic('n03-turere', 10, 175, 108, 91.87),
  set(['The lions thought he was', 'on guard. He was in bed.'], 124, 174, 198, 44, 56, { leading: L }),
  text([
    'Richard Turere’s father had put him in charge of the cows. They lived beside Nairobi National Park, and at night the lions walked out of it and ate them. He tried a fire. It helped the lions to see. He tried a scarecrow. On the second night, he says, they thought: this thing is not moving.',
    'One night he walked round the shed with a torch, and no lion came. So he built somebody who would walk round it for ever. He took a car battery, the blinker from a motorcycle and some torch bulbs, and made the fence flash. “I was sleeping in my bed,” he said. He was eleven.',
    'Later the neighbours had lights too. Scientists counted the attacks at forty-three farms: 184 before the lights, and seven after.'], 124, 219.5, 198, 47, 2, { ...T, gutter: 6 }),
  note('Richard Turere, some years later. Photograph: Lion Lights, CC BY 4.0, from WIPO Magazine; printed here in dots', 10, 267.6, 200, 5),
  ...band(276, 67, 'Thousands died carrying Britain’s war. Britain kept their pay.', [
    'In the First World War Britain made East Africans carry its army’s loads. More than 400,000 were on the books. Many died under names that their families did not know, so nobody claimed their wages.',
    'In 1933 a government commission found that the pay of thousands had been “retained by the British Government for its own use”. London then gave Kenya £50,000 for its land plans. Would the dead men’s families have any of it? a member of Parliament asked in 1935. “No, Sir,” said the minister.'], 1),
  ...band(344, 58, 'The doctor is on his way. He is on a zebra.', [
    'Dr Rosendo Ayres Ribeiro came from India in 1899 and began with a surgery in a tent. In 1907, says The Standard of Nairobi, he bought a tame zebra and rode it to see his patients. Later he sold it to a zoo in India, for 800 rupees.',
    'A young tame zebra will follow you into the house and jump on your bed, wrote Sir Charles Eliot, who had run the country, and make you “realise what horse-play means”.'], 0),
  rule(10, 401, 312), set(['Whenever', 'she went for', 'a walk, so did', 'her tent.'], 10, 402.5, 104, 62, 42, { weight: 400, leading: 1.02 }), pic('n03-tent', 116, 403, 92, 60),
  text([
    'In Lamu, about 1910, a lady of rank did not go out in a veil. She went out in a tent: two cloths on sticks, with one bearer in front, one behind, and the lady walking in the middle, where nobody could see her.',
    'The Englishman C. H. Stigand thought that it looked like “a party of children playing at elephants under the tablecloth”. The bearers were slaves.'], X, 404, W, 58, 1, T),
];
