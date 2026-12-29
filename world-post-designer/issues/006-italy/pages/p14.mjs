// Issue 006 · page 14 · THE TABLE: Artusi's cookbook and his two cats, the macaroni-eaters of Naples, three recipes, Artusi on
// coffee, the month ahead and what things cost.
// Sources, read at source for this page on 29 December 2026:
//   Pellegrino Artusi, La scienza in cucina e l'arte di mangiar bene, 25th edition (Florence, 1922; "Si vende ... presso gli
//     eredi di Pellegrino Artusi"; 790 recipes), Gutenberg #59047: "La storia di un libro che rassomiglia alla storia della
//     Cenerentola" (Trevisan, "Questo è un libro che avrà poco esito"; the Florence publisher given dinner, "Se il suo lavoro
//     l'avesse fatto Doney"; publishers want "un nome celebre o conosciutissimo"; Milan, "Di libri di cucina non ci
//     occupiamo"; L. 200 and the author's rights; "una escandescenza, che non occorre ripetere"; the printer Salvadore Landi;
//     "un fiasco solenne", "mille copie soltanto"; Forlimpopoli's fair and the tobacconist; the Rome magazine got the title
//     wrong; Mantegazza, "cento edizioni", "Troppe, troppe! ... sarei contento di due", two lectures; the 2nd edition of 1,000,
//     the 3rd of 2,000, the 4th and 5th of 3,000); the Prefazio ("La cucina è una bricconcella", "fallaci o incomprensibili",
//     "una cazzaruola in capo", "la passione, molta attenzione e l'avvezzarsi precisi"); Stecchetti's letter on the third
//     edition ("Finalmente abbiamo un libro di cucina e non di cannibalismo ..."); the hygiene notes (the cotticugno proverb;
//     "il mio carissimo amico Sibillone ... l'andava a smaltire sui tetti"); No. 104 Spaghetti alla rustica; No. 125 Salsa di
//     pomodoro; No. 758 Gelato di albicocche; No. 776 Caffè; the two June menus. Our translations.
//   The same book, first edition (Florence, Salvadore Landi, 1891), archive.org artusi-1891 (Public Domain Mark): the OCR (475
//     recipes; No. 80 is the same Father Tomato sauce; Sibillone is named only in the dedication) and the page images of the
//     dedication, pp. V-VI (decorated initial "A"; the small black cat on a crescent moon at the foot of p. VI).
//   Francesco De Bourcard (ed.), Usi e costumi di Napoli e contorni descritti e dipinti, vol. 2 (Naples, G. Nobile, 1858; "con
//     50 tavole incise in rame e colorite"), copy of the Institute of Literary Research, Polish Academy of Sciences, on
//     archive.org (Public Domain): C. T. Dalbono, "La taverna", pp. 74-76 (OCR read; the footnotes "Vedi la figura"), and the
//     plate "I mangia-maccaroni" (signed Fil. Palizzi dis., Cucinotta inc.); E. Rocco, "Il pizzajuolo", p. 124 (OCR read).
//   Law 5 March 1977 no. 54, art. 1, and law 20 November 2000 no. 336, art. 1 (normattiva.it): the Festa della Repubblica moved
//     to the first Sunday in June from 1977; back on 2 June, again a holiday, from 2001.
//   Pope Francis, Angelus of 29 June 2014 (vatican.va): "i fedeli di Roma, nella festa dei Santi Patroni".
//   Almanac computed for this issue (research_notes/almanac-june-2027.md, PyEphem; CEST).
//   Prices: ECB reference rates, 24 December 2026 (USD 1.0695, GBP 0.83718); ATAC's BIT pages, read 28 December 2026 (EUR 1.50,
//     100 minutes; MULTIBIT 15; 24 h 8.50; 48 h 15; 72 h 22; monthly 35; annual 250); ISTAT, "Prezzi al consumo - Novembre 2026"
//     (NIC +5.4 % on the year; regulated energy +62.8 %).
// Attributed or general: Florence's feast of St John on 24 June and the calcio storico final "by tradition" that day (press
//   reports found by search).
// Not used: Latini's sauce of 1692 (the 1692 volume not seen); Moriondo's espresso patent (not read at source); the copy counts
//   in the 1922 text (its title page says 138,000 and its preface 283,000); carbonara; a minimum wage; espresso and museum prices.
const X = [10, 62.67, 115.33, 168, 220.67, 273.33];
const W2 = 101.33, W4 = 206.67;

const story = `For years Pellegrino Artusi tried out recipes in his kitchen in Florence and wrote them down. When the book was done he showed it to a learned friend, Francesco Trevisan, a teacher of literature from Verona. Trevisan read it and passed sentence: “This is a book that will have little success.”
Dismayed but not convinced, Artusi took it to a publishing house in Florence where he had spent a good deal on earlier books of his, and gave the owners dinner to help them decide. They enjoyed it. Then, after a great deal of dithering, one of them said that if Doney had written it, it could be taken seriously. Publishers, thought Artusi, cared only that a book bore a famous name. If Doney had written it, he replied, nobody would understand a word.
A publisher in Milan answered: “We don’t deal in cookery books.” A third offered 200 lire for the book and the author’s rights. Artusi flew into a rage, “which there is no need to repeat”. He paid the printer, Salvadore Landi, himself and, expecting “a solemn fiasco”, had only a thousand copies printed. That first edition, of 1891, had 475 recipes.
It began badly. He gave two copies to a charity fair in his home town, Forlimpopoli, and the winners made fun of them and sold them to the tobacconist. A magazine in Rome listed it among books received and got the title wrong.
Then Professor Paolo Mantegazza took it up. “With this book you have done a good deed,” he told Artusi, “and so I wish you a hundred editions.” “Too many, too many!” Artusi answered. “I would settle for two.” The second edition, again of a thousand copies, sold faster; the third was of two thousand, the fourth and fifth of three thousand each. The poet Lorenzo Stecchetti wrote that a relative had thanked him for it: “At last we have a cookery book and not a book of cannibalism, because all the others say: take your liver, cut it into slices, etc.”
Artusi wrote as he cooked, plainly. “Cooking is a little rascal,” his preface begins: “it often drives you to despair, but it gives pleasure too.” He warned that most cookery books were “misleading or incomprehensible”, the Italian ones above all. You need not be born “with a saucepan on your head”: all it takes is love of it, a lot of attention and the habit of being exact. The edition of 1922, sold by his heirs, held 790 recipes.`;

const dedica = `Our translation:
To two of my best friends, with snow-white coats, Biancani and Sibillone, I dedicate this book. To you who, free of envy and spite, and never bored, keep me constant company; to you who, when I was in the kitchen trying out these dishes, rubbed against my legs with your little tails in the air, longing to be the first to give me your opinion; to you who, unlike the rest of your kind, cannot be called traitors, and who, if you are guilty of the odd theft, were led astray only by the irresistible pull of a piece of cheese or a quarter of roast chicken; … to you, finally, who often make me laugh with your antics and your nimble, graceful leaps, and have never left on my hands the marks of unkindness.
It never says what they were. A later edition does: “my dearest friend Sibillone, when he had indigestion, went a day or two without eating and walked it off on the roofs.” At the foot of the dedication sits a small cat on the moon (right): a black one, though his were white.`;

const naples = `“Macaroni, as everyone knows, are the mark by which foreigners know the common people of Naples,” Carlo Tito Dalbono wrote in 1858, in a book of the city’s customs edited by Francesco De Bourcard.
They were eaten at the tavern. Beside the steaming cauldron stood a great dish of white cheese, “a new pyramid of Egypt”, striped from tip to base with black pepper and topped with a tomato or, failing that, a red flower. The tavern-keeper, often not young, “ruddy and plump, spherical from the navel down”, held the plate in one hand and sprinkled the cheese with the other, and sometimes stained the macaroni purple with tomato juice or ragù. He was perfectly fair. No flirt and no bully could move him, and if he was ever bribed into giving one or two macaroni extra, “it is only for love of a little girl”.
The true macaroni-eater wanted nothing else. “He cries death to master cooks, makes war on sauces, curses broths”; offered a bowl of broth, he would think his life in danger. The common man “makes a fork of two fingers, lifts the macaroni or the vermicelli half a span above his mouth, and then with a slight spiral turn sends them in with a skill that betrays practice, and chews without ever getting dirty”. At that line a footnote says: “See the picture.”`;

const sauce = `Artusi’s recipe, the same in 1891 as in 1922. Our translation:
“There was a priest in a town in Romagna who poked his nose into everything and, worming his way into families, wanted a finger in every household affair. He was an honest man all the same, and since more good than harm came of his zeal, people let him be; but the sharp-tongued townsfolk had christened him Don Pomodoro, Father Tomato, because tomatoes get into everything. So a good sauce of this fruit will be a great help in the kitchen.
“Finely chop together a quarter of an onion, a clove of garlic, a piece of celery as long as a finger, a few basil leaves and enough parsley. Season with a little oil, salt and pepper, break up seven or eight tomatoes, and put everything on the fire together. Stir now and then, and when you see the juice thickened like a thin cream, push it through a sieve and use it.” It is good, he adds, with boiled meat, and excellent on pasta with cheese and butter.
Today: about 1 kg of ripe tomatoes, 40 g of onion, a garlic clove, 8 cm of celery, a few basil leaves, a small handful of parsley, 2 tablespoons of olive oil. Simmer for 30 to 40 minutes, stirring, then pass it through a food mill or a sieve.`;

const spaghetti = `“The ancient Romans left garlic to the lowest of the people,” Artusi begins, “and Alfonso, King of Castile, hated it so much that he punished anyone who came to court with garlic on his breath. The ancient Egyptians, wiser, worshipped it as a god.” Shun it, he says, and you miss dishes like this one, “which often settles my stomach when I have upset it”.
“Make a little chop of two cloves of garlic and a good pinch of parsley, with basil if you like; put it on the fire with plenty of oil, and as soon as the garlic begins to colour, throw in six or seven tomatoes in pieces, with salt and pepper. When they are well cooked, sieve the juice, which will serve four or five, and with it and grated Parmesan dress the spaghetti. But cook them only a little, in plenty of water, and send them to the table at once, so that they have no time to drink up the sauce, and stay juicy.”
Today: 4 tablespoons of olive oil, about 700 g of tomatoes, 50 g of Parmesan, 400 g of spaghetti for four.`;

const ice = `“Tasty, very ripe apricots, weighed with their stones, 300 g. Fine white sugar, 200 g. Water, half a litre. A garden lemon. Boil the sugar in the water for 10 minutes; when it is ice-cold, add the apricot pulp pushed through a sieve, and the lemon juice. Sieve it again before putting it in the ice-cream freezer. This is a generous amount for four.” Without a machine, freeze it in a shallow tray and break it up with a fork every half hour until it sets.`;

const coffee = `“It is said that a Muslim priest in Yemen, having noticed that the goats which ate the berries of a certain plant were livelier and more playful than the others, roasted the seeds, ground them, made an infusion, and discovered coffee just as we drink it.” Coffee, Artusi wrote, had been called “the intellectual drink, the friend of men of letters, of scientists and of poets”.
His blend: 250 g of Puerto Rico, 100 g of San Domingo and 150 g of Mocha, each roasted separately, slowly, over wood rather than charcoal, until chestnut-brown, then spread out in the air to cool, as they did in Florence. Coffee loses a fifth of its weight in the roasting. Fifteen grams make a generous cup; for a crowd, 10 g a head will do. But “for children, coffee should be absolutely forbidden”.
Professor Mantegazza held that coffee does nothing for the digestion. Artusi begged to differ: for people whose nerves it stirs, it does, “and the custom of taking a cup of good coffee after a lavish dinner proves it”.`;

const almanac = `Times are Italian summer time, two hours ahead of Greenwich.
Wednesday 2 June is the Festa della Repubblica, the national day: 81 years since the vote on page 12. From 1977 it was kept on the first Sunday in June instead. A law of 2000 brought it back to 2 June, as a holiday again, from 2001.
The moon is new at 9.40 on the evening of Friday 4 June, at first quarter on Friday 11 June, full at 2.44 on the morning of Saturday 19 June, and at last quarter on Sunday 27 June.
The longest day is Monday 21 June, and the solstice falls at 4.10 that afternoon. Rome has 15 hours 17 minutes of daylight, from 5.33 to 8.50; Milan, further north, 15 hours 44 minutes; Palermo, 14 hours 52. Rome’s earliest sunrise of the year comes around 15 June, and its latest sunset around 27 June.
Thursday 24 June is the feast of St John the Baptist, Florence’s patron saint, when by tradition the city plays the final of its calcio storico, a fierce old form of football, in Piazza Santa Croce. Tuesday 29 June is the feast of Saints Peter and Paul, Rome’s patron saints.
For June, Artusi’s menus offered pigeons with peas, stuffed courgettes, young cockerels and a sour-cherry ice. And his proverb: “In April, don’t lighten your clothes; in May, go slow; in June, throw off your woolly vest, but don’t pawn it: you might need it.”`;

const prices = `These were the prices at the end of December 2026. They will have moved by the time you read this, which is why they are dated.
On 24 December 2026 one euro bought $1.0695, or £0.837, at the European Central Bank’s rate.
A ticket for Rome’s buses, trams and metro, the BIT: €1.50, about $1.60 or £1.26, good for 100 minutes, but for only one ride on the metro. Ten cost €15; a day ticket, €8.50; three days, €22; a month’s pass, €35.
Prices in November 2026 were 5.4 per cent higher than a year before, by ISTAT’s national index, pushed up by the cost of energy.
In Naples in 1858, Emmanuele Rocco wrote, street-sellers offered small pizzas at a grano each, and as the day went on and the pizzas grew colder, the pieces grew bigger.
And a publisher once offered Artusi 200 lire for his book and all his rights. He said no.`;

const inBox = { columns: 1, size: 8.6, leading: 1.32, gap: 0.35, dropcap: false, indent: false, justify: false };

export default {
  template: 'blank',
  _layout: [
    { add: { type: 'sectionhead', x: 10, y: 19, w: 312, h: 15, text: 'THE TABLE', sub: 'Artusi’s cookbook and his two cats, the macaroni-eaters of Naples, three recipes, the month ahead and what things cost' } },
    { add: { type: 'headline', x: 10, y: 38, w: 312, h: 25, size: 34, text: 'Publishers turned his cookbook down. He printed it himself, and dedicated it to his two cats' } },
    { add: { type: 'deck', x: 10, y: 64, w: 312, h: 12, text: 'In 1891 Pellegrino Artusi of Florence paid for a thousand copies of his recipes, sure they would flop. They did not. His story, in his own words, with his cats, his tomato sauce and the macaroni-eaters of Naples.' } },

    { add: { type: 'image', x: 10, y: 79, w: W2, h: 172, img: 'p14-mangia', fit: 'cover', treatment: 'none',
      caption: 'I mangia-maccaroni, “the macaroni-eaters”: drawn by Filippo Palizzi, engraved on copper by Saro Cucinotta and coloured, for De Bourcard’s book on the customs of Naples (1858).',
      credit: 'INSTITUTE OF LITERARY RESEARCH, POLISH ACADEMY OF SCIENCES · PUBLIC DOMAIN' } },

    { add: { type: 'body', x: X[2], y: 79, w: W4, h: 99, columns: 4, size: 9.5, text: story } },

    { add: { type: 'box', x: X[2], y: 182, w: W4, h: 69, fill: '#f3eee2', border: 0 } },
    { add: { type: 'image', x: X[2] + 3, y: 185, w: 44, h: 63, img: 'p14-dedica', fit: 'cover', treatment: 'none', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'kicker', x: X[2] + 51, y: 185, w: 105, h: 6, color: 'red', text: 'TO TWO OF MY BEST FRIENDS' } },
    { add: { type: 'body', x: X[2] + 51, y: 191.5, w: 112, h: 57, columns: 2, gutter: 4, size: 8.4, leading: 1.3, gap: 0.3, dropcap: false, indent: false, justify: false, text: dedica } },
    { add: { type: 'image', x: 286, y: 196, w: 30, h: 41, img: 'p14-cat', fit: 'contain', treatment: 'none', showCaption: false, caption: '', credit: '' } },
    { add: { type: 'byline', x: 278, y: 239.5, w: 43, h: 5, size: 5.5, align: 'center', color: '#6b665c', font: 'label', text: 'FIRST EDITION, 1891 · PUBLIC DOMAIN' } },

    // the lower band
    { add: { type: 'kicker', x: 10, y: 255, w: W2, h: 6, style: 'rule', color: 'red', text: 'NAPLES, 1858 · THE MACARONI-EATERS' } },
    { add: { type: 'body', x: 10, y: 262, w: W2, h: 105, columns: 2, size: 9.5, text: naples } },

    { add: { type: 'box', x: 10, y: 370, w: W2, h: 95, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: 13, y: 373, w: W2 - 6, h: 6, color: 'red', text: 'WHAT THINGS COST' } },
    { add: { type: 'body', x: 13, y: 379.5, w: W2 - 6, h: 83, ...inBox, size: 9, leading: 1.36, gap: 0.5, text: prices } },

    { add: { type: 'box', x: X[2], y: 255, w: W2, h: 210, fill: '#f2d7d3', border: 0 } },
    { add: { type: 'kicker', x: X[2] + 3, y: 258, w: W2 - 6, h: 6, color: 'red', text: 'AT HOME · FATHER TOMATO’S SAUCE' } },
    { add: { type: 'body', x: X[2] + 3, y: 264.5, w: W2 - 6, h: 82, ...inBox, text: sauce } },
    { add: { type: 'kicker', x: X[2] + 3, y: 347, w: W2 - 6, h: 6, color: 'red', text: 'SPAGHETTI, COUNTRY STYLE' } },
    { add: { type: 'body', x: X[2] + 3, y: 353.5, w: W2 - 6, h: 69, ...inBox, text: spaghetti } },
    { add: { type: 'kicker', x: X[2] + 3, y: 425, w: W2 - 6, h: 6, color: 'red', text: 'FOR JUNE · APRICOT ICE' } },
    { add: { type: 'body', x: X[2] + 3, y: 431.5, w: W2 - 6, h: 32.5, ...inBox, text: ice } },

    { add: { type: 'box', x: X[4], y: 255, w: W2, h: 118, fill: '#ffffff', border: 0.4, borderColor: 'ink' } },
    { add: { type: 'kicker', x: X[4] + 3, y: 258, w: W2 - 6, h: 6, color: 'red', text: 'THE MONTH AHEAD · ITALY IN JUNE 2027' } },
    { add: { type: 'body', x: X[4] + 3, y: 264.5, w: W2 - 6, h: 106, ...inBox, size: 8.8, leading: 1.34, gap: 0.45, text: almanac } },

    { add: { type: 'box', x: X[4], y: 377, w: W2, h: 88, fill: '#f3eee2', border: 0 } },
    { add: { type: 'kicker', x: X[4] + 3, y: 380, w: W2 - 6, h: 6, color: 'red', text: 'ARTUSI ON COFFEE' } },
    { add: { type: 'body', x: X[4] + 3, y: 386.5, w: W2 - 6, h: 76.5, ...inBox, text: coffee } },
  ],
};
