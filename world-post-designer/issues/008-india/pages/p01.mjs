// Issue 008 · page 1 · front: the clock. A drawn clock at half a minute to twelve, with the order of the night beside it, under the
// headline; the story down the two left columns; the pledge as a document, Nehru's Hindustani words, the stat and the contents below the clock.
// Facts: Constituent Assembly Debates vol. V, 14 August 1947, pp. 1–11 (ledger A §§2–6; V1 read the order, the silence, Nehru's translated
// Hindustani, the English speech, Radhakrishnan's "as soon as the clock strikes 12", Kamath, "Aye", the President's instructions and
// "half a minute to 12", the midnight pledge, the message to the Viceroy and Hansa Mehta's flag on page images of Parliament's 1997 reprint).
// The pledge is set in our own type in its midnight wording (V1 §1.9: identical in all three editions). 15 August 1947 was a Friday (the
// record's adjournment: "Friday, the 15th August 1947"). Mountbatten was not in the hall (Campbell-Johnson; A §§2, 7). No conch, no astrologers.
// The hall: "Constitution Hall of Parliament House" (Lok Sabha 1997 reprint, foreword and preface, read at source); the building is round
// (Byron 1931, Architectural Review, Fig. 7). Stat: Burrard 1907, Table IX, mean of six stations 29,002 ft (ledger C; V2).

const story = `At eleven o’clock on the night of 14 August 1947, a Thursday, the Constituent Assembly of India met in New Delhi, in the Constitution Hall of the great round building that became India’s Parliament House. Its members had been chosen to write a constitution for a free India. That night they had a different job: to take power from the British at the stroke of midnight.
Dr Rajendra Prasad, the Assembly’s President, began with a song. “The first item on the Agenda is the singing of the first verse of Vande Mataram,” he said. “We will listen to it all standing.” Sucheta Kripalani, a member from the United Provinces, sang it. Prasad gave his address in Hindustani. The English version in the record does not hide his sorrow: “The country, which was made by God and Nature to be one, stands divided today.” Then the House stood in silence for two minutes “to honour the memory of those who have died in the struggle for freedom in India and elsewhere”.
Jawaharlal Nehru, who was to be free India’s first Prime Minister, rose to move the motion. He spoke first in Hindustani, and he did not pretend that the night was all joy. In the Punjab, which was about to be cut in two, there was killing. “Not far from Delhi, big cities are ablaze and its heat is reaching us here,” he said, in the record’s English translation. “Our happiness cannot be complete.”
Then he spoke in English, in the words that made the night famous: “Long years ago we made a tryst with destiny, and now the time comes when we shall redeem our pledge, not wholly or in full measure, but very substantially. At the stroke of the midnight hour, when the world sleeps, India will awake to life and freedom.”
He did not say them at midnight. Nehru sat down well before it, perhaps half an hour before; the record gives no times. Two more speeches followed. A Muslim member from the United Provinces, Chaudhari Khaliquzzaman, seconded the motion in Hindustani. Then the philosopher Dr S. Radhakrishnan spoke at length in English. “The body politic may be divided,” he said, “but the body historic lives on.” And from midnight, he warned, “we cannot throw the blame on the Britisher.” He ended by asking the House to take the pledge “as soon as the clock strikes 12”.
By now the clock was in charge. H. V. Kamath had two amendments ready, but “since the zero hour is fast approaching”, he said, he would not move them. The members said “Aye”. Prasad told them what would happen next. He would read the pledge out sentence by sentence, in Hindustani and then in English, and they would say each sentence after him. Visitors were to stay in their seats.
Then he waited. “It is just half a minute to 12,” he said. “I am expecting the clock to strike 12.”
The record tells the next moment in one line: “As the clock struck twelve (mid-night), Mr. President and all the Members stood up and took the pledge.” Their words are printed on this page. Nobody made a speech at midnight itself, and the Viceroy, Lord Mountbatten, was not in the hall.
The Assembly sent him a message instead: it had “assumed power for the governance of India”, and it wanted him to stay on as the first Governor-General of the free country. Prasad and Nehru were to carry it to him themselves. Then Hansa Mehta rose with a flag. “It is in the fitness of things,” she said, “that this first flag that will fly over this august House should be a gift from the women of India.” The record lists the seventy-four women of the committee that gave it. Number 68 on the list is Nehru’s daughter, Indira Gandhi.
Sucheta Kripalani sang again, and the House rose “till Ten of the Clock”. India was a few minutes old. Page 2 follows its first day: crowds beyond counting in Delhi, a fast in Calcutta, and a border kept in a drawer until the celebrations were over.`;

const inside = `The day after · page 2
Strange but true · page 3
A letter from a clerk · page 4
The bridges that grow · page 5
Zeros in stone · page 6
Wells you walk down into · page 7
The map of India · pages 8 and 9
Six towers · page 10
The pundit’s rosary · page 11
The first women · page 12
Words that came home · page 13
The table · page 14
Games and puzzles · page 15
Next month · page 16`;

const pledge = `“At this solemn moment when the people of India, through suffering and sacrifice, have secured freedom, I .........., a member of the Constituent Assembly of India, do dedicate myself in all humility to the service of India and her people to the end that this ancient land attain her rightful and honoured place in the world and make her full and willing contribution to the promotion of world peace and the welfare of mankind.”`;

const X = [10, 62.67, 115.33, 168, 220.67, 273.33], W2 = 101.33, W4 = 206.67;
const BY = 314; // top of the panels under the clock

export default {
  template: 'frontsentence',
  headline: ['Half a minute to twelve'],
  dateline: [{ place: 'NEW DELHI', date: '14 AUGUST 1947' }],
  body: [story, inside],
  image: [
    { img: 'p01-clock', fit: 'contain',
      caption: 'The night of 14 August 1947: the order of the sitting, from the Assembly’s own record, and the clock as the President waited for it.',
      credit: 'DRAWING: THE WORLD POST, FROM THE CONSTITUENT ASSEMBLY DEBATES, VOL. V' }
  ],
  _layout: [
    { find: { type: 'masthead', nth: 0 }, set: { h: 46 } },
    { add: { type: 'edition', x: 10, y: 59, w: 154, h: 27, size: 62 } },
    { find: { type: 'dateline', nth: 0 }, set: { x: 168, y: 63, w: 154, h: 8, align: 'right' } },
    { find: { type: 'headline', nth: 0 }, set: { y: 90, h: 21, w: 312, size: 52, leading: 0.95 } },
    { add: { type: 'deck', x: 10, y: 112, w: 312, h: 15, size: 13,
      text: 'On the night of 14 August 1947, in a round building in New Delhi, the assembly that would write India’s constitution sat late into the night to take power from the British. Its chairman watched the clock. When it struck, every member stood and made the same promise.' } },
    { find: { type: 'image', nth: 0 }, set: { x: X[2], y: 130, w: W4, h: 178 } },
    { find: { type: 'body', nth: 0 }, set: { x: 10, y: 130, w: W2, h: 335, columns: 2, size: 9.5, leading: 1.42, dropcap: true } },
    { add: { type: 'rule', x: 113.0, y: 130, w: 1, h: 335, orientation: 'v', thickness: 0.2, color: 'ink' } },
    // the pledge, as a document
    { add: { type: 'box', x: X[2], y: BY, w: W2, h: 100, border: 0.4, borderColor: 'ink', fill: '#f3eee2', frame: 'double' } },
    { add: { type: 'kicker', x: X[2] + 5, y: BY + 5, w: W2 - 10, h: 7, color: 'red', text: 'THE PROMISE, AT MIDNIGHT' } },
    { add: { type: 'body', x: X[2] + 5, y: BY + 13, w: W2 - 10, h: 60, columns: 1, size: 11.4, leading: 1.4, dropcap: false, indent: false, justify: false, text: pledge } },
    { add: { type: 'body', x: X[2] + 5, y: BY + 75, w: W2 - 10, h: 21, columns: 1, size: 8.6, leading: 1.32, dropcap: false, indent: false, justify: false, color: 'soft',
      text: 'Each member said it after the President, a sentence at a time, in Hindustani and in English, putting his or her own name where the dots are. Constituent Assembly Debates, vol. V.' } },
    { add: { type: 'pullquote', x: X[2], y: BY + 106, w: W2, h: 45, size: 14,
      text: '“Not far from Delhi, big cities are ablaze and its heat is reaching us here. Our happiness cannot be complete.”',
      attribution: 'Jawaharlal Nehru, that night, in Hindustani (the record’s translation)' } },
    { add: { type: 'rule', x: 218.2, y: BY, w: 1, h: 465 - BY, orientation: 'v', thickness: 0.2 } },
    { add: { type: 'stat', x: X[4], y: BY, w: W2, h: 50, number: '29,002', unit: 'feet',
      label: 'The height of Peak XV, later called Everest, worked out from sightings taken at six towers on the plains of India in 1849–50. The story is on page 10.' } },
    { find: { type: 'rule', nth: 0 }, set: { x: X[4], y: BY + 51, w: W2, h: 1, thickness: 0.4 } },
    { find: { type: 'kicker', nth: 0 }, set: { x: X[4], y: BY + 54, w: W2 } },
    { find: { type: 'body', nth: 1 }, set: { x: X[4], y: BY + 62, w: W2, h: 465 - BY - 62, columns: 1, size: 10, leading: 1.4 } }
  ]
};
