# Issue 007 Peru: fact ledger for the regular pages. Strange but True (p. 3), The Table's dated panels (p. 14: The Month Ahead · July 2027, What Things Cost in soles), Games (p. 15), and the picture-law ruling

Tags: [primary] the document itself · [institutional] museum, university, government, national library or archive · [scholarly] peer-reviewed or academic book · [press] · [Wikipedia-only] · [enthusiast/unverified] · [from memory] the researcher is confident but could NOT open a source this session; the editor must check it before print · suffix "via search" = seen only in a search-engine snippet or summary, page not opened · suffix "via WebFetch" = not used (one WebFetch attempt failed, see Method). "[our translation]" = translated by researcher G, with the original beside it. Where sources disagree, both are given. Researcher G. Downloads (untrusted data) are in /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/G/. Request log: /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/G/_requests.log. Scripts: /tmp/claude-0/s/504754327388/scratchpad/issue007/scripts/G_get.sh, G_html2txt.py, G_crop.py, G_almanac.py, G_almanac_check.py, G_games.py.

**Search summaries are model summaries.** Every "via search" quotation below is the search tool's paraphrase of a snippet. Treat every figure tagged "via search" as "wording and number to be re-checked" against the named page before print.

**Promise from Issue 006.** The "Also in Issue 007" line promised "what things cost in soles, and the map". Part D below covers the soles. The map is not in this file.

## Method and limits

Read directly. The full texts of public-domain works, some downloaded for Issue 006 and re-used here without new requests:
- W. H. Prescott, *History of the Conquest of Peru* (1847). Gutenberg #1209, https://www.gutenberg.org/cache/epub/1209/pg1209.txt (Prescott died 1859).
- Garcilaso de la Vega, *Royal Commentaries of the Yncas*, vol. II, tr. Clements R. Markham (Hakluyt Society, 1871). archive.org `firstpartofroyal02vega`, https://archive.org/details/firstpartofroyal02vega (Garcilaso died 1616; Markham died 1916).
- W. W. Skeat, *An Etymological Dictionary of the English Language*, 4th edition (Oxford, 1910). archive.org `etymologicaldict00skea`. Also Skeat, *Principles of English Etymology, Second Series* (Oxford, 1891), §328, "Peruvian word-list". archive.org `principlesofengl00skeauoft`. Skeat died 1912.
- Charles Darwin, *Journal of Researches* (*Voyage of the Beagle*), 2nd edition (1845). Gutenberg #944, https://www.gutenberg.org/cache/epub/944/pg944.txt.
- Manuel A. Fuentes, *Lima, or Sketches of the Capital of Peru* (London, Trübner, 1866). archive.org `limaorsketchesof00fuen`, https://archive.org/details/limaorsketchesof00fuen (text only; page images unreachable, see Blocked). Fuentes died 1889 [from memory].
- A. W. Haggis, "Fundamental errors in the early history of cinchona", *Bulletin of the History of Medicine* 10:3 (October 1941), pp. 417–459. archive.org `sim_bulletin-of-the-history-of-medicine_1941-10_10_3`. This is a modern text: it is paraphrased here, with short credited quotes only.
- R. Cardellino and J. Mueller, "Wool and other animal fibers in South America", in FAO, *Proceedings of the Symposium on Natural Fibres* (FAO, c. 2009), pp. 43–60. https://www.fao.org/4/i0709e/i0709e07.pdf [institutional].

Laws and official notes read directly [primary]:
- El Peruano (busquedas.elperuano.pe): DS 015-2026-TR (minimum wage); Ley 31530 (6 August); Ley 31822 (23 July, and the full list of holidays); RM 000434-2026-MC (Machu Picchu fares for 2027); RM 216-2018-MC (Machu Picchu visitor rules).
- gob.pe: an ATU press note on Metropolitano fares; a Municipalidad de Lima press note on potato prices; the Ministry of Culture's 2016 compilation of heritage law (cdn.www.gob.pe).
- INEI, the October 2026 price report (PDF).
- BCRP statistics API (exchange rates).
- WIPO Lex, Decreto Legislativo 822 (Peru's copyright law, 1996 text).
- Dirección Desconcentrada de Cultura Cusco, press notes for April 2025 (PDF).

Pictures:
- NASA images-api: 2 searches and 2 originals downloaded and viewed.
- Wellcome Collection API: 12 catalogue calls (two returned HTTP 400), one IIIF manifest, one OCR text, and 14 previews or info.json files. Ten Wellcome images were viewed.

**Requests:** 59 curl requests, all logged, one at a time, about 3 s apart. No 429s. Request 44 (www5.kb.dk, the Guaman Poma facsimile) failed at the proxy with "CONNECT tunnel failed, response 502". I did not retry it, and nothing else was tried for it. www.bcrp.gob.pe answered with an Incapsula bot page ("Pardon Our Interruption"), so I did not use that host again.
- Wasted requests: 2 on JavaScript-only gob.pe pages (search and /feriados), 2 on Wellcome HTTP 400s caused by my wrong `include` values, and 2 on blank album pages.

**Searches:** 24 web searches. That is twice the brief's ~12, as the Issue 006 agent's 24 was. Most went on finding the exact El Peruano and gob.pe URLs, because the gob.pe search pages are JavaScript-only. The rest went on checking six strange items that have no allowlisted source (Pizarro's head, the Yavari, the cuy Last Supper, the hairless dog, the coat of arms, the vicuña's fibre).

**WebFetch:** 1 attempt (archive.archaeology.org, the Pizarro feature) failed with ENOTFOUND. I made no further attempts.

Calculations are my own scripts:
- moon phases by Meeus, *Astronomical Algorithms*, ch. 49;
- sunrise and sunset by the NOAA/Meeus solar algorithm;
- both cross-checked with PyEphem (agreement within 1 minute).

---

## PART A: STRANGE BUT TRUE (11 candidates, ranked by laugh or gasp; myths box at the end)

### A1. Pizarro's head turned up in a lead box, and the body shown to visitors for 86 years was someone else's · RANK 1 (gasp)

Facts:
1. Francisco Pizarro was killed in his house in Lima on Sunday 26 June 1541. The leader of the attackers, Rada, cried "Why are we so long about it? Down with the tyrant!" Pizarro, wounded in the throat, "tracing a cross with his finger on the bloody floor, … bent down his head to kiss it, when a stroke, more friendly than the rest, put an end to his existence." [primary-period secondary: Prescott 1847, bk IV ch. 5; PD] Gutenberg #1209.
2. He was buried in haste: "A grave was hastily dug in an obscure corner" of the cathedral, at night. "A few years later" his remains were "placed in a sumptuous coffin"; "in 1607 … his bones were removed to the new cathedral, and allowed to repose side by side with those of Mendoza, the wise and good viceroy." [Prescott 1847; PD]
3. Church records of 1661 describe a lead casket, inside a wooden box covered in velvet, with an inscription naming the skull as Pizarro's. [press: Atlas Obscura, Archaeology magazine, via search; the inscription's Spanish wording was NOT seen]
4. By the late 19th century the cathedral was showing a mummified body in a glass coffin as Pizarro. Visitors were told this for decades. Two 1894 New Zealand newspaper items (Papers Past AS18940421.2.47.8 and NEM18940428.2.16) seem to report the display; neither was opened. [press, via search] The date usually given for the display is 1891, at the 350th anniversary of his death [from memory].
5. In 1977 workers cleaning a crypt under the altar found two boxes of bones. One held a lead box with a skull, and the inscription matched the 1661 record. The opening is dated 18 June 1977 in one source. [press, via search: atlasobscura.com/places/pizarro-s-tomb; archive.archaeology.org/online/features/peru/pizarro.html]
6. In 1984 the US forensic anthropologist William R. Maples and Robert Benfer examined the remains. The skull fitted the headless skeleton, and the bones carried many sword wounds (reported as at least 10 stab wounds and 14 cuts), matching the accounts of the murder. The study is W. R. Maples, B. P. Gatliff, H. Ludeña, R. Benfer and W. Goza, "The death and mortal remains of Francisco Pizarro", *Journal of Forensic Sciences* 34(4), 1989. [scholarly, via search: citation only, paper not read] The historian Hugo Ludeña was called in. [press, via search]
7. The real remains are now in the chapel at the right of the cathedral's entrance, and the "mummy" was removed. [press, via search; from memory]

Myth check: the "wrong mummy" story is well attested in the press, but I could not open an institutional or scholarly page for it. The cathedral's own museum would be the source to cite. The wound count differs between retellings.

Quotations: Prescott (1847, PD), as above, may be quoted at length. The cathedral inscription has not been seen in any language.

Five tests: (1) Two sentences? Yes. (2) Physical reaction? Gasp. (3) Enough beyond page one? Yes: murder, three burials, the impostor, forensic science. (4) A real document to print? Prescott; the 1661 inscription if the editor can get it. (5) Evergreen? Yes.

Retelling: For nearly a century, visitors to Lima's cathedral paid their respects to a mummy in a glass coffin labelled as Francisco Pizarro, the conqueror of Peru. In 1977 workers cleaning a crypt found his real skull in a lead box, and forensic scientists matched it to a skeleton full of sword wounds.

Pictures (ranked):
1. **Drawn by us**: a lead box with a skull and a blank inscription band. A second panel could show "1891–1977, the glass coffin" against "1977, the lead box". Allowed (our own work). Recommended.
2. Wellcome V0041836, "The execution of the Inca Emperor Atahuallpa on the stake, ordered by Pizarro". Line engraving with etching after Alonzo Chappel, published by Henry J. Johnson, New York, "Copyright 1882". Item: https://wellcomecollection.org/works/m67hbnzk. File: https://iiif.wellcomecollection.org/image/V0041836/full/max/0/default.jpg. Licence: PDM (Wellcome; US 1882, Chappel died 1887). **Seen** at 900 × 1408; full size not read. It shows the Inca chained to a stake among torch-bearing soldiers, a friar holding up a cross, and Pizarro on horseback at upper right. **Not for page 3**: grim, and the scene is wrong. Prescott says Atahuallpa was spared the fire and garrotted after agreeing to baptism (Prescott bk III ch. 7, "the milder form of the garrote"). It could go in the myths box.
3. Wellcome V0044911, "Atahualpa (?) begging Pizarro for mercy", etching by A. C. F. Villerey after N. Vallain. PDM. Not seen.
4. The portrait of Pizarro in Prescott 1847, vol. 1 frontispiece: archive.org `historyofconques01pres_1`. Not reachable: its page images are on ia600802 and ia800802, which are not on the allowlist (see Blocked).

### A2. Lima is named after an idol that talked, and the god made it answer the common people · RANK 2 (laugh)

Facts:
1. "The word Rimac is the present participle, and signifies 'He who speaks.' The valley was so called from an idol there, in the shape of a man, which spoke and gave answers to questions, like the oracle of the Delphic Apollo." [Garcilaso, tr. Markham 1871, bk VI ch. XXX, p. 187; PD]
2. "Thus Rimac, or Lima, or the City of the Kings, all mean one and the same thing. The city has for its arms three crowns and a star." It was called "Of the Kings" "from its having been commenced on the day of the Epiphany." [Garcilaso, same page; PD]
3. The great god Pachacamac would speak only to kings and lords, "but that he would order the idol Rimac, who was his slave, to speak to the common people, and to answer all their inquiries … The latter idol thus had his name of 'Speaker' confirmed, for as he was obliged to answer all, he had to talk a great deal." [Garcilaso, bk VI ch. XXXI; PD]
4. Cusco also had a "great ward called Rimac-pampa, which means the 'square that speaks;'", where laws were proclaimed. [Garcilaso, bk VII; PD]
5. The river through Lima is still the Rímac, and a district of Lima is called Rímac. [from memory] The river shows in NASA photo sts084-727-053, whose caption names the Chillón, Rímac and Mala rivers [institutional: NASA caption].

Myth check: Garcilaso says the Spanish historians confused Rimac with Pachacamac. That "Lima" is a Spanish rendering of "Rimac" is Garcilaso's claim. It is widely repeated, but a modern linguist's view (e.g. *limaq*, the coastal pronunciation) was not checked. Print it as "according to Garcilaso".

Five tests: (1) Yes. (2) Laugh ("he had to talk a great deal"). (3) Yes: the oracle, Pachacamac, the three crowns. (4) Garcilaso's text, 1609, in the 1871 English. (5) Yes.

Retelling: According to the Inca historian Garcilaso, Lima takes its name from Rimac, "he who speaks", a talking idol in the valley. The great god Pachacamac spoke only to kings, so he made Rimac answer everyone else, and Rimac "had to talk a great deal".

Pictures:
1. NASA sts084-727-053 (Space Shuttle Atlantis, May 1997): Lima and Callao from orbit. https://images-assets.nasa.gov/image/sts084-727-053/sts084-727-053~orig.jpg, 5184 × 5276. NASA photograph, not copyrighted (US Government work; NASA media guidelines). **Seen**: the city grid, the curving bay, the La Punta/Callao peninsula with breakwaters, San Lorenzo island, a brown sediment plume and marine cloud offshore. The frame is rotated about 180°, so turn it to put north up. A thin dark line and a blur at the edges are parts of the spacecraft and must be cropped. Zoomed crop: /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/G/crop_lima_city.jpg.
2. **Drawn by us**: the idol as a speech bubble over a map of the Rímac valley.
3. NASA iss072e519089 (Lima city lights, January 2025): not downloaded, NASA, not copyrighted.

### A3. The Countess of Chinchón was never cured, and the cinchona tree is spelt wrong · RANK 3 (laugh)

Facts:
1. Skeat (1910): "CINCHONA … Named by Linnæus, in 1742, after the countess of Chinchon, wife of the governor of Peru, cured by it A.D. 1638. Hence the name should have been Chinchona." [scholarly; PD]
2. Haggis (1941) set out to show that "the romantic story of the cure of the Countess of Cinchon" and other events in the discovery of the bark "are no more than fables". "It is to Bado that we owe the first account of the cure of the Countess of Chinchon." That is Sebastiano Bado, *Anastasis Corticis Peruviae* (Genoa, 1663), a quarter of a century after the supposed cure. [scholarly; modern, paraphrase plus short quotes]
3. Bado wrote the name in an Italian form ("Cinchon"), and Linnaeus took his spelling from it (*Genera Plantarum*, 2nd edition, 1742). That is why the genus lacks its "h". [scholarly: Haggis 1941, read]
4. The Count of Chinchón was viceroy from 1629 [institutional: Wellcome catalogue note]. The countess said to have been cured is usually named Ana de Osorio. She was his first wife and probably died before he went to Peru; his wife in Lima was Francisca Henríquez de Ribera. [from memory, consistent with Haggis]
5. The tree is on Peru's coat of arms: the vicuña on blue, the quina (cinchona) tree on white, and a cornucopia spilling coins on red. The arms were created by the law of 25 February 1825 and fixed by Decreto Ley 11323 of 31 March 1950. [institutional, via search: canalipe.gob.pe "descubre-que-hay-dentro-del-escudo-nacional"; BCRP "formato-escudo.pdf"; IGN atlas]

Myth check: see the myths box. The quinine bark was real and it worked against malaria. The countess story is the fable.

Five tests: (1) Yes. (2) Laugh (the famous cure that never happened, and the spelling that stuck). (3) Yes: Jesuits, malaria, the coat of arms. (4) Skeat's entry; the Wellcome fresco with its Latin inscription. (5) Yes.

Retelling: For three centuries the story went that a Spanish countess in Lima was saved from fever by Peruvian bark, and Linnaeus named the tree *Cinchona* in her honour. Historians now call the cure a fable, and even the name is misspelt: it should be "Chinchona".

Pictures:
1. Wellcome V0048080 (Wellcome image rt5mwj4g, work nqaqnkj9). A painted copy (c. 1930?) of a fresco in the Ospedale di Santo Spirito, Rome: the Count of Chinchón receives the bark. https://iiif.wellcomecollection.org/image/V0048080/full/max/0/default.jpg, **5076 × 4305**. PDM (Wellcome). **Seen**: a sepia trompe-l'oeil panel with a seated man in a plumed hat at a table, a standing courtier, and a bearded man in a feather headdress holding branches; a globe on a column at left and an archway at right. Inscription: "PERUVIAE COLLECTA NOVIS CHINCONIUS ORIS / ACCIPIT A SERVO PHARMACA FEBRIFUGA" = "Chinchón receives from a servant the fever-chasing medicine gathered on the new shores of Peru" [our translation]. The Wellcome title says "the countess takes cinchona", but the scene shown is the count receiving the bark. Re-check the record's dating before print. Note: the other record of this subject, hkg6atd4, is CC BY-NC and **not usable**.
2. Wellcome V0043209, "Cinchona (gathering and drying cinchona bark in a Peruvian forest)". Wood engraving by C. Laplante, c. 1867, after Faguet. https://iiif.wellcomecollection.org/image/V0043209/full/max/0/default.jpg, **3150 × 2245**. PDM. **Seen**: a forest clearing with felled trunks, bark stacked to dry, thatched shelters, a worker, and mountains beyond. The caption is engraved under the picture.
3. Wellcome V0010839, "The imaginary castle of the Countess of Chinchon", watercolour. PDM per the catalogue search. Not seen.
4. **Drawn by us**: the coat of arms. It is a national symbol, so see Open questions on how it may be used.

### A4. "Peruvian dew": the capital where it hardly ever rains, and yet everything is damp · RANK 4 (laugh)

Facts:
1. Darwin anchored at Callao on 19 July 1835 ("We stayed here six weeks"): "A dull heavy bank of clouds constantly hung over the land, so that during the first sixteen days I had only one view of the Cordillera behind Lima." [primary; PD]
2. "It is almost become a proverb, that rain never falls in the lower part of Peru. Yet this can hardly be considered correct; for during almost every day of our visit there was a thick drizzling mist, which was sufficient to make the streets muddy and one's clothes damp: this the people are pleased to call Peruvian dew." [primary; PD]
3. "That much rain does not fall is very certain, for the houses are covered only with flat roofs made of hardened mud; and on the mole shiploads of wheat were piled up, being thus left for weeks together without any shelter." [primary; PD]
4. That drizzle is the garúa of the Lima winter (June to October). The coast is dry because the cold Humboldt current chills the air from below, so a lid of cloud forms but rarely rains. [from memory; standard physical geography] NASA photograph S43-151-159 (August 1991) is captioned "Lima, Peru lies under the clouds just north of the clear coastal area" [institutional: NASA caption via the images API].
5. A July sidelight for The Month Ahead: at the Anniversary of Independence in July 1835, "instead of each regiment displaying the Peruvian flag, a black one with death's head was unfurled." [Darwin; PD]
6. On the hills near Lima Darwin saw "beds of beautiful yellow lilies, called Amancaes". This is the flower shown with Chabuca Granda on the S/ 10 note [via search: BCRP].

Myth check: "It never rains in Lima" is the myth. Darwin corrects it himself. Lima's yearly total is only a few millimetres to a couple of centimetres [from memory: SENAMHI not reachable].

Five tests: (1) Yes. (2) Laugh (rain that the locals call dew; wheat left out on the quay for weeks). (3) Yes. (4) Darwin's journal. (5) Yes. And he was there in July.

Retelling: When Darwin reached Lima in July 1835 he was told it never rains there, yet a drizzle made the streets muddy every day: "this the people are pleased to call Peruvian dew." It was dry enough all the same that houses had mud roofs, and shiploads of wheat sat on the quay for weeks without cover.

Pictures:
1. NASA sts084-727-053 (as A2; seen): the marine cloud deck lying offshore beside the clear city. 5184 × 5276. NASA, not copyrighted.
2. NASA S43-151-159 (STS-43, August 1991; "Lima … lies under the clouds"): the best match for the garúa, but **not downloaded** and its size is not read. NASA, not copyrighted.
3. **Drawn by us**: Darwin's wheat sacks on the mole under a grey lid of cloud.

### A5. Lima's "tapadas": women veiled down to one eye, who made fools of the dandies · RANK 5 (laugh)

Facts (all Fuentes 1866 [primary-period; PD], archive.org `limaorsketchesof00fuen`, pp. 98–101 and the bullfight chapter):
1. The saya (a narrow, plaited outer skirt) and manto (a hood "drawn up to cover the head") were "now things of the past" by 1866.
2. "The manto (hood) so disguised the wearer that even intimate friends could not recognize each other … The gallant who accosted her must have no little self-confidence to endure the sly repartees and biting sarcasms which escaped from the cherry-lips of a lady thus veiled."
3. "But what disappointments often occurred! An elegant figure, a white and well-turned arm, a tiny little foot, the corner of an expressive black eye, were not unfrequently found to belong to a toothless old hag whose other eye was wanting."
4. On bullfight days the Alameda was "animated by the presence of hundreds of tapadas … and many a dandy with great pretensions to wit has been obliged to abandon the field ashamed at the failure of his batteries."
5. It was replaced by the "manto chilena (Chilian mantilla), with which she now veils and disguises herself, but less completely than with the manto."
6. The book has three engravings of the costume: "Veiled lady going to Mass", "Veiled lady in a public garden" and "Lady veiled with the Chilian mantilla" (pp. 99–101).

**Caution:** the same paragraph goes on with racist language about Black women. Quote only the lines given here, and do not print the paragraph whole.

Five tests: (1) Yes. (2) Laugh. (3) Yes: fashion, freedom, the church's disapproval [not checked]. (4) The Fuentes engravings, if they can be fetched. (5) Yes.

Retelling: In old Lima, fashionable women went out as "tapadas", hooded so that only one eye showed, and used their disguise to tease any man bold enough to speak to them. Fuentes warned in 1866 that the dark eye peeping out might belong to "a toothless old hag whose other eye was wanting".

Pictures:
1. **Fuentes 1866 engravings** ("Veiled lady going to Mass" and the others), PD by age. **Not reachable**: the LoC copy's page images are on ia801507 and ia601507 (banned by the brief); the University of California copy `limaorsketcheso00fuenrich` (NOT_IN_COPYRIGHT, 342 images) is on ia902806 and ia802806 (not on the allowlist). Best if another route is allowed.
2. **Drawn by us** from Fuentes's description: a woman in saya and manto showing one eye. Recommended for now.
3. Wellcome L0041399, "A Lady of Lima in her full Dress", from *The Costume of the Inhabitants of Peru* (London: J. Edington, undated; Wellcome work cbttm4yr). Hand-coloured stipple engraving. https://iiif.wellcomecollection.org/image/L0041399/full/max/0/default.jpg, **2672 × 4008**. The licence is CC BY in the images API, while the same book's IIIF manifest (b33522881) says PDM. Credit "Wellcome Collection, CC BY" to be safe. **Seen**: a seated woman in a hooped white skirt with pink bands, a pink bodice, a gold-patterned shawl, and a lace cap. **She is not veiled**, so this is not a tapada. Usable as "how a Lima lady dressed at home". The companion plates L0041400 ("Male inhabitant of Lima of the middle class of society") and L0041401 ("A Female of Lima of the middle Class of Society") were also seen; the album's other 15 plates were not. One of them may show the saya y manto: worth one more look by the picture editor.

### A6. "Jerky" is a Quechua word, and so are condor, puma, llama, guano and pampa · RANK 6 (laugh: a word the reader eats)

Facts (Skeat 1910 dictionary [scholarly; PD] unless marked):
1. JERKED BEEF: "a singular corruption of ccharqui, the S. American name for it, which is a Peruvian word". Prescott: the people's meat "cut into thin slices" became "charqui, the dried meat of the country". The earlier English form was "jerkin beef" (Capt. John Smith: "as drie as their jerkin beefe in the West Indies"). The word comes from "Peruv. ccharquini, to make jerked (or hung) beef". *Jerky* is the later American form [from memory].
2. CONDOR: "Span. condor, corrupted from Peruvian cuntur". Bailey's dictionary of 1731 calls it "a strange and monstrous bird".
3. PUMA: first in English in a 1792 translation of Buffon: "The American animal, which the natives of Peru call puma, and to which the Europeans have given the denomination of lion, has no mane".
4. LLAMA: "according to Garcilasso de la Vega, is a Peruvian word signifying flock"; "But the Peruv. Dict. gives 'llama, carnero de la tierra,' i.e. sheep of the country."
5. ALPACA: "made by prefixing al- (for Arab. al, def. article) to the native Peruvian name paco". So an Arabic "the" sits in front of a Quechua word.
6. GUANO: "Peruvian huanu, dung". In English since the 1604 translation of Acosta.
7. PAMPAS: "From the Peruv. pampa, a plain". Garcilaso "complains that the Spaniards often mispronounced pampa as bamba".
8. COCA: "Peruv. cuca". In English by 1577 (Frampton, *Joyfull Newes*). "Der. coca-ine."
9. Also from Quechua per Skeat: VICUNA (Acosta 1604), GUANACO (huanacu), OCA, INCA, and QUININE (see the myths box). Skeat's *Principles* (1891, §328) lists these 13 together as the "Peruvian word-list" and notes that Quechua "contains no g", so *guano* and *guanaco* are Spanish spellings of *huanu* and *huanacu*.
10. QUINOA (Spanish *quinua*, from Quechua *kinwa*): **not in Skeat**. [from memory] Check the OED or the RAE before print.
11. POTATO is **not** Quechua: it comes from Taíno *batata* (the sweet potato) via Spanish. The Quechua word is *papa*, the word Spanish still uses. [from memory; Skeat 1910 gives potato < Span. *batata*, "a Haytian word"]

Five tests: (1) Yes. (2) Laugh ("you've been eating Quechua"). (3) Yes; it feeds the Games page. (4) Skeat's entries. (5) Yes.

Retelling: When you eat beef jerky you are speaking Quechua, the language of the Incas: it comes from *ch'arki*, dried meat. Condor, puma, llama, pampa and guano came into English from the same language, and "alpaca" even picked up an Arabic "al-" on the way through Spain.

Pictures:
1. **Drawn by us**: a "word tree" from Quechua roots to English leaves.
2. Wellcome V0020900, "A vicunna", etching by P. Mazell (late 18th century, probably for Pennant's *History of Quadrupeds* [from memory]). https://iiif.wellcomecollection.org/image/V0020900/full/max/0/default.jpg, **2715 × 2715**. PDM. **Seen**: a woolly vicuña in profile on a bare plain, captioned "The Vicunna — 136 — N.71". The engraver gave it hooked claws like a dog's (a camelid's toes end in nails and soft pads), which makes a nice caption.
3. Wellcome V0023137, "Zoological Society of London: two llamas", coloured etching; V0021566, "A llama", stipple engraving by Huet the younger. Both PDM. Not seen.

### A7. The Inca's wool: wearing vicuña without leave meant death, and the animals were rounded up by hand, shorn and let go · RANK 7 (gasp)

Facts (Garcilaso, tr. Markham 1871, bk VI ch. VI, pp. 115–118 [PD], unless marked):
1. The royal hunt "was called Chacu. The word means literally to stop or intercept". It was led by the Inca, who "ordered out 20,000 or 30,000 Indians", forming "a great circle of twenty or thirty leagues in circumference".
2. Hunting was otherwise banned, "for the Ynca said that he wanted the game for the people, and not the people for the game."
3. The animals numbered "in some districts … 20,000, 30,000, or 40,000 head". "All the game was taken by hand." "The huanacus and vicuñas were let go, as soon as they had been shorn. An account was kept on the quipus".
4. The wool of the vicuñas "was all reserved for the Ynca … No one else was allowed to wear it on pain of death."
5. Each district was hunted every three years, "because the Indians say that it takes that time for the fleeces of the vicuñas to grow to their full length again".
6. Garcilaso, writing about 1609: "Now it is said that few have escaped the destruction caused by Spanish arquebuses".
7. Today: Peru's vicuñas recovered "after a period of near extinction". "In Peru the vicuña population is now 140,000 and increasing". They are "captured during large scale community based events called 'Chakus'". Peru produces "about 5,500 kg/year" of the fibre, with a "Fiber diameter range 10-15 mic", the highest market price of all special fibres. [institutional: FAO c. 2009, read] Sernanp reports a record 40,700+ vicuñas inside protected areas [institutional, via search; date not seen]. The vicuña is on the coat of arms [via search] and on the S/ 10 note [via search: BCRP].

Five tests: (1) Yes. (2) Gasp (death for wearing the wrong wool; 30,000 beaters). (3) Yes. (4) Garcilaso. (5) Yes; the modern figures need dates.

Retelling: Under the Incas only the ruler could wear vicuña wool, the finest in the world, and anyone else who wore it could be put to death. Every three years tens of thousands of beaters drove the wild vicuñas into a ring, sheared them by hand and set them free, and Peruvian villages still hold the same round-up, the chaccu.

Pictures:
1. Wellcome V0020900, Mazell's "Vicunna" (as A6; seen; 2715 × 2715; PDM).
2. Wellcome V0021448, "Alpacas grazing in Peru", lithograph by P. S. Duval & Co. after Lt Lardner Gibbon, USN (1850s). PDM. Not seen.
3. **Drawn by us**: a diagram of the chaccu ring.

### A8. A steamship carried over the Andes in pieces on mules, which burned llama dung · RANK 8 (gasp; via search only)

Facts (all via search, so to be re-checked):
1. The *Yavari* was ordered by the Peruvian government in 1861 (one source says 1862) through the James Watt Foundry, which subcontracted the hull to Thames Ironworks. It was shipped in kit form and carried by mule over the Andes to Lake Titicaca. [institutional, via search: UK National Historic Ships register no. 2302, https://www.nationalhistoricships.org.uk/register/2302/yavari]
2. It was launched on Christmas Day 1870, and its engine was at first fuelled with llama dung. [press, via search: MercoPress, 26 August 2006]
3. Its sister ship *Yapura* (later BAP *Puno*) followed in 1872–73. [Wikipedia-only/press, via search]
4. The *Yavari* is now a museum ship at Puno. [press, via search]
5. Lake Titicaca lies "at an elevation of 12,507 feet" (3,812 m), "the highest large lake in the world", "More than 120 miles long and 50 miles wide". [institutional: NASA ISS008-E-05649 caption, read via the images API]

Myth check: Titicaca is "the world's highest navigable lake", says the tourist line. NASA's 2020 caption says "one of the highest navigable lakes in the world". Use "one of".

Retelling: In the 1860s Peru ordered a steamship from Britain, had it taken to pieces, and sent it by mule over the Andes to Lake Titicaca, nearly 4 km up. It was launched on Christmas Day 1870, and at first it burned llama dung.

Pictures:
1. NASA iss063e053023 (ISS, 22 July 2020): the whole of Lake Titicaca. https://images-assets.nasa.gov/image/iss063e053023/iss063e053023~orig.jpg, **5568 × 3712**. NASA, not copyrighted. **Seen**: a deep-blue lake in tan altiplano, the small south-eastern basin joined by a strait, a peninsula on the west shore, cloud and snow on the cordillera at upper right. North is roughly up (inferred).
2. NASA ISS008-E-05649 (2003): not downloaded.
3. **Drawn by us**: mules carrying ship plates over a pass. No free photo of the Yavari was found, and a modern photo would be "PERU HERITAGE: check".

### A9. Christ's Last Supper in Cusco Cathedral has guinea pig on the table · RANK 9 (laugh; via search only)

Facts (via search, to be re-checked):
1. A Last Supper by the Cusco painter Marcos Zapata (also recorded as Marcos Sapaca Inca) hangs in Cusco Cathedral. It is usually dated 1753 (one source gives c. 1748). [press/academic, via search: e.g. Zendt, Univ. of Mississippi course paper, span322.olemiss.edu; Atlas Obscura]
2. The main dish is a roast cuy (guinea pig), an Andean food and a traditional sacrificial animal. Guides also say the cup holds chicha (maize beer); that reading is interpretive. [press, via search]
3. One travel blog calls the animal a chinchilla. That is an error.

Retelling: In Cusco Cathedral, Jesus and the apostles sit down to their Last Supper in front of a roast guinea pig. The painter, Marcos Zapata, put a favourite Andean dish on the most famous table in Christian art.

Pictures:
1. **Drawn by us**: the platter only. Recommended.
2. Photographs of the painting: "PERU HERITAGE: check". Under DL 822 art. 144 even a simple modern photograph has its own 70-year right in Peru, so never make one first choice. None was found under PD, CC0 or CC BY on an allowlisted host.

### A10. Fresh fish at 3,400 metres: relay runners carried sea fish up to the Inca's table · RANK 10 (gasp; overlaps the chasqui story, check with researcher F)

Facts:
1. Prescott (1847, bk I ch. 2; PD): the chasquis carried messages "at the rate of a hundred and fifty miles a day". "They frequently brought various articles for the use of the Court; and in this way, fish from the distant ocean, fruits, game, and different commodities from the hot regions on the coast, were taken to the capital in good condition, and served fresh at the royal table." [primary-period secondary; Prescott's footnote source not in the Gutenberg text]
2. Cieza de León (tr. Markham; PD): the Incas "obtained … fish from the Pacific Ocean". [primary-period, Gutenberg #48770]

Myth check: tourist claims such as "fish from the coast in 24 hours" are not in Prescott. Print Prescott's words and not a number of hours.

Retelling: Cusco is more than 300 km from the sea and 3,400 m up, yet the Inca ate fresh ocean fish. Relays of runners passed it from hand to hand, said Prescott, so that it was "served fresh at the royal table".

Pictures: **drawn by us** (a fish in a relay of hands; a map). Guaman Poma's chasqui drawing (www5.kb.dk) was blocked: proxy 502 (see Blocked).

### A11. A dog that is national heritage · RANK 11 (weak; via search only)

1. Ley 27537 (22 October 2001) declared the Peruvian hairless dog ("perro sin pelo del Perú") a breed native to Peru. [primary, via search: peru.justia.com; Andina] Andina also mentions an earlier Ley 25737 (1991). [press, via search: conflicting]
2. The often-repeated rule that coastal archaeological museums must keep a pair of these dogs: [from memory]. NOT confirmed.

Recommendation: drop, or use only as a photo-free one-liner after the law is read.

### A12. (Move to The Month Ahead) A national holiday for one pilot · 23 July

Ley 31822 (El Peruano, 8 July 2023; primary, read) declares 23 July "Día de la Fuerza Aérea del Perú y feriado nacional … en conmemoración al heroico sacrificio del Capitán FAP José Abelardo Quiñones Gonzales". He died in 1941 in the war with Ecuador [from memory]. His remains lie at the Las Palmas air base [Ley 31822, art. 3].

### Myths box (short; each sourced above)

1. **"The Countess of Chinchón was cured by Peruvian bark."** A fable first told by Bado in 1663, 25 years later (Haggis 1941). And the tree's name is misspelt (Skeat 1910).
2. **"Quinine means 'bark' in Quechua."** Doubtful. Skeat only says *kina* "is said to mean 'bark'". Haggis shows that La Condamine's "quina = cloak, hence bark" is not in the vocabularies of 1604 and 1614, which have *quinaay-lliclla* (a small Indian mantle), and that *quina-quina* first named the Peruvian balsam tree, not cinchona.
3. **"It never rains in Lima."** Darwin, July 1835: drizzle almost every day, "Peruvian dew".
4. **"Titicaca is the world's highest navigable lake."** NASA (2020): "one of the highest navigable lakes in the world". NASA (2003): "the highest large lake".
5. **"Potato is a Quechua word."** No: Taíno *batata* via Spanish. The Quechua word is *papa*.
6. **"The 25 coins in the coat of arms' cornucopia stand for 1825."** A popular reading. The law does not say so [via search].
7. Optional: **"Atahuallpa was burned at the stake."** He was garrotted after agreeing to baptism (Prescott 1847). The famous Chappel engraving (A1, picture 2) shows the stake.

---

## PART B: THE TABLE (p. 14), the dated panels

Agent C writes the recipe. This part supplies the two dated panels, as on the Italy p. 14:
1. **The Month Ahead · July 2027** (Part C).
2. **What things cost, in soles** (Part D).

Every number carries its date in print, as the paper is sold for years.

---

## PART C: THE MONTH AHEAD · JULY 2027

### C1. Public holidays in July 2027 (law: DL 713 art. 6 as rewritten by Ley 31822, 2023) [primary]

| Date (2027) | Day | Holiday | Source |
|---|---|---|---|
| 23 July | **Friday** | Day of the Peruvian Air Force, for Capt. FAP José Abelardo Quiñones (Ley 31822, art. 4 of Ley 16126 as amended) | El Peruano NL 2194316-1, https://busquedas.elperuano.pe/dispositivo/NL/2194316-1 |
| 28 July | **Wednesday** | Fiestas Patrias (Independence) | DL 713 art. 6 as rewritten by Ley 31822 |
| 29 July | **Thursday** | Fiestas Patrias | same |
| (6 August) | Friday | Battle of Junín (Ley 31530, El Peruano 26 July 2022), **outside July** | https://busquedas.elperuano.pe/dispositivo/NL/2089960-2 |
| (29 June) | Tuesday | St Peter and St Paul, just before July | DL 713 art. 6 |

Weekdays were computed in Python (G_almanac.py).
- 23 July 2027 falls on a Friday, so Peru gets a long weekend (23–25 July). Wednesday 28 and Thursday 29 July make a two-day midweek holiday.
- Whether Friday 30 July 2027 will be declared a "día no laborable" for the public sector is decided by decree each year: **check El Peruano in June–July 2027** (Open question).
- I did not check whether any law after Ley 31822 (2023) changed the list (Open question).

Full list of national holidays (Ley 31822, complementary provision; read): 1 Jan; Maundy Thursday and Good Friday; 1 May; 7 June (Batalla de Arica y Día de la Bandera); 29 June; 23 July; 28 and 29 July; 6 Aug; 30 Aug (Santa Rosa de Lima); 8 Oct (Combate de Angamos); 1 Nov; 8 Dec; 9 Dec (Batalla de Ayacucho); 25 Dec.

Background, 28 July 1821: San Martín proclaimed independence in Lima's Plaza Mayor. The proclamation was repeated in other squares of the city, and the Act of Independence had been signed on 15 July. [institutional, via search: Congreso PDF "a-mensaje-1821-2.pdf"; Gobierno Regional Pasco; Municipalidad de Miraflores] The proclamation's wording differs between transcriptions. Use the Congreso PDF, https://www3.congreso.gob.pe/Docs/participacion/museo/congreso/files/mensajes/1822-1840/a-mensaje-1821-2.pdf, which was not opened (host not on the allowlist).

### C2. Festivals in July 2027 (dates checked for 2027 where possible)

| 2027 | Festival | Status of source |
|---|---|---|
| Thu 15 – Sun 18 July; **central day Fri 16 July** | Virgen del Carmen, Paucartambo (Cusco): about 19 dance troupes (Qhapaq Ch'unchu, Qhapaq Qolla, Saqra and others); masked dancers on the rooftops | [institutional, via search: TVPerú and Radio Nacional say "del 15 al 18 de julio … El 16 de julio (día central)"]. National Heritage by Resolución Directoral 543/INC of 11 April 2006 [via search]; the mask-making declared heritage by RVM 084-2018-VMPCIC-MC [via search: El Peruano NL 1660804-1]. Congress declared a UNESCO nomination of national interest [via search]; not inscribed as far as found. |
| 16 July | Virgen del Carmen is also kept in many other towns (e.g. Pisac; Lima's Barrios Altos) | [from memory] |
| Sun 25 July | Santiago (St James): in the central Andes the herranza, the marking of cattle with ribbons and songs | [from memory] |
| Sun 25 July | Día Nacional del Pisco (the fourth Sunday of July; 25 July in 2027 by calendar) | [from memory: RM of 1999]; the weekday was computed |
| 28–29 July | Fiestas Patrias; the military parade in Lima is on 29 July | [from memory] |
| just before: 24 June | Inti Raymi, Cusco (outside July) | [from memory] |

### C3. Season

July is mid-winter and the heart of the **dry season in the Andes** (roughly May to September [from memory]): clear blue days, frosty nights in Cusco and Puno, and the best month for trekking and for the vicuña chaccus, which run from May to November [via search: market profile, Ministerio de Agricultura]. On the coast it is the garúa season: grey skies and drizzle in Lima (Darwin, July 1835, see A4).

### C4. Sun (computed; G_almanac.py, NOAA/Meeus algorithm; centre of the sun at −0.833°, flat horizon; Peru time = UTC−5, no summer time)

| Place | Date | Sunrise | Sunset | Daylight |
|---|---|---|---|---|
| Lima (Plaza Mayor, 12.046° S, 77.030° W) | Thu 1 July 2027 | 06:29 | 17:55 | 11 h 26 min |
| Lima | Sat 31 July 2027 | 06:27 | 18:02 | 11 h 35 min |
| Cusco (Plaza de Armas, 13.517° S, 71.979° W) | Thu 1 July 2027 | 06:12 | 17:32 | 11 h 21 min |
| Cusco | Sat 31 July 2027 | 06:09 | 17:40 | 11 h 31 min |

PyEphem (same convention) agrees to the second rounded: Lima 06:29:09 and 17:54:54 on 1 July. Cusco's mountains hide the real sunrise for longer. Days lengthen by about 9–10 minutes over the month.

### C5. Moon phases, July 2027 (computed by Meeus ch. 49 in G_almanac.py; ΔT = 70 s; cross-checked with PyEphem: agreement within 1 minute)

| Phase | Peru time (UTC−5) |
|---|---|
| New moon | Sat 3 July 2027, 22:02 (ephem 22:01) |
| First quarter | Sat 10 July 2027, 13:38 |
| **Full moon** | **Sun 18 July 2027, 10:44** |
| Last quarter | Mon 26 July 2027, 11:54 |
| (next new moon) | Mon 2 August 2027, 05:05 |

Notes:
- The full moon of 18 July grazes the edge of the Earth's outer shadow. My rough calculation gives a penumbral magnitude of about 0.03, which is invisible to the eye. It happens in daytime in Peru, so there is nothing to see. [computed; eclipse catalogues not checked]
- The new moon of 2 August 2027 brings the long total solar eclipse over Spain, North Africa and Egypt [from memory]. It is not visible from Peru, and it is outside July.
- From Cusco the full moon rises at about 17:49 on 18 July [ephem].

### C6. On this day in July (optional fillers)

- 19 July 1835: Darwin's *Beagle* anchored at Callao [primary].
- 15 July 1821: Act of Independence signed in Lima [via search].
- 23 July 1941: Quiñones [from memory; Ley 31822 confirms the commemoration].
- 24 July 1911: Hiram Bingham reached Machu Picchu [from memory]. Bingham died in 1956, so his photographs are PD in Peru from 1 January 2027 (see Part F).
- 28 July 1821: San Martín's proclamation (C1).

---

## PART D: WHAT THINGS COST, IN SOLES (dated; print the date beside every figure)

Suggested heading line: "These were the prices at the end of 2026 …", as in Issue 006.

| Item | Price | Date | Source and tag |
|---|---|---|---|
| **Minimum wage** (Remuneración Mínima Vital, private sector, per month) | **S/ 1,230** (up from S/ 1,130) | from **1 October 2026** | DS 015-2026-TR, art. 1.2, El Peruano 28 Sep 2026 [primary] https://busquedas.elperuano.pe/dispositivo/EX/2559163-1 |
| … second step | **S/ 1,300** (+S/ 70) | by a decree "a emitirse durante el primer semestre del año 2027" | same [primary]. **By July 2027 it may already be S/ 1,300.** Check before print. |
| **US dollar** | US$ 1 = **S/ 3.441** (interbank, monthly average; buy 3.440, sell 3.442) | **November 2026** (updated 3 Dec 2026) | BCRP series PN01207PM [primary] https://estadisticas.bcrp.gob.pe/estadisticas/series/api/PN01205PM-PN01206PM-PN01207PM-PN01235PM/json/2025-1/2026-11 |
| **Euro** | € 1 = **S/ 3.802** | November 2026 | BCRP series PN01235PM [primary] |
| (for comparison) | US$ 1 = S/ 3.747 (Jan 2025); S/ 3.373 (Nov 2025); S/ 3.442 (Oct 2026). € 1 = S/ 3.899 (Nov 2025); S/ 3.856 (Oct 2026) | | BCRP [primary] |
| **Metropolitano** (Lima rapid bus), trunk route | **S/ 3.20** | April–May 2026 | ATU note, 28 April 2026 [primary] https://www.gob.pe/institucion/atu/noticias/1384899-… (full URL in the request log) |
| … feeder plus trunk, integrated | **S/ 3.50** (free transfers within 2 hours) | from 2 May 2026 | same |
| **Metro Line 1** | **S/ 1.50** (half fare S/ 0.75) | 2025–26 | Ositran, via search [institutional, via search]. A Congress note says the ATU ruled out a rise [via search]. ositran.gob.pe was not opened. |
| **Machu Picchu**, Peruvians, residents and Andean Community citizens (2027 promotional fares) | **S/ 64** for most routes; **S/ 112** for Huayna Picchu (3-A), Machupicchu Mountain (1-A) and the Great Cavern (3-C); students and minors S/ 32 or S/ 80; under 3 free | all of **2027** | RM 000434-2026-MC (10 Dec 2026; El Peruano 12 Dec 2026), signed by the Minister of Culture Alberto Ismael Beingolea Delgado [primary] https://busquedas.elperuano.pe/dispositivo/NL/2583207-1 |
| **Machu Picchu**, foreign adults | **S/ 163** (S/ 152 in 2026), including S/ 11 for Sernanp under the unified TuBoleto ticket | from 1 Jan 2027 | **via search only** [institutional, via search: Radio Nacional, "machu-picchu-tarifas-aumentaran-desde-el-1-de-enero-del-2027"; El Peruano notes 301047 and 310269]. The underlying resolution was NOT read. |
| Bus Aguas Calientes – Machu Picchu (Consettur) | US$ 12 one way / US$ 24 return per guides; other sites say more | — | [enthusiast/unverified]. **No official source: leave out.** |
| **Potatoes**, wholesale, Gran Mercado Mayorista de Lima | papa blanca and Yungay **S/ 1.20/kg**; Canchán and peruanita S/ 2.20; huayro S/ 2.80; **papa amarilla S/ 4.30–4.50** (up from S/ 3.30–3.50) | **12 October 2026** | Municipalidad de Lima, Nota de prensa 609-2026-OGCRI-MML [institutional] https://www.gob.pe/institucion/munilima/noticias/1455376-… Potatoes were 32.39% of the market's incoming volume of food, and papa blanca 89.69% of the potato. |
| Inflation, Lima | +0.57% in October 2026; **5.25%** over 12 months | October 2026 | INEI, *Informe Técnico* October 2026 [primary] https://www.inei.gob.pe/media/principales_indicadores/informe-de-precios-octubre2026.pdf. November 2026: +1.08% month, 6.27% year [via search]. |
| "Menú" lunch | **not found** at source | | INEI gives the % change only ("menú en restaurantes 0,3%", Oct 2026). Open question. |
| Stamp (Serpost) | **not found** | | Search found no tariff; serpost.com.pe is not on the allowlist. Open question. |

**Notes and coins**
- The currency is the sol (S/). Before 2015 it was the "nuevo sol"; it replaced the inti in 1991 at 1 sol = 1,000,000 intis [from memory].
- **Notes** of the newest family [institutional, via search: BCRP multimedia pages and Nota Informativa 15 Dec 2023; the BCRP site itself returned a bot page]:
  - S/ 10: Chabuca Granda (songwriter); vicuña and amancaes flower;
  - S/ 20: José María Arguedas (writer); condor and cantuta;
  - S/ 50: María Rostworowski (historian); jaguar and Puya raimondii;
  - S/ 100: Pedro Paulet (rocket pioneer); marvellous spatuletail hummingbird;
  - S/ 200: Tilsa Tsuchiya (painter), issued **15 December 2023**.
  - The S/ 10 and S/ 100 circulated from 2021; the S/ 20 and S/ 50 from 20 July 2022.
  - Older designs remain legal tender [from memory].
- **Coins** [from memory, not checked]: 10, 20 and 50 céntimos; S/ 1, S/ 2 and S/ 5. The 1 and 5 céntimo coins were withdrawn.
- A nice fact: the notes honour writers, artists, a historian and a scientist, and three of the five portraits are of women [via search; editor's call].

---

## PART E: GAMES (p. 15)

### E1. Word search: 19 words (14 × 14 grid; built and checked by G_games.py, random seed 7007; every word appears exactly once)

Words:
- Quechua in English: LLAMA, ALPACA, VICUNA, CONDOR, PUMA, GUANO, PAMPA, COCA, QUINOA, JERKY, INCA, KHIPU, CHASQUI.
- Places: CUSCO, LIMA, ANDES, TITICACA.
- Foods: CEVICHE, POTATO.

The words read in six directions: across, down, backwards, and three diagonals.

```
F Y N L Y K R E J T R A I D
S C C E C T Y C A C N I K H
A C A C I T I T R O D N O C
G P U G H L L A M A K E N K
T U S U D K A C A P L A P A
Y M R A H E H S Y M B A N L
Y A K N C A H C A Y A U N Y
J D F O S U E P A O C O C L
Y O M Q Y V M L N I M A U A
M D U N I A A I V U C D S N
T I C C P N U R P O B N C I
M T H B D Q C I C B B T O M
D E J E L C H P O T A T O B
N E S E K K A M I L C J L D
```

Answer key (row, column of the first letter, direction):
- LLAMA 4,6 across; ALPACA 5,12 backwards; VICUNA 10,9 diagonal up-right; CONDOR 3,14 backwards;
- PUMA 4,2 down; GUANO 4,4 down; PAMPA 11,5 diagonal up-right; COCA 12,9 diagonal up-right;
- QUINOA 12,6 diagonal up-right; JERKY 1,9 backwards; INCA 2,12 backwards; KHIPU 14,6 diagonal up-right;
- CUSCO 8,13 down; LIMA 14,10 backwards; ANDES 10,7 diagonal down-left; TITICACA 3,8 backwards;
- CEVICHE 7,8 diagonal down-left; POTATO 13,8 across; CHASQUI 5,8 diagonal down-left.

Intro line idea: "Nine of these words came into English from Quechua. Which one only pretends?" Answer: POTATO, which is Taíno via Spanish (A6). The page builder may regenerate the grid; keep the word list.

"How to say it" box (simplified, from Skeat 1891 and general knowledge [from memory for the phonetics]):
- ch'arki ≈ CHAR-kee;
- kuntur ≈ KOON-toor;
- chaski ≈ CHAS-kee;
- khipu ≈ KEE-poo;
- Qosqo (Cusco in Quechua) ≈ KOS-ko;
- Rímac ≈ REE-mahk.
- Skeat: Quechua "contains no g".

### E2. Decode the khipu (proposal; agent B has the knot rules)

- **Game:** a drawn khipu with a main cord, four pendant cords (one per village) and one top cord that should hold their total.
- **Knot rules** (agent B to confirm): clusters of single knots for hundreds and tens, a long knot for units 2–9, a figure-eight knot for 1, and an empty space for zero.
- **Task 1:** "How many llamas did each village send?" (e.g. 132, 47, 205, 18).
- **Task 2:** "The top cord says 412, but the four cords add up to 402. Which cord did the khipu-keeper knot wrong?" Make exactly one cord differ by 10 (a missing tens knot) so that there is one answer.
- **Make it:** "Tie your age, or today's date, on a piece of string."
- **Link:** Garcilaso says the vicuñas of the royal hunt were counted "on the quipus … as if it had been tame" (A7). That is a real use to quote beside the game.

### E3. Quiz: 8 questions, answers from this issue's likely stories (page numbers to be filled by the editor)

1. Which snack takes its name from the Quechua for dried meat? **Jerky (ch'arki).** (p. 3)
2. According to Garcilaso, what does "Rímac", the river that gave Lima its name, mean? **"He who speaks."** (p. 3)
3. Which tree grows on Peru's coat of arms? **The cinchona (quina), source of quinine.** (p. 3)
4. How often did the Inca's hunters shear the wild vicuñas? **Every three years.** (p. 3)
5. Is "potato" a Quechua word? **No: Taíno *batata* via Spanish; Quechua says *papa*.** (pp. 3 and 15)
6. How did the Incas keep accounts without writing? **On khipus, knotted cords.** (khipu story)
7. On which two days does Peru celebrate its independence? **28 and 29 July (proclaimed 28 July 1821).** (p. 14)
8. What did Lima's people call the drizzle that Darwin met in 1835? **"Peruvian dew" (garúa).** (p. 3)

Reserve questions:
- How high is Lake Titicaca? **About 3,812 m (12,507 ft), NASA.**
- How far a day did the chasqui relay carry a message, per Prescott? **About 150 miles (240 km).**

### E4. Logic puzzle: "The fish for the Inca" (a chasqui relay; unique solution checked by G_games.py; each of the six clues is needed)

Four runners, Amaru, Waman, Kuntur and Uturunku, ran the four legs of a relay from the coast up to Cusco. Each carried one thing on his leg: a fish, a khipu, a bag of coca leaves or a feather. Who ran which leg, carrying what?
1. The fish came up from the sea, so it was carried on the first leg.
2. Kuntur ran the last leg into Cusco.
3. Amaru ran the leg just before the runner with the feather.
4. Waman carried neither the khipu nor the coca.
5. The khipu was not carried on either of the two middle legs.
6. The coca came on the leg straight after the feather.

**Answer:** leg 1 Amaru (fish); leg 2 Waman (feather); leg 3 Uturunku (coca); leg 4 Kuntur (khipu).

The names are Quechua words: amaru, serpent; waman, falcon; kuntur, condor; uturunku, jaguar [from memory: check with agent B or a dictionary]. Box: "Prescott wrote in 1847 that the chasquis brought 'fish from the distant ocean' to be 'served fresh at the royal table'."

Alternative number puzzle (yupana): a counting tray of 4 rows (units, tens, hundreds, thousands) with pebbles; add two loads of llamas by moving pebbles and "carry" every ten. Present it simply as "a counting board like the yupana drawn by Guaman Poma (c. 1615)". Avoid the disputed theories about how the yupana was used [from memory: there are several]. Guaman Poma's drawing is at www5.kb.dk, which returned a proxy 502 (Blocked).

---

## PART F: THE PICTURE LAW, settled from the primary texts (the brief's "Trap 1" and "Trap 2")

**1. Copyright, Decreto Legislativo 822** (Ley sobre el Derecho de Autor, 23 April 1996). Read on WIPO Lex, https://www.wipo.int/wipolex/en/text/129301, which is the 1996 text; later amendments were not seen. [primary]
- Art. 52: works last "toda la vida del autor y setenta años después de su fallecimiento, cualquiera que sea el país de origen de la obra".
- Art. 53: anonymous works last 70 years from disclosure. Art. 54: collective and audiovisual works last 70 years from publication.
- Art. 56: all terms run "desde el día primero de enero del año siguiente".
- Art. 57: expiry "determina el pase de la obra al dominio público".
- **Art. 144: a photograph "que no tenga el carácter de obra" (a simple photograph) has its own right, and "La duración de este derecho será de setenta años contados a partir del primero de enero del año siguiente a la realización de la fotografía."** So:
  - In July 2027, any photograph *taken* in 1956 or earlier is free of the art. 144 right in Peru.
  - A photograph that is an original *work* runs life + 70 under art. 52.
  - Bingham (died 1956): PD in Peru from 1 January 2027.
  - Martín Chambi (died 1973): protected to the end of 2043. **Do not use.**
  - Modern photographs of anything, including faithful photographs of old paintings, should be treated as protected.
- Art. 145: whoever first publishes an *unpublished* public-domain work gets 10 years of rights. This is rare, but watch for "first publication" archive images.
- Art. 43(e): artworks permanently in streets and squares, and building façades, may be reproduced "por medio de un arte diverso", with the author, title and place given. So **our own drawing** of a public monument is allowed.
- Art. 29 [read earlier]: the State may defend the paternity and integrity of public-domain works. Do not distort them or mis-credit them.
- Transitional provision: works under the old law (Ley 13714) keep any longer term.

**2. Heritage: Machu Picchu photography.**
- The 2025 press note: Dirección Desconcentrada de Cultura Cusco, Nota de Prensa N.º 106-2025, 2 April 2025, in https://www.culturacusco.gob.pe/dmdocuments/transparencia/2025/Abril/Notas_Prensa_Abril_2025.pdf [primary, read]. It rests on **art. 19 of the *Reglamento de Uso Sostenible y Visita Turística para la Conservación de la Llaqta de Machupicchu*** (RM 070-2017-MC, amended by RM 216-2018-MC and later).
- RM 216-2018-MC (El Peruano NL 1657402-1, read): art. 19 ("Objetos y comportamientos no permitidos en la Llaqta") forbids "Realizar filmaciones o fotografías con fines publicitarios", while allowing promotional filming under the Reglamento's procedure. Art. 20: offenders are removed without refund, and legal action may follow. Visitors accept the Reglamento by buying a ticket.
- **Ruling:** these are rules of conduct *at the site* for people taking photographs or filming there, for advertising. They do not make it unlawful to *publish* an existing lawful image. They matter if we commission new photography (do not), or if a modern photo's maker broke them.

**3. Ley 28296** (Ley General del Patrimonio Cultural de la Nación, 2004), read in the Ministry of Culture's 2016 compilation, https://cdn.www.gob.pe/uploads/document/file/560720/marcolegalokversiondigital.pdf.pdf [primary].
- I found **no provision on images or photographs of heritage** in the law as compiled.
- The rules on reproductions concern physical replicas: museum replicas must be labelled as reproductions, and replicas for sale must be marked "réplica".
- Later amendments and the 2006 Reglamento (DS 011-2006-ED) were not read: Open question.

**Practical rule for this issue:**
- (a) Old PD prints, drawings and NASA images are safe.
- (b) Photographs taken in 1956 or earlier are out of art. 144 in Peru. Bingham is fine from 2027; Chambi is not.
- (c) Mark any modern photograph of a Peruvian site or object "PERU HERITAGE: check", and never make it first choice.
- (d) Our own drawings are always allowed, including drawings of public monuments (art. 43(e)).
- (e) The coat of arms and other national symbols: use rules not read (Open question).

---

## Blocked

| Host | Exact URL | What it would have given | Importance (1 = high) |
|---|---|---|---|
| ia600802 / ia800802.us.archive.org (not on the allowlist; not requested) | page images of https://archive.org/details/historyofconques01pres_1 (Prescott 1847 vol. 1) | the engraved portrait of Pizarro, PD, for A1 | 2 |
| ia801507 / ia601507 (banned by the brief); ia902806 / ia802806 (not on the allowlist); not requested | page images of `limaorsketchesof00fuen` and `limaorsketcheso00fuenrich` | Fuentes's 1866 engravings of the tapadas ("Veiled lady going to Mass"), PD, the best picture for A5 | 1 |
| www5.kb.dk (proxy: "CONNECT tunnel failed, response 502") | https://www5.kb.dk/permalink/2006/poma/362/en/text/ | Guaman Poma's drawings (the khipu-keeper with the yupana; the chasqui) for Games and A10 | 2 |
| www.bcrp.gob.pe (Incapsula bot page) | https://www.bcrp.gob.pe/nuevosbilletes.html | official confirmation of the notes and coins in circulation | 2 |
| archive.archaeology.org (WebFetch: ENOTFOUND) | https://archive.archaeology.org/online/features/peru/pizarro.html | a press account of the 1977 find and the 1984 study | 3 |
| not on the allowlist, so not requested | ositran.gob.pe (Metro fare), serpost.com.pe (stamp), consettur.com (bus), leyes.congreso.gob.pe and www3.congreso.gob.pe (law texts; San Martín's proclamation), peru.justia.com (Ley 27537), paperspast.natlib.govt.nz (1894 reports of the Pizarro mummy), Journal of Forensic Sciences (Maples 1989), nationalhistoricships.org.uk (Yavari) | the "via search" items in A1, A8, A11 and Part D | 2 |
| www.gob.pe search and /feriados (JavaScript-only; answered but empty) | https://www.gob.pe/busquedas?term=remuneracion+minima+vital ; https://www.gob.pe/feriados | nothing (worked round via El Peruano) | 3 |

## Open questions

1. **Minimum wage in July 2027:** will the second tranche (S/ 1,300) have been decreed by then? Check El Peruano in June 2027 and print whichever applies, with its date.
2. **Machu Picchu fare for foreigners** (S/ 163 from 1 January 2027): seen via search only. Find the resolution in El Peruano before print.
3. **The menú lunch and the Serpost stamp:** no price found at source. Drop them, or ask another agent with access.
4. **Coins:** from memory only. Confirm from BCRP (the host returned a bot page).
5. **Holidays:** has any law since Ley 31822 (2023) changed DL 713 art. 6? Will Friday 30 July 2027 be a "día no laborable"? Check in mid-2027.
6. **Paucartambo 2027 programme** (15–18 July is the usual pattern): confirm with the Municipalidad de Paucartambo or DDC Cusco nearer the time.
7. **Pizarro:** the wording of the 1661 inscription and the year the "mummy" went on show (1891?). The cathedral museum or the Maples 1989 paper should settle both.
8. **Quinoa** etymology: check the OED or the RAE. And the Quechua meanings of the puzzle's names (amaru, waman, kuntur, uturunku).
9. **National symbols:** are there rules on reproducing the coat of arms (e.g. Ley 31194? not checked)? If so, a drawing may still need care.
10. **Wellcome V0048080:** the dating of the copy (c. 1930) and of the fresco (possibly c. 1850). Re-read the record before writing the caption.
11. **Costume of the Inhabitants of Peru** (Edington, London): 15 plates not viewed; one may show the saya y manto. The picture editor can check the IIIF manifest https://iiif.wellcomecollection.org/presentation/v2/b33522881.
12. **NASA S43-151-159** (Lima under cloud, 1991): download and check its size if A4 runs with a photo.
