// Issue 006 · page 3 · STRANGE BUT TRUE: a market stall of nine short true stories, each under a numbered price card, with the myths marked.
// Sources (research_notes/regulars-strange-table-prices-games.md Part A and republic-montessori-solferino-florence.md §6, re-read this session):
// San Marino: J. T. Bent, A Freak of Freedom (1879), pp. 178–183, read in the archive.org text (Monge's offer; "only asked to be left alone";
//   "swamped in the future arrangement of kingdoms"; Bonaparte's letter from Modena, 28 Feb 1797; "only on payment for the same"). The 1861
//   letters as quoted by Don H. Doyle, "From San Marino, With Love", New York Times Opinionator, 28 March 2011, read in the copy kept in the
//   Lincoln Financial Foundation Collection (archive.org abrahamlincolnfolinc_17): the Regents' English, the council's decree "conferred for
//   ever to the President pro tempore", Lincoln's reply of 7 May 1861. The same file: "traces its history back to the year 301".
// Lava: Skeat, Etymological Dictionary, s.v. LAVA (Florio 1598; "a late word"); Serao, Istoria dell'incendio del Vesuvio (1738), ch. II.
// Pizza: Rocco in De Bourcard, Usi e costumi di Napoli, vol. 2 (1858), pp. 123–125, our translation; Rumeo, Nuova smorfia (1866), numbers
//   re-read in the full OCR this session (62, 63, 73, 24, 77). Nowak's argument via press reports: hedged as "has argued".
// Gondolas: Howells, Venetian Life (1866), read; the year 1562 via search only: hedged ("usually dated").
// Parmesan bank: press reports via search only (finews, money.it, Tasting Table, Fox News; 1953): hedged; no figures.
// Caesar: Suetonius, tr. Thomson, Julius 82 (the wounds, the groan, "some authors relate", the Greek). The site, the excavation and the
//   sanctuary via search only: hedged ("archaeologists believe", "soon after", "since the early 1990s").
// Campione: Historisches Lexikon der Schweiz and others via search (777, Sant'Ambrogio): hedged ("the usual account goes"); Regulation (EU)
//   2019/474 and its application from 1 January 2020 via search (title seen on eur-lex and legislation.gov.uk; date from Luxembourg customs).
// Wine windows: Rondinelli, Relazione del contagio (1634), pp. 34–35 of the 1714 reprint, our translation; the 1500s and "about 180" via
//   search: hedged and attributed. Quarantine: Howard, An Account of the Principal Lazarettos in Europe (1789), pp. 10–12 and the 1770
//   report; Ragusa 1377, thirty days: Vicentini et al., Infez Med 2023 (abstract); Skeat, s.v. QUARANTINE ("a space of forty days").

const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33;

const sanmarino = `In February 1797 General Bonaparte, then campaigning in Italy, sent the mathematician Gaspard Monge up the mountain to San Marino, the little republic on Monte Titano. Monge brought the general’s “inviolable friendship”, and an offer: “if any part of your frontier is absolutely necessary to you, I am charged by the General-in-Chief to beg of you to let him know.”
San Marino thanked him and said no. It only asked, as an English historian put it in 1879, to be left alone. Had it accepted, he thought, it would have been “swamped in the future ar\u00adrange\u00adment of king\u00addoms”.
On 28 February Bonaparte wrote from Modena. He was sending “four field-pieces, of which I make you a present”, and “a thousand measures of corn”. San Marino replied that it would gladly receive the cannons and the corn, but only if it could pay for them.
In 1861 the two Captains Regent wrote to Abraham Lincoln, “in our own hand and in English, although we have little knowledge and no practice in the language”: their council had voted to make every President of the United States a citizen for ever. Lincoln, not yet a month into a civil war, replied: “Although your dominion is small, your State is nevertheless one of the most honored, in all history.”`;

const lava = `The word the whole world uses for melted rock began as an Italian word for rain. John Florio’s Italian dictionary of 1598 defines lava as “a running gullet, streame, or gutter sodainly caused by raine”. It comes from lavare, to wash.
When Vesuvius erupted in May 1737, the Neapolitan doctor Francesco Serao wrote a history of the eruption. He described its river of fire as “quel profluvio di materie sciolte e roventi, che i nostri chiamano Lava”: that outpouring of melted, red-hot matter which our people call lava. English borrowed the word, and in 1910 the great etymologist Walter Skeat still called it “a late word”.`;

const pizza = `The story everyone knows: in June 1889 Raffaele Esposito, a pizza-maker of Naples, baked for Queen Margherita, named a pizza after her and received the palace’s thanks in a letter. The food historian Zachary Nowak has argued that the letter is a later fake, its handwriting and seal wrong, with no trace of it in the royal records.
Naples was putting mozzarella and basil on its pizzas long before that. In 1858 Emmanuele Rocco described pizzas topped with grated cheese, lard and “a few leaves of basil”, others with “thin slices of mozzarella”, and some with ham, tomato or clams.
The city even dreamt of pizza. A dream-book of 1866 gave the lottery number to play for each dream: pizza with anchovies, 62; with mozzarella, 63; with clams, 73; any pizza, 24. The pizza-maker himself was 77.`;

const gondola = `Venice’s gondolas are black by law. The great families once competed to outshine one another on the water, until a decree of the Senate, usually dated 1562, ordered every gondola painted black.
An English traveller at a wedding in Venice around 1800 saw the gondolas make “a fine show, though all of them were painted of a sable hue, in consequence of a sumptuary law, which is very necessary in this place, to prevent an expense which many who could not bear it would incur”. The American consul William Dean Howells quoted him in 1866 and added: “Black is not the color of the gondolas alone, but of all boats in Venetia.”`;

const cheese = `In Emilia a bank will lend you money against cheese. Credito Emiliano, of Reggio Emilia, takes wheels of Parmigiano Reggiano as security for loans to the dairies that make them, according to many reports over the years, and is said to have done so since 1953.
The wheels are pledged, not sold. They sit in the bank’s own warehouses for the life of the loan, ageing all the while, and when the loan is repaid the maker takes them back. A great cheese takes a long time to mature; the loan pays the dairy’s bills while it waits.`;

const cats = `On the Ides of March, 44 BC, Julius Caesar was stabbed to death at a meeting of the Senate, in a hall built by his old rival Pompey. Ar\u00adchae\u00adol\u00ado\u00adgists believe the back of that hall lies in Largo di Torre Argentina, a sunken square of temple ruins in the middle of Rome, dug out in the late 1920s.
The ruins now belong to cats. Strays moved in soon after the excavation, and since the early 1990s volunteers have run a sanctuary among the columns, feeding the cats and caring for them.
The Roman biographer Suetonius counted twenty-three wounds. Caesar, he says, gave only a groan at the first. The hall where he fell was ordered shut up, and Augustus later had Pompey’s statue taken out of it.`;

const campione = `Campione d’Italia is an Italian town on the shore of Lake Lugano with Switzerland on every side: to drive there from Italy you must go through Switzerland.
It stayed Italian, the usual account goes, because in 777 a Lombard landowner left it to the abbey of Sant’Ambrogio in Milan, which held it for nearly a thousand years. When the lands around it became Swiss, Campione stayed with Milan.
For decades the town lived like a Swiss one, paying in Swiss francs. Only on 1 January 2020 did a European Union regulation bring it inside the EU’s customs border.`;

const wine = `All over old Florence, in the walls of palaces, there are little hatches: buchette del vino, wine windows. Most seem to date from the 1500s, when families with country estates were allowed to sell their own wine from their town houses.
In the plague of 1630–33 they came into their own. In 1634 Fran\u00adcesco Ron\u00addi\u00adnelli wrote an account of the epidemic. He describes how the wine-sellers, to avoid handling the flasks of customers who were mostly poor, fitted the little door with a tin pipe. The wine went out through the pipe. The money came in on a copper paddle and went straight into vinegar.
About 180 survive, by the count of the society that records them.`;

const quarantine = `In 1377 the republic of Ra\u00adgusa, now Du\u00adbrov\u00adnik, ordered travellers from places with plague to wait thirty days before they entered the city. Venice made the wait forty days: quaranta giorni. Ships from the Ottoman lands, its rules said in the 1700s, were “indispensably subjected to the full quarantine of forty days”. Malta, Howard found, kept ships with foul bills for eighty.
John Howard, the English prison reformer, wanted to try it himself. In the 1780s he sailed from Smyrna on a ship with a “foul bill” of health; it was “sixty days from the time of leaving Smyrna” before he reached Venice. There he was towed in a boat on a ten-foot cord; near the landing the cord was let go, and his boat was “pushed with a pole to the shore”.
In the old lazaretto, the city’s plague island, the walls of his room had not been cleaned “probably for half a century”. Against “strong prejudices” he whitewashed them with lime, and made the room “so sweet and fresh, that I was able to drink tea in it in the afternoon”. Over the gateways of two warehouses, carved in stone, stood three saints, Sebastian, Mark and Roch, “reckoned the patrons of this lazaretto”. He stayed forty-two days.`;

const myths = `“Et tu, Brute?” Caesar’s famous last words are Shakespeare’s. Suetonius says Caesar only groaned, “although some authors relate” that he said to Brutus, in Greek, “You too, my child?”
“Gondolas are black in mourning for the plague.” Nothing supports it. Every old account gives the reason as a law against extravagance (No. 4).
“The wine windows were made for the plague.” They are older. The plague of the 1630s found them a new use (No. 8).
“Venice invented quarantine.” Ragusa’s thirty days of 1377 came first. The forty days, and with them the name, came later (No. 9).
“San Marino was founded in AD 301.” That is its tradition: a stonecutter called Marinus, hounded by his enemies, became a hermit on the mountain. The Republic’s English historian called the story “shrouded in mystery and legendary accounts”.`;

// One stall: a numbered price card (red tab), a headline and the story in two columns. Returns the ops and the y below it.
const stall = (x, y, n, tag, head, hh, bodyH, text) => ({
  ops: [
    { add: { type: 'kicker', x, y, w: W2, h: 6, style: 'tab', color: 'red', text: `N\u00ba\u00a0${n} \u00b7 ${tag}` } },
    { add: { type: 'headline', x, y: y + 7.5, w: W2, h: hh, size: 17, leading: 1.0, text: head } },
    { add: { type: 'body', x, y: y + 9 + hh, w: W2, h: bodyH, columns: 2, size: 9.5, dropcap: false, text } }
  ],
  end: y + 9 + hh + bodyH
});

// Stack stalls down one column from y0, with a gap between them.
const column = (x, y0, items) => {
  const ops = []; let y = y0;
  for (const it of items) { const s = stall(x, y, ...it); ops.push(...s.ops); y = s.end + 5; }
  return ops;
};

const top = 175;
const colA = column(X[0], top, [
  [2, 'NAPLES, 1737', 'Lava began as a word for rain', 6.5, 54, lava],
  [3, 'NAPLES, 1858 AND 1866', 'Dreamt of a pizza? Play sixty-three', 6.5, 67.5, pizza],
  [4, 'VENICE', 'Why every gondola is black', 6.5, 55, gondola]
]);
const colB = column(X[2], top, [
  [5, 'REGGIO EMILIA', 'The bank that lends against cheese', 6.5, 50, cheese],
  [6, 'ROME, 44 BC', 'The cats who live where Caesar died', 6.5, 66, cats],
  [7, 'CAMPIONE D’ITALIA', 'An Italian town in the middle of Switzerland', 12.5, 50, campione]
]);
const colC = column(X[4], top, [
  [8, 'FLORENCE, 1630–33', 'Wine through a hole in the wall', 6.5, 60, wine],
  [9, 'RAGUSA AND VENICE', 'Forty days, and tea in the afternoon', 6.5, 99.5, quarantine]
]);

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'STRANGE BUT TRUE', sub: 'Nine true stories that sound made up, and five famous ones that are not quite true' } },
    { add: { type: 'image', x: 10, y: 38, w: 206.67, h: 130.3, img: 'p03-naya', treatment: 'none',
      caption: 'The Grand Canal, Venice, about 1875, with the domes of Santa Maria della Salute on the right: a “night view” attributed to Carlo Naya. Pictures like this were often made by day and printed dark. Gondolas wait at their mooring poles in the middle distance (No. 4).',
      credit: 'ALBUMEN PRINT, ATTRIBUTED TO CARLO NAYA · THE METROPOLITAN MUSEUM OF ART · PUBLIC DOMAIN (CC0)' } },
    { add: { type: 'kicker', x: X[4], y: 38, w: W2, h: 6, style: 'tab', color: 'red', text: 'N\u00ba\u00a01 \u00b7 SAN MARINO, 1797 AND 1861' } },
    { add: { type: 'headline', x: X[4], y: 45.5, w: W2, h: 16, size: 23, leading: 0.98, text: 'The tiny republic that insisted on paying for its presents' } },
    { add: { type: 'body', x: X[4], y: 63.5, w: W2, h: 104.5, columns: 2, size: 9.5, dropcap: true, text: sanmarino } },
    { add: { type: 'rule', x: 10, y: 171.5, w: 312, h: 1, thickness: 0.6 } },
    ...colA, ...colB, ...colC,
    { add: { type: 'image', x: X[4], y: 374, w: W2, h: 91, img: 'p03-lazaretto', fit: 'contain',
      caption: 'Howard’s plan of the old lazaretto, 1789: warehouses (A) and courts (B) for goods, rooms (C) for people, a church, wells and a burying ground.',
      credit: 'PL. 12, J. HOWARD, AN ACCOUNT OF THE PRINCIPAL LAZARETTOS IN EUROPE, 1789 · WELLCOME COLLECTION · PUBLIC DOMAIN' } },
    { add: { type: 'box', x: 10, y: 413, w: 206.67, h: 52 } },
    { add: { type: 'kicker', x: 14, y: 416, w: 198.67, h: 6, color: 'red', text: 'FIVE THINGS THAT ARE NOT QUITE TRUE' } },
    { add: { type: 'body', x: 14, y: 423.5, w: 198.67, h: 40, columns: 4, gutter: 4, size: 8.8, leading: 1.3, dropcap: false, indent: false, gap: 0.7, fill: 'auto', text: myths } },
    { add: { type: 'rule', x: 112.9, y: 175, w: 1, h: 234, orientation: 'v', thickness: 0.3 } },
    { add: { type: 'rule', x: 218.2, y: 175, w: 1, h: 290, orientation: 'v', thickness: 0.3 } },
    { add: { type: 'rule', x: 218.2, y: 38, w: 1, h: 130, orientation: 'v', thickness: 0.3 } }
  ]
};
