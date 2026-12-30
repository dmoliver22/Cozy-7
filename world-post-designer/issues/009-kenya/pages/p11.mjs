// Issue 009 · page 11 · THE FILES THEY DID NOT BURN · custom: a file of seven folders, tabs stepping across the page, each holding
// one document set large with a plain note beside it; the third holds the chart of 1,015 marks.
// Sources (V2 and ledger E; [read at source] unless marked):
// - Mutua and others v FCO, [2012] EWHC 2678 (QB), 5 October 2012, https://www.judiciary.uk/wp-content/uploads/JCO/Documents/
//   Judgments/mutua-fco-judgment-05102012.pdf: para 27 (the government's barrister, before each cross-examination in July 2012);
//   31 (ages, farming communities); 37 (Nzili); 38–39 (Nyingi: arrested December 1952; "left for dead … among the corpses of his
//   companions … found alive by a European doctor"); 42 (released about January 1961); 45 (Mara, July 1954, Gatithi);
//   48, 54 (overlooked; Anderson; Inglett); 105 and note 13 (Erskine, December 1953 and February 1954); 113–115 (the policy;
//   294 boxes, about 1,500 files; declined three times; "Some documents were clearly destroyed in Kenya before independence").
// - Leigh Day's page on the claims: Nyingi a tractor driver, arrested 24 December 1952, never took the oath, never charged; the words
//   of Nzili and Nyingi from their witness statements.
// - "If, therefore, we are going to sin…": AJIL Unbound 119 (2025) p. 182, citing Anderson, JICH 39 (2011) p. 710, citing the Hanslope
//   disclosure. Given to Griffith-Jones, writing to Baring, by the claimants' lawyers. The date is disputed: none printed.
// - Executions: HC Deb 4 June 1956 vol. 553 cols 712–4 [read again 30 Dec 2026]. "The reply contains a number of figures": John Hare.
// - Hola: HC Deb 16 June 1959 vol. 607 cols 248–384 (85 men; the water statement, col. 259; fractured skulls, col. 332); 27 July 1959
//   vol. 610 col. 258 ("a grave mistake … made in good faith"), cols 181–182 ("manhandled to the site of work").
// - The Guardian, 18 April 2012 (1961, "might embarrass Her Majesty's government"; ash; crates [photograph of the paper seen];
//   Hanslope Park).
// - Hague, 6 June 2013, https://www.gov.uk/government/news/statement-to-parliament-on-settlement-of-mau-mau-claims (OGL v3.0): the
//   statement read whole; no "sorry", no "apolog-". £2,600 each: The Standard, Nairobi, citing The Guardian.
// - Dead: Hague ("over 2,000 people"); Mbunga, Journal of African History 2025 (11,503; at least 20,000; 1,819 of 1,877 civilians
//   African); Lari: HL Deb 31 March 1953 cols 370–3 and Mbunga.
// Not printed: any alleged torturer's name; "forgot to burn"; "Operation Legacy" (Uganda's name for it); "apologised"; how Mr Mutua's
// claim ended; whether any claimant is alive; a year for "sin quietly"; 1,090 hanged; Mrs Ngondi's claim (not admitted).
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const LEAD = `In July 2012 Wambugu wa Nyingi, who had once driven a tractor in Nyeri, went to the High Court in London to give evidence against the British government. He was 84 that year. Before he was cross-examined, the government’s own barrister told the court that one thing was not in dispute. Nyingi had been tortured, “at the hands of the Colonial Administration”.
He had waited fifty-three years. In 1952 Britain, which ruled Kenya, declared an emergency against the Mau Mau, a secret movement, mostly of Kikuyu people, fighting for land and freedom. Nyingi was arrested on Christmas Eve. He says he never took the Mau Mau oath. Nobody charged him with anything, and he was held for eight years. In March 1959, at a camp called Hola, he was beaten and “left for dead”, the judge wrote, “among the corpses of his companions”, until a doctor examining the bodies found that one of them was alive.
Paulo Nzili, 85, and Jane Muthoni Mara, about 73, came to court with him. She had been about 15 when she was sexually assaulted at a camp for questioning suspects. The government did not dispute their evidence either.
But where was the paperwork? The historian David Anderson had said that some 300 boxes of papers brought back from Kenya seemed to be missing. An official at the Foreign Office, Edward Inglett, went looking. In 2011 the boxes turned up on the shelves of a secure government site in Buckinghamshire: 294 of them, holding about 1,500 files. Three times they had been offered to the public archives, and three times refused.
The killing was not all on one side. The Mau Mau killed more than 2,000 people, most of them Africans; at Lari, one night in March 1953, they set fire to huts with families inside. The government’s forces killed at least 11,503 Mau Mau suspects. Some historians say at least 20,000.`;
const Y = 128, TAB = 7.5, H7 = [33, 44, 75, 36, 36, 36, 46];
const top = H7.map((_, i) => Y + TAB + H7.slice(0, i).reduce((a, b) => a + b, 0));
const doc = (i, kicker, quote, note, { size = 21, ink = '#1d1b18', kick = '#B5121B', qw = 190, nx = 216, nw = 101 } = {}) => [
  { add: { type: 'kicker', x: 15, y: top[i] + 3.4, w: qw, h: 5, color: kick, text: kicker } },
  { add: { type: 'headline', x: 15, y: top[i] + 9.4, w: qw, h: H7[i] - 17, size, leading: 1.1, color: ink, text: quote } },
  { add: { type: 'body', x: nx, y: top[i] + 3.4, w: nw, h: H7[i] - ([3, 4, 5].includes(i) ? 10.5 : 4), columns: 1, size: 9.4, leading: 1.36, justify: false, dropcap: false, color: ink, text: note } },
];
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE HIDDEN FILES', sub: 'Kenya and Britain, 1952 to 2013' } },
    { add: { type: 'headline', x: 10, y: 35.5, w: 312, h: 26, size: 66, leading: 1, text: 'The files they did not burn' } },
    { add: { type: 'deck', x: 10, y: 61.8, w: 312, h: 7, size: 13, text: 'Three elderly Kenyans said that they had been tortured under British rule. Much of the evidence lay in 294 boxes that Britain had mislaid.' } },
    { add: { type: 'body', x: 10, y: 70.5, w: 312, h: 57, columns: 6, gutter: 4, size: 9.6, leading: 1.38, justify: false, dropcap: true, text: LEAD } },
    { add: { type: 'image', x: 10, y: Y, w: 312, h: 314, img: 'p11-file', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    ...doc(0, 'THE GENERAL', '“I think the revelation would be shattering.”',
      'Sir George Erskine, who commanded the troops in Kenya, had learned that some teams of interrogators were using torture. He hoped that London would not send an independent inquiry, and this was why. Two months later he wrote to his wife: “I simply won’t have British officers torturing prisoners.” Both sentences are his.', { size: 29 }),
    ...doc(1, 'THE ATTORNEY GENERAL', '“If, therefore, we are going to sin,\nwe must sin quietly.”',
      'Kenya’s chief lawyer, Eric Griffith-Jones, to the Governor, Sir Evelyn Baring. This one was in the boxes. The letter has been quoted with more than one date, so we print none.', { ink: '#ffffff', kick: '#ffffff', size: 32 }),
    { add: { type: 'kicker', x: 15, y: top[2] + 3.4, w: 190, h: 5, color: '#B5121B', text: 'A TABLE FOR PARLIAMENT' } },
    { add: { type: 'headline', x: 15, y: top[2] + 9.4, w: 196, h: 9, size: 21, text: 'Hanged in three and a half years: 1,015' } },
    { add: { type: 'body', x: 216, y: top[2] + 3.4, w: 101, h: 16, columns: 1, size: 9.4, leading: 1.36, justify: false, dropcap: false,
      text: 'Each mark is one person, hanged under the emergency laws up to March 1956. Fewer than a third were hanged for murder. The minister did not read the table aloud.' } },
    { add: { type: 'image', x: 15, y: top[2] + 20.5, w: 302, h: 47, img: 'p11-marks', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    ...doc(3, 'A NOTE TO THE PRESS', '“The deaths occurred after they had drunk\nwater from a water cart.”',
      'The day before, eighty-five prisoners at Hola had been marched out to dig a trench, and were to be made to work by force. Guards beat eleven of them to death. The doctors found fractured skulls. The minister in London later called the note “a grave mistake”, made in good faith.', { size: 24 }),
    ...doc(4, 'HOW TO DESTROY A FILE', '“The waste should be reduced to ash\nand the ashes broken up.”',
      'With independence coming, new governments were to be handed nothing that “might embarrass Her Majesty’s government”. Papers could be burned, or sunk at sea in weighted crates. Some of Kenya’s were destroyed, the judge found. Many others were packed, and sent to Britain.', { size: 24 }),
    ...doc(5, 'THE WITNESS', '“You cannot repay a sin with a sin.”',
      'Paulo Nzili was castrated in detention in 1957. Of the man who did it, his statement says: “I forgive him.” That October the judge let all three cases go to trial, fifty years on. (In independent Kenya, too, Mau Mau supporters were forbidden to meet until about 2003.)', { size: 36 }),
    ...doc(6, 'THE FOREIGN SECRETARY', '“The British Government recognises that Kenyans were subject to torture.”',
      'So William Hague told Parliament. The government “sincerely regrets” it, he went on. It paid £19.9 million, for 5,228 people and their lawyers: about £2,600 each, newspapers reported. It did not accept that it was liable, and the statement does not contain the word “sorry”.\nWambugu wa Nyingi had asked for one thing in his own statement: that the wrongs be “recognised by the British Government so that I can die in peace”.', { size: 27 }),
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p11-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
