# Verification: Page 6 (The Huexotzinco Codex) and Page 7 (Rubber and the ballgame)

Checked 16 December 2026.

## How this was checked, and its limits

**Tags**
- [primary]: the document itself, seen this session.
- [institutional]: LoC, INAH, museum or university page.
- [scholarly]: peer-reviewed paper or academic book.
- [press]
- [Wikipedia-only]
- "via search snippet": the wording comes from the search engine's summary of the page, not from the page itself. Open the page before quoting any of it word-for-word in print.

**What WebFetch could reach**
- WebFetch reached en.wikipedia.org, commons.wikimedia.org / upload.wikimedia.org and iiif.wellcomecollection.org.
- **www.loc.gov answered HTTP 403** to the first request, for the item page mss47662-2657. Following the brief, it was not tried again. So the LoC item page, the WDL description, the "Voices of the Early Americas" essay and the Kluge posts were **not opened**; their wording below is via search snippet.
- These hosts failed with ENOTFOUND, so they were not opened. revistas.inah.gob.mx and www.biodiversitylibrary.org are on the environment allowlist but still did not resolve for WebFetch.
  - webarchive.library.unt.edu (archived LoC "Treasures" page)
  - content.govdelivery.com (LoC bulletin)
  - americancontact.princeton.edu (Barbara Mundy on the codex)
  - revistas.inah.gob.mx
  - www.biodiversitylibrary.org (Stirling's BAE Bulletin 138)
- No further hosts were probed after that.

**Search budget**
- The search budget ran out after 31 searches: 200 per turn, shared by all agents. All 31 went on Page 6.
- So **Page 7 could not be searched at all**. It rests on:
  - primary texts I read myself: Sahagún's Spanish via the Wellcome OCR, and the Weiditz drawing;
  - Wikipedia, used only to identify the sources it cites;
  - R5's earlier search-snippet findings, not re-checked.

**Requests:** 31 WebSearch calls, plus 2 refused for budget, and about 40 WebFetch calls. There were no 429s. Cloudflare was not met, because loc.gov was dropped after its 403. curl was not used. Two image files came through WebFetch and are stored at /tmp/claude-0/s/504754327388/scratchpad/verify-p6p7/img/.

---

## PAGE 6: THE HUEXOTZINCO CODEX

### 6.1 What the codex is, the case, the date 1531

**VERDICT: CONFIRMED (institutional and scholarly, mostly via search snippet). Two corrections:**
- **"79 documents" is wrong.** It is 79 *leaves* of Spanish testimony.
- **Name the three judges carefully.** The safe wording is "the First Audiencia, led by Nuño de Guzmán". The names Ortiz de Matienzo and Delgadillo were not found on any source page this session.

**What the codex is**
- **LoC, Teachers blog,** Cheryl Lederle, "The Huexotzinco Codex: Taxes and Turkeys from Sixteenth-Century Mexico", Sept. 2011. https://blogs.loc.gov/teachers/2011/09/the-huexotzinco-codex-taxes-and-turkeys-from-sixteenth-century-mexico/ [institutional, via search snippet]
  - "a vibrantly colored, eight-sheet manuscript written on amatl, paper made from tree bark".
  - The post frames the case as "a court case between the Spanish government and indigenous residents of a small town in Mexico". That simplifies the story: the case sat inside Cortés's suit (see below).
- **Haude & Villafana (LoC conservators),** "Un estudio técnico del Códice de Huexotzinco de 1531 mediante examen macroscópico e imágenes multimodales", *Estudios de Cultura Náhuatl* 66 (2023): 109–128, doi:10.22201/iih.30618002e.2023.66.78131. https://nahuatl.historicas.unam.mx/index.php/ecn/article/view/78131 [scholarly, via search snippet]
  - The codex is "eight pictographic paintings on Indigenous papers and 79 sheets of European papers of testimony".
- **Villafana, Haude & Satorius,** "An analytical study of the Huexotzinco Codex using X-ray fluorescence, fiber optic reflectance spectroscopy, and portable Fourier-transform infrared spectroscopy", *Heritage Science* 9 (2021), doi:10.1186/s40494-021-00524-1, open access. [scholarly, abstract via search snippet]
  - Dated 1531. The pigments include "a unique Maya blue formulation".
  - It also identifies "a silicate material used as a matrix for an organic yellow dye".
- **Albro & Albro,** "The Examination and Conservation Treatment of the Library of Congress Harkness 1531 Huejotzingo Codex", *JAIC* 29:2 (1990): 97–115. https://cool.culturalheritage.org/jaic/articles/jaic29-02-001.html [scholarly, via search snippet]
  - The codex as treated: 74 foliated leaves of Spanish text, five loose silked leaves, and eight fold-out drawings in colour on native-made papers.
  - The paper carries 16 different watermarks.
- **Flag:** a search snippet says a companion note in *ECN* reports that one panel ("Pintura III") is on maguey paper, not amate. That was not checked. Until it is, say "native paper", not "bark paper", for every sheet.

**The case**
- **Smarthistory,** Lauren Kilroy-Ewbank, "The Codex Huexotzinco", 2021. https://smarthistory.org/codex-huexotzinco/ [scholarly-educational, via search snippet]
  - "The sheets in the Codex Huexotzinco likely survive because they were used as evidence in Cortés's lawsuit to reclaim what he felt had been taken from him by these three men of the Audiencia."
- **JAIC 1990** [via search snippet, paraphrase]: three Spaniards were accused of trying to take over Cortés's properties and powers in Mexico while he was in Spain in 1528.
- **LoC wording** (the search engine attributed it to the LoC exhibit and blog pages; the exact page was not pinned) [institutional, via search snippet]:
  - "When Cortés returned, the Nahuas joined him in a legal case against the abuses of the Spanish administrators."
  - Cortés was away in 1529–1530.
- **The three names:** one search summary gave "Guzmán, Ortiz de Matienzo, and Delgadillo", but the source page was not identified. The present en.wikipedia article does not name Matienzo or Delgadillo.

**Print:** "In 1531 the Nahua town of Huexotzinco joined Hernán Cortés's lawsuit against the First Audiencia, the royal judges led by Nuño de Guzmán who had run New Spain while Cortés was away. The town's painters set down what had been taken: eight painted sheets, filed with 79 leaves of Spanish testimony."

### 6.2 The banner: twenty people (8 men, 12 women) sold to buy its gold

**VERDICT: CONFIRMED.** The sources are the Mapas Project (University of Oregon), the LoC 1974 guide as quoted on Wikipedia, and R4's count on the LoC scan.
- **The Mapas Project** (Wired Humanities, University of Oregon), element entries for the Huexotzinco Codex. [scholarly/institutional, via search snippet]
  - "male slaves", https://mapas.wired-humanities.org/node/34103. Eight men; "these slaves were sold by Huexotzinco to indigenous merchants in exchange for the gold that was used to make the banner with the Madonna and child".
  - "six slaves", https://mapas.wired-humanities.org/node/34861. The women "were sold by Huexotzinco to obtain gold for the making of the banner with the Madonna and child".
- **Wikipedia,** citing Warren, trans., in *The Harkness Collection* (LoC 1974), pp. 105, 109 [Wikipedia-only for the number]: "had to sell twenty slaves to indigenous merchants".
  - Citing the 1974 guide, pp. 62–63: "two groups of 6 women".
- **R4,** earlier session [primary, scan seen]: counted 8 men + 12 women on the Virgin sheet, which is 20.
- **Not usable:** a search summary credited Andrés Reséndez, *The Other Slavery* (2016), with "eight males and twelve women, all tethered by the neck" in 1529. An exact-phrase search found nothing. Do not quote it.

**Print:** "To buy the gold, the town sold twenty of its people as slaves to native merchants, eight men and twelve women. The painters drew every one of them."

### 6.3 What the money bought (gold, feathers) and the banner itself

**VERDICT: PARTLY CONFIRMED.**
- **Confirmed:** gold and feathers.
- **Wikipedia-only:** the exact "three gold ingots and nine long feathers" and the "16 × 16 in" size.
- **Smarthistory** (Kilroy-Ewbank) [via search snippet]: the Marian image is a military banner (war standard). The Huexotzinca witnesses said it was made of feathers and gold.
- **Wikipedia,** citing Warren 1974, pp. 105, 109 [Wikipedia-only]: "received in payment three gold ingots and nine long feathers".
- **Possible tension:** Wikipedia, citing the 1974 guide pp. 62–63, says the sheet's "nine flags with the stylized feathers depict nine bundles of quetzal feathers, each containing 20 feathers". That is not obviously the same thing as "nine long feathers". Check the guide.
- **Banner size:** "About 16" x 16", gold leaf, One of the earliest native productions related to Catholicism" (1974 guide pp. 62–63, as quoted on Wikipedia; search hits only reproduce Wikipedia). [Wikipedia-only]
- **"Earliest image":** LoC blog [institutional, via search snippet]. Everette Larson (LoC Hispanic Division) calls the Virgin sheet the "most important page": among the earliest, perhaps the very first, Madonna made by Indigenous people in the Americas.
- **Print:** "one of the earliest". Do not say "the first".

### 6.4 The 1974 LoC guide (Cline; Warren's translations)

**VERDICT: LOCATED, NOT READ.**
- **Bibliography** [catalogue records, via search snippet]: *The Harkness Collection in the Library of Congress: Manuscripts Concerning Mexico: A Guide*, with selected transcriptions and translations by J. Benedict Warren. Washington, D.C.: Library of Congress, 1974. xi, 315 pp., ill.
- **Cline's introduction,** "The Harkness 1531 Huejotzinco Codex", is in the same volume (Wikipedia cites pp. 49–51).
- **Full scan:** Internet Archive, https://archive.org/download/harknesscollecti00libr/harknesscollecti00libr.pdf. Seen only as a search-result URL; archive.org is not reachable from this session.
- **HathiTrust:** no record of the guide turned up. A separate HathiTrust record, "The Huexotzinco codex =", exists: https://catalog.hathitrust.org/Record/101727801 (contents unknown; perhaps the LoC facsimile).
- **Rights:** a 1974 LoC publication, so probably a US government work. Check whether Warren's translations were made for the LoC before quoting them at length.
- **Next step:** open the archive.org PDF and read:
  - pp. 49–51 (outcome);
  - pp. 62–63 (sheet key, banner size);
  - pp. 105, 109, 115, 119 (testimony of Lucas, Esteban and Don Tomé).

### 6.5 The 1538 decision (two-thirds of the tribute returned)

**VERDICT: CONFIRMED as the LoC's own statement (via search snippet). The 1538 document itself was not seen.**
- **LoC American Treasures,** "Huexotzinco Codex, 1531". loc.gov/exhibits/treasures/trt045.html, archived at webarchive.library.unt.edu/eot2008/20090113032144/… [institutional, via search snippet]
  - "In 1538, King Charles of Spain agreed with the judgement against the Spanish administrators and ruled that two-thirds of all tributes taken from the people of Huexotzinco be returned."
- **LoC bulletin,** "The Huexotzinco Codex: A Treasure of the Library's Hispanic Collections". https://content.govdelivery.com/accounts/USLOC/bulletins/2b5afa [institutional, via search snippet]
  - "The colonial court in Mexico ruled in favor of the indigenous peoples, and when the case was later retried in Spain in 1538, King Charles upheld the ruling."
- **Mapas Project, plate 1.** https://mapas.wired-humanities.org/huexotzinco/elements/huexotzincoplate1/000 [via search snippet]: "the petitioners received a 66% reduction". The figure matches; the framing (reduction, not refund) differs.
- **Wikipedia's own footnote** for 1538 is the Mapas Project, not a primary document. Its body says "Charles I of Spain" and its note says "Charles V": these are the same man.
- **FLAG:** one search summary said Smarthistory has the two-thirds returned *to Cortés*, not to the town. Read the Smarthistory page before print.
- **Not found:** the 1538 royal document (its text, shelfmark or date), and whether anything was actually repaid.

**Print:** "In 1538 the case was heard again in Spain, and the king upheld the verdict: two-thirds of the tribute was to be returned to the town (so the Library of Congress records). Whether it ever was is not known."

### 6.6 Provenance: Monteleone archive, Rosenbach, Harkness

**VERDICT: CONFIRMED (scholarly and institutional, via search snippet). The donation year is 1928 for the codex; the Harkness gift as a whole ran over 1928–29.**
- **JAIC 1990 (Albro & Albro)** [scholarly, via search snippet]:
  - "until 1925, the 1531 Huejotzingo Codex was part of the private archive belonging to the descendants of Cortés".
  - The dealer Rosenbach later "sold a partial collection of the papers to Harkness".
- **LoC Manuscript Division, Harkness Collection finding aid.** https://hdl.loc.gov/loc.mss/eadmss.ms014059 [institutional, via search snippet]: the "Harkness 1531 Huexotzingo codex (known until 1974 as the Codex Monteleone), part of the Harkness Collection since 1928".
- **LoC Manuscript Division collection page** (archived loc.gov/rr/mss/coll/107.html) [institutional, via search snippet]: "In 1928 and 1929, Edward Stephen Harkness presented the Library of Congress with documents from the first 200 years of Spanish rule in Mexico and Peru."
- **LoC Treasures** [via search snippet]: "donated to the Library in 1928 by Edward Stephen Harkness".

**Print:** "Kept for four centuries in the archive of Cortés's heirs, the dukes of Monteleone, it was sold in 1925, bought through the dealer A.S.W. Rosenbach by Edward S. Harkness, and given to the Library of Congress in 1928." It was called the "Codex Monteleone" until 1974.

### 6.7 How to read the glyphs

**VERDICT: CONFIRMED for flag = 20, the 400 sign, and the collar meaning slave. Correction: the 400 sign is described variously as a tuft of hair, a feather or a bundle of reeds. Call it a "tuft".**
- **Smarthistory** (Kilroy-Ewbank) [via search snippet]:
  - each tribute item is shown as a glyph on top of a flag, a bundle of reeds or a bag;
  - "a flag was a count of 20, and a bundle was equal to 400".
- **Visual Lexicon of Aztec Hieroglyphs** (ed. Stephanie Wood, Wired Humanities Projects, University of Oregon) [scholarly/institutional, via search snippet]
  - Codex Mendoza f. 19r: a pair of flags glossed "xl", so one flag = 20.
  - The *centzontli* entries: 400. "literally, it refers to one entire ('cen') head ('tzontli') or large clump of hair".
  - In the Codex Mendoza it looks like a branching tree or a dark feather; in the Codex Sierra, a hank of hair, a group of sticks, grass blades or a leafless tree. https://aztecglyphs.wired-humanities.org/content/centzontli-mdz26r
- **Thelma Sullivan,** *Compendio de la gramática náhuatl* (UNAM-IIH) [scholarly, via search snippet]: *centzontli*, 400, from "ce, 'uno'; tzontli, 'cabellos'".
- **The collar.** Mapas Project, "six slaves" [via search snippet]: "the cord or yoke attached to the collars on their necks is an indicator of their slave status".
  - Visual Lexicon, *cuauhcozcatl* (Codex Mendoza f. 66r), https://aztecglyphs.wired-humanities.org/node/2051 [via search snippet, paraphrase]: a wooden neck-ring attached to a stick of segmented reed, used to control an enslaved person.
- **The 1974 guide** (as quoted on Wikipedia):
  - "the pot at the top of a bundle of reeds is 400 pots of liquid amber";
  - nine feather-topped flags = nine bundles of 20 quetzal feathers.

**Print key:**
- small flag = 20;
- feathery "tuft" (a head of hair) = 400;
- a figure with a collar and rod at the neck = an enslaved person;
- the object drawn on top of a count says what was counted.

---

## PAGE 7: RUBBER AND THE BALLGAME

### 7.1 El Manatí rubber balls, about 1600 BC, the oldest known

**VERDICT: UNCONFIRMED this session beyond Wikipedia** (no search budget; doaks.org not reachable). The figures are consistent across Wikipedia articles.
- **Wikipedia, "Mesoamerican rubber balls"** [Wikipedia-only]: "a dozen balls were found in the Olmec El Manati sacrificial bog and dated to roughly 1600 BCE".
  - Its table: 5 balls 10–14 cm across, 1700–1600 BCE; 2 balls 22 cm across, c. 1200 BCE.
- **Wikipedia, "Mesoamerican ballgame":** five balls "approximately 1700–1600 BCE".
- **Source to open:** Ponciano Ortiz C. & María del Carmen Rodríguez, "Olmec Ritual Behavior at El Manatí: A Sacred Space", in Grove & Joyce (eds.), *Social Patterns in Pre-Classic Mesoamerica* (Dumbarton Oaks, 1999), pp. 225–254 (free PDF at doaks.org).
- **Print:** "about 1600 BC".

### 7.2 How rubber was made: Hosler, Burkett & Tarkanian 1999; Tarkanian & Hosler 2011

**VERDICT: the bibliography is CONFIRMED; the findings are UNCONFIRMED directly (paper not opened). Sahagún confirms that rubber sandals existed.**
- **Citation** (via Wikipedia): Hosler, Burkett & Tarkanian, "Prehistoric Polymers: Rubber Processing in Ancient Mesoamerica", *Science* 284 (5422): 1988–1991, 18 June 1999, doi:10.1126/science.284.5422.1988.
  - Wikipedia's sentence is hedged: "mixing it with the juice of what was likely Ipomoea alba".
- **Earlier notes:** R5 has MIT News (1999, 2010) and the Tarkanian & Hosler 2011 *Latin American Antiquity* abstract, all via search snippet and not re-checked.
  - The abstract: elasticity "is maximized with a 1:1 volume ratio of latex to I. alba juice".
- **Sahagún, Robredo 1938, vol. 3** [primary, seen]. Wellcome OCR, canvases b29827620_0003_0137–0138, §10 "De los olmecas, uixtotin y mixtecas":
  - "dase también allá el ulli, que es una goma negra de un árbol que se llama ulli"
  - "usaban también cotaras hechas de ulli"
  - [our translation] "rubber also grows there, a black gum from a tree called ulli… they also wore sandals made of rubber".
  - So rubber sandals are documented in writing, even if none survives archaeologically.
- **Print:** keep "latex of the rubber tree mixed with juice of a morning-glory vine" (Castilla elastica and Ipomoea alba). Credit "MIT archaeologists Dorothy Hosler and colleagues (1999)". Have the editor open the *Science* abstract before printing any recipe ratio.

### 7.3 Paso de la Amada (Chiapas) ballcourt, "about 1650 BC"

**VERDICT: CORRECTED / CONFLICT. Do not print 1650 BC unqualified.**
- **The discovery paper's title,** via Wikipedia: Hill, Blake & Clark, "Ball court design dates back 3,400 years", *Nature* 392 (1998): 878–879, doi:10.1038/31837. That is about 1400 BC.
- **Wikipedia, "Paso de la Amada":** "a ballcourt structure, which was dated to 1400 BCE".
- **Wikipedia, "Mesoamerican ballgame",** lead: the game was "played since at least 1650 BCE", citing Blomster & Salazar Chávez, *Science Advances* 6(11) eaay6964 (2020), doi:10.1126/sciadv.aay6964.
  - That paper dates the Etlatongo court to 1374 BCE.
- **Unverified (memory):** 1650 BC is probably the *calibrated* date of the same Paso de la Amada court, used in later work. It could not be checked.
- **Print:** "more than 3,400 years old", which is true on either dating. Or omit the court's date and keep the El Manatí balls.

### 7.4 "Olmec" = "rubber people", the Aztecs' name for the Gulf lowlanders

**VERDICT: CONFIRMED in substance.** The Aztec-era use of the name and its link to rubber country come from Sahagún [primary]. The etymology rests on Wikipedia citing Diehl 2004.
- **Sahagún, Robredo 1938, vol. 3, §10 "De los olmecas, uixtotin y mixtecas"** [primary, seen]. The Book X chapter on the peoples of the land; the chapter number XXIX is from memory, the § heading was seen.
  - "Estos tales así llamados están hacia el nacimiento del sol" ("These so-called live towards the sunrise").
  - Their rich land grows cacao and "el ulli, que es una goma negra" (see 7.2).
- **Wikipedia, "Olmecs"** [Wikipedia-only], citing Richard A. Diehl, *The Olmecs: America's First Civilization* (Thames & Hudson, 2004), p. 14, and Coe 1968 p. 42:
  - "Thus literally meaning 'rubber people' in Nahuatl."
  - The Nahuas "called their contemporary neighbors in the Gulf Lowlands 'rubber people'".
  - This "was documented some 2,000 years after the end of the ancient Olmec culture".
- **Print:** "'Olmec' is an Aztec word, *olmeca*, 'the rubber people', for the people of the Gulf coast where the rubber tree grew. Archaeologists borrowed it for a civilisation two thousand years older, whose own name for itself is unknown."

### 7.5 Colossal heads: 17 known; up to about 3.4 m; Stirling from 1938/39

**VERDICT: Wikipedia-only (citing scholarly) for the count and size. Correct "from 1938" to "from 1939", or say "late 1930s".**
- **Wikipedia, "Olmec colossal heads"** [Wikipedia-only]:
  - "Seventeen confirmed examples are known", citing Diehl 2004 p. 111;
  - range "1.17 to 3.4 metres" in the lead, but 1.47–3.4 m in the body (Pool 2007 p. 106). The lead is internally inconsistent.
  - The La Cobata head is "the largest known head" (Hammond 2001).
- **Stirling:**
  - The lead says the Tres Zapotes head was excavated "by Matthew Stirling in 1938"; the body says "It was excavated by Matthew Stirling in 1939" (Casellas Cañellas 2004 p. 152; Diehl 2004 p. 14).
  - The "Olmecs" article: Stirling "conducted the first detailed scientific excavations of Olmec sites in the 1930s and 1940s".
  - The prior notes (deep-chicxulub…md) read this as a 1938 visit and a 1939 dig.
- **Not verified:** Smithsonian–National Geographic sponsorship (memory). Stirling's BAE Bulletin 138 (1943) remains unread (biodiversitylibrary.org did not resolve).
- **Print:** "seventeen are known (as of 2026), the tallest about 3.4 m"; "excavated by Matthew Stirling of the Smithsonian from 1939". The plan's "up to about 3 metres" is safe.

### 7.6 Rules: hips not hands; stone rings; ball weight; sacrifice

**Hips, not hands: CONFIRMED [primary].**
- Sahagún, Robredo 1938, vol. 2, Libro VIII cap. X (canvas 0304): "no jugaban con las manos sino con las nalgas herían a la pelota" ("they did not play with their hands; they struck the ball with their buttocks").
- Gear: "traían para jugar unos guantes en las manos, y una cincha de cuero en las nalgas, para herir a la pelota."
- Weiditz's caption (7.7) says the same.

**Stone rings: CONFIRMED for Aztec courts [primary]. "Rings came late" is Wikipedia-only.**
- Sahagún: "estaban dos piedras como muelas" de molino, with holes wide enough for the ball; "Y el que metía la pelota por allí ganaba el juego".
- Wikipedia's statement that rings were Postclassic carries no citation, and the "late addition" line is tagged [citation needed].
- **Print:** "by Aztec times".

**Weight: UNCONFIRMED for a figure. CONFIRMED for size and solidity [primary].**
- Sahagún (canvas 0303): balls "tamañas como unas grandes bolas de jugar a los bolos (y) eran macizas" ("as big as large bowling balls, and solid").
- He also calls ulli "muy liviana y salta como pelota de viento".
- The 3–4 kg figure is Wikipedia citing Filloy Nadal 2001 p. 30, for *modern* hip-ulama balls. Wikipedia elsewhere gives 9 lb (lead) and 3–6 lb (body), which conflict. Ancient weights are not known.
- **Print:** "solid rubber, as big as a large bowling ball"; give a weight only with "modern ulama balls weigh about 3–4 kg" and check Filloy Nadal first.

**Sacrifice: CONFIRMED that no source supports "losers (or winners) were sacrificed" as a rule.**
- Sahagún's chapter on the lords' game (VIII.X) speaks only of stakes.
- His Book II, cap. XXXIV (feast of Panquetzaliztli; heading on canvas b29827620_0001_0286, text on 0290) [primary]: "iba derecho al juego de pelota que estaba en medio del patio, que llamaban teotlachco; allí mataba cuatro cautivos".
  - These were captives killed in the court at a festival, not players.
- Wikipedia cites:
  - Schele & Miller 1986 p. 249, for the speculation that captives played rigged games;
  - Cohodas 1991 p. 255, who reads the Tajín and Chichén panels as showing "practiced ballplayers, perhaps the captain of a team".
- **Print:** "In Tenochtitlan captives were sacrificed in the great ballcourt at one festival. Nothing shows that the losers, or the winners, of a game were killed as a rule."

### 7.7 Christoph Weiditz draws Nahua ballplayers in Spain, 1528

**VERDICT: the drawing and caption are CONFIRMED [primary, seen]. "1528, at the court of Charles V" is partly confirmed (Wikipedia citing scholarly).**
- **Commons file page,** https://commons.wikimedia.org/wiki/File:Weiditz_Trachtenbuch_010-011.jpg: "'Trachtenbuch' des Christoph Weiditz, Germanisches Nationalmuseum Nürnberg, Hs. 22474. Bl. 10–11 Indianer beim Ballspiel".
  - Source: dlib.gnm.de/item/Hs22474. Licence: PD (mechanical scan of a public-domain original).
- **The caption on f. 11, read from the 2,586 × 1,733 px scan** [primary; my transcription, letters uncertain where marked]:
  - "Auf solliche manier spilen die Indianer mit ainem auf geblassen bal mit dem hindert[?] On die hend an zu Rieren auf der Erdt, haben auch ain hardt leder for dem hindern…"
  - It continues: "…dar mit er vom bal den widerstraich Entpfacht haben auch solich ledern hent schuech an".
  - [our translation] "In this manner the Indians play with a blown-up ball, with the backside, without touching it with the hands, on the ground. They also have a hard leather over the backside, so that it takes the rebound from the ball; they also wear such leather gloves."
  - **Story gift:** Weiditz thought the ball was inflated, but Sahagún says the balls were solid ("macizas").
- **Spain, 1528–29:** Wikipedia ("Christoph Weiditz"), citing Classen, *Neuphilologische Mitteilungen* 105:4 (2004): 395–406: "Between 1528 and 1529 he stayed in Spain".
- **The troupe:** Wikipedia ("Mesoamerican ballgame"), citing Mercedes de la Garza & Ana Luisa Izquierdo, "El ullamaliztli en el siglo XVI", *Estudios de Cultura Náhuatl* 14 (1980): 315–333, p. 325: in 1528 Cortés "sent a troupe of ōllamanime (ballplayers) to Spain to perform for Charles V".
- **Date of the book:** the bound Trachtenbuch is dated "1530/1540" by the GNM (R5, via search; also Wikipedia's link text). The drawings record what Weiditz saw in Spain in 1528–29.
- **Print:** "drawn by the German artist Christoph Weiditz, who saw them perform in Spain in 1528–29".
- **Image:** upload.wikimedia.org/wikipedia/commons/1/12/Weiditz_Trachtenbuch_010-011.jpg, 2,586 × 1,733 px. That is about 219 mm wide at 300 dpi for the double page, about 2 columns. For larger, use the GNM's own scan.

### 7.8 Ulama still played in Sinaloa

**VERDICT: UNCONFIRMED this session** (no search budget).
- Wikipedia cites Ted Leyenaar, "The Modern Ballgames of Sinaloa: a Survival of the Aztec Ullamaliztli", in E. M. Whittington (ed.), *The Sport of Life and Death* (Thames & Hudson, 2001), pp. 123–128; and John Fox, *The Ball* (Harper, 2012).
- **Print** only with "as of 2026" after an editor confirms. A current INAH or university page or a recent scholarly report would do.

### 7.9 Sahagún on the game and the betting: the Spanish text and its place

**VERDICT: CONFIRMED [primary].**
- **Where:** Fray Bernardino de Sahagún, *Historia general de las cosas de Nueva España*, ed. Pedro Robredo (México, 1938), vol. 2, **Libro Octavo** ("De los Reyes y Señores…"; heading on canvas b29827620_0002_0281), **Capítulo X, "De los pasatiempos y recreaciones de los señores"** (canvases 0303–0304).
  - This is the Spanish text of Sahagún's work, the same Book VIII, ch. 10 as the Florentine Codex.
  - Scan: Wellcome Collection, b29827620. The OCR was read via https://iiif.wellcomecollection.org/annotations/v3/b29827620_0002/b29827620_0002_0304.jp2/line. The scan licence is CC BY-NC, so quote the words, not the image.
- **The court:** "el juego de la pelota se llamaba tlaxtli o tlachtli".
- **Stakes** (lines t3–t5): "ganábanse oro y chalchihuites y cuentas de oro y turquesas, y esclavos, y mantas ricas y maxtles ricos, y maizales y casas"
  - [our translation] "they won gold and jade, gold beads and turquoises, slaves, rich cloaks and loincloths, maize fields and houses".
- **The king's balls:** "teníanle sus pelotas de ulli guardadas" ("his balls of rubber were kept for him").
- **Its end:** the game was given up "por ser sospechoso de algunas supersticiones idolátricas".

---

## Not checked (no source reached)
- "The court as a model of the sky" (plan, Page 7): no source seen in any of the notes. Cut it, or find a scholarly source (e.g., Whittington 2001; Miller & Houston).
- The World Digital Library description and the LoC item page text: www.loc.gov answered 403.
- The Kluge Center posts were seen as titles only:
  - "A 16th Century Codex Tells a Story of Resistance to Colonial Rule", June 2022;
  - Dan Turello, "Scholars at the Library Reflect on the Historical and Personal Significance of the Huexotzinco Codex (1531)" (about scholars' study of facsimiles on 3–4 October 2022).

## To finish before print (best sources, in order)
1. archive.org PDF of the 1974 Harkness guide: pp. 49–51, 62–63, 105–119.
2. Smarthistory page: the "returned to whom" question; open the page itself.
3. Hosler et al. 1999 abstract (science.org or PubMed) and Ortiz & Rodríguez 1999 (doaks.org PDF).
4. Hill, Blake & Clark 1998 and Blomster & Salazar Chávez 2020: calibrated versus uncalibrated date for Paso de la Amada.
5. Stirling, BAE Bulletin 138 (1943) and the Smithsonian "Explorations and Field-Work" for 1939.
6. Leyenaar 2001, or a current institutional source, for ulama in Sinaloa.
