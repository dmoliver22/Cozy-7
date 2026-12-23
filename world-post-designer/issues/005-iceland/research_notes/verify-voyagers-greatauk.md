# Issue 005 Iceland: second-round check. Page 10 (the hermits, the settlers, Guðríður), page 13 (the last great auks, the pufflings), page 14 (the shark)

Tags as in the first-round ledgers: [primary] · [institutional] · [scholarly] · [press] · [Wikipedia-only] · [enthusiast/unverified]; "via search" = seen only in a search-engine summary, page not opened (wording to be re-checked). "[our translation]" = translated by this checker. Verifier V6. Downloads (untrusted data) are in /tmp/claude-0/s/504754327388/scratchpad/issue005/v6/ ; request log: requests.log there.

## Method and limits

- 35 curl requests (log above): 33 answered 200, but 4 of those 200s were PMC reCAPTCHA pages ("Checking your browser"), not articles; 1 refused by the proxy (idp.nature.com); 1 answered 403 with a Cloudflare Turnstile bot check (timarit.is). No 429. Plus 8 web searches.
- Read directly: Reeves, *The Finding of Wineland the Good* (1890), the OCR text (hOCR search text with its page index) and three page images (plates 51 and 55, the title verso); *Ootheca Wolleyana* vol. II (1905–07), OCR text and three plates (Tabb. XIV–XVI); Helgason et al. 2001 (PMC1274484) in full; Heimaslóð (heimaslod.is) pages *Pysjur*, *Lundi*, *Fiska- og náttúrugripasafnið* as raw wikitext; Met Open Access API (search "Audubon"; object 918311). Landnámabók's sailing distances were re-read in the first-round downloads already on disk (R4's archive.org texts of *Origines Islandicae* vol. 1 and Ellwood 1898), with no new request.
- **Blocked, and not routed around (brief's rule):**
  - www.nature.com redirected the Kuitems paper to idp.nature.com, which the proxy refused.
  - pmc.ncbi.nlm.nih.gov served a reCAPTCHA on 3 of 4 article pages (PMC1287529, PMC11625576, PMC5485528 twice, the last 8 minutes apart). Its search pages worked.
  - timarit.is answered every request with a "Security check" page ("Varið með Cloudflare Turnstile").

---

## 1. L'Anse aux Meadows and 1021 (Kuitems et al. 2021) — NOT FOUND (paper unreachable)

- **Claim (ledger C4):** three pieces of wood from three trees, cut with metal blades, felled in 1021, 28 years after the AD 993 radiocarbon spike; season "determined from the cells at the bark edge"; species "fir and juniper".
- **What I could reach:**
  - Nothing of the paper itself. https://www.nature.com/articles/s41586-021-03972-8 → 303 to https://idp.nature.com/authorize?response_type=cookie&client_id=grover&redirect_uri=… → proxy "connect_rejected, HTTP 403".
  - A PMC copy exists: PMC8770119, seen in search results only. I did not try it: it is another route to the same file, and PMC was showing reCAPTCHAs anyway.
- **Via search only** (University of Groningen release, rug.nl; NPR, 21 Oct 2021), wording to be re-checked:
  - "each of the three wooden objects exhibited this signal 29 growth rings (years) before the bark edge". Counting the 993 ring as the first, ring 29 is 1021, so this agrees with the ledger's "28 years after 993".
  - NPR says four pieces were examined.
  - A search summary attributes to the paper's text that items 4A 59 E3-1, 4A 68 E2-2 and 4A 68 J4-6 come from different trees.
  - Season of felling, species per piece, and the authors' own hedges: **not seen**.
- **Verdict:** unsettled. Print only what the ledger already hedges: "a study published in 2021 found that wood cut with metal blades at L'Anse aux Meadows came from trees felled in 1021". Leave out the seasons and species.
- **For the editor:** either allow PMC8770119, or have a person read the Nature page in a browser.

---

## 2. Guðríður: the Flateyjarbók plate, the translation, the sailing days

### 2a. The plate of Flateyjarbók col. 288 — FOUND, fetched, looked at

- **Which plate it is.** Reeves's plate **55** shows the top half of **Flateyjarbók column 288**. It is the last column of *Grænlendinga þáttr*, and it contains "Síðan varð Guðríðr nunna ok einsetukona".
  - Archive.org file `winelandthegood00reevrich_0227.jp2` (OCR leaf 226). It sits immediately after Reeves's printed text of col. 288 (p. 158).
  - The column number "288" is pencilled at the top of the leaf.
- **What it shows** (zoomed):
  - A greyish photograph of one half-column of Gothic book-hand on stained vellum, 27 lines.
  - Line 1 begins "þau urðu þaðan í frá nema ills. Nú er at segja frá því er [Karlsefni bjó skip sitt]", matching Reeves's line 1.
  - Line 15 has "keypti hann glaumbæiar lond".
  - Lines 19–21 read, with abbreviations: "…lata gera kirkiu i Glaum|bæ· siðan uarð g[uðríð]r nunna ⁊ einsetu kona ⁊ var þar meðan…". This is the line to point to with a callout.
  - The column ends "…er nú er nökkut orði á komit". After it comes a paler last line, a rubric, which I cannot read. Reeves says the sub-titles are written in red in the manuscript.
  - A single word is written in the left margin at about line 8 (not read).
  - "55." is printed at the lower left of the plate.
- **Format** [primary: Reeves p. 102]. Reeves divided "each column of the Flatey Book text into two parts… each page of this phototypic reproduction represents one-fourth of the page of the original", "in order to preserve the text in its actual size". So **the plate is actual size**. He also notes: "The hand, which is the same throughout, is that of John Thordsson" (the priest Jón Þórðarson).
- **The firm.** The title verso reads "*Plates by Pacht and Crone, Copenhagen*". I read the page image; the OCR's "Parhl and Crow" is wrong, which settles the ledger's query.
- **Files:**
  - `/tmp/claude-0/s/504754327388/scratchpad/issue005/v6/reeves_flateyjarbok_col288_plate55_full.jp2`: the original archive.org JP2, **2014 × 3054 px**, 300 ppi, whole book page.
  - `…/reeves_flateyjarbok_col288_plate55_full.jpg`: the same as a JPEG.
  - `…/reeves_flateyjarbok_col288_plate55_platecrop.jpg`: the photograph alone, **1561 × 1810 px** (about 130 × 150 mm at 300 dpi; actual size).
  - Source: https://ia801801.us.archive.org/zipview.php?zip=/14/items/winelandthegood00reevrich/winelandthegood00reevrich_jp2.zip&file=winelandthegood00reevrich_jp2/winelandthegood00reevrich_0227.jp2 ; item https://archive.org/details/winelandthegood00reevrich
- **Credits and licence.**
  - Creator: phototype by Pacht & Crone, Copenhagen, for A. M. Reeves (d. 1891), published London 1890. Manuscript: Flateyjarbók, written by Jón Þórðarson (late 14th century; date from memory).
  - Licence: public domain. Published 1890, a faithful photographic reproduction of a 2D manuscript; archive.org marks it "NOT_IN_COPYRIGHT".
- **Runner-up, also fetched: plate 51 = Flateyjarbók col. 286, top half** (file `_0219.jp2`). It has Snorri's birth and the cradle scene. Readable on it:
  - "Í þann tíma fœddi Guðr[íðr] sveinbarn kona Karlsefnis ok hét sá sveinn S|norri"
  - "…en Guðr[íðr] sat í durum inni með vöggu Snorra sonar síns. Þá bar skugga í dyrnar ok gekk þar inn kona í svörtum námkyrtli…"
  - "286" is pencilled at the top. A diagonal crease or crack in the vellum runs across the right-hand side of the text block.
  - Files: `…/reeves_flateyjarbok_col286_plate51_full.jp2` / `_full.jpg` (**2014 × 3054 px**) and `…/reeves_flateyjarbok_col286_plate51_platecrop.jpg` (**1443 × 2055 px**). Same licence.
  - (Leaf `_0220` is the lower half of col. 286, with a large decorated initial "N". It has a "Reese Library of the University of California" stamp in the page margin, outside the plate. Plates 51 and 55 have no stamp.)

### 2b. Reeves's English against the ledger — CONFIRMED, with three small corrections

Each passage below was checked word for word against the OCR. Page numbers are Reeves 1890's.

- CONFIRMED p. 31 (Eiríks saga): "Gudrid was the name of Thorbiorn's daughter. She was the most beautiful of her sex, and in every respect a very superior woman."
- CONFIRMED pp. 34–35 (Eiríks saga), the seeress scene, every quoted sentence:
  - "Although I am neither skilled in the black art nor a sibyl… Warlocks."
  - "This is an incantation… for that I am a Christian woman."
  - "Gudrid then sang the song, so sweet and well…"
  - "Thou shalt make a most worthy match here in Greenland… than I have power clearly to unfold."
- CONFIRMED pp. 71–72 (Flatey Book), Thorstein sitting up, from "Then Thorstein Ericsson sat up, and exclaimed: 'Where is Gudrid?' Thrice he repeated the question…" to "…and there thou shalt die."
- CONFIRMED p. 72 (Flatey Book): "assembled a company of sixty men and five women". The cattle sentence continues "…as it was their intention to settle the country, **if they could**"; the ledger stops short of the last three words.
- CONFIRMED p. 72 note 1: "'ganga suðr,' go to the South; an expression employed here, doubtless, as in many other places in Icelandic sagas, to signify a pilgrimage to Rome."
- CONFIRMED p. 73: "It was at this time that Gudrid, Karlsefni's wife, gave birth to a male child, and the boy was called Snorri."
- CONFIRMED pp. 73–74: the cradle scene, from "Gudrid was sitting within, in the doorway, beside the cradle of her infant son, Snorri" to "whereupon the woman vanished". Reeves prints "namkirtle (70)" with a note marker.
- CONFIRMED p. 50 (Eiríks saga): "Snorri, Karlsefni's son, was born the first autumn, and he was three winters' old when they took their departure."
- CONFIRMED p. 52: "His mother believed that he had made a poor match, and she was not at home the first winter. However, when she became convinced that Gudrid was a very superior woman, she returned to her home, and they lived happily together."
- CONFIRMED p. 77: "After Karlsefni's death, Gudrid, together with her son, Snorri, who was born in Wineland, took charge of the farmstead; and when Snorri was married, Gudrid went abroad, and made a pilgrimage to the South, after which she returned again to the home of her son, Snorri, who had caused a church to be built at Glaumbœr. Gudrid then took the veil and became an anchorite, and lived there the rest of her days."
  - **CORRECTED:** Reeves spells it **Glaumbœr**, not "Glaumbær", if quoted exactly.
- CONFIRMED p. 12 (Kristni saga): "he also found men on a wreck at sea, wherefore he was called Leif the Lucky [Leifr hinn heppni]".
- CONFIRMED p. 14 (Codex Frisianus): "his father, Eric, said that one account should balance the other, that Leif had rescued the ship's crew, and this that he had brought the trickster to Greenland."
- CONFIRMED p. 52: the genealogy ends "…the father of Herra Hauk the Lawman."
- **CORRECTED, p. 77, the house-neat sale.** Reeves's words are "I will give thee half a 'mörk' in gold for it". The ledger's "half a mark of gold" is a paraphrase, fine as one but not as a quotation. Reeves notes "MS. half".
- **CORRECTED, the Old Norse of col. 288, Reeves p. 158.** Reeves prints "ok hafði hann þá látit **gøra** kirkju í **Glaumbœ**". The ledger has "gera" and "Glaumbæ".
  - The rest of the ledger's transcription matches: "Síðan varð Guðríðr nunna ok einsetukona, ok var þar meðan hon lifði."
  - [our translation]: "Then Guðríður became a nun and an anchoress, and stayed there for as long as she lived."
- Old Norse of col. 286 (Reeves p. 154) confirmed: "Í þann tíma fœddi Guðríðr sveinbarn, kona Karlsefnis, ok hét sá sveinn Snorri." [our translation]: "At that time Guðríður, Karlsefni's wife, gave birth to a boy, and the boy was called Snorri."
- Copyright: Reeves's English (1890) and his Old Norse texts are public domain; quote at length.

### 2c. Sailing days (*dœgr*) from the texts, for the drawn map — CONFIRMED (ledger C9.8), with additions

**What a *dœgr* is.** Reeves's note 46, pp. 173–174, quotes *Rímbegla*: "In the day there are two 'dœgr'; in the 'dœgr' twelve hours." He adds that the Landnámabók figures "have led many writers to the conclusion, that the word 'dœgr' may also indicate a longer period than twelve hours, and possibly the same as … a day of twenty-four hours". He works out "approximately one hundred and eight miles" for a dœgr's sail from the Norway–Iceland run [primary, PD].
- The translators already disagree: Ellwood says "seven half-days"; *Origines Islandicae* says "seven days' [24 hours']".
- **On the map, print "dœgr" with a one-line explanation, not hours.**

| Crossing | dœgr | Source passage |
|---|---|---|
| Stad (Norway) → Horn (east Iceland) | 7 | Landnámabók I.1, Hauksbók text, OI vol. 1 p. 14: "Svá segja vitrir menn, at ór Norege frá Staðe sé vii dœgra sigling til Horns á austanverðo Íslande". OI's English: "seven days' [24 hours'] sailing west to Horn". Ellwood 1898, Pt I ch. 1: "seven half-days' sailing to Horn, in eastern Iceland". Reeves p. 173: "seven 'dœgra-sigling'". |
| Snæfellsnes → Hvarf (Greenland) | 4 | Same passage: "en frá Snæfellznese iiii dœgra sigling til Hvarfs á Grœnalande". OI: "But from Snowfellsness, where it is shortest, there is four days' sailing to Cape Wharf in Greenland." |
| Reykjanes → Jölduhlaup (Ireland) | 3 / 5 / 8 | OI p. 15, Hauksbók: "þriggja dœgra haf" (three). OI's English emends it: "eight [MS. three] days' sea to Mare's leap in Ireland". Ellwood (Sturlubók): "five days' main". Reeves: "five [some MSS. have three]". **Manuscripts disagree: draw no number, or give "3–5" with a note.** |
| Langanes → Svalbarði (in Hafsbotn) | 4 | OI p. 15: "fiogorra dœgra haf til Svalbarða norðr í Hafsbotn". OI: "four days' sea to Swal-bard north in Sea-bottom". |
| Kolbeinsey → the wastes of Greenland | 1 | OI p. 15: "En dœgr-sigling es til Óbygða á Grœnalande ór Kolbeinsey í norðr." OI: "one day's sailing to Greenland out of Colbansey in the north". |
| Ireland → Hvítramannaland ("Ireland the Great") | 6 | Landnámabók, quoted by Reeves p. 11: "it is said to be six 'dœgra' sail west of Ireland". Legend: do not draw it as a real place. |
| Norway (Møre) → Eyrar (Iceland), Þórarinn Nefjólfsson | 8 | *Óláfs saga helga*, quoted by Reeves p. 173: "he sailed in eight 'dœgr' to Eyrar in Iceland, and went at once to the Althing", and "I parted with King Olaf … four nights ago". Reeves: "this could not have been a normal voyage". A record run, good for a caption. |
| Bjarni, Iceland → lost → Greenland (Grænlendinga saga) | 3 days + "many" + 1 + 2 + 3 + 4 | Reeves pp. 63–64: "sailed for three days, until the land was hidden by the water… thus it lasted for many 'dœgr.'… sailed that 'dœgr' through before they saw land" (the first land, level and wooded); "They sailed for two 'dœgr' before they saw another land" (flat and wooded); "for three 'dœgr,' when they saw the third land; this land was high and mountainous, with ice-mountains upon it"; "They sailed now for four 'dœgr,' when they saw the fourth land", which was Greenland, where he landed at his father's cape. |
| Leifr, Markland → Vínland (Grænlendinga saga) | 2 | Reeves p. 65: "sailed away upon the main with north-east winds, and were out two 'dœgr' before they sighted land". |
| Karlsefni, Bear Island(s) → Helluland (Eiríks saga) | 2 | Reeves p. 42: "Thence they bore away to the southward two 'dœgr'". Hauksbók: "Þaðan sigldu þeir II dœgr í suðr". AM 557 (p. 43 n. 1): "They were out two 'dœgr'". |
| Karlsefni, Helluland → Markland | 2 | Reeves p. 43: "Then they sailed with northerly winds two 'dœgr'". Both manuscripts agree. |
| Karlsefni, Markland → Kjalarnes | 2 / unstated | AM 557 (Reeves p. 43 n. 3): "Then when two 'dœgr' had elapsed, they descried land". Hauksbók: "sailed southward along the land for a long time". |

- **What the sagas do NOT give:**
  - No *dœgr* for Iceland → Greenland in Eiríks saga. Eiríkr's own crossing is given without a number.
  - No *dœgr* for Greenland → Helluland on Leifr's voyage.
  - No Greenland → Vínland total.
  - Do not add the legs together on the map as if they were one voyage. Reeves himself says the saga distances "seem in many cases to be much greater than is reconcilable with our knowledge of the actual distances traversed".

---

## 3. DNA and the settlement

### 3a. The ancestry figures

- **Earlier study, mtDNA — CONFIRMED and refined** [scholarly, read in full]. Helgason A, Hickey E, Goodacre S, Bosnes V, Stefánsson K, Ward R, Sykes B, "mtDNA and the islands of the North Atlantic: estimating the proportions of Norse and Gaelic ancestry", *Am J Hum Genet* 68 (2001) 723–737, https://pmc.ncbi.nlm.nih.gov/articles/PMC1274484/
  - Abstract: "the ancestral contributions of mtDNA lineages from Scandinavia to the populations of Iceland, Orkney, the Western Isles, and the Isle of Skye are 37.5%, 35.5%, 11.5%, and 12.5%, respectively."
  - Table 4, Iceland: Scandinavian .375 (95% CI .215–.570), Gaelic **.625 (.430–.785)**.
  - The text: "the Icelanders have a similar proportion of Scandinavian mtDNA ancestry to that of the Orkney islanders, indicating that the majority of Icelandic matrilines originated from the British Isles."
  - So the ledger's "about 62%" is 62.5%, but the uncertainty is wide (43–79%). **Print "most of the female line, perhaps three in five"** rather than a bare 62%.
  - Sample: modern Icelanders, not skeletons.
- **Earlier study, Y chromosome — CONFIRMED only as cited.** The 2001 paper's introduction: "a majority of the female settlers may have originated from the British Isles, whereas ∼80% of male settlers were Scandinavian (Helgason et al. 2000b, 2000c)". The 2000 paper itself (PMC1287529, "Estimating Scandinavian and Gaelic ancestry in the male settlers of Iceland", AJHG 67:697–717) returned a reCAPTCHA. **CORRECTED:** use "about 80%", the authors' own summary, not the ledger's "75%" from Wikipedia.
- **Ebenesersdóttir et al. 2018 (*Science* 360:1028) — NOT FOUND in a readable copy.** PMC search: "No results were found"; it shows only a PubMed citation match. science.org is not on the allowlist. The settlers 56% / Icelanders today 70% Norse figures remain [Wikipedia-only]. If printed, say "a 2018 study of 27 ancient skeletons", and have the figures checked against the paper before print.

### 3b. The landnám tephra — CORRECTED (caution)

- **Via search, scholarly PDFs** (Edinburgh, JCU repository and others; wording to be re-checked):
  - Tephra "dated to AD 871 ± 2 in GRIP (Grönvold et al., 1995) and 877 ± 4 in GISP2 (Zielinski et al., 1997)".
  - Later work by the same group (Schmid et al. 2017, "Tephra isochrons and chronologies of colonization", *Quaternary Geochronology* 40:56–66) and papers after it use **AD 877 ± 1** for the Landnám tephra layer.
  - I could not open any of these. My understanding, not from a source read here: the shift follows the revised Greenland ice-core chronology of 2015.
- **Verdict:** "871 ± 2" is the original 1995 ice-core date and the name of the Reykjavík exhibition. It is no longer the only, or the latest, figure. Print "a layer of ash that fell in the 870s" (or "about 877"), and the exhibition name as a name.

---

## 4. The great auks

### 4a. Thomas et al. 2017 (PMC5485528) — NOT FOUND (reCAPTCHA twice)

- **Via search only** (abstract snippets; wording to be re-checked):
  - The authors compared mitochondrial genomes from the last two birds' organs (Natural History Museum of Denmark) with five candidate skins, in Bremen, Brussels, Kiel, Los Angeles and Oldenburg.
  - The study "partially solves" the question of where the skins went.
  - Snippets give the birds as "collected in June 1844".
- The match to Brussels, and how the paper tells the 1844 killing: **not seen**.
- The 2025 Cavill et al. paper (Cincinnati) was not reachable either (academic.oup.com is not on the allowlist).
- **Verdict:** keep the ledger's wording with its year hedges ("DNA studies published in 2017 and 2025"). Do not quote the paper.

### 4b. Iceland's great auk, 1971 — PARTLY (via search only); timarit.is blocked

- https://timarit.is/page/4259086 → 403 "Öryggisathugun / Security check … Cloudflare Turnstile". The Morgunblaðið pages of 1971 were not tried: the host is the same.
- **Via search** (search summaries of the same timarit page: *Náttúrufræðingurinn* 1995, p. 68, article by **Ævar Petersen**):
  - The bird was bought at a **Sotheby's** auction in London in 1971 for **£9,300**.
  - The money was raised by **public collection in four days**.
  - The bird was Icelandic in origin and had belonged to the Danish **Count Raben's family since 1821**.
  - It is held by the Icelandic Institute of Natural History (now Náttúrufræðistofnun Íslands).
- A Náttúruminjasafn Íslands exhibition handout (nmsi.is, not reachable) reportedly says it was bought at auction in London in 1971 with money the nation gave in a collection of a few days, and that it is the only great auk in Iceland.
- **Not found:** the auction date; who bid in the room; the hammer price against the total (the £9,000 vs £9,300 conflict stays open); where it is on show.
- **Confirms, though via search:** it is not one of the 1844 pair (Raben, 1821). This agrees with Grieve 1885 [primary, in the first-round ledger].

---

## 5. Great-auk pictures

### 5a. *Ootheca Wolleyana*, vol. II — FOUND: eight colour lithographs of great auk eggs (Tabb. XIV–XXI), three fetched

- **The item.** archive.org id `oothecawolleyana02wollfo` is **vol. II, Parts III–IV (1905–1907)**, not 1864. Archive.org's "date: 1864" is the date of Part I. https://archive.org/details/oothecawolleyana02wollfo ; scanned at 400 ppi by Smithsonian Libraries; "NOT_IN_COPYRIGHT".
- **The plates, from the List of Plates and the text** [primary]:
  - Tabb. XIV–XX are eggs of *Alca impennis*, two views of each egg.
  - Tab. XXI shows coloured plaster casts.
  - Newton: "the Plates executed by him [Mr. Grönvold] (Tabb. xiv.—xxi.) are unsurpassed by any that have appeared".
  - Each plate is signed "**H. Grönvold, pinx.**" (lower left) and "**Bale & Danielsson, Ltd. lith.**" (lower right), and titled "Ootheca Wolleyana Tab. XIV" etc. (top right; all three zoomed). The plates are printed sideways on the page; my JPEGs are turned upright.
- **Licence.** Henrik Grønvold (1858–1940, dates from memory: check) and Bale & Danielsson, London, 1905: public domain. Published before 1931 (US), and the artist died more than 70 years ago (UK, EU, Iceland).

**Tab. XIV = § 4832: "Eldey, Iceland, 1835?"**
- Catalogue entry: "From Mr. D. Barclay Bevan, 12 December, 1846, through Mr. Gould… for twenty-eight shillings". This is Wolley's own first great auk egg.
- Seen: two views of one egg, upright, blunt end up. Cream ground with heavy chestnut-to-dark-brown blotches and long wandering hair-lines, and paler grey-brown under-markings. At full size the lithographic stipple is visible.
- Each egg is about 1,120 × 1,670 px.
- Files: `/tmp/claude-0/s/504754327388/scratchpad/issue005/v6/ootheca_wolleyana_tabXIV_greatauk_egg_full.jpg` (**3645 × 2053 px**) and `…_leaf0409.jp2` (original, 2053 × 3645).
- Source: https://ia601904.us.archive.org/zipview.php?zip=/26/items/oothecawolleyana02wollfo/oothecawolleyana02wollfo_jp2.zip&file=oothecawolleyana02wollfo_jp2/oothecawolleyana02wollfo_0409.jp2
- **Best for page 13:** an egg from Eldey, bought by the man who later went to Iceland to find the last birds.

**Tab. XV = § 4833: "Eldey, before 1837?"**
- Catalogue entry: "From Mr. J. P. Wilmot, 23 March, 1856".
- Seen: a pale yellow-cream egg with black-grey blotches clustered at the blunt end, and ochre-olive scrawls.
- File: `…/ootheca_wolleyana_tabXV_greatauk_egg_full.jpg` (**3645 × 2053 px**); original `…_leaf0411.jp2`.

**Tab. XVI = § 4834: "Eldey, 1841?"**
- Catalogue entry: "From Mr. Calvert, September, 1860".
- Seen: a plain buff egg with sparse small grey and brown spots. The title runs close to the top edge of the scan.
- File: `…/ootheca_wolleyana_tabXVI_greatauk_egg_full.jpg` (**3645 × 2053 px**); original `…_leaf0413.jp2`.

**Not fetched:** Tabb. XVII–XX (§§ 4835–4837, "Newfoundland Seas?", Lord Lilford's eggs) and XXI (casts). Files `_0415`, `_0417`, `_0419`, `_0421`, `_0423` in the same zip.

**Caption caution:** every provenance carries Newton's own "?". Write "an egg believed to come from Eldey", not "from Eldey".

### 5b. A great auk print (the bird) — NOT FOUND on an allowed host

- **Met:**
  - Search v1.1 "great auk": 0 hits (first round).
  - "Audubon": 30 objects with images. Sample 918311 is a Havell *Birds of America* plate (pl. 80, *Prairie Titlark*, 1830, hand-coloured etching and aquatint, isPublicDomain true; gift of Dr. and Mrs. Michael and Elyn Stubblefield, 2024).
  - No Great Auk (pl. 341) is in the Met's searchable images. Image host not requested.
- **Gutenberg** search "auk": nothing usable. Sambourne's Gairfowl (574 × 1020 px) stays the best picture of the bird we have seen.
- **For the publisher** (Commons, names from the first-round ledger, unseen): File:PinguinusImpennus.jpg (Audubon pl. 341; Audubon d. 1851, Havell d. 1878); File:Keulemans-GreatAuk.jpg (J. G. Keulemans, d. 1912); File:Alca Impennis by John Gould.jpg (Gould d. 1881). Audubon's pl. 341 is also in the National Gallery of Art's Open Access (CC0), but nga.gov is not on the allowlist.

---

## 6. The Greenland shark (Nielsen et al. 2016) — NOT FOUND (abstract unreachable)

- **Tried:**
  - science.org and pubmed.ncbi.nlm.nih.gov are not on the allowlist.
  - oceanservice.noaa.gov is not on the allowlist.
  - A domain-restricted search found nothing on www.usgs.gov or pubs.usgs.gov.
  - PMC has no copy of the paper; the PMC papers that cite it (e.g. PMC12770505, PMC7540863) were not opened (reCAPTCHA).
- **Via search** (secondary wording in PMC papers): "as long as 392 ± 120 years"; "at least 272 years and potentially over 400 years".
- **Verdict:** keep the ledger's hedged figures ("at least 272 years"; "392 ± 120" for the largest of 28 females). Cite "Nielsen et al., *Science*, 2016"; quote nothing.

---

## 7. The pufflings of Heimaey — PARTLY

**Heimaslóð** (the Vestmannaeyjar encyclopedia), https://heimaslod.is/index.php/Pysjur and https://heimaslod.is/index.php/Lundi (section "Lundapysjur"), read as raw wikitext. Modern text in copyright: paraphrase plus a few words.
- When the pufflings leave their burrows in August, the town's lights draw them in "hundruðum saman" ("by the hundred" [our translation]), and they land on hard streets and in dark gardens, "stundum eru kettir á sveimi" ("sometimes there are cats on the prowl" [our translation]).
- In the evenings in August, children go round the town with cardboard boxes ("pappakassa") gathering the lost pufflings, often "tíu pysjur eða meira" each ("ten pufflings or more" [our translation]).
- The birds spend the night indoors, and early next morning the children carry the boxes to clean water at the Eiði, Höfðavík or Ofanleitishamar and swing each bird high into the air so that it takes wing out to sea.
- The puffin page adds: puffins lay one egg; the puffling leaves the burrow at about 45 days old.
- **This confirms the plan's "August nights, children, cardboard boxes, the cliffs."**

**Not on Heimaslóð:** who runs the rescue, since when, and counts. Searches for "pysjueftirlit*" and "Sæheimar" found only the aquarium's history.
- The aquarium was founded 1964 and renamed Sæheimar in 2010; its directors are listed, among them Margrét Lilja Magnúsdóttir.
- No puffling work is mentioned.

**Via search only** (press; none on the allowlist):
- The count is known as the "Puffling Patrol" / *Pysjueftirlitið*, where finders weigh and log their birds online (Science News).
- The Sea Life Trust's Beluga Whale Sanctuary on Heimaey runs a puffin hospital (its own page; the season is not dated).
- Náttúrustofa Suðurlands lists *Pysjueftirlitið* in its 2025 annual report, p. 9 (content not seen).
- Counts: **7,627 in 2019** (HuffPost); 2024: "more than 4,200" (Science News) against "more than 3,000" (National Geographic), so they conflict.

**Verdict:**
- The tradition is CONFIRMED.
- Organiser, start year and counts are NOT CONFIRMED from a source we can cite.
- Print the box without numbers, or with "thousands in a good year" only after someone reads the Náttúrustofa Suðurlands or Puffling Patrol figures directly.

---

## Pictures fetched (all looked at; full-size files in /tmp/claude-0/s/504754327388/scratchpad/issue005/v6/)

| File | Pixels | Creator, date | Licence basis |
|---|---|---|---|
| reeves_flateyjarbok_col288_plate55_full.jp2 / _full.jpg | 2014 × 3054 (page) | Pacht & Crone phototype for Reeves, 1890; MS by Jón Þórðarson | PD: 1890, faithful reproduction of a 2D manuscript |
| reeves_flateyjarbok_col288_plate55_platecrop.jpg | 1561 × 1810 (plate only, actual size) | same | same |
| reeves_flateyjarbok_col286_plate51_full.jp2 / _full.jpg | 2014 × 3054 | same | same |
| reeves_flateyjarbok_col286_plate51_platecrop.jpg | 1443 × 2055 | same | same |
| ootheca_wolleyana_tabXIV_greatauk_egg_full.jpg (+ _leaf0409.jp2) | 3645 × 2053 | H. Grønvold pinx., Bale & Danielsson lith., 1905 | PD: published 1905; artist d. 1940 |
| ootheca_wolleyana_tabXV_greatauk_egg_full.jpg (+ _leaf0411.jp2) | 3645 × 2053 | same | same |
| ootheca_wolleyana_tabXVI_greatauk_egg_full.jpg (+ _leaf0413.jp2) | 3645 × 2053 | same | same |

Previews (`*_prev.jpg`) are in the same folder. `reeves_0008_titleverso_scale2.jpg` is the title verso, the evidence for the Pacht & Crone credit.

## Blocked

| Host / URL | What it would have given | Importance |
|---|---|---|
| idp.nature.com, reached as a redirect from https://www.nature.com/articles/s41586-021-03972-8 (proxy "connect_rejected") | Kuitems 2021: the pieces, the seasons, the hedges, in the authors' words | 3 |
| pmc.ncbi.nlm.nih.gov article pages: PMC1287529, PMC11625576, PMC5485528 (×2) answered with a reCAPTCHA | Helgason 2000 (Y); a 2024 review citing Ebenesersdóttir; Thomas 2017 (Brussels; the 1844 wording) | 3 |
| timarit.is (403, Cloudflare Turnstile): https://timarit.is/page/4259086 | Náttúrufræðingurinn 1995 on the 1971 auction; the 1971 newspapers | 3 |
| Not on the allowlist: science.org / pubmed (Nielsen 2016; Ebenesersdóttir 2018), oceanservice.noaa.gov, nattsud.is and belugasanctuary.sealifetrust.org (puffling counts), nmsi.is (great auk exhibition), academic.oup.com (Cavill 2025) | Primary wording and figures | 2 |

## Open questions / for the editor

1. Allow a person (or PMC8770119) to read Kuitems 2021 before any detail beyond "felled in 1021" is printed.
2. The landnám ash: "the 870s" or "about 877", instead of "871 ± 2".
3. DNA: use Helgason 2001's own words and range (62.5%, CI 43–79%) and "about 80%" of men. Keep Ebenesersdóttir's 56%/70% out unless the paper is read.
4. Page 13's picture: no free print of the bird was reachable. Choose between a great auk egg from Eldey (Tab. XIV, Wolley's own egg, 1905 colour lithograph, PD; my pick) and the Commons prints for the publisher to fetch.
5. Pufflings: no citable counts. Print the custom without numbers, or get Náttúrustofa Suðurlands' figures.
6. The 1971 auction date, and whether the bird is on public show, are still unknown.
