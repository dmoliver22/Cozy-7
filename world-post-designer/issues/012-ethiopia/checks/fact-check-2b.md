# Last fact check B: pages 8 to 16 (Issue 012, Ethiopia), 2 January 2027
Checked: the frozen words r2/words and the pages in r2/proofs, against f1/words, the sources on disk and the reports f1/B and f1/C. Paths below start at /tmp/claude-0/s/504754327388/scratchpad/ethiopia/
Counts: WRONG 5, STRETCHED 7, UNCLEAR 8. My scripts: r2/play/ (g.py the game, geo.py the map, j.py the old issues, sd.py the comparison).
Since r2 was frozen, the live folder has changed pages 1, 3, 4, 8, 9, 15 and 16. None of the points below is repaired there, except U7.

## WRONG
**W1. p8, map: the name "Sudan" stands in South Sudan.**
 The word covers 33.0 to 33.4 E, 9.0 N (map-stops.mjs LANDS, ['Sudan', 150, 232]; turned back into degrees with the formula in art/e08_map.py). Tested against Natural Earth 1:10m (scratchpad/issue009/geo/ne/ne_10m_admin_0_countries): 100 per cent South Sudan. The map now says that Gambella borders on Sudan.
 -> `['Sudan', 182, 119]` (34.0 to 34.4 E, 12.5 N: 100 per cent Sudan; clear of the stairs, of the text of story 2 and of its red line).
**W2. p9, map: the name "Kenya" stands in Somalia.**
 The word covers 41.7 to 42.1 E, 3.2 N, east of Mandera: 100 per cent Somalia. So two names lie in Somalia and none in Kenya.
 -> `['Kenya', 380, 424]` (40.1 to 40.5 E, 3.3 N: 100 per cent Kenya, on black).
**W3. p16: "11: NASA. The Australian stamp: State Library of Queensland. The rest we drew."**
 Not drawn by us: the three photographs on page 3 (Taytu and Abate: Vanderheym 1896, pp. 83 and 111; Buh: Le Roux 1902, p. 171; notes P, picture list 1 to 3), the staves on page 11 (Villoteau 1809, p. 753), and three stamps besides the Australian one: Egypt (Naguib's memoir, issue 002 p. 16), Ireland (print from Harrington's book, 1884, issue 003 p. 16) and Iceland (Sölvi Helgason, National Library of Iceland, issue 005 p. 16).
 -> "3: Vanderheym; Le Roux." before "5:", and at the end: "11: NASA; Villoteau. The stamps: our own issues, with the credits given there; Australia, State Library of Queensland. The rest we drew." (about one line longer; the column has little room, see the proof.)
**W4. p12: "and he was told that he could have a new trial. We could not find out if he ever got it."**
 No source says that he was told. The US immigration agency wrote to a SENATOR: "After Negewo was returned to Ethiopia, he was entitled to a new trial" (dl-E/chrg_stream.html, p. 47). And the page still leaves out how it ended as far as we know: "he is now serving a life sentence there" (same volume, p. 117, November 2007), and again a senator's statement in October 2009 (dl-E/chrg111.html, pp. 114-115). C had asked for this. The folio says "1977 to 2009", but nothing on the page is from 2009.
 -> "A court in Ethiopia had already sentenced him to prison for life. In 2009 a senator said that he was serving it. He was entitled to a new trial. We could not find out if he ever got it." (7 words more, about two lines; the column has about four lines free.)
**W5. p16: "We left one of them out. The shout is ours, and so is rule 7."**
 Cohen (dl-P/ja18.txt, lines 27485 to 27610, pp. 493-495) has at least three more: taking two beans out of the other's wegg ("manger"), the shouted objections (protecting a group of three; no change of mind once a hole is touched), and round after round in which the winner takes over holes. Notes P 1b say the same. And "the smallest player goes second" is ours too: in Cohen they draw lots ("on tire à qui commencera").
 -> "We left some of them out. Ours are the shout, rule 7, and who goes second."

## STRETCHED
**S1. p8, story 4: "Later a necklace came up out of the water, so bright, it is said, that it brings tears to the eyes. Every new king wore it."**
 There were two: "two bead necklaces (Ucok and Gurmato)", brought by the first son, Ucoda (dl-H/selig.txt, Seligman pp. 109-110).
 -> "Later two necklaces came up out of the water, so bright, it is said, that they bring tears to the eyes. Every new king wore them."
**S2. p8, story 2: "where she had raised ten children".** Notes H have only "married, ten children". "Raised" is ours.
 -> "where she had had ten children" or "She had ten children. She left her home, became a nun, and prayed at this lake for twelve years."
**S3. p15, question 3: "How many mirrors shine in the queen's church?"** They lay ON the roof, on a red cloth, in the 1730s (p4).
 -> "How many mirrors shone on the queen's church?"
**S4. p15, question 4: "Where did a young mother hide her letters?"** Page 5 does not call her young. She had nursed for seven years before she married in 1858 (notes B, fact 1), so in 1866 she was probably past thirty (our reckoning). And they were the prisoners' letters.
 -> "Where did baby Freedom's mother hide letters?"
**S5. p16: "We also looked in the Somali country, in Afar and in the far south, and found no such journey in the books we could open."** It sounds as if we had travelled there, and no book on the Somali region or Afar was opened for it: "Somali region and Afar: nothing read" (notes H, 1.6).
 -> "We also looked for stories from the Somali country, from Afar and from the far south, and found none that we could check."
**S6. p9, note: "The dashed line was never finally settled".** There are two dashed lines: Somalia on page 9, and a short one to South Sudan on page 8 (art/e08_map.py; notes H, 1.9).
 -> "The dashed lines were never finally settled, and parts of the others are argued over too."
**S7. p11, quotation, with p16.** Budge has "the king (died A.D. 1344) was so deeply absorbed [in listening to] his voice" (dl-Z/saints.txt, about line 31207). The date is cut and the square brackets are gone without a sign. Until now page 16 said so ("without his date for the king"); that note has been dropped.
 -> p16: "11: Budge, 1928 (his date for the king left out);"

## UNCLEAR
U1. **Krestos Samra, honest or not?** Yes, in the main. Page 8 has "they tell", page 9 "as Christians ... tell them", page 16 "We have not read the Life ... only what others say of it". Every sentence but S2 is in notes H, stop 3. But it is now the largest story on the map and a front-page line, and "others" is Wikipedia and a search summary. Pages 12 and 13 name Wikipedia openly. -> "We have not read the Life of Krestos Samra, only what others say of it, Wikipedia among them."
U2. p8, number 2. Notes H put the place on the SOUTHERN shore (37.4 E, 11.6 N). The number stands at 36.72 E, 11.95 N, west of the lake, about 80 km off. The label says only "Lake Tana", so nothing printed is false. It can stay (the heading of story 3 is in the way).
U3. p8, the name "Eritrea": 28 per cent of it lies over Sudan. -> `['Eritrea', 275, 24]` (all in Eritrea).
U4. p8, story 4, "The Baro river": the tale names no river and no place. The pin is the notes' choice (Anywaa country). Page 9 covers it with "both sides of the border".
U5. p9: Somaliland is not named, as notes H 1.9 suggested ("Somalia" and, smaller, "(Somaliland)"). "Somalia" does stand in undisputed Somalia. For the editor.
U6. p15, question 1, "What came with five hundred jars of honey?" Cows, oxen, horses and enslaved people came too (p3). -> "Who guarded five hundred jars of honey?" Answer: twelve cats.
U7. p8, story 5, in the frozen proof: the last line, "was gone.", runs into the black border and cannot be read. The live page (proofs/p08.png, 09:57) has repaired it with a shorter text.
U8. p16, still missing: p2 "S. Strelcyn, 1972" (the tale as it stands in this scroll; comment in p02.mjs); p5 the year 1922 for Flad; p12 the press reports on Hirut's archive, seen only through a search.

## The map, number by number
Recomputed from the coordinates in notes H: 1, 3, 4, 5, 6 and 7 stand exactly there (to 0.1 mm), all inside Ethiopia; 2 see U2. Gondar, Maqdala and Addis Ababa are right. Names: South Sudan, Somalia and Djibouti are in their own countries; Sudan and Kenya are not (W1, W2); Eritrea mostly (U3).

## The seven stories against the sources
1 right: Budge 1928, I p. 155; 1906 ch. 79 (rope, weight, six wings, monks on a rock). "Centuries later": 6th and 13th century, notes H.
2 see S2 and U1. 3 right, and the order is right: dl-H/takla.txt, chs. 16-17; dl-Z/saints.txt, IV pp. 1241-1242 (gold and silk, church door, veil, the offer, "never marry another", his anger, the face, the whole night).
4 right but S1: "second son" = Cuwai. 5 right: dl-H/has3.txt, p. 52 (Koran, "buried outside Ethiopia", sentries, Loransiyos). 6 right: dl-H/dsmith.txt, pp. 59-60.
7 right: dl-H/burton.txt, lines 7590 to 7630. "Of God" and "who never dies" are our explanation, not Burton's.

## Changed sentences on the other pages
- **p10: all hold.** The price: Burton ("on condition that he should lay the head of the Emperor Claudius at her feet") and Whiteway p. xxxv; "whose men had killed her husband", Nur, 1559: Burton. "Neither first nor last": dl-D/minas.txt, pp. 41-42. The same Nur on pages 9 and 10: no contradiction.
- **p11: all hold but S7.** Semien: dl-I/t_budge.txt, p. 266 ("became an anchorite in the desert of Samen, where he died"); dl-F/lavi5.txt, p. 3190 ("un monastère du Samên"). "One telling" is right.
- **p12: holds but W4.** "Alien Tort Statute (ATS) of 1789" (S07 p. 132); the suit under it (p. 116); "the law of nations" (p. 80); lift, waitress, porter (p. 2); first to be charged (pp. 10, 117). "Her torturer" is covered by the court's finding (p. 117). 1990, the sum and the bankruptcy: Q-late-checks only.
- **p13, p14: all hold.** The names of the five dishes have no source in the notes; they are labels for our own drawing.
- **p15: the rules can be played, and in the new order they no longer clash.** The drawn move is right, and it is Cohen's own example. My program: only the fifth hole ends in "Wegg!" (2, 11, 7, 11 = 31 beans, last in the top left hole, makes four). The others end in an empty hole after 30, 29, 12, 21 and 5 beans. The position comes up in a real game (opening 6, reply 3). 20,000 random games: first 6,753, second 12,657, draw 590 = 1.87 to 1: "almost twice as often" is right. Riddles: dl-H/has3.txt, pp. 198-199, right.
- **Quiz against the pages:** 1 twelve cats (p3), 2 a caterpillar (p11), 3 380 (p4), 4 walking sticks (p5; also sandals and donkeys), 5 he chews quietly (p14): all right. The wording of 1, 3 and 4: see above.
- **p16, farewell:** five people, each sentence right: Ōkawa (001 p2), Casella (006 p2), Laínez (007 p2, "two rifles at a time ... under a long dress"), Joyce (003 p2, "The hangman had not understood a word"), Aster Ganno (012 p3; Cerulli p. 15, "collected and printed by").
- **p16, stamps:** all twelve agree with their own issues, 1 to 10 and 12 with page 1, Australia with pages 1 and 3.
- **p16, sources and years:** every year printed agrees with the notes or the title data on disk (Castanhoso 1564: Whiteway's introduction, dl-D/whiteway.txt line 5933; Stern 1868; Villoteau 1809; Le Roux 1902; Vanderheym 1896). Missing ones: U8.

## The new live wordings, read only
"They went up by serpent, home by angel and away by cloud": true of stories 1, 2 and 3, and 6. "The dead man got away", "One word, and three men came", "Read it all? Prove it": nothing against them.

## Points of the first reports, pages 8 to 16
- **B, repaired:** S5 (but see S2), S7, S8, S9, S10, S11, S12, S13, S14, S15, S16 (in the words; the drawing still has planks), S18, U1, U4, U6. **Still there, harmless:** U2 (Budge's "worm"), U5. **Worse than before:** U3, now S7.
- **C, repaired:** W1, W2, W3, S1, S4, S5, S7, S8, S9, S10, S11, U1, U3 (all five parts), U4, U5, U6; in the sources list Powell-Cotton and the Manchuria Daily News. **Half repaired:** S2 ("in charge of it" can stay), S6 (now W5), U2 (the page no longer says that he was sentenced while away). **Not repaired:** S3 (now W4). **Left as it was:** U7.
- No other page now contradicts another, and I found no plain error of English on pages 8 to 16.
