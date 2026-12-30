// Issue 009 · page 11 · THE FILES THEY DID NOT BURN · custom: a file of seven folders, tabs stepping across the page, each holding
// one document set large with a plain note beside it; the second holds the chart of 1,015 marks; the last, black, is the tractor driver's.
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
//   disclosure. Given to Griffith-Jones, writing to Baring, by the claimants' lawyers. The date: June 1957 in most press reports (Kenyans.co.ke, 26 Nov
//   2019, after The Guardian of 18 April 2012; The Standard, 5 Nov 2013 [read 30 Dec 2026]); a scholar, A. Duffy, says 1953. The note says “most reports”. The memorandum: judgment of 2012,
//   para 107, annexed to Baring's letter of 25 June 1957. The line about the spleen: Kenyans.co.ke, quoting The Guardian's report.
// - Executions: HC Deb 4 June 1956 vol. 553 cols 712–4 [read again 30 Dec 2026]. "The reply contains a number of figures": John Hare.
// - Hola: HC Deb 16 June 1959 vol. 607 cols 248–384 (85 men; the water statement, col. 259; fractured skulls, col. 332); 27 July 1959
//   vol. 610 col. 258 ("a grave mistake … made in good faith"), cols 181–182 ("manhandled to the site of work").
// - The Guardian, 18 April 2012 (1961, "might embarrass Her Majesty's government"; ash; crates [photograph of the paper seen];
//   Hanslope Park).
// - Hague, 6 June 2013, https://www.gov.uk/government/news/statement-to-parliament-on-settlement-of-mau-mau-claims (OGL v3.0): the
//   statement read whole; no "sorry", no "apolog-". £2,600 each: The Standard, Nairobi, citing The Guardian.
// - Dead: Hague ("over 2,000 people"); Mbunga, Journal of African History 2025 (11,503; at least 20,000; 1,819 of 1,877 civilians
//   African); Lari: HL Deb 31 March 1953 cols 370–3 and Mbunga.
// - Nyingi's request: Linebaugh, Curating the Colonial Past (2025), p. 1, quoting his witness statement.
// Not printed: any alleged torturer's name; that every paper below was in the boxes; "forgot to burn"; "Operation Legacy" (Uganda's name for it); "apologised"; how Mr Mutua's
// claim ended; whether any claimant is alive; that Baring wrote the line (one article says so); 1,090 hanged; Mrs Ngondi's claim (not admitted).
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const LEAD = `In March 1959 a doctor was examining the bodies at a prison camp called Hola when he found that one of them was alive. It was Wambugu wa Nyingi, who had once driven a tractor in Nyeri.
Britain ruled Kenya in those days. Since 1952 it had been fighting the Mau Mau, a secret movement, mostly of Kikuyu people, who wanted land and freedom. Nyingi says that he never took their oath. Nobody charged him with anything, and he was held for eight years.
In July 2012, at 84, he went to the High Court in London with two others, Paulo Nzili and Jane Muthoni Mara, to give evidence against the British government. Before he was cross-examined, the government’s own barrister said that one thing was not in dispute. Nyingi had been tortured, “at the hands of the Colonial Administration”.
Where was the proof, after fifty-three years? A great deal of it was on a shelf. A historian, David Anderson, had said that some 300 boxes of Kenya’s papers seemed to be missing. In 2011 an official went to look, and found 294 of them in a secure government store in Buckinghamshire. The public archives had been offered them three times and had said no.
The killing was not all on one side. The Mau Mau killed more than 2,000 people, most of them Africans. The government’s forces killed at least 11,503 suspects. Nor did independent Kenya want to talk about it: until about 2003 the Mau Mau’s supporters were forbidden to meet.`;
const Y = 128, TAB = 7.5, H7 = [30, 75, 44, 33, 33, 34, 57.5];
const top = H7.map((_, i) => Y + TAB + H7.slice(0, i).reduce((a, b) => a + b, 0));
const doc = (i, kicker, quote, note, { size = 21, ink = '#1d1b18', kick = '#B5121B', qw = 190, nx = 216, nw = 101 } = {}) => [
  { add: { type: 'kicker', x: 15, y: top[i] + 3.4, w: qw, h: 5, color: kick, style: 'plain', text: kicker } },
  { add: { type: 'headline', x: 15, y: top[i] + 9, w: qw, h: H7[i] - (i === 0 || i === 2 ? 14 : 9.5), size, leading: 1.08, color: ink, text: quote } },
  { add: { type: 'body', x: nx, y: top[i] + 3.4, w: nw, h: H7[i] - ([3, 4, 5].includes(i) ? 10.5 : 4), columns: 1, size: 10, leading: 1.34, justify: false, dropcap: false, color: ink, text: note } },
];
export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE HIDDEN FILES', sub: 'Kenya and Britain, 1952 to 2013' } },
    { add: { type: 'headline', x: 10, y: 35, w: 312, h: 34, size: 83.5, leading: 1, text: 'The files they did not burn' } },
    { add: { type: 'body', x: 10, y: 71.5, w: 312, h: 56, columns: 5, gutter: 4, size: 10.7, leading: 1.36, justify: false, dropcap: true, text: LEAD } },
    { add: { type: 'image', x: 10, y: Y, w: 312, h: 314, img: 'p11-file', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    ...doc(0, 'THE GENERAL', '“I think the revelation would be shattering.”',
      'Sir George Erskine, who commanded the troops, knew that some interrogators were using torture. He hoped that London would not send an independent inquiry, and this was why. Two months later he told his wife: “I simply won’t have British officers torturing prisoners.”', { size: 29 }),
    { add: { type: 'kicker', x: 15, y: top[1] + 3.4, w: 190, h: 5, color: '#B5121B', style: 'plain', text: 'A TABLE FOR PARLIAMENT' } },
    { add: { type: 'headline', x: 15, y: top[1] + 9.2, w: 196, h: 11, size: 24, text: 'Hanged in three and a half years: 1,015' } },
    { add: { type: 'body', x: 216, y: top[1] + 3.4, w: 101, h: 16, columns: 1, size: 10, leading: 1.34, justify: false, dropcap: false,
      text: 'One mark is one person, hanged under the emergency laws. Fewer than a third were hanged for murder. The minister did not read the table aloud.' } },
    { add: { type: 'image', x: 15, y: top[1] + 20.5, w: 302, h: 47, img: 'p11-marks', fit: 'cover', showCaption: false, caption: '', credit: '' } },
    ...doc(2, 'THE ATTORNEY GENERAL', '“If, therefore, we are going to sin,\nwe must sin quietly.”',
      'Eric Griffith-Jones, the colony’s chief lawyer, wrote this to the Governor, Sir Evelyn Baring. Most reports date it to June 1957, when he set out in a secret memorandum how prisoners who would not obey might be beaten. Newspapers printed a line of it in 2012: “Vulnerable parts of the body should not be struck, particularly the spleen, liver or kidneys.”', { ink: '#ffffff', kick: '#ffffff', size: 34 }),
    ...doc(3, 'A NOTE TO THE PRESS', '“The deaths occurred after they had drunk\nwater from a water cart.”',
      'The day before, at Hola, eighty-five prisoners had been marched out to dig a trench. Guards beat eleven of them to death. The doctors found fractured skulls. The minister in London later called the note “a grave mistake”.', { size: 25 }),
    ...doc(4, 'HOW TO DESTROY A FILE', '“The waste should be reduced to ash\nand the ashes broken up.”',
      'Independence was coming, and new governments were to be handed nothing that “might embarrass Her Majesty’s government”. Some of Kenya’s papers were destroyed. Many were packed, and sent to Britain.', { size: 25 }),
    ...doc(5, 'THE WITNESS', '“You cannot repay a sin with a sin.”',
      'Paulo Nzili was castrated in detention in 1957. He was 85 when he came to court. Of the man who did it, his statement says: “I forgive him.”', { size: 36.5 }),
    ...doc(6, 'THE TRACTOR DRIVER', '“…so that I can\ndie in peace.”',
      'Wambugu wa Nyingi had asked for one thing: that the wrongs done to him and to other Kenyans be “recognised by the British Government so that I can die in peace”.\nOn 6 June 2013 the Foreign Secretary, William Hague, told Parliament that Kenyans had been “subject to torture”, and that the government “sincerely regrets” it. It paid £19.9 million, for 5,228 people and their lawyers: about £2,600 each, newspapers reported. The statement does not contain the word “sorry”.', { size: 58, ink: '#ffffff', kick: '#f2d7d3' }),
    { add: { type: 'image', x: 10, y: 449, w: 312, h: 16, img: 'p11-kanga', fit: 'cover', showCaption: false, caption: '', credit: '' } },
  ],
};
