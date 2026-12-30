// Issue 008 · page 1 · front: the clock. Four picture teasers above the masthead; INDIA as the big word; the headline; a drawn clock at
// half a minute to twelve with the President's words and the night in five lines beside it; the story down the two left columns; below the
// clock the pledge as a document and Tagore's "Where the mind is without fear"; a one-line index at the foot.
// Second build (independent review of 008): teasers replace the 29,002 ft stat and the bare contents list; the Nehru pull quote, which
// repeated the story, is gone; the story opens on midnight and is cut by about a third.
// Facts: Constituent Assembly Debates vol. V, 14 August 1947, pp. 1–11 (ledger A §§2–6; V1 read the order, the silence, Nehru's translated
// Hindustani, the English speech, Radhakrishnan's "as soon as the clock strikes 12", the President's instructions and "half a minute to 12",
// the midnight pledge, the message to the Viceroy and Hansa Mehta's flag on page images of Parliament's 1997 reprint).
// The pledge is set in our own type in its midnight wording (V1 §1.9: identical in all three editions). The record's adjournment: "Friday,
// the 15th August 1947". Mountbatten was not in the hall (Campbell-Johnson; A §§2, 7). No conch, no astrologers.
// The hall: "Constitution Hall of Parliament House" (Lok Sabha 1997 reprint, foreword and preface, read at source); the building is round
// (Byron 1931, Architectural Review, Fig. 7). The record gives no time for Nehru's speech: the story and deck say only "before midnight".
// Tagore: Gitanjali no. 35, Project Gutenberg #7164, read at source; its title page: "A collection of prose translations made by the author
// from the original Bengali". Died 1941 (page 3's source). Portrait: Rhys 1915 frontispiece, as page 3. Teasers: pages 12, 11, 5 and 4.

const story = `As the clock struck midnight and 14 August 1947 became the 15th, nobody made a speech. The members of the Constituent Assembly of India simply got to their feet. The record of the sitting has one line for it: “As the clock struck twelve (mid-night), Mr. President and all the Members stood up and took the pledge.” Their words are printed on this page. In that minute India became a free country.
They had met at eleven, in the Constitution Hall of the great round building in New Delhi that became India’s Parliament House. They had been chosen to write a constitution. That night they had another job: to take power from the British.
Dr Rajendra Prasad, their President, began with a song. Sucheta Kripalani, a member from the United Provinces, sang the first verse of Vande Mataram, and everyone stood to hear it. Prasad spoke in Hindustani, and the English version in the record does not hide his sorrow: “The country, which was made by God and Nature to be one, stands divided today.” Then the House was silent for two minutes, for those who had died in the struggle for freedom.
Jawaharlal Nehru, who was to be the first Prime Minister, rose next. In the Punjab, which was about to be cut in two, there was killing, and he did not pretend otherwise. “Not far from Delhi, big cities are ablaze and its heat is reaching us here,” he said in Hindustani. “Our happiness cannot be complete.”
Then he turned to English, and to the words that made the night famous: “Long years ago we made a tryst with destiny, and now the time comes when we shall redeem our pledge, not wholly or in full measure, but very substantially. At the stroke of the midnight hour, when the world sleeps, India will awake to life and freedom.”
They are remembered as the words of midnight. They were not. Nehru sat down well before it, and two more men spoke after him. Chaudhari Khaliquzzaman, a Muslim member from the United Provinces, seconded him. The philosopher Dr S. Radhakrishnan spoke at length. “The body politic may be divided,” he said, “but the body historic lives on.” And from midnight, he warned, “we cannot throw the blame on the Britisher”.
Prasad explained how they would take the pledge: a sentence at a time, after him, in Hindustani and then in English. Then there was half a minute left, and nothing to do but wait for the clock.
When the promise had been made, the House sent word to the Viceroy, Lord Mountbatten, who was not in the hall. It had “assumed power for the governance of India”, and it wanted him to stay on as the free country’s first Governor-General.
Hansa Mehta rose with a flag. “It is in the fitness of things,” she said, “that this first flag that will fly over this august House should be a gift from the women of India.” The record prints the names of the seventy-four women of the committee that gave it. Number 68 is Nehru’s daughter, Indira Gandhi.
Sucheta Kripalani sang again, and the House rose until ten in the morning. Page 2 follows that first day: ten times the crowd anyone had planned for, a fast in Calcutta, and a new border that was ready, and kept secret until the party was over.`;

const poem = `Where the mind is without fear and the head is held high;
Where knowledge is free;
Where the world has not been broken up into fragments by narrow domestic walls;
Where words come out from the depth of truth;
Where tireless striving stretches its arms towards perfection;
Where the clear stream of reason has not lost its way into the dreary desert sand of dead habit;
Where the mind is led forward by thee into ever-widening thought and action—
Into that heaven of freedom, my Father, let my country awake.`;

const pledge = `“At this solemn moment when the people of India, through suffering and sacrifice, have secured freedom, I .........., a member of the Constituent Assembly of India, do dedicate myself in all humility to the service of India and her people to the end that this ancient land attain her rightful and honoured place in the world and make her full and willing contribution to the promotion of world peace and the welfare of mankind.”`;

const X = [10, 62.67, 115.33, 168, 220.67, 273.33], W2 = 101.33, W4 = 206.67;
const TOP = 163, BY = 313, END = 452; // the story; the panels under the clock; above the index line

const TEASERS = [
  ['p01-joshee', 'THE FIRST WOMEN', 'Seventeen, alone, and going to be a doctor', 12],
  ['p01-rosary', 'THE PUNDIT’S ROSARY', 'He walked to Lhasa and counted every step', 11],
  ['p01-bridge', 'THE BRIDGES THAT GROW', 'The bridge their grandfathers planted', 5],
  ['p01-1729', 'A LETTER FROM A CLERK', 'The taxi number that was not dull after all', 4]
];
const teasers = TEASERS.flatMap(([img, k, t, pg], i) => {
  const x = 10 + i * 79;
  return [
    { add: { type: 'image', x, y: 10, w: 27, h: 34, img, fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'kicker', x: x + 30, y: 10, w: 45, h: 5, style: 'plain', size: 6.8, color: '#B5121B', text: k } },
    { add: { type: 'headline', x: x + 30, y: 16, w: 45, h: 23, size: 16, leading: 1.0, text: t } },
    { add: { type: 'kicker', x: x + 30, y: 39.4, w: 45, h: 5, style: 'plain', size: 7.6, color: 'ink', text: `PAGE ${pg}` } }
  ];
});

export default {
  template: 'frontsentence',
  headline: ['Half a minute to twelve'],
  dateline: [{ place: 'NEW DELHI', date: '14 AUGUST 1947' }],
  body: [story, poem],
  image: [
    { img: 'p01-clock', fit: 'cover', caption: '', credit: '' }
  ],
  _layout: [
    { find: { type: 'masthead', nth: 0 }, set: { y: 44.5, h: 46 } },
    { find: { type: 'dateline', nth: 0 }, set: { x: 88, y: 95.5, w: 234, h: 8, align: 'left', style: 'plain', color: 'accent', size: 12 } },
    { find: { type: 'headline', nth: 0 }, set: { y: 124.5, h: 36, w: 312, size: 93, leading: 0.95 } },
    { find: { type: 'image', nth: 0 }, set: { x: X[2], y: TOP, w: W4, h: 146, treatment: 'none', showCaption: false } },
    { find: { type: 'body', nth: 0 }, set: { x: 10, y: TOP, w: W2, h: END - TOP, columns: 2, size: 9.8, leading: 1.41, dropcap: true, justify: false } },
    { find: { type: 'body', nth: 1 }, set: { x: X[4], y: BY + 9, w: W2, h: 97, columns: 1, size: 10.7, leading: 1.4, gap: 0.75, dropcap: false, indent: false, justify: false, hyphens: false } },
    { find: { type: 'kicker', nth: 0 }, set: { x: X[4], y: BY, w: W2, h: 7, color: 'ink', text: 'LET MY COUNTRY AWAKE' } },
    { find: { type: 'rule', nth: 0 }, set: { x: 10, y: 47, w: 312, h: 1, thickness: 0.4 } },
    ...teasers,
    { add: { type: 'edition', x: 10, y: 94, w: 76, h: 29, size: 86, number: 'INDIA', text: '' } },
    { add: { type: 'deck', x: 88, y: 104.6, w: 234, h: 19, size: 13.5,
      text: 'Nehru’s famous words about the midnight hour were spoken before midnight. When the clock struck, nobody made a speech. Every member of India’s new Assembly stood up and made the same promise, and you can read it out loud from this page.' } },
    { add: { type: 'rule', x: 113.0, y: TOP, w: 1, h: END - TOP, orientation: 'v', thickness: 0.2, color: 'ink' } },
    // the pledge, as a document
    { add: { type: 'box', x: X[2], y: BY, w: W2, h: END - BY, border: 0.4, borderColor: 'ink', fill: '#f3eee2', frame: 'double' } },
    { add: { type: 'kicker', x: X[2] + 5, y: BY + 5, w: W2 - 10, h: 7, color: '#B5121B', text: 'THE PROMISE, AT MIDNIGHT' } },
    { add: { type: 'body', x: X[2] + 5, y: BY + 15, w: W2 - 10, h: 96, columns: 1, size: 14.2, leading: 1.42, dropcap: false, indent: false, justify: false, hyphens: false, text: pledge } },
    { add: { type: 'body', x: X[2] + 5, y: BY + 112, w: W2 - 10, h: 24, columns: 1, size: 8.5, leading: 1.32, dropcap: false, indent: false, justify: false, color: '#6b665c',
      text: 'Each member said it after the President, a sentence at a time, in Hindustani and in English, putting his or her own name where the dots are. The promise, and the order of the night above, are from the Assembly’s own record, the Constituent Assembly Debates, vol. V.' } },
    // Tagore
    { add: { type: 'rule', x: 218.2, y: BY, w: 1, h: END - BY, orientation: 'v', thickness: 0.2 } },
    { add: { type: 'image', x: X[4], y: END - 32, w: 27, h: 32, img: 'p01-tagore', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'body', x: X[4] + 31, y: END - 32.5, w: W2 - 31, h: 32, columns: 1, size: 8.8, leading: 1.36, dropcap: false, indent: false, justify: false,
      text: 'Rabindranath Tagore, from Gitanjali, in his own English. He wrote it under British rule and died in 1941, six years before this night. Fifty years after his death India changed the law for his sake: that story is on page 3.' } },
    // the index
    { add: { type: 'rule', x: 10, y: 455, w: 312, h: 1, thickness: 0.4 } },
    { add: { type: 'body', x: 10, y: 457.5, w: 312, h: 7, columns: 1, size: 8.6, leading: 1.2, dropcap: false, indent: false, justify: false,
      text: 'ALSO INSIDE   The day after 2 · Strange but true 3 · Zeros in stone 6 · Wells you walk down into 7 · The map of India 8–9 · Six towers 10 · Words that travelled 13 · The table 14 · Games & activities 15 · Next month 16' } }
  ]
};
