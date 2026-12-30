// Issue 008 · page 2 · THE DAY AFTER · custom: two cities, one day. Byron's 1931 plan and photograph of the round Council House across
// the top; Delhi and Calcutta in two stories either side of a drawn time rule; the border in a drawer across the foot, with a drawn chart.
// Sources (ledger A, story 2 and 3; V1): Delhi: Campbell-Johnson, Mission with Mountbatten (1951), diary for 15–16 August, pp. 158–161,
// 167 (memoir, in copyright: short quotes only): 8.30 a.m., "Dr. Kania", the flash-bulb "like a bomb", the bronze doors, God Save the King
// then Jana Gana Mana, the crowd "over a quarter of a million", Grady's "loud whisper", 5,000 children, Princes Park "some thirty
// thousand" vs "nearer three hundred thousand", "approximately six Indians to a chair", the rainbow, the hood of the carriage, twelve in
// the carriage, Vaughan-Thomas, the Red Fort on the 16th "some half a million". CAD V pp. 13–23 (V1, page images): "Ten of the Clock",
// the messages, Truman under "Additional Messages", Mountbatten's "We miss his presence here today", "(The sound of a gun being fired
// was heard.)", the shouts. Calcutta: CWMG vol. 89: chronology pp. 527–8; preface p. vi (Hydari Mansion, "an old abandoned house in the
// predominantly Muslim locality of Beliaghata"); item 27 (BBC note, 11 August, Gandhi's own English); item 55 (Agatha Harrison letter,
// his own English); item 57 (ministers, via Pyarelal); item 59 (2 p.m., N. K. Bose); item 61 (prayer meeting, Harijan, reported speech);
// item 63 (Amrit Kaur, 16 August); preface p. viii (31 August, the fast). The border: Campbell-Johnson p. 152 (Mountbatten's reason);
// Menon 1957 (ready 13 August, published 17 August, the shares); Bose's diary p. 267 (Khulna, 18 August); Census of India 1951 vol. I
// part I-A §33 ("about 72 lakhs"; "very nearly the same"). Deaths: hedged range only (via search). Byron: Architectural Review, Jan 1931,
// p. 18 (A §5): "Spanish bull-ring", "mill-wheel dropped accidentally on its side". Distance Delhi–Calcutta great circle ≈ 1,300 km.

const delhi = `Delhi’s day began early. At half past eight on the morning of Friday 15 August, in the Durbar Hall of Government House, Lord Mountbatten was sworn in by the Chief Justice. The last Viceroy was now the first Governor-General of a free India. A press photographer’s flash bulb went off “like a bomb”, wrote Alan Campbell-Johnson, Mountbatten’s press attaché, who kept a diary. Then the great bronze doors were opened, and the band played “God Save the King”, followed by Jana Gana Mana.
At ten the Assembly met again, with the Mountbattens as guests. Messages from around the world were read out, but the President forgot one, from President Truman of the United States. It was read only after the American ambassador “had expostulated in a loud whisper”. In the record it comes last, under “Additional Messages”.
Mountbatten spoke, and said of the one man not there: “We miss his presence here today.” Then he gave the signal for the flag, and the record notes: “(The sound of a gun being fired was heard.)” Members shouted “Mahatma Gandhi ki jai”. Outside, a crowd that Campbell-Johnson put at over a quarter of a million kept rushing at the doors, and Nehru had to be called out of the chamber to calm it.
After lunch, five thousand schoolchildren were given sweets. In the evening the flag was to be raised in Princes Park, near the war memorial. The planners had expected about thirty thousand people. “The numbers were nearer three hundred thousand.” They sat “approximately six Indians to a chair”. Mountbatten could not get near the flagpole and took the salute from his carriage. As the flag went up, light rain began to fall, and a rainbow appeared.
Nehru could not reach his car. He rode home sitting on the hood of the state carriage, which by then held twelve people, among them four women, a child and a photographer pulled out of the crush. The BBC’s Wynford Vaughan-Thomas called it the greatest crowd scene he had ever witnessed. Very early next morning the flag went up over the Red Fort, and Nehru spoke to a crowd of perhaps half a million.`;

const calcutta = `The man they shouted for was not in Delhi. Mohandas Gandhi was in Calcutta, some 800 miles away, in an old abandoned house in Beliaghata, a mostly Muslim part of the city. On 13 August he had moved in there with H. S. Suhrawardy, the Muslim League leader who had been premier of Bengal. They would stay together, Gandhi said, “till every Hindu and Muslim was safe”. An angry demonstration of Hindus greeted him.
Days before, the BBC had asked him for a message to broadcast on the great day. He sent word that he had nothing to say, and wrote on a used slip of paper: “I must not yield to the temptation. They must forget that I know English.”
On the 15th he did what he had asked all India to do: he fasted, he spun cotton on his wheel, and he prayed. To his friend Agatha Harrison he dictated a letter in English as he worked. “This letter I am dictating whilst I am spinning,” it begins. “You know, my way of celebrating great events, such as today’s, is to thank God for it and, therefore, to pray. This prayer must be accompanied by a fast, if the taking of fruit juices may be so described.”
West Bengal’s new ministers came to see him. He told them to be humble. “Beware of power; power corrupts.” To a group of Communists who called at two o’clock, he said he could not join in the rejoicing, “which is a sorry affair”. All day crowds gathered on the lawns, and each time he went to the window and stood with his hands folded to greet them.
At his prayer meeting that day he described what he had seen. Muslims had shouted the same slogans of joy as the Hindus, “the Hindus were admitted to mosques and Muslims were admitted to the Hindu mandirs”. But he was sorry, he said, “that madness still raged in Lahore”.
Next day he wrote to his friend Amrit Kaur, now a minister in Delhi: “Though there is rejoicing, somehow or other, there is disturbance within.” He was right to worry. At the end of the month violence came back to Calcutta, and Gandhi started a fast “to end only if and when sanity returns to Calcutta”.`;

const line = `On 15 August, millions of people in the Punjab and Bengal did not know which country they lived in. A British lawyer, Sir Cyril Radcliffe, had drawn the lines that would cut both provinces in two. His awards were ready by 13 August. Mountbatten held them back: he did not want “the controversy and grief that it was bound to arouse on both sides” to spoil Independence Day. The lines were made public on 17 August.
In Khulna, in Bengal, Congress workers raised the Indian flag on the 15th, sure that their district would stay in India. The award gave it to Pakistan. Gandhi, on his day of silence, wrote out his answer: “The Union Flag must go, Pakistan must be hoisted without demur, with joy if possible. Award is award, good or bad.”
That morning in the Assembly, Mountbatten had admitted that “the pain of division has shorn today’s events of some of its joy”. “As might have been anticipated,” wrote V. P. Menon, a senior official of the time, “the Radcliffe award satisfied none of the parties.”
Then the people moved. India’s census of 1951 counted about 7.2 million who had come from Pakistan, and judged that very nearly as many had gone the other way. Nobody counted the dead. Historians’ estimates run from about 200,000 to two million.`;

const X = [10, 62.67, 115.33, 168, 220.67, 273.33], W2 = 101.33, W3 = 154;
const TOP = 243, MID = 390; // the two-city band

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE DAY AFTER', sub: 'Friday 15 August 1947: crowds in Delhi, a fast in Calcutta, and a border kept in a drawer' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 20, size: 48, text: 'Delhi cheered. Gandhi fasted and spun.' } },
    { add: { type: 'deck', x: 10, y: 59, w: 312, h: 12, size: 13,
      text: 'On India’s first day, the capital was packed with more people than anyone had planned for. The man they all shouted for was 800 miles away, in a borrowed house in Calcutta. And the new border was still a secret.' } },
    { add: { type: 'image', x: 10, y: 74, w: W3, h: 164, img: 'p02-plan', fit: 'contain',
      caption: 'Where the night happened: the Council House, the building that became India’s Parliament House, in the architect’s first-floor plan, published in 1931. The Constituent Assembly met in its Constitution Hall.',
      credit: 'SIR HERBERT BAKER, ARCHITECT · THE ARCHITECTURAL REVIEW, JANUARY 1931 · PUBLIC DOMAIN' } },
    { add: { type: 'image', x: X[3], y: 74, w: W3, h: 120, img: 'p02-tower', fit: 'cover',
      caption: 'The same building from the tower of the South Secretariat, as the Review printed it in 1931, with old Delhi in the far distance.',
      credit: 'THE ARCHITECTURAL REVIEW, JANUARY 1931 · PUBLIC DOMAIN' } },
    { add: { type: 'pullquote', x: X[3], y: 198, w: W3, h: 40, size: 14,
      text: '“It resembles a Spanish bull-ring, lying like a mill-wheel dropped accidentally on its side.”',
      attribution: 'The writer Robert Byron, unimpressed, in 1931' } },
    { add: { type: 'rule', x: 10, y: TOP - 2, w: 312, h: 1, thickness: 0.4 } },
    // Delhi
    { add: { type: 'kicker', x: 10, y: TOP + 1, w: 128, h: 7, color: 'ink', text: 'DELHI' } },
    { add: { type: 'headline', x: 10, y: TOP + 8, w: 128, h: 10, size: 19, text: 'Six to a chair, and a rainbow' } },
    { add: { type: 'body', x: 10, y: TOP + 20, w: 128, h: MID - TOP - 20, columns: 2, gutter: 4.5, size: 9.2, leading: 1.36, dropcap: true, text: delhi } },
    // the time rule
    { add: { type: 'image', x: 144, y: TOP + 1, w: 44, h: MID - TOP - 1, img: 'p02-day', fit: 'contain', showCaption: false, caption: '', credit: '' } },
    // Calcutta
    { add: { type: 'kicker', x: 194, y: TOP + 1, w: 128, h: 7, color: 'red', text: 'CALCUTTA' } },
    { add: { type: 'headline', x: 194, y: TOP + 8, w: 128, h: 10, size: 19, text: '“They must forget that I know English”' } },
    { add: { type: 'body', x: 194, y: TOP + 20, w: 128, h: MID - TOP - 20, columns: 2, gutter: 4.5, size: 9.2, leading: 1.36, dropcap: true, text: calcutta } },
    // the line in the drawer
    { add: { type: 'rule', x: 10, y: MID + 3, w: 312, h: 1, thickness: 0.4 } },
    { add: { type: 'kicker', x: 10, y: MID + 6, w: 200, h: 7, color: 'red', text: 'THE LINE IN THE DRAWER' } },
    { add: { type: 'headline', x: 10, y: MID + 13, w: 206.67, h: 9, size: 17, text: 'A border kept secret until the party was over' } },
    { add: { type: 'body', x: 10, y: MID + 24, w: 206.67, h: 465 - MID - 24, columns: 4, size: 9.0, leading: 1.36, dropcap: false, text: line } },
    { add: { type: 'rule', x: 218.2, y: MID + 6, w: 1, h: 465 - MID - 6, orientation: 'v', thickness: 0.2 } },
    { add: { type: 'image', x: X[4], y: MID + 6, w: W2, h: 465 - MID - 6, img: 'p02-split', fit: 'contain', showCaption: false, caption: '', credit: '' } }
  ]
};
