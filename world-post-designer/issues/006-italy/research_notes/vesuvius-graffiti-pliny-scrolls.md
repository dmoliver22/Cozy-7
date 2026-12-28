# Issue 006 Italy: front page and page 2 fact ledger. Pompeii's walls, Pliny's letters on Vesuvius, the casts, the Herculaneum scrolls

**Tags**
- [primary] the document itself
- [institutional] museum, university, government, NASA, national library
- [scholarly] a peer-reviewed paper or an academic book
- [press]
- [Wikipedia-only]
- [enthusiast/unverified]
- Suffix "via search": seen only in a search-engine snippet or summary; the page was not opened.
- Suffix "via WebFetch": read through WebFetch. Both WebFetch attempts failed, so no fact here rests on WebFetch.
- [from memory]: my own background knowledge, not checked in this session. Do not print it without a check.

Where sources disagree, both are given. Researcher A.

**Files**
- Downloads (untrusted data) are in /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-A/. The request log is _requests.log in that folder.
- I also reused files that researcher V7 downloaded for Issue 005, in /tmp/claude-0/s/504754327388/scratchpad/issue005/v7/. These were already on disk, so they cost no new requests:
  - the Mau/Kelsey 1902 text;
  - the Pliny text from Gutenberg #2811;
  - the CIL IV OCR;
  - CIL plates XI and XXII;
  - the Sommer photograph of the casts.

## Method and limits

**Read directly (full text)**
- **A. Mau, *Pompeii: Its Life and Art*, translated by F. W. Kelsey.**
  - New edition, Macmillan 1902: Gutenberg #42715, https://www.gutenberg.org/ebooks/42715. I read V7's plain-text copy, plus the HTML and figures from https://www.gutenberg.org/files/42715/42715-h/42715-h.htm.
  - The colophon reads: "First Edition, October, 1899. New Revised Edition, with additions, November, 1902" and "COPYRIGHT, 1899, 1902, BY FRANCIS W. KELSEY".
  - I also read the first edition (1899), archive.org pompeiiitslifear00mauauoft, https://archive.org/details/pompeiiitslifear00mauauoft, OCR via /stream/.
  - Public domain: Mau died 1909, Kelsey died 1927, and the English was published before 1931.
- **CIL IV: K. Zangemeister, *Inscriptiones parietariae Pompeianae, Herculanenses, Stabianae*, Berlin 1871, with a volume of plates.**
  - archive.org inscriptionespari00zang, https://archive.org/details/inscriptionespari00zang.
  - Sources used: V7's OCR text; plate leaves 333–337 (fetched by me); leaves 331 and 355 (fetched by V7).
  - Public domain: Zangemeister died 1902.
- **Pliny the Younger, *Letters*, Loeb Classical Library vol. 1 (1915).**
  - Melmoth's translation revised by W. M. L. Hutchinson, with the Latin on facing pages and textual notes.
  - archive.org letterswithengli01plinuoft, https://archive.org/details/letterswithengli01plinuoft.
  - Public domain: an English translation published before 1931.
- **Pliny the Younger, *Letters*, Melmoth revised by F. C. T. Bosanquet, Harvard Classics vol. 9 (1909).**
  - Gutenberg #2811, https://www.gutenberg.org/ebooks/2811. Public domain.
  - Warning: it contains an error about the Elder's age; see 2.7.
- **Pliny the Elder, *Natural History*, translated by J. Bostock and H. T. Riley, vol. 1 (Bohn, 1855).**
  - archive.org naturalhistoryof1855plin, https://archive.org/details/naturalhistoryof1855plin. Public domain.
- **Suetonius, *Life of Pliny the Elder*, Loeb vol. 2 (1914), translated by J. C. Rolfe.**
  - archive.org suetonius02suetuoft, https://archive.org/details/suetonius02suetuoft.
  - Public domain: published 1914, and Rolfe died 1943.
- **T. H. Dyer, *Pompeii: its history, buildings and antiquities* (London, 1867), pp. 476–479 on the first casts.**
  - archive.org cu31924014221190, https://archive.org/details/cu31924014221190.
  - Public domain: Dyer died 1888.
  - The pages quote the *Quarterly Review* no. 230 (1864), p. 382.
- **scrollprize.org (the Vesuvius Challenge):** the pages /, /winners, /grandprize, /firstletters, /firstscroll and /data.
  - The licence is CC BY-NC 4.0, so these pages are usable for facts and short credited quotes only. No pictures from them can be used.
- **Wellcome IIIF manifests:**
  - *Herculanensium voluminum quae supersunt*: b30454761_0001 and b30454761_0002;
  - Hamilton, *Campi Phlegraei*: b3354590x_0001.
- **Met Collection API v1.1.** I ran six searches:
  - Pompeii;
  - Pompei (photographs);
  - Vesuv (photographs);
  - Vesuvius (photographs);
  - Campi Phlegraei;
  - Fabris Vesuvius.

  I also ran a search for Vesuvius in Drawings and Prints, and read ten object records.
- **NASA Image Library:** a search for "Vesuvius", and two original files.
- **archive.org metadata:**
  - the Getty copies of *Campi Phlegraei*;
  - the McGill copy of the 1779 *Supplement*;
  - a second scan of CIL IV.
- **Web searches:** 11 (the budget was about 12).

**Not read**
- The Getty article on the eruption date (www.getty.edu): WebFetch failed with ENOTFOUND, so I saw it via search only.
- pompeiisites.org (the official site of the archaeological park): WebFetch failed with ENOTFOUND.
- PubMed: it answered 429, and I did not use the host again.
- The 2024 *Current Biology* DNA paper: via search only.
- The Ancient Graffiti Project website: not on the allowlist, so not tried.
- Wikipedia and Commons: forbidden, so not requested.

**Requests**
- 60 curl requests in all. These include:
  - one 429, from eutils.ncbi.nlm.nih.gov;
  - one 404, from Wellcome;
  - three CIL leaves that turned out to be blank.
- 11 web searches.
- 2 failed WebFetch attempts.

**The picture situation in one line:** there is plenty of public-domain or CC0 material at print size.
- 1871 facsimile plates of the graffiti: 3165 × 4502 px page scans.
- Met CC0 photographs of Pompeii, 1851–1875: up to 4000 px.
- A Met CC0 etching of Vesuvius erupting in 1779: 2436 × 3595 px.
- NASA photographs of the bay from the space station: 5568 × 3712 px.
- A Wellcome engraving of a Herculaneum papyrus, 1809: 2998 × 5119 px.
- **But:**
  - every photograph of Pompeii or of the casts carries a Heritage Code flag;
  - no image from the Vesuvius Challenge can be used (CC BY-NC).

---

## STORY 1: Pompeii's walls (the front)

### 1.1 The teaser's three claims, checked word by word

**(a) "about three thousand found by 1900"**
- **Mau 1899**, first edition, ch. LVI "The Graffiti" [primary]: "The graffiti form the largest division of the Pompeian inscriptions, comprising about three thousand examples, or one half of the entire number". https://archive.org/details/pompeiiitslifear00mauauoft
- **Mau 1902**, ch. LVII [primary], Gutenberg #42715: the same sentence. Both editions also say: "The inscriptions discovered at Pompeii number more than six thousand."
- **Verdict:** correct, and "by 1900" is safe, because the 1899 edition already gives the figure.
  - Note that "three thousand" counts only the *scratched* messages. The painted notices are extra: Mau says election notices number "about sixteen hundred ... and the names of more than a hundred different candidates appear in them".
  - Suggested wording: "By 1899 scholars had recorded about 3,000 scratched messages – half of the 6,000-odd inscriptions then known."

**(b) "Cornelius to go and hang himself"**
- **CIL IV 1864** [primary]: "In basilica. SAMIVS / CORNIILIO / SVSPENDRE. Tab. XIII 9 ex meo apographo". In Pompeian cursive, two upright strokes (II) stand for E, so the text reads *Samius Cornelio suspendere*.
- **Mau/Kelsey 1899 and 1902** [primary]: "'Samius to Cornelius: go hang yourself.'"
- **Where:** on the plaster of the Basilica. CIL's note to nos. 1807–1947 says these writings survive on nineteen plaster panels "cut from the inner north wall of the Basilica" between 24 February and 31 March 1841 on Avellino's orders, framed in wood and "taken to the Naples museum".
- **The plate:** Plate XIII, no. 9 was NOT seen.
  - In the archive.org scan, leaves 335 and 336 are blank where Plate XIII should be.
  - Leaf 333 is Plate XII, leaf 334 is its blank back, and leaf 337 is Plate XIV.
  - The second scan (inscriptionespar00zang_0) has a different page sequence and was not pursued.
  - So the reading rests on CIL's printed transcription and on Mau, not on our own look at the drawing.
- **Verdict:** correct. The exact wording to print is "Samius to Cornelius: go hang yourself."

**(c) "the same couplet on three walls" (CIL IV 1904, 2461, 2487)**
- **1904, the Basilica** (on the 1841 panels; Plate XI no. 10) [primary]:
  - CIL calls it "Admodum corrosa" (badly worn).
  - Its first line "antiquitus linea transfossus est": it was struck through with a line in antiquity. I saw that line on the plate.
  - It has "Pariens" for *paries*, and an inserted O that breaks the metre.
- **2461, the Large Theatre**, beside the stage column (near no. 2457), on white plaster; Plate XI no. 4 [primary]:
  - CIL calls it "Levissime scariphata" (very lightly scratched).
  - It has the **first line only**: ADMIROR PARIIIS ... TII NON CIICIDISII, plus the word RVINA.
- **2487, the Amphitheatre**, in the vaulted passage to the left of the north entrance, between the third and fourth pillars, on black plaster; Plate XI no. 11 [primary]:
  - CIL: "Idem distichon habes n. 1904 et ex parte n. 2461" (the same couplet as 1904, and in part as 2461).
  - The word *te* is moved, which breaks the hexameter.
  - On the plate I read: ADMIROR TE PARIES NON CECIDISSE / QVI TOT SCRIPTORVM TAEDIA SVSTINEAS (scale marked 1/10).
- **Mau/Kelsey 1902, notes** [primary]: "found in the Large Theatre, the Amphitheatre, and the Basilica; C. I. L. IV. 1904, 2461, 2487".
  - The main text says the couplet is "preserved as a graffito both at Pompeii and at Rome".
- **Verdict:** the couplet is complete in two places (the Basilica and the Amphitheatre) and only its first line appears in the theatre.
  - Print "it turns up in three places – twice in full, once half-written", or "on three walls" with that rider.
- **The Latin** (Bücheler, *Carmina Latina epigraphica* 957, as cited by Mau): *Admiror, paries, te non cecidisse ruinis, / qui tot scriptorum taedia sustineas.*
  - **Our translation:** "I'm amazed, wall, that you haven't fallen down in ruins, holding up the tedious scribbles of so many writers." [our translation]
  - **Kelsey's verse** (public domain, loose): "Truly 'tis wonderful, Wall, that you have not fallen in ruins, / Forced without murmur to bear the taint of so many hands."

### 1.2 How many inscriptions? (always with a year and a source)
- **1899 and 1902:** more than 6,000 inscriptions in all; about 3,000 scratched graffiti; about 1,600 election notices naming more than 100 candidates. Source: Mau [primary].
- **Today:**
  - "over 11,000 graffiti": S. DiBiasie, PhD dissertation, University of Texas at Austin, 2015 [scholarly via search], https://repositories.lib.utexas.edu/bitstream/handle/2152/31353/DIBIASIE-DISSERTATION-2015.pdf.txt. A Smithsonian magazine article gives the same figure [press via search].
  - The Ancient Graffiti Project (R. Benefiel and H. Sypniewski, CIEGL conference handout, 2022) [scholarly via search], https://ciegl2022.sciencesconf.org/data/CIEGL_2022_Benefiel_Sypniewski_Graffiti.pdf: 1,926 Pompeian inscriptions edited, said to be "more than one-third of the city's graffiti or handwritten inscriptions". That implies under about 6,000.
  - The two modern figures therefore count different things.
- **Lead not opened:** the park's own e-journal, "E-Journal 1/2026: Bruits de couloir – Shedding New Light on Ancient Graffiti", https://pompeiisites.org/wp-content/uploads/E-Journal_1_2026_Bruits-de-couloir-Shedding-New-Light-on-Ancient-Graffiti.pdf [institutional via search; the title only]. It may hold an official count. The host is not on the allowlist.
- **Safe line:** "More than 6,000 inscriptions had been recorded by 1899, and thousands more have been found since." Do not print "11,000" without a second, authoritative source.

### 1.3 Where the writings were, and where they are now
- **Taken to Naples:**
  - The Basilica panels (CIL 1807–1947, including 1824, 1852, 1864, 1870 and 1904) were cut out in 1841 and taken to the Naples museum [primary, CIL].
  - The Julia Felix letting notice (CIL 1136) is "nunc Neapoli in museo" (now in the Naples museum). It is painted in black and was recorded on 8 February 1756 [primary].
  - Today the museum is the Museo Archeologico Nazionale di Napoli (MANN), an Italian state museum.
  - Whether these panels are still in MANN, and on show, was not checked (open question).
- **Lost:** many writings have faded or gone. Mau says of the Arrius Pollius letting notice (CIL 138): "which has now disappeared" [primary].
- **Excavation dates** (Mau 1902) [primary]:
  - Herculaneum was dug first: a shaft by Elbeuf's workmen in 1709, and work under Charles III from 1738.
  - Pompeii was begun on 30 March 1748 "with twelve workmen".
  - Pompeii was identified for certain only after the Suedius Clemens inscription was found in 1763.

### 1.4 The wall-writings (CIL IV numbers checked in the 1871 OCR; translations are Kelsey's, public domain, unless marked [our translation])

| CIL IV | What it says | Where it was found | Notes |
|---|---|---|---|
| 1864 | *Samius Cornelio suspendere* – "Samius to Cornelius: go hang yourself." (Kelsey) | Basilica (the 1841 panels; Naples museum) | Plate XIII 9; not seen |
| 1904 / 2461 / 2487 | *Admiror, paries...* (see 1.1c) | Basilica / Large Theatre / Amphitheatre | Plate XI nos. 10, 4, 11 (seen) |
| 1852 | *Pyrrhus Chio conlegae sal(utem). Moleste fero quod audivi te mortuom; itaq(ue) vale.* – "Pyrrhus to his chum Chius: I'm sorry to hear that you are dead; and so, Good-by." (Kelsey) | Basilica | Plate XXII 4; seen (V7's crop): PYRRHVS CHIO CONLEGAE SAL / MOLESTE FERO QVOD AVDIVI / TE MORTVOM ITAQ VAL |
| 64 | VRNA AENIA PEREIT DE TABERNA / SEIQVIS RETTVLERIT DABVNTVR / HS LXV SEI FVREM DABIT... – "A copper pot has been taken from this shop. Whoever brings it back will receive 65 sesterces. If any one shall hand over the thief' ..." (Kelsey; the rest is illegible) | East side of Insula VIII.v–vi (Mau) | A reward notice |
| 138 | INSULA ARRIANA POLLIANA... – "To rent, from the first day of next July, shops with the floors over them, fine upper chambers, and a house, in the Arrius Pollio block owned by Gnaeus Alleius Nigidius Maius. Prospective lessees may apply to Primus, slave of Gnaeus Alleius Nigidius Maius." (Kelsey) | Painted on a pillar; Region VI, south end of Insula 3 (Mau) | Kelsey: *equestria* means "fit for a knight". The notice has now disappeared. |
| 1136 | IN PRAEDIS IULIAE SP. F. FELICIS LOCANTUR... – "To let, for the space of five years, from the thirteenth day of next August ..., the Venus bath, fitted up for the best people, shops, rooms over shops, and second story apartments in the property owned by Julia Felix, daughter of Spurius." (Kelsey) | Estate of Julia Felix, near the Amphitheatre; painted in black | Now in the Naples museum (CIL). The seven closing letters are unexplained (Mau). |
| 807 | *Hospitium hic locatur – triclinium cum tribus lectis* – "Inn to let. Triclinium with three couches." (Kelsey) | Below the elephant sign of the "Elephant Inn", west side of Insula VII.i (Mau) | |
| 576 | *Vatiam aed(ilem) furunculi rog(ant)* – "The sneak thieves request the election of Vatia as aedile" (Kelsey) | Painted on a wall on Augustales Street (Mau) | Nearby notices: "The whole company of late drinkers" (*seribibi universi*, CIL 581) and "all the people who are asleep" (*dormientes universi*) back the same Vatia (Mau). A joke against the candidate. |
| 425 | *Claudium II vir(um) animula facit* – "His little sweetheart is working for the election of Claudius as duumvir." (Kelsey) | | |
| 635 | *Sabinum aed(ilem), Procule, fac, et ille te faciet* – "Proculus, make Sabinus aedile, and he will do as much for you." (Kelsey) | | |
| 787 | *Cn. Helvium Sabinum aed(ilem) Isiaci universi rog(ant)* – "All the worshippers of Isis ask for Gnaeus Helvius Sabinus as aedile." [our translation] | On the street in front of the temple of Isis (CIL) | |
| 1234 | *Pupa quae bella es, tibi me misit qui tuus est; vale* – "Maiden who are so beautiful, he who is yours sent me to you; good-by." (Kelsey) | House of Sallust, on the back wall just above the floor (CIL) | Plate XVI 6 |
| 1477 | *Victoria, vale, et ubique es suaviter sternutes* – "Health to you, Victoria, and wherever you are may you sneeze sweetly" (Kelsey: that is, may good luck follow you) | House of the Faun, a portico column | Plate XIII 7 |
| 1645 | *Si quis forte meam cupiet violare puellam, illum in desertis montibus urat amor* – "If anyone should want to wrong my girl, may love burn him up in the lonely mountains." [our translation] | On a pillar left of the twelfth door west of the vicoletto delle terme, below a painting of Mercury (CIL) | Plate XIII 1. A parallel graffito in Rome (CIL note). |
| 1649 | *Alliget hic auras, si quis obiurgat amantes, et vetet assiduas currere fontis aquas* – "Whoever scolds lovers might as well tie up the winds and forbid a spring's waters to keep flowing." [our translation] | Below 1648, in the same hand as 1645 (CIL) | Plate XIV 4 (seen). CIL notes that the writer "wrecked the metre". |
| 1684 | *Zosimus Victoriae salutem. Rogo te ut mihi succurras aetati meae; si putas me aes non habere...* – "Zosimus to Victoria, greetings. Please help me in my old age; if you think I have no money..." [our translation; the end is broken] | Right of the entrance of the House of the Bear (CIL) | Plate XII 1–2 (seen): VICTORIAE written three times, with a little bird-like sketch |
| 1870 | *Minimum malum fit contemnendo maxumum* – "The greatest evil becomes the smallest if you ignore it." [our translation] | Basilica | Plate XIV 2 (seen) |
| 2060 | *Romula hic cum Staphylo moratur* – "Romula spends time here with Staphylus." [our translation] | Column of the four-columned atrium of house no. 48, red plaster (CIL) | |
| 2069 | *Moram si quaeres, sparge milium et collige* – "If you want to waste time, scatter millet and pick it up again." [our translation] | House of Holconius (CIL) | |
| 2119 | *Vici Nuceriae in alea (denarios) DCCCLV s(emis), fide bona* – "I won 855½ denarii gambling at Nuceria – fair and square." [our translation] | Stabian Baths (CIL) | Plate XIV 8 (seen) |
| 2124 | NERONI CAESARI AVGVSTO (written NIIRONI CAIISRI AGVSTO) – "To Nero Caesar Augustus" | Stabian Baths, south wall of passage f, white plaster (CIL) | Plate XIV 6 (seen) |
| 1293 | *Campani, victoria una cum Nucerinis peristis* – "Campanians, you perished in the victory along with the Nucerians." [our translation; the sense is disputed] | Outer wall of the House of the Dioscuri (CIL) | Plate XXI 25. CIL links it to Tacitus, *Annals* XIV.17. |
| 1329 | *Nucerinis infelicia* – "Bad luck to the Nucerians!" [our translation] | | Plate XXVII 12 |
| 2183 | *Puteolanis feliciter, omnibus Nucherinis felicia, et uncu(m) Pompeianis Petecusanis* – roughly "Good luck to the people of Puteoli, all good things to the Nucerians, and the hook for the Pompeians and Pithecusans" [our translation; the hook dragged executed criminals] | In the brothel (CIL 2173–2296 are "in lupanari") | |

**The riot of AD 59.** This is the background to 1293, 1329 and 2183.
- **What happened** (Mau 1902) [primary]:
  - At a gladiator show given by the expelled senator Livineius Regulus, people from Pompeii and Nuceria traded insults, then stones, then weapons.
  - The Nucerians had "many killed and wounded".
  - The Senate exiled Regulus, banned games at Pompeii "for the space of ten years" and dissolved illegal clubs.
- **The painting:** a wall painting of the fight was found in 1869 and is in the Naples Museum (Mau Fig. 101). HERITAGE CODE: check (MANN) if a photograph of it is used.

### 1.5 Myth check
- **The fake quotations most often circulated online:** my search found no specific, debunked fake graffito. Related items:
  - Snopes (2022) debunked a viral claim about "cat mosaics" from a new Pompeii villa [press via search], https://www.snopes.com/fact-check/mosaics-cats-discovered-pompeii/.
  - Macquarie University researchers have tested whether some Latin graffiti are ancient fakes ("False positive", via search), https://researchers.mq.edu.au/en/publications/false-positive-testing-the-authenticity-of-latin-graffiti-in-anci/.
  - **Rule for the paper:** print only lines that have a CIL number, from the table above.
- **"Fools' names, like their faces, / Are always seen in public places":** NOT Pompeian. Kelsey quotes it as a modern English skit, for comparison.
- **"Truly 'tis wonderful, Wall...":** Kelsey's free verse, not a literal translation. Use our literal one.
- **"Samius to Cornelius" is a love quarrel:** nothing in the text says so.
- **"Pompeii's graffiti are mostly obscene":** Mau's sample is mostly names, greetings, election jokes, rents and lost property. There are obscene ones (in the brothel, for example), but "mostly" is unproven.
- **The eruption date:** any graffito article that says "24 August" should be hedged (see 2.6).
- **The couplet:** whole on two walls, not three (see 1.1c).

### 1.6 Quotations and copyright
- **Public domain:** CIL IV (1871), Mau/Kelsey (1899 and 1902), Bücheler (1895). Quote freely.
- **Our own translations** are marked [our translation], with the Latin beside them.
- **Modern work** (Benefiel, DiBiasie, the Ancient Graffiti Project): in copyright. Use figures only, credited.

### 1.7 Five tests
1. **Two sentences:** yes (below).
2. **Physical reaction:** yes. You laugh at the rent ads, the "sneak thieves" election poster and "go hang yourself". There is a lump in the throat at "I'm sorry to hear that you are dead; and so, good-bye".
3. **Enough beyond page one:** yes. Elections, rent, the AD 59 riot, love, gambling, and the Basilica panels cut out in 1841.
4. **A real document to print:** yes. The 1871 CIL plates are facsimile drawings of the actual scratches (public domain).
5. **Evergreen:** yes, provided the count carries its year ("by 1899").

**Two-sentence retelling:** The people of Pompeii scribbled on everything – election slogans, flats to let, a reward for a stolen copper pot, love notes and insults like "Samius to Cornelius: go hang yourself". One wit even scratched "I'm amazed, wall, that you haven't collapsed under so much scribbling", and the same lines turn up in the Basilica, the theatre and the amphitheatre.

### 1.8 Pictures, Story 1 (ranked; all seen by me unless stated)

**1. CIL IV, Plate XI: facsimiles of scratched writings, including the "Admiror, paries" couplet (nos. 4, 10, 11). FIRST CHOICE for the front graphic.**
- **Item:** https://archive.org/details/inscriptionespari00zang (leaf 0331).
- **Largest file:** https://ia800809.us.archive.org/BookReader/BookReaderImages.php?zip=/28/items/inscriptionespari00zang/inscriptionespari00zang_jp2.zip&file=inscriptionespari00zang_jp2/inscriptionespari00zang_0331.jp2&id=inscriptionespari00zang&scale=1
  - 3165 × 4502 px. The plate is printed sideways, so rotate it by −90°.
  - Local copy: /tmp/claude-0/s/504754327388/scratchpad/issue005/v7/cil4_tab11_leaf0331_full.jpg
- **Creator and date:** drawn by K. Zangemeister ("C. Z. fecit"), printed by C. Hellfarth of Gotha; Berlin, 1871.
- **What I saw:**
  - About eleven numbered facsimiles in black line on a cream page, each with its scale (1/1, 1/2, 3/4, 1/10, 1/12).
  - No. 11: ADMIROR TE PARIES NON CECIDISSE / QVI TOT SCRIPTORVM TAEDIA SVSTINEAS, in large capitals.
  - No. 10: the same couplet in cursive, its first line crossed through with a long line.
  - No. 4: ADMIROR PARIES, loosely scratched.
  - A strip with nos. 10–11 is roughly 3,900 × 450 px, enough for a full-width band.
- **Licence:** public domain. Basis: published 1871; the author died in 1902.
- **Heritage Code:** not flagged under the brief's rule, because this is a 19th-century drawing in a German book, not a photograph. The originals are in MANN (1904) and at the site (2461, 2487).

**2. CIL IV, Plate XIV** (seen by me).
- **Largest file:** the same URL with leaf 0337; 3165 × 4502 px, sideways.
- **Local copy:** /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-A/cil4_leaf0337_full.jpg. Rotated preview: prev_leaf0337_rot.jpg; crop: crop_tab14_item8_nuceria.jpg.
- **What I saw:** "XIV" at top right, "C. Z. fecit" bottom left, "C. Hellfarth impr. Gothae" bottom right. The facsimiles include:
  - no. 2: MINIMVM MALVM ... (1870);
  - no. 4: ALLIGET HIC AVRAS... (1649);
  - no. 6: NERONI CAESARI AVGVSTO (2124);
  - no. 8: VICI NVCERIAE IN ALEA ... FIDE BONA (2119);
  - no. 3: names with HIC FVIT.
- **Licence:** public domain (as no. 1). Good for page-1 spot crops of the gambling boast.

**3. CIL IV, Plate XII** (seen by me).
- **Largest file:** leaf 0333; 3165 × 4502 px.
- **Local copy:** /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-A/cil4_leaf0333_full.jpg; crop: crop_tab12_items1_2.jpg.
- **What I saw:**
  - Nos. 1–2: VICTORIAE written repeatedly, a small sketch of a bird or figure, then ZOSIMVS VICTORIAE SALVTEM / ROGO TE VT MIHI SVCVRAS IITATI... in big uneven capitals (CIL 1684).
  - Also no. 3: RVSTIVM VERVM DVVMVIRVM ROGAMVS AVG...
- **Licence:** public domain.

**4. CIL IV, Plate XXII, no. 4: "Pyrrhus to Chius".**
- **Largest file:** leaf 0355; 3165 × 4502 px.
- **Local copy:** /tmp/claude-0/s/504754327388/scratchpad/issue005/v7/cil4_tab22_leaf0355_full.jpg. I viewed V7's crop crop_tab22_item4_pyrrhus.jpg.
- **What I saw:** three cursive lines, PYRRHVS CHIO CONLEGAE SAL / MOLESTE FERO QVOD AVDIVI / TE MORTVOM ITAQ VAL, at half scale.
- **Licence:** public domain.

**5. Firmin-Eugène Le Dien (with Gustave Le Gray), "Pompeii, Pompey's Lane, Tomb Monument of Mamia", ca. 1853.** Salted paper print from a waxed paper negative. Met 2013.954.
- **Item:** https://www.metmuseum.org/art/collection/search/629811
- **Largest file:** https://images.metmuseum.org/CRDImages/ph/original/DP319714.jpg, 3475 × 2552 px. That is 294 mm wide at 300 dpi.
- **What I saw:**
  - A paved Roman street of big polygonal stones running straight away from the camera to an arched brick gateway, with ruined walls on both sides.
  - At right, the tomb bench with carved letters MAMI[A].
  - At lower left, a marble slab with a carved scroll pattern.
  - A thin wind-blown tree at top right.
  - A small painted "5" on a stone at lower right.
  - The blind stamp "LE DIEN ET GUSTAVE LE GRAY" in the street.
  - Pencil captions on the mount: "Pompei" and "Voie de Pompeïa – Monument de Mammia".
  - No writing is visible on the walls (I zoomed in).
  - The gate is probably the Herculaneum Gate on the Street of Tombs [from memory; compare Mau Fig. 113].
- **Licence:** CC0 (Met Open Access, isPublicDomain true). Basis: the photographer died in 1865.
- **HERITAGE CODE: check.** The subject is the site held by the Parco Archeologico di Pompei (Italian state). The risk is low, because this is an early photograph held outside Italy, which is the brief's preferred class. Under the brief it is still not first choice.
- **Quality:** the best-looking photograph found for the front.

**6. Alfred-Nicolas Normand, "Temple of Jupiter, Pompeii", 1851.** Salted paper print from a paper negative. Met 2018.201.
- **Item:** https://www.metmuseum.org/art/collection/search/785777
- **Largest file:** https://images.metmuseum.org/CRDImages/ph/original/DP-19675-001.jpg, 4000 × 2789 px.
- **What I saw:**
  - The temple podium with broken column shafts along its top and a brick arch at the left.
  - The cone of Vesuvius on the horizon at upper left (I zoomed in).
  - An empty forum floor in front.
  - Faded, low-contrast tones with a strong blue-green cast that needs correcting.
- **Licence:** CC0. Basis: the photographer died in 1900.
- **HERITAGE CODE: check** (Parco Archeologico di Pompei).
- **Use:** "the city and the mountain" in one frame.

**7. Mau Fig. 17, "Scene in the Forum. Citizens reading a public notice. Wall painting."**
- **File:** https://www.gutenberg.org/files/42715/42715-h/images/fig017.jpg, only 346 × 441 px.
- **What I saw:** a drawing of four men reading a long board fixed to the pedestals of three equestrian statues.
- **Licence:** public domain (1902).
- **Size:** too small for print. Better redrawn by us.
- **HERITAGE CODE: check:** the original painting is in MANN [from memory: from the estate of Julia Felix].

- **Not found:** no public-domain or CC0 *photograph* of an actual Pompeian graffito.
  - The Met has none (my searches returned no graffiti photographs).
  - The CIL drawings are the best substitute.
- **Drawable:** a spread of six "posts" redrawn from the CIL plates in their own letter shapes, each with our translation and its place on a small plan of the town.

---

## STORY 2: Pliny's letters (page 2)

### 2.1 Texts and their status
- **Letters VI.16 and VI.20, to Tacitus.**
  - Latin and English from the Loeb of 1915 (Melmoth rev. Hutchinson) [primary], https://archive.org/details/letterswithengli01plinuoft.
  - Public domain: an English translation published before 1931.
- **Second English version:** Melmoth rev. Bosanquet, Harvard Classics, 1909 (Gutenberg #2811). Public domain. It has one bad error; see 2.7.
- **The letters were written** about 25 years after the eruption, at Tacitus's request [from memory: about AD 106–107]. VI.16 itself opens with Tacitus asking for an account of the uncle's death [primary].

### 2.2 Pliny the Elder: his post and his book
- **His post:** "Erat Miseni classemque imperio praesens regebat." – "He was at that time with the fleet under his command at Misenum." (Loeb) [primary]
- **Suetonius, *Life of Pliny the Elder*** (Rolfe, Loeb 1914) [primary], https://archive.org/details/suetonius02suetuoft:
  - "He was commanding the fleet at Misenum, and setting out in a Liburnian galley during the eruption of Vesuvius to investigate the causes of the phenomenon from nearer at hand, he was unable to return because of head winds. He was suffocated by the shower of dust and ashes, although some think that he was killed by a slave, whom he begged to hasten his end when he was overcome by the intense heat."
  - Latin: "cum enim Misenensi classi praeesset et flagrante Vesubio ad explorandas propius causas liburnica pertendisset, nec adversantibus ventis remeare posset, vi pulveris ac favillae oppressus est, vel ut quidam existimant a servo suo occisus, quem aestu deficiens ut necem sibi maturaret oraverat."
  - The same life says he wrote 20 books on Rome's German wars and 37 books of *Natural History*.
- **His work habits** (Pliny, Letter III.5, Loeb) [primary]:
  - the 37 books of *Natural History*;
  - he studied from midnight or one in the morning;
  - he was read to in the bath;
  - he left 160 notebooks of extracts.
- **His age:** Latin "decessisse anno sexto et quinquagensimo" = he died in his 56th year, so he was 55. Loeb English: "he died in his fifty-sixth year" [primary].
- ***Natural History*, Bostock & Riley 1855** [primary], https://archive.org/details/naturalhistoryof1855plin:
  - Book III, ch. 9 (p. 197): "Herculaneum, Pompeii, from which Mount Vesuvius may be seen at no great distance, and which is watered by the river Sarnus".
  - Book II, ch. 52: "M. Herennius, a magistrate of the borough of Pompeii, was struck by lightning when the sky was without clouds."
  - One of Bostock's footnotes here gives doubtful dates; do not use it.

### 2.3 Hour by hour: the uncle (VI.16)
Roman hours are counted from sunrise, so "the seventh hour" is about 1 p.m. (Loeb).

**Day 1, about 1 p.m.**
- His sister (Pliny's mother) points out "a cloud of very unusual size and appearance". He had sunbathed, had a cold bath and lunched, and was studying.
- He calls for his shoes and climbs to a high point to watch.

**Then**
- He orders a light vessel (*Liburnica*), and his nephew stays behind to study.
- As he leaves the house, a note arrives from Rectina, whose villa lay at the foot of the mountain with no escape except by sea.
- He changes plan: "He ordered large galleys to be launched" (*deducit quadriremes*) and steers "direct ... to the point of danger", dictating notes as he goes.

**Approaching the coast**
- Hot, thick ash falls on the ships, then pumice and blackened stones.
- A sudden shoal forms, and debris from the mountain blocks the shore.
- The helmsman urges turning back. Pliny: "Fortune befriends the brave; carry me to Pomponianus."

**At Stabiae**
- Pomponianus has loaded his boats but cannot sail against the wind. The same wind carries Pliny in.
- Pliny bathes and "sate down to supper with great cheerfulness, or at least (what is equally heroic) with all the appearance of it" (Loeb). Then he sleeps, snoring.
- Flames show on Vesuvius in the dark.
- The courtyard fills with ash and pumice until his door is nearly blocked.

**Day 2**
- The house shakes, so they go outdoors with pillows tied on their heads.
- "It was now day everywhere else, but there a deeper darkness prevailed than in the most obscure night".
- On the shore the sea is still too rough to sail. He lies on a sail and drinks cold water.
- Flames and a smell of sulphur scatter the rest. He stands up with the help of two slaves and falls dead.

**"The third day from that he last beheld"**
- His body is found "entire and uninjured ... its posture was that of a sleeping, rather than a dead man."

### 2.4 Misenum: the nephew (VI.20)

**The night (the earthquake)**
- The tremors grow so violent "that one might think that the world was not being merely shaken, but turned topsy-turvy".
- Mother and son sit in the forecourt. "I was not quite eighteen – but I called for a volume of Livy, and began to read".
- A Spanish friend of the uncle scolds them.

**Six in the morning (*hora diei prima*)**
- Buildings totter, and they leave the town with a crowd.
- "The coaches which we had ordered out, though upon the most level ground, were sliding to and fro"; "we beheld the sea sucked back", leaving "many sea animals captive on the dry sand" (Loeb).
- "a black and dreadful cloud" opens on "long fantastic flames, resembling flashes of lightning but much larger" (Loeb), then comes down over the sea. It "had already begirt the hidden Capreae, and blotted from sight the promontory of Misenum".

**The mother**
- She begs him to run without her: *posse enim iuvenem, se et annis et corpore gravem bene morituram, si mihi causa mortis non fuisset*. That is, he was young and could escape; she was old and heavy and would die content if she had not caused his death [our translation].
- He refuses, takes her hand and makes her walk faster.

**Darkness**
- "not like that of a moonless or cloudy night, but of a room when it is shut up, and the lamp put out."
- Shrieks of women, crying children, shouting men.
- "the greater part imagining that there were no gods left anywhere, and that the last and eternal night was come upon the world."

**Then**
- "we were obliged every now and then to rise and shake them [the ashes] off, otherwise we should have been buried and even crushed under their weight."
- At last "the sun appeared, though lurid as when an eclipse is in progress"; everything was "cover'd over with a drift of ashes, as with snow" (*tamquam nive*) (all Loeb).
- They return to Misenum and spend a night of fear. They would not leave until there was news of the uncle.

### 2.5 Key lines: public-domain Latin and English (Loeb 1915, unless marked)
- "Nonum Kal. Septembres hora fere septima mater mea indicat ei apparere nubem inusitata et magnitudine et specie." – "On the 24th of August, about one in the afternoon, my mother desired him to observe a cloud of very unusual size and appearance."
- "non alia magis arbor quam pinus expresserit. Nam longissimo velut trunco elata in altum quibusdam ramis diffundebatur" – "I cannot give you a more exact description of its figure, than by resembling it to that of a pine-tree, for it shot up a great height in the form of a trunk, which extended itself at the top into several branches".
- "Fortes," inquit, "Fortuna iuvat. Pomponianum pete." – "Fortune befriends the brave; carry me to Pomponianus." (Harvard Classics: "'Fortune,' said he, 'favours the brave; steer to where Pomponianus is.'")
- "Cervicalia capitibus imposita linteis constringunt; id munimentum adversus incidentia fuit." – "They tied pillows upon their heads with napkins; and this was their whole defence against the showers that fell round them."
- "Iam dies alibi, illic nox omnibus noctibus nigrior densiorque" – "It was now day everywhere else, but there a deeper darkness prevailed than in the most obscure night".
- "Innitens servulis duobus assurrexit et statim concidit" – "He raised himself up with the assistance of two of his slaves, but instantly fell".
- "agebam enim duodevicesimum annum" – "I was not quite eighteen".
- "nox, non quasi illunis aut nubila, sed qualis in locis clausis lumine exstincto" – "darkness ... not like that of a moonless or cloudy night, but of a room when it is shut up, and the lamp put out."
- "altoque cinere tamquam nive obducta" – "cover'd over with a drift of ashes, as with snow" (Loeb).

### 2.6 The date: 24 August, or autumn?
- **The text:** the Loeb's Latin, from its chosen manuscripts, reads *Nonum Kal. Septembres*, nine days before the Kalends of September, which is 24 August [primary].
  - Other manuscripts and early editions give other dates, including readings that point to late October or 1 November (Getty article via search, https://www.getty.edu/news/when-did-vesuvius-erupt-august-october-24/).
  - The editors chose "Septembres"; it is not the only reading.
- **The 2018 charcoal note** [press via search]:
  - It was found in a house in Regio V that was being redecorated, and was announced on 16 October 2018 (ANSA, https://www.ansa.it/english/news/lifestyle/arts/2018/10/16/find-suggests-pompeii-eruption-in-oct_9d778882-2364-4a15-b6e6-6e8ca49b9571.html).
  - It reads "XVI K Nov", that is, 17 October. **No year is written.**
  - The park's officials argued that charcoal would not have survived long, so the note was from 79. Critics such as Pedar Foss say it could be from an earlier year (Getty via search).
- **Other evidence for autumn** [via search; not checked at source]:
  - autumn fruit, including pomegranates, walnuts and chestnuts;
  - wine jars already sealed;
  - braziers in use;
  - the spread of the ash, which suits autumn winds (Rolandi et al. 2007);
  - a coin of Titus naming his 15th acclamation as *imperator*. Some date that title to after early September 79, but others dispute the coin's date.
- **Evidence for summer** [via search]: the manuscript tradition, and some summer foodstuffs (*garum*).
- **The debate is not settled:** a 2025 conference reportedly did not settle it [via search; unverified].
- **What the paper can safely print:** "AD 79 – traditionally 24 August, the date in most texts of Pliny's letter, though many scholars now argue for the autumn, perhaps 24 October." Do not print either date as fact.

### 2.7 Myth check
- **"Pliny the Elder was 65" / "in his sixty-sixth year":** WRONG.
  - The Harvard Classics/Gutenberg #2811 English of III.5 says "sixty-sixth".
  - The Latin says "anno sexto et quinquagensimo", his 56th year, and the Loeb gets it right.
  - He was 55. Do not copy the Gutenberg text here.
- **"Pliny the Younger was 18":** Latin *duodevicesimum annum agebam* = "I was in my eighteenth year", so he was 17. The Loeb has "not quite eighteen"; the Harvard Classics' "but eighteen years of age" is loose. Print "17".
- **"Rectina, wife of Bassus":** "Bassi" is an editor's conjecture (Gesner). The manuscripts read "Tasci" (Loeb textual note: "Bassi Gesner ... Tasci K, Müller e codd."). Print "a woman called Rectina".
- **"He sailed out of scientific curiosity only":** he first ordered a light boat to look, then switched to warships to rescue people after Rectina's note.
- **"He died of the fumes":** that is the nephew's conjecture ("as I conjecture"). Suetonius adds a rumour that a slave killed him at his request. A modern theory blames his heart or asthma [from memory]. Print "he collapsed and died on the beach".
- **"Pompeii is in the letters":** Pliny never names Pompeii in VI.16 or VI.20 (I searched the Loeb volume). The places he names include Misenum, Stabiae, Capreae (Capri) and Vesuvius.
- **"Plinian eruption":** a modern volcanologists' term named after the letters, not Pliny's own word [from memory].

### 2.8 Five tests
1. **Two sentences:** yes.
2. **Physical reaction:** yes. The snoring admiral, pillows tied on heads, "a room ... and the lamp put out", the mother begging her son to leave her.
3. **Enough beyond page one:** yes. Two letters, two viewpoints, an hour-by-hour timeline, the date dispute, Suetonius's slave rumour.
4. **A real document to print:** yes. The Latin and English of 1915 are public domain.
5. **Evergreen:** yes, if the date is hedged.

**Two-sentence retelling:** At about one in the afternoon a 17-year-old at Misenum watched a cloud "like a pine tree" rise across the bay, while his uncle – admiral of the Roman fleet – launched warships to rescue people at the foot of Vesuvius and died on the beach at Stabiae the next day. The nephew survived a day of darkness "like a room with the lamp put out", and years later wrote it all down for the historian Tacitus: the only eyewitness account we have.

### 2.9 Pictures, Story 2 (ranked; all seen by me)

**1. NASA, ISS Expedition 67, photograph iss067e010622, 12 April 2022: the whole Bay of Naples from orbit. FIRST CHOICE.**
- **Item:** https://images.nasa.gov/details/iss067e010622
- **Largest file:** https://images-assets.nasa.gov/image/iss067e010622/iss067e010622~orig.jpg, 5568 × 3712 px.
- **Local copy:** /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-A/nasa_iss067e010622_orig.jpg; crops: crop_iss067_misenum.jpg, crop_iss067_vesuvius.jpg.
- **What I saw:**
  - The bay with south roughly at the top.
  - The Sorrento peninsula on the left, Capri at the top, Ischia and Procida at top right.
  - The Capo Miseno headland with Lago Miseno behind it (zoomed).
  - The crater of Vesuvius in the centre, ringed by towns.
  - The ports of Naples and Castellammare.
- **Licence:** public domain. Basis: a NASA image (US government work, not copyrighted).
- **Use:** rotate it so north is up and label Misenum, Stabiae, Herculaneum, Pompeii and Vesuvius. This is the base for Pliny's route.

**2. Louis Boily, "Eruption of Vesuvius, August 8, 1779", 1779.** Etching. Met 2013.1000.
- **Item:** https://www.metmuseum.org/art/collection/search/631849
- **Largest file:** https://images.metmuseum.org/CRDImages/dp/original/DP856658.jpg, 2436 × 3595 px. That is 206 × 304 mm at 300 dpi.
- **Local copy:** /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-A/met_631849_DP856658.jpg
- **What I saw** (upright):
  - A vast fountain of glowing fire and stones rising from the cone, with lightning forking through a dark ash cloud above.
  - A town skyline with a domed church and towers along the shore below the mountain.
  - Reflections on calm water.
  - In the foreground, on a grassy bank, three men: one seated, two pointing up at the eruption (zoomed).
- **Licence:** CC0 (Met Open Access, isPublicDomain true). Basis: made in 1779.
- **Captioning:** it shows the 1779 eruption, NOT AD 79, and the caption must say so. Good for the "pine tree" description and as a front alternative if the front leads on the volcano.

**3. Giacomo Caneva, "[Vesuvius from Mergellina]", ca. 1855.** Salted paper print. Met 2005.100.570.
- **Item:** https://www.metmuseum.org/art/collection/search/286574
- **Largest file:** https://images.metmuseum.org/CRDImages/ph/original/DP138038.jpg, 3863 × 1835 px.
- **What I saw:**
  - The twin profile of Monte Somma and the cone of Vesuvius across the bay.
  - Naples houses on the left.
  - A low fort on the water (perhaps Castel dell'Ovo; not confirmed).
- **Licence:** CC0. Basis: the photographer died in 1865.
- **Heritage Code:** none needed in my reading, as this is a distant landscape.
- **Use:** a wide panoramic strip, the view Pliny's household would have seen, from the other side of the bay.

**4. Mau Fig. 1, "Map of Ancient Campania" (1902).**
- **File:** https://www.gutenberg.org/files/42715/42715-h/images/fig001.jpg, 550 × 472 px.
- **What I saw:** a line map of the bay with Misenum (Miseno), Baiae, Puteoli, Neapolis, Herculaneum, VESUVIUS M., Pompeii, Stabiae (Castellammare), Surrentum, Capreae, Aenaria (Ischia), the Sarnus and the Via Appia.
- **Licence:** public domain.
- **Use:** too small to print, but a good base for our own map.

**5. NASA, ISS Expedition 61, photograph iss061e006435, 15 October 2019.**
- **Largest file:** https://images-assets.nasa.gov/image/iss061e006435/iss061e006435~orig.jpg, 5568 × 3712 px.
- **What I saw:** Vesuvius between the sprawl of Naples and the Pompeii plain.
- **Licence:** public domain (NASA).

**6. Not seen:** Met 341193, John Robert Cozens, "View of Vesuvius", graphite, 18 August [1782]. The API says isPublicDomain true. File: https://images.metmuseum.org/CRDImages/dp/original/DP805646.jpg (not downloaded).

---

## STORY 3: The casts

### 3.1 Fiorelli's method (1863), in public-domain sources
- **Mau 1902** [primary]: casts "have been made from time to time since 1863" (with Fig. 7, "Cast of a man"). Fiorelli directed the excavations from 20 December 1860 to 1875.
- **Dyer 1867, pp. 476–477** [primary], https://archive.org/details/cu31924014221190:
  - The ash hardened around bodies "as in a plaster mould"; when the bodies decayed, "their forms were as accurately preserved and rendered as in the mould prepared for the casting of a bronze statue".
  - "In a happy moment the idea occurred to Signor Fiorelli of filling up these cavities with liquid plaster, and thus obtaining a cast of the objects which had been inclosed in them. The experiment was first made in a small street leading from the Via del Balcone Pensile towards the Forum."
  - The bodies lay on the pumice "at a height of about fifteen feet" above the ancient street.
- **The *Quarterly Review*, no. 230 (1864), p. 382, quoted by Dyer** [primary; the author is anonymous in Dyer; from memory it may be A. H. Layard, unverified]:
  - "Among the first casts thus obtained were those of four human beings ... We have death itself moulded and cast – the very last struggle and final agony brought before us."
  - It goes on to describe:
    - two women, "probably mother and daughter", the girl of fifteen with "her embroidered sandals";
    - a third woman with two silver cups, jewels, a dozen silver coins and her keys;
    - a man "of almost colossal size" who lay down "to meet death like a brave man".
  - It adds: "These victims of the eruption were not found together, and they do not appear to have belonged to the same family or household."
- **The month:** February 1863 [from memory; check].
- **How it works**, for a diagram:
  1. Ash hardens around a body.
  2. The body decays, leaving a hollow with the bones at the bottom.
  3. A hole is made and liquid plaster poured in.
  4. When it sets, the ash is dug away, revealing the cast with the bones inside it.

### 3.2 How many died: always give the year and source
- **Mau 1902** [primary]: "it has been estimated that in Pompeii itself, about two thousand persons perished", in a city of "twenty thousand or more". Twenty skeletons were found in the cellar of the Villa of Diomedes: eighteen adults and two children.
- **Modern figures** [via search]:
  - about 1,200 bodies recovered (Smithsonian);
  - about 2,000 (*Archaeology* magazine, 2003).
- **Luongo et al. 2003** (*Journal of Volcanology and Geothermal Research* 126: 169–200, DOI 10.1016/S0377-0273(03)00147-1) [scholarly via search]: 38% of the victims found died in the first, pumice-fall phase. Their total was not seen.
- **Number of casts:** "about 100" or "104" [via search; unverified]. The 2024 DNA study worked on casts under restoration: 86 casts, 14 sampled [via search].
- **Safe line:** "More than 1,000 victims have been found in Pompeii; in 1902 the total dead were estimated at about 2,000." Do not print a single modern total.

### 3.3 The DNA study (2024)
- **The paper:** E. Pilli, S. Vai, D. Caramelli, D. Reich et al., *Current Biology*, November 2024 [scholarly via search].
  - Press releases: Max Planck Society, https://www.mpg.de/23699890/dna-evidence-rewrites-pompeii-eruption-story ; *Archaeology* magazine, https://archaeology.org/news/2024/11/08/dna-from-pompeiis-dead-analyzed ; University of Florence, https://www.unifi.it/en/node/8399.
- **The findings** [via search]:
  - In the House of the Golden Bracelet, the adult long called a "mother" holding a child was an adult male, unrelated to the child.
  - The four people taken to be a "family" had no genetic ties to one another.
  - [from memory, not in what I saw: the victims' ancestry was largely eastern Mediterranean. Check before printing.]
- **Status:** the paper itself was not read (the host is not on the allowlist). Check it before printing details.

### 3.4 Myth check
- **"The casts are plaster statues":** no. They are plaster poured into the hollow left by the body, and the bones are inside (the DNA came from these bones; via search).
- **"Mother and child" / "a family":** both are 19th-century or modern stories. Two are disproved by DNA (2024). The *Quarterly Review* already doubted in 1864 that the four first casts were one household.
- **"People were caught by lava":** no lava reached Pompeii. Victims died in pumice fall, then in pyroclastic surges (hot gas and ash). The 1860s writers thought it was "thick black mud" (Dyer).
- **"Twenty thousand died":** that was Mau's estimate of the *population*, not of the dead.

### 3.5 Quotations
- Dyer (1867) and the *Quarterly Review* (1864) are public domain; quote freely (exact text above).
- The modern DNA paper: paraphrase it, credited.

### 3.6 Five tests
1. **Two sentences:** yes.
2. **Physical reaction:** yes. A girl of fifteen in embroidered sandals; "death itself moulded and cast".
3. **Enough beyond page one:** moderate. The method, the first four casts, the DNA twist.
4. **A real document to print:** yes. The 1864/1867 text, and Sommer's photograph of about 1875 (flagged).
5. **Evergreen:** yes, but the DNA findings should carry "2024".

**Two-sentence retelling:** When the ash that buried Pompeii hardened around the dead, their bodies rotted away and left hollow moulds of their last moments, and in 1863 Giuseppe Fiorelli poured plaster into the holes. In 2024 DNA from the bones inside showed that some of the most famous "families" were not related at all.

### 3.7 Pictures, Story 3

**1. A diagram drawn by us of Fiorelli's method. FIRST CHOICE** (no picture risk). The four steps are in 3.1.

**2. Giorgio Sommer, "[Plaster Casts of Bodies, Pompeii]", ca. 1875.** Albumen print. Met 2012.111.
- **Item:** https://www.metmuseum.org/art/collection/search/299472
- **Largest file:** https://images.metmuseum.org/CRDImages/ph/original/DP262064.jpg, 3881 × 2833 px.
- **What I saw:**
  - Two whole-body casts laid side by side on dark cloth over a paved floor.
  - The upper figure lies on its back, one arm raised and knees bent.
  - The lower figure lies on its side, face down into its arm, with the cloth texture of the garment visible.
  - A printed caption strip at the bottom: "... Impronte umane (Pompei)".
- **Licence:** CC0 (Met). Basis: the photographer died in 1914.
- **HERITAGE CODE: check.** The objects belong to the Parco Archeologico di Pompei (Italian state). This is an early photograph held outside Italy.
- Also check whether a picture of human remains suits the page.

**3. Mau Fig. 7, "Cast of a man".**
- **File:** https://www.gutenberg.org/files/42715/42715-h/images/fig007.jpg, 450 × 304 px.
- **Licence:** public domain (1902).
- **Size and flag:** one column at most. HERITAGE CODE: check (Parco Archeologico di Pompei).

---

## STORY 4: The Herculaneum scrolls

### 4.1 The Villa of the Papyri [all via search unless marked]
- **The dig:**
  - The villa was dug by tunnels in the 1750s for the Bourbon kings, with the engineer Karl Weber working under Alcubierre (Weber's Swiss origin is from memory).
  - A mosaic was found in 1750.
  - Papyri were first met in autumn 1752, about 21 rolls in two wooden cases (Oxford Herculaneum project and Getty pages).
  - [from memory] The Getty Villa in Malibu is modelled on the villa's plan.
- **How many rolls:**
  - "1,814" rolls and fragments in the official count (via search);
  - "about 1,800 fragments, perhaps 800 volumes" (Oxford, via search);
  - "about 1,100 scrolls" (Getty, via search).
  - **Safe line:** "about 1,800 charred rolls and pieces of rolls – the only library to survive whole from the ancient world" [the last clause is a common claim; check].
- **Where they are now:** most are in the Biblioteca Nazionale di Napoli (an Italian state library). A few are in Paris (Institut de France) and Oxford [scrollprize pages, primary, for PHerc. Paris. 4 and the Naples scans].
- **Depth:** buried under "20 meters" of volcanic material (scrollprize.org) [primary]. National Geographic gives 20 m over the town's beach [press via search].

### 4.2 Unrolling them in the 18th century
- **Piaggio's machine** [via search]: Antonio Piaggio's machine began unrolling the first scroll in 1756, and the work took four years.
  - Piaggio also sketched the 1779 eruption for Hamilton's *Supplement* to *Campi Phlegraei* (via search).
  - No public-domain drawing of the machine was located.
- **The engraved facsimiles:** the Naples academy published engraved copies of the unrolled texts in *Herculanensium voluminum quae supersunt* (Naples, 1793–1855; 10 volumes in 8). Source: the Wellcome catalogue record [institutional].

### 4.3 The Vesuvius Challenge, from its own pages (scrollprize.org, read directly) [primary]
- **Launch:** March 2023, by Nat Friedman and Daniel Gross, building on Brent Seales's EduceLab at the University of Kentucky. Seales's team had scanned scrolls in a particle accelerator from 2019 (https://scrollprize.org/firstletters).
- **First word, announced 12 October 2023** (https://scrollprize.org/firstletters):
  - Luke Farritor, a "21yo computer science student" and SpaceX intern, found the word in August and won the $40,000 First Letters Prize.
  - Youssef Nader, an Egyptian graduate student in Berlin, came second ($10,000).
  - Casey Handmer won the First Ink Prize ($10,000).
  - The word: ΠΟΡΦΥΡΑϹ, *porphyras*, "purple".
  - Papyrologists identified 13 letters.
- **Grand Prize, announced 5 February 2024** (https://scrollprize.org/grandprize):
  - $700,000 to Youssef Nader, Luke Farritor and Julian Schilliger, for work submitted by midnight on 1 January 2024. The winners page dates the round "December 31, 2023", $850,000 in total.
  - The target was 4 passages of 140 characters each at 85% legibility. They delivered 15 columns, more than 2,000 characters, about 5% of the scroll.
  - The scroll: PHerc. Paris. 4, from the Institut de France, scanned at the Diamond Light Source.
  - The subject is pleasure (Epicurean): music, food, and a man called Xenophantus.
  - Richard Janko on the author: probably Philodemus ("It seems very likely").
  - Three runners-up won $50,000 each.
- **Later results:**
  - first automated segmentation (December 2024);
  - the $60,000 First Title Prize (May 2025) to Marcel Roth and Micha Nowak [from memory: the title was Philodemus, *On Vices*, on PHerc. 172 in Oxford; check].
- **25 June 2026** (https://scrollprize.org/firstscroll):
  - PHerc. 1667 ("Scroll 4") was read **in full without opening**: about 1.4 m of papyrus, about 22 columns (their lower parts).
  - It is Stoic ethics naming Aristocreon (Chrysippus's nephew).
  - It was scanned at the ESRF's BM18 beamline with the Biblioteca Nazionale di Napoli.
  - The same page reports two more results:
    - PHerc. 139 was identified as Philodemus, *On Gods*, Book 8;
    - ink in PHerc. Paris. 4 was made visible in 3D.
- **Later in 2026:** First Letters prizes for PHerc. 343 and 306B (October), 211, 846A and 846B (November), and 358 (December).
- **Totals:** "$2,287,250" awarded so far; a new $1 million Grand Prize for 2027 is announced on the site.

### 4.4 Licence: NOT usable for pictures
- **The site footer:** "Content licensed CC BY-NC 4.0 unless otherwise specified".
- **The data page:** CC BY-NC 4.0. EduceLab-Scrolls data is copyright EduceLab / University of Kentucky.
- **So:** NC is not allowed, and no scans, renders or ink images from the Challenge can be used. Facts may be used, credited.

### 4.5 Myth check
- **"AI read the scrolls":** machine-learning ink detection *found* the ink. Human papyrologists read and checked the text.
- **"The whole library has been read":** no. By the end of 2026 one scroll had been read in full, one about 5%, and a handful had first letters or titles.
- **"The first word was found by one student":** Farritor saw it first, but the prize was shared, and the Grand Prize was a team of three.
- **"1,800 books":** pieces are not books; see 4.1.

### 4.6 Five tests
1. **Two sentences:** yes.
2. **Physical reaction:** yes. A 21-year-old seeing "purple" inside a charcoal lump.
3. **Enough beyond page one:** yes.
4. **A real document to print:** yes. The 1809 engraving (public domain), though not the modern scans.
5. **Evergreen:** partly. It is a moving story, so date every result.

**Two-sentence retelling:** The eruption also turned a whole library at a villa in Herculaneum to charcoal: hundreds of scrolls too fragile to open, dug up in the 1750s. In 2023 a 21-year-old student used AI on X-ray scans to find the first word inside an unopened scroll – "purple" – and by 2026 a whole scroll had been read without unrolling it.

### 4.7 Pictures, Story 4

**1. *Herculanensium voluminum quae supersunt*, engraved plate of a papyrus, Naples 1809. FIRST CHOICE.**
- **Source:** the second volume of Wellcome's set, manifest b30454761_0002, canvas 0060. Probably tomus II (1809), edited by N. Ciampitti; check the title page.
- **Item:** https://wellcomecollection.org/works/vtbn9g2r
- **Largest file:** https://iiif.wellcomecollection.org/image/b30454761_0002_0060.jp2/full/max/0/default.jpg, 2998 × 5119 px. I saw it at 800 px and zoomed on the header and the signatures.
- **Local copies:**
  - /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-A/wellcome_herc_v2_0060_800.jpg
  - crop_herc_v2_0060_header.jpg
  - crop_herc_v2_0060_sigs.jpg
- **What I saw:**
  - An engraved facsimile of two columns of a charred papyrus, "COL. V" and "COL. VI", with ragged, holed edges and Greek capitals.
  - The header "Ἐπικούρου περὶ φύσεως Β" (Epicurus, *On Nature*, Book 2).
  - Signed "Gio. Casanova dis." (drawn by) and "Bart. Orazj inc." (engraved by).
- **Licence:** Public Domain Mark (Wellcome; "free of known restrictions under copyright law"). Basis: printed in 1809.
- **Heritage Code:** not flagged under the brief's rule (an 1809 print). The papyrus itself is in the Biblioteca Nazionale di Napoli.

**2. A drawing by us of virtual unwrapping:**
1. a CT scan of the roll;
2. the papyrus surface traced (segmentation);
3. the surface flattened;
4. ink detected;
5. letters read.

The source for the steps is scrollprize.org (facts only).

**3. A drawing by us of the scroll's location:** the villa above the ancient shore at Herculaneum, under 20 m of deposits.

- **Not seen:**
  - a public-domain drawing of Piaggio's machine (not found);
  - the Getty "Villa dei Papiri" pages (host not on the allowlist).

---

## STORY 5: Pictures across the issue, the map and the coastline

### 5.1 The front page: picture ranking under the brief's rules
1. **CIL IV Plate XI**, the couplet strip (public domain, 3165 × 4502 page) – the story's own document. Pair it with our translation in large type.
2. **Le Dien, Street of Tombs**, ca. 1853 (CC0, 3475 × 2552). The finest photograph, but HERITAGE CODE: check, so not first choice.
3. **Boily, Vesuvius erupting**, 1779 (CC0, 2436 × 3595) – if the front leads on the volcano; caption it as 1779.
4. **Normand, Temple of Jupiter with Vesuvius**, 1851 (CC0, 4000 × 2789; HERITAGE CODE: check; needs colour correction).

### 5.2 The map: positions and distances (for a map drawn by us)
- **Approximate coordinates** [from memory; check on a map before drawing]:
  - Capo Miseno: 40.78 N 14.09 E;
  - Herculaneum (Ercolano excavations): 40.81 N 14.35 E;
  - Vesuvius summit: 40.82 N 14.43 E;
  - Pompeii (Forum): 40.75 N 14.49 E;
  - Stabiae (the Varano villas, Castellammare di Stabia): 40.70 N 14.49 E.
- **Straight-line distances** [our calculation from those coordinates]:

| From | To | Distance |
|---|---|---|
| Misenum | Herculaneum | about 22 km |
| Misenum | Vesuvius | about 29 km |
| Misenum | Pompeii | about 34 km |
| Misenum | Stabiae | about 35 km |
| Vesuvius summit | Herculaneum | about 7 km |
| Vesuvius summit | Pompeii | about 9 km |
| Vesuvius summit | Stabiae | about 15 km |
| Pompeii | Stabiae | about 5 km |

- **Base maps:**
  - Mau Fig. 1, "Map of Ancient Campania" (public domain, 550 × 472);
  - NASA iss067e010622 for today's coastline.
- **Pliny's route** (VI.16): Misenum, across the bay toward the shore below Vesuvius, then (blocked by shoals) south with the wind to Stabiae.

### 5.3 How far the AD 79 coast lay from today's
- **Pompeii, Mau 1902** [primary]: "It is now about a mile and a quarter from the nearest point of the city to the sea; in antiquity it was less than a third of a mile."
  - That is about 2 km in 1902, against under about 500 m in AD 79.
  - The old coastline "can still be traced by means of a clearly marked depression, beyond which the stratification of the volcanic deposits thrown out in 79 does not reach".
  - The river Sarno "now flows nearly two thirds of a mile from Pompeii; in antiquity ... not more than half so far away".
- **Modern studies** [scholarly via search]:
  - The eruption deposits pushed the shoreline near Pompeii out by about 1 km (*Quaternary Research*, Cambridge).
  - The AD 79 shoreline ran very close to the city's western and southern sides (*Land*, MDPI, August 2024, https://mdpi.com/2073-445X/13/8/1198).
  - One source gives Pompeii as only about 700 m inland today [via search]. This conflicts with the others, so prefer Mau's "about 2 km".
- **Herculaneum** [press via search, National Geographic]: the town stood on the shore. The sea is now nearly half a kilometre away, and the ancient beach lies under about 20 m of volcanic deposits.
- **Safe line for the map caption:** "In AD 79 the sea came to within about half a kilometre of Pompeii's walls and lapped the edge of Herculaneum; ash and river silt have since pushed the coast out by up to 2 km."

### 5.4 Other sources checked, with no usable result
- **Met searches:**
  - "Campi Phlegraei": no hits;
  - "Fabris Vesuvius": 0;
  - "Vesuvius" in Drawings and Prints: 20 objects. I read four records: 341193 (Cozens), 631849 (Boily, used above), and 383345 and 393910 (fans, 18th–19th century; not looked at).
- **Hamilton, *Campi Phlegraei* (1776), with plates after Pietro Fabris:**
  - Wellcome b3354590x_0001 is the text volume only (Public Domain Mark, 108 canvases of about 5800 × 8500 px).
  - The plates volume b3354590x_0002 returned 404.
  - Getty Research Institute copies on archive.org are marked NOT_IN_COPYRIGHT, but their files sit on servers outside the allowlist, so I recorded them without requesting:
    - https://archive.org/details/gri_33125009359809 (vol. 2, 222 images; servers ia903102 and ia803102);
    - https://archive.org/details/gri_33125008279644 (vol. 1, 110 images; server ia803104).
  - The 1779 *Supplement* (the eruption of August 1779, with Fabris plates after Piaggio's sketches; text in English and French; 5 plates; McGill University Library) is at https://archive.org/details/McGillLibrary-125815-2608. Its server, ia800801, is not on the allowlist; I read the metadata only.
- **NASA:** also PIA11091 (ASTER, 26 September 2000) and sts058-73-024 (1993). Not downloaded.

### 5.5 Drawable alternatives
- A map of the bay in AD 79 against today: the coast then and now, Pliny's route, the five places, and the direction of the ash fall to the south-east.
- Pliny's "pine tree": a column and canopy drawn from his description, set beside the 1779 etching.
- Fiorelli's four steps (3.1).
- The scroll pipeline (4.7).
- A timeline from "Day 1, 1 p.m." to "Day 3", in two columns: the uncle at Stabiae, the nephew at Misenum.

---

## Blocked

| Host | Exact URL | What it would have given | Importance (1–3, 3 = high) |
|---|---|---|---|
| archive.org (a gap, not a block) | https://archive.org/details/inscriptionespari00zang, leaves 0335–0336 | CIL IV Plate XIII, with no. 9, the drawing of "Samius to Cornelius: go hang yourself", the teaser's line. The leaves are blank in this scan; the second scan (inscriptionespar00zang_0, server ia801801) has a different page sequence and was not pursued. | 3 |
| www.getty.edu | https://www.getty.edu/news/when-did-vesuvius-erupt-august-october-24/ | The full date evidence: manuscript readings, the coin, the fruit, Foss's objection. WebFetch: ENOTFOUND. | 2 |
| pompeiisites.org | https://pompeiisites.org/en/ and https://pompeiisites.org/wp-content/uploads/E-Journal_1_2026_Bruits-de-couloir-Shedding-New-Light-on-Ancient-Graffiti.pdf | The park's own statements on the 2018 charcoal note, the victim count, the number of casts, and possibly an official count of the graffiti. WebFetch: ENOTFOUND for /en/; the PDF was not tried. | 2 |
| eutils.ncbi.nlm.nih.gov | esearch for Pompeii victims and casts (request 44) | Peer-reviewed counts and the DNA paper's abstract. Answered 429, and the host was not used again. | 1 |
| archive.org servers ia903102, ia803102, ia803104, ia800801 (not on the allowlist) | https://archive.org/details/gri_33125009359809 ; https://archive.org/details/gri_33125008279644 ; https://archive.org/details/McGillLibrary-125815-2608 | Hamilton/Fabris colour plates of Vesuvius (1776 and 1779), public-domain prints of the volcano erupting by night. | 2 |
| iiif.wellcomecollection.org | manifest b3354590x_0002 | The *Campi Phlegraei* plates volume at Wellcome. Returned 404. | 1 |
| www.cell.com / Current Biology (not tried; not allowed) | the Pilli et al. 2024 paper | Exact DNA findings and cast numbers. | 2 |
| Wikimedia Commons (forbidden) | — | Modern photographs of graffiti. No File: names recorded; licence pages not read. | 1 |

## Open questions
1. **Plate XIII of CIL IV:** another scan is needed to see no. 9, "Samius to Cornelius", in Zangemeister's drawing.
2. **The total number of Pompeian inscriptions today:** needs an authoritative source and year. The leads are the park's 2026 e-journal and the Ancient Graffiti Project. The "11,000" and "under 6,000 graffiti" figures disagree.
3. **The victim total:** "about 1,200 recovered" against "about 2,000". Find the park's current figure, with its year.
4. **The number of casts:** about 100? 104? 86 under restoration?
5. **Whether the 1841 Basilica panels** (CIL 1864, 1904 and others) are still in MANN, and whether any are on display.
6. **A public-domain image of Piaggio's unrolling machine:** none found.
7. **The date of the first cast:** February 1863 is from memory. Also, who wrote the 1864 *Quarterly Review* article?
8. **The First Title Prize (2025):** which scroll, and which title (from memory: PHerc. 172, Philodemus, *On Vices*)?
9. **The Herculaneum beach victims** (about 300 skeletons, from memory): not checked. Needed if the page mentions Herculaneum's dead.
10. **The map coordinates:** check on a modern map. A modern source for "about 2 km inland today" is also needed (Mau's 1902 figure may have changed).
11. **Heritage Code:** the editor should decide whether 1850s photographs of the Pompeii site and of the casts, held by the Met, are acceptable in a paper that is sold.
