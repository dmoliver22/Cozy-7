// Sources. Lion: J. H. Patterson, The Man-Eaters of Tsavo (1907). Runner: research_notes/N, story 3 (kenyans.co.ke, 20 January 2019; en.wikipedia.org), read; accounts differ on
// the year and the distance. Porters: N, story 1: Report of the Kenya Land Commission (1934), ss. 2048-2068; Hansard, 6 November 1934 and 25 March 1935. Zebra, satellite, tent: V4, G, F.
import { fol, flood, head, set, text, rule, RED, WHITE } from '../../../scripts/poster-kit.mjs';
const T = { size: 12.2, leading: 1.31 }, X = 214, W = 108;
const items = [
  [50, 77, 'A lion was tearing off the roof. The clerk below sent this.', [
    'One night on the new railway, a lion that had taken to eating the staff climbed on to the roof of Kimaa station and began to tear off the corrugated iron. The telegraph clerk was in the room underneath. He sat down at his instrument and sent those seven words to the Traffic Manager.',
    'The lion cut its feet badly and gave up.'], 30],
  [128, 62, 'The race started without him. He won it anyway.', [
    'Nyandika Maiyoro, a runner from Kisii, had an interpreter to tell him when his race was called. In Madagascar in 1953, one account says, the gun went while the interpreter was in the lavatory. He came back to find the 3,000 metres under way and Maiyoro still standing by the seats. Why aren’t you running? he shouted. This is your race!',
    'Maiyoro walked to the line. The others had run more than 100 metres. He caught them all.']],
  [191, 80, 'Thousands died carrying Britain’s war. Britain kept their pay.', [
    'In the First World War Britain made East Africans carry its army’s loads. More than 400,000 were on the books. Many died under names that their families did not know, so nobody claimed their wages.',
    'In 1933 a government commission found that the pay of thousands had been “retained by the British Government for its own use”. London then gave Kenya £50,000 for its land plans. Would the dead men’s families have any of it? a member of Parliament asked in 1935. “No, Sir,” said the minister.']],
  [272, 62, 'The doctor will see you now. He came by zebra.', [
    'Dr Rosendo Ayres Ribeiro came from India in 1899 and began with a surgery in a tent. In 1907, says The Standard of Nairobi, he bought a tame zebra and rode it to see his patients. Later he sold it to a zoo in India, for 800 rupees.',
    'There was another that followed its owner into the house and jumped on the bed. It showed you, wrote the Commissioner, “what horse-play means”.']],
  [335, 74, 'Her satellite took off from the sea. It helped find a black hole.', [
    'Marjorie Townsend ran a project for NASA. On 12 December 1970 an Italian team launched her satellite from a platform off the coast of Kenya. It was the country’s seventh independence day, so, NASA says, she named it Uhuru, the Swahili for freedom.',
    'It was the first satellite sent up only to look at the sky in X-rays. It counted 339 sources. One of them, its team said, was “probably the first black hole”.']],
  [410, 56, 'Whenever she went for a walk, so did her tent.', [
    'In Lamu, about 1910, a lady of rank did not go out in a veil. She went out in a tent: two cloths on four sticks, with a slave in front, a slave behind, and the lady walking in the middle, where nobody could see her.',
    'C. H. Stigand, an Englishman, thought that it looked like “a party of children playing at elephants under the tablecloth”.']],
];
export default [
  fol('Six things to tell somebody tonight.'),
  head('One lion, one zebra, one rocket. All true.', 10, 17, 312, 28, { color: RED }),
  ...items.flatMap(([y, h, t, b, dy = 0], i) => [
    rule(10, y - 2, 312), set(t, 10, y, 198, h - 3, 60, { weight: i % 2 ? 400 : 700, leading: 0.94 }),
    text(b, X, y + 1 + dy, W, h - 5 - dy, 1, T)]),
  flood(X, 51, W, 26, RED),
  set('Lion fighting with station. Send urgent succour.', X + 4, 53.5, W - 8, 22, 25, { color: WHITE, leading: 1 }),
];
