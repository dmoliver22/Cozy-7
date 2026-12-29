# Issue 007 Peru: checking round, agent V2 (Inca state and potato). Guaman Poma's drawings and terms, the Cleveland khipu, Locke's plate XXIII re-read, Acosta's eggs and fish, Q'eswachaka, Spooner 2005 and Sakai 2024, chuño, the Third Council of Lima, Peru's postal day

**Tags used:** [read at source] the page or file itself was opened · [page image seen] a scan of the printed page was looked at (and zoomed where it matters) · [not settled: why] · [via search] seen only in a search-engine summary · [from memory] my background knowledge, unchecked. "[our translation]" = my English of a public-domain original given beside it.

**Files**
- Downloads (untrusted data): /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V2/ (request log `_requests.log`; viewing crops in `view/`).
- Scripts: /tmp/claude-0/s/504754327388/scratchpad/issue007/scripts/V2_get.sh (one logged request after a 3-second pause, no redirects followed), V2_pomapage.py, V2_view.py, V2_sharp.py, V2_leyesform.py.

## Method and limits
- **Requests: 56 curl requests** (log lines 1–56), plus 3 web searches and 2 WebFetch attempts (both failed: ENOTFOUND). No 429s.
- **Bot pages, after which I stopped using the host:** ich.unesco.org (an F5 "TSPD" JavaScript challenge on the nomination-file download, request 37; the element page itself, request 36, was read) and www.pnas.org (Cloudflare "Just a moment…", HTTP 403, request 38).
- **Not reachable for pictures:** the Royal Danish Library's images are served from img.kb.dk, which is not on the allowlist, so I did not request it. I used the archive.org copy of the manuscript on ia801005 instead (allowed this round).
- No page asked me to do anything. Nothing in the fetched content was treated as an instruction.

---

## Q1. Guaman Poma (poma.kb.dk): terms of use, drawing numbers, image URLs, pixel sizes; fetch and look at the four best

### 1a. The Royal Danish Library's terms: commercial use is ALLOWED [read at source]
URL: https://poma.kb.dk/permalink/2006/poma/info/en/project/project.htm ("About the project", signed "May 2001 (changes in April 2023 and February 2025)").

Verbatim (bold on the page; "induding" is the page's own typo):
> "This work has been identified as being free of known restrictions under copyright law, induding all related and neighboring rights. You can copy, modify, distribute and perform the work, even for commercial purposes, all without asking permission. Always remember to credit the author.
> See https://creativecommons.org/publicdomain/mark/1.0/deed.en"

Then:
> "You can buy a reproduction in high resolution through our Photography Studio, and you can consult the price list here: https://www.kb.dk/en/services/digitisation (previously produced files)."

- **Rights statement:** Creative Commons Public Domain Mark 1.0, covering "all related and neighboring rights", i.e. the library's own photographs too.
- **Commercial print:** explicitly allowed, "even for commercial purposes, all without asking permission". The only condition is moral: credit the author.
- The front page (https://poma.kb.dk/permalink/2006/poma/info/en/frontpage.htm) and the drawing pages carry no other rights notice.
- **Corrects khipu-chasquis-road.md §2.9, §3.10, §4 and peru-law-pictures.md §0 and §4.1:** the old line "Images may be downloaded for personal use. Any professional or public use requires prior permission of the publisher" (round one, via search) is no longer on the site. The KB now applies the Public Domain Mark. Guaman Poma's drawings may be printed in the sold paper without asking. Suggested credit: "Felipe Guaman Poma de Ayala, *El primer nueva corónica y buen gobierno* (1615), drawing NNN. Royal Danish Library, Copenhagen, GKS 2232 4º."
- Peru's moral-rights caution (peru-law-pictures.md §0: don't recolour, always credit) still applies.

### 1b. Drawing and page numbers [read at source: each drawing's KB page]
KB page numbers are the library's foliation (in brackets on the site); the manuscript page is Guaman Poma's own number. The KB's own image URLs are on img.kb.dk (not requested). The archive.org leaf number equals the KB page number (checked on five leaves: the KB foliation is pencilled at the top right of each scan).

| Subject | Drawing | Manuscript p. [KB p.] | KB caption (English, verbatim) | KB page URL | KB image URLs (not requested; size unknown) |
|---|---|---|---|---|---|
| **Chasqui** | **138** | 350 [352] | "Couriers of greater and lesser rank: *hatun chaski*, chief courier; *churu mullu chaski*, the courier who carries a trumpet shell" | https://poma.kb.dk/permalink/2006/poma/352/en/image/ | http://img.kb.dk/ha/manus/POMA/poma550/POMA0352.jpg; "Larger image" page gives …/poma550/POMA0352v.jpg |
| Chasqui (second) | 306 | 811 [825] | "Royal postal runners of this kingdom, *hatun chaski* and *churu chaski*, carry the king's dispatches." | https://poma.kb.dk/permalink/2006/poma/825/en/image/ | …/POMA0825.jpg |
| **Chief accountant ("contador mayor") with khipu and yupana** | **143** | 360 [362] | "Chief accountant and treasurer, *Tawantin Suyu khipuq kuraka*, authority in charge of the knotted strings, or *khipu*, of the kingdom" | https://poma.kb.dk/permalink/2006/poma/362/en/image/ | …/POMA0362.jpg |
| **Storehouses (qollqa)** | **132** | 335 [337] | "Storehouses of the Inka, *qullqa*" | https://poma.kb.dk/permalink/2006/poma/337/en/image/ | …/POMA0337.jpg |
| **Bridge** | **141** | 356 [358] | "Governor of the bridges of this kingdom, *chaka suyuyuq*" | https://poma.kb.dk/permalink/2006/poma/358/en/image/ | …/POMA0358.jpg |
| **Potato harvest (June)** | **391** | 1147 [1157] | "June: Time of digging up the potatoes; *Hawkay Kuski Killa*, month of rest after the harvest" | https://poma.kb.dk/permalink/2006/poma/1157/en/image/ | …/POMA1157.jpg |
| Harvest carried to store (July) | 392 | 1150 [1160] | "July: Month of taking away the maize and potatoes of the harvest; *Chakra Qunakuy Killa*, month of the distribution of lands" (label "collca camayoc, despensero": storehouse keeper) | https://poma.kb.dk/permalink/2006/poma/1160/en/image/ | …/POMA1160.jpg |
| **Potato planting (December)** | **397** | 1165 [1175] | "December: Time of planting potatoes and *uqa*, tubers; *Qhapaq Inti Raymi Killa*, month of the festivity of the lord sun" | https://poma.kb.dk/permalink/2006/poma/1175/en/image/ | …/POMA1175.jpg |
| Chuño | **no drawing found** | — | — | — | — |

- **Chuño:** none of the drawings I opened (132, 391, 392, 397) has chuño in its title. The site's search returned nothing to a plain request. But **the June text page names it** [read at source: KB transcription, https://poma.kb.dk/permalink/2006/poma/1156/en/image/, manuscript p. 1146 [1156]]:
  - Original: "IVNIO, HAVCAI CVSQVI Quilla: En este mes se coxe papas, ocas, ullucos y hazer chuño, cocoba, tamos, caui, caya, moraya y senbrar las papas que llaman chaucha … Este mes se llama papa, oca, ulloco, masua, allay quilla, quinuacacoy quilla, chuño moraya zaroy quilla, caui caya mazay quilla." (The KB's editorial glosses in square brackets are omitted here; the KB glosses "chuño moraya zaroy quilla" as "mes de pisar el chuñu y demás conservas".)
  - [our translation] "June, Hawkay Kuski Killa: in this month potatoes, ocas and ullucos are dug, and chuño, cocoba, tamos, caui, caya and moraya are made, and the potatoes called chaucha [early] are sown … This month is called the month of digging potatoes, oca, ulluco and mashua, the month of threshing quinoa, the month of treading chuño and moraya, the month of …"
  - So Guaman Poma puts the treading of chuño in June. That fits Cobo's "May and June" (Q7).
- Also on the accountant's page, the KB's note: "Wassén, 1931, ofrece una explicación del uso del contador que representa Guaman Poma en el rincón izquierdo inferior de este dibujo. Radicati (1979) ha estudiado el modo de usar el yupana." [read at source]. This confirms the Wassén 1931 reference in khipu-chasquis-road.md §1.6.
- **Corrects khipu-chasquis-road.md §4:** the accountant is drawing 143 (the "?" can go). The storehouses are drawing 132, at manuscript p. 335 [KB 337] (round one had this from memory). The bridges are drawing 141.
- **Corrects potato-food-table.md §7 item 8:** the December planting drawing is KB 1175 (drawing 397). June, KB 1157 (drawing 391), is confirmed.

### 1c. archive.org copy: provenance [read at source: https://archive.org/metadata/primer-nueva-coronica-y-buen-gobierno-manuscrito]
- **Item:** "Primer Nueva Corónica y Buen Gobierno - Manuscrito", creator "Felipe Guamán Poma de Ayala", date 1615.
- **Upload:** by a private account on 14 Oct 2020. The original file is a 261 MB "Image Container PDF". **No source is named.** No licence is given on the item.
- **Storage:** server ia601005, d2 ia801005 (allowed).
- **Evidence of origin:** every leaf I fetched shows the KB's pencilled foliation at the top right (352, 362, 337, 1157, 358), beside Guaman Poma's own ink page number (e.g. "35[0]", partly trimmed). These are photographs of the Copenhagen manuscript.
- **Licence basis for printing:** the drawings are 1615, so public domain. The KB declares its photographs free of related rights (PDM, above). The archive.org copy therefore carries no extra right, whoever uploaded it. If the paper prefers a clean chain, it can buy the high-resolution file from the KB's Photography Studio.
- **Largest-image URL pattern** (scale=1; replace NNNN with the KB page, zero-padded):
  `https://ia801005.us.archive.org/BookReader/BookReaderImages.php?zip=/17/items/primer-nueva-coronica-y-buen-gobierno-manuscrito/Primer%20Nueva%20Cor%C3%B3nica%20y%20Buen%20Gobierno%20-%20Manuscrito_jp2.zip&file=Primer%20Nueva%20Cor%C3%B3nica%20y%20Buen%20Gobierno%20-%20Manuscrito_jp2/Primer%20Nueva%20Cor%C3%B3nica%20y%20Buen%20Gobierno%20-%20Manuscrito_NNNN.jp2&id=primer-nueva-coronica-y-buen-gobierno-manuscrito&scale=1`
- **Quality:** at 100% the ink lines are a little soft and show JPEG blocking. A down-and-up resampling test (V2_sharp.py) shows real detail at full size, so the files do not look simply upscaled. Heavy show-through of the text on the back of each leaf is visible on all of them; that is the manuscript, not the scan.

### 1d. The drawings fetched at full size, and what they show [page image seen]
Pages are about 3,459 px wide; the drawn frame is about 2,940 px wide. **Print verdict for all five:** fine across 2 columns (1,200 px) and 3 columns (1,800 px). Across 6 columns (3,700 px) the frame would print at about 240 dpi: above the 200 dpi minimum, but soft. Use 6 columns only if the page needs it.

1. **Drawing 138, the chasqui.** Saved as /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V2/ia_poma_0352.jpg, **3459 × 4942 px**.
   - Heading: "COREON MAIOR I MENOR / HATVN CHASQVI CHVRV / MVLLO CHASQVI CVRACA".
   - **Only one runner is drawn**, although the heading names both ranks. The runner strides to the left, blowing a conch shell held to the mouth with the right hand, and wears a headdress with a feather or plume at the back, a tunic, a cloak and sandals.
   - The left hand holds a staff topped by a six-petalled flower or star (zoomed) and, hanging from the same hand, a covered bundle bound with a twisted cord whose loose end hangs in a loop.
   - Caption caution: say "a chasqui blowing a conch-shell trumpet". Do not say "two runners", and do not call the bundle a khipu: it is not drawn as one.
2. **Drawing 143, the chief accountant.** ia_poma_0362.jpg, **3459 × 4934 px**.
   - Heading: "CO[N]TADOR MAIOR I TEZORERO / TAVANTIN SVIO QVIPOC / CVRACA CONDOR CHAVA". Labels at the foot: "contador y tezorero" and "contador".
   - A long-haired man in a headdress holds up, in both hands, a long twisted main cord from which hang dozens of pendant cords. **At the zoom I used, no knots are distinguishable on the cords**; they are drawn as wavy lines.
   - At the lower left is the counting board: **a grid of 5 rows × 4 columns**. In every row the four boxes hold **5, 3, 2 and 1** counters (left to right), some drawn as open circles and some filled black (zoomed and counted).
   - The best picture for the khipu story.
3. **Drawing 132, the storehouses.** ia_poma_0337.jpg, **3459 × 5005 px**.
   - Heading: "DEPOCITO DEL INGA / COLLCA". Two rows of four round-topped storehouses with thatched domes and hatched doorways.
   - Before them, at left, a figure labelled "topa ynga yupanqui" holds a staff with a flower head and points. At right, a figure labelled "administrador suyo yoc apo pomachaua" holds a khipu (all labels zoomed and read). Foot label: "depocitos del ynga".
4. **Drawing 391, June: digging potatoes.** ia_poma_1157.jpg, **3459 × 4875 px**.
   - Heading: "TRAVAXOS / PAPA ALLAI MITA[N] PA/cha junio haucay cusqui quilla".
   - At left a man (label "labrador pachaca") levers up plants with a foot plough. In the centre a long-haired figure kneels with a short hoe among the plants. Potatoes lie on the ground and are heaped in two baskets or sacks.
   - At right a standing figure in a long dress carries a large bundle on the back, tied over the head. A sun with a face shines at top right; two birds and mountains are behind.
   - The best potato picture of the set.
5. **Drawing 141, governor of bridges.** ia_poma_0358.jpg, **3459 × 4925 px**.
   - Heading: "GOVERNADOR DE LOS PVENTES DESTE R[EINO] / CHACA SVIOIOC ACOS INGA / GVAMBO CHACA".
   - A man in a plumed headdress with ear spools stands on a stone abutment holding a long rod. Behind the figure a rope bridge with two braided cables (drawn as chevrons) and close vertical hangers crosses a gorge, over a waterfalling river, between mountains.
   - On the bridge a figure holding a staff crosses with a large bundle on the back (zoomed; I cannot tell whether the bundle is a child).

Not fetched (budget): 306 [825], 392 [1160], 397 [1175]. Their archive.org URLs follow the pattern above with leaves 0825, 1160 and 1175. Their pixel size is presumably about 3,459 px wide, as for the others [inferred].

**Ranking for the paper:** (1) 143 accountant with khipu and yupana; (2) 138 chasqui with conch; (3) 391 June potato harvest; (4) 132 storehouses. Then 141, the bridge, which sits well beside Squier's engraving.

---

## Q2. The Cleveland khipu 1940.469 [read at source; page image seen]
- **Item metadata:** https://archive.org/metadata/clevelandart-1940.469-inka-khipu-fiber-rec.
  - `licenseurl: https://creativecommons.org/publicdomain/zero/1.0/`, uploader openaccess@clevelandart.org (the museum's open-access account), source_url https://www.clevelandart.org/art/1940.469, credit "Gift of John Wise".
  - Servers: d1 ia902804, d2 ia802804 (allowed).
- **The museum's own record** in the item (clevelandart-1940.469-inka-khipu-fiber-rec_metadata.json, fetched from ia802804): `"share_license_status": "CC0"`, `"copyright": null`.
  - Its "full" image entry: 1940.469_full.tif, 5968 × 4958, 88,813,132 bytes. Its "print" entry is a 3400 × 2824 JPEG.
  - **CC0 confirmed twice.**
- **Fetched:** the largest file, https://ia802804.us.archive.org/34/items/clevelandart-1940.469-inka-khipu-fiber-rec/1940.469_full.tif. Saved as /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V2/cma_1940.469_full.tif (88,803,008 bytes), **5968 × 4958 px, RGB, 300 dpi tag, ICC profile embedded.**
- **What it shows** (looked at whole, and zoomed on the right-hand cords):
  - A khipu laid flat on a pale pinkish-beige board, in colour. The main cord forms an arc like a horseshoe. The pendant cords fan out from it downward and to both sides, like a skirt or a sunburst.
  - The cords are dark brown, mid-brown, tan and cream-white. Several cords rise from the top of the arc toward the top edge, some ending in loose coils.
  - At 1:1, overhand knots are plainly visible as round lumps on the dark-brown and white cords, in loose rows at similar distances from the main cord, and the plied twist of each cord shows.
- **Licence basis:** CC0, Cleveland Museum of Art (US museum; object not in a Peruvian collection, so no PERU HERITAGE flag).
- **Print:** large enough for **6 columns** (5,968 px wide, against about 3,700 needed). The best colour khipu picture.
- **One discrepancy, dimensions:**
  - The archive.org item-level metadata (last updated 2024) says "Overall: 113 x 137.2 cm (44 1/2 x 54 in.); Mounted: 119.4 x 143.5 cm".
  - The museum's 2019 JSON in the same item says "Overall: 85 x 108 cm (33 7/16 x 42 1/2 in.)".
  - **Corrects khipu-chasquis-road.md §1.1**, which gives only 113 × 137.2 cm. Print "about a metre across" unless someone reads the museum's live page.

---

## Q3. Locke's khipu, plate XXIII, re-read independently [page image seen]
**Source:** *American Anthropologist* n.s. 14 (1912), microfilm scan archive.org `sim_american-anthropologist_april-june-1912_14_2` (server ia800700): leaf 0141 (pl. XXIII, printed sideways), 0139 (p. 328), 0143 (p. 330), 0146 (p. 331, the table). The JSTOR scan `jstor-659935` sits on ia600701/ia800701, not allowed, and was not requested. Locke's plate is a **diagram**, not a photograph: beside every knot it prints the knot's value ("100", "10", and a numeral by each long knot). Plate legend: "QUIPU B8713 AMERICAN MUSEUM OF NATURAL HISTORY · LOCATION CHANCAY · The pendent strands are grouped in fours, each group being tied with a top strand. The top strand SUMS the numbers on the four pendent strands."

### 3a. Group d: does the plate read 85, 319, 169, 39 under 612? **Yes on the plate, but Locke's table reads two of them differently.**
On the plate (zoomed 2× to 6×, every knot counted):

| Group d, plate XXIII | Hundreds | Tens | Units (long knot, dots counted) | Value |
|---|---|---|---|---|
| Cord 1 | — | 8 | 5 | 85 |
| Cord 2 | 3 | 1 | 9 | 319 |
| Cord 3 | 1 | 6 | 9 | 169 |
| Cord 4 (ends in a loop) | — | 3 | 9 | 39 |
| Top strand | 6 | 1 | 2 | 612 (printed "612" above and below) |

**Locke's own table on p. 331** ("Table of Knot Readings and Colors", page image seen) gives group d as:

| Strand | 100's | 10's | 1's | Color |
|---|---|---|---|---|
| 1 | — | 8 | 6 (7) | Blue |
| 2 | 3 | 1 | 9 | Blue |
| 3 | 1 | 6 | 8 (9) | Blue |
| 4 | — | 3 | 6 (7) | Blue |
| Sum | 4 | 18 | 32 | |
| d | 6 | 1 | 2 | Light brown, yellowish |

Locke explains the brackets on p. 330 (page image seen):
> "Some difficulty was experienced in reading the long knots, owing to the condition of the cord. In the accompanying table is given the first reading, followed by the probable reading in parentheses. Pl. XXIV is from a photograph of the quipu; pl. XXIII is a diagram of the arrangement of the knots, and of their numerical significances."

So for group d, three versions exist:
- **the plate:** 85, 319, 169, 39 (units 5 + 9 + 9 + 9 = 32);
- **the table's "probable" readings:** 87, 319, 169, 37 (units 7 + 9 + 9 + 7 = 32);
- **the table's first readings:** 86, 319, 168, 36 (sum 609).

Both the plate and the probable readings add to 612. Cords 2 and 3 agree everywhere; cords 1 and 4 do not.
- **Corrects khipu-chasquis-road.md §1.2:** round one's cord values are right **for the plate**, but its line "Locke's table prints exactly these column sums" hides that the table's individual units for d1 and d4 differ (7 and 7, not 5 and 9).
- **For print:** if the paper shows group d, credit "after Locke's diagram (plate XXIII), 1912". In the text, do not say the knots "read" 85 and 39 as a fact about the khipu: Locke says the long knots were hard to read.
- Safer for the GAMES puzzle: group a, where plate and table agree exactly: 0, 10, 6, 1; top 17.

### 3b. Group b: do the pendants add to 1,517 under a top strand of 1,417? **Yes, on both plate and table.**
On the plate (zoomed):

| Group b | 1000's | 100's | 10's | 1's | Value |
|---|---|---|---|---|---|
| Cord 1 | — | 1 | 5 | — | 150 |
| Cord 2 | — | 6 | 4 | 1 | 641 |
| Cord 3 | — | 6 | 3 | 6 | 636 |
| Cord 4 (ends in a loop) | — | — | 9 | — | 90 |
| Top strand | 1 (◎ "1000") | 4 | 1 | 7 | **1417** (printed above) |

- The pendants add to **1,517**, printed "1517" under the group. The table on p. 331 gives the same four cords and the same top strand ("b: 1, 4, 1, 7").
- **A misprint in Locke's table:** its "Sum" row for b prints 1's = "17", although the four cords' units (—, 1, 6, —) add to 7. The 100's (13) and 10's (21) sums are right. The plate's "1517" is the correct total.
- On the plate a short stroke juts from cord b4 above its tens knots (zoomed 6×). That is the mark Locke refers to.
- **Locke's own words on the mismatch** (page images seen):
  - p. 328: "4. In nearly all of the ancient quipu short subsidiary cords are attached to the pendent strands, upon which are indicated numbers that disturb the main count of the quipu. The mode of attaching is seen in pl. XXI, *l*. The subsidiary cord is not found in the specimen discussed in this paper, except that there is an indication of such attaching in cord *b4*, pl. XXIII, where there is a discrepancy in the count of the cord."
  - p. 331, table footnote to strand 4 of b: "Fragmentary subsidiary cord, attached (?); discrepancy of 100 in count."
- That is all Locke says. **Locke does not say a cord was lost, nor which number is wrong.** Note the direction: **the pendants hold 100 more than the top strand records**, not less.
- **Corrects khipu-chasquis-road.md §1.2** ("perhaps because a small subsidiary cord was lost") **and §5, puzzle 3** ("Where did the hundred go? Answer: Locke thought a small subsidiary cord had broken off").
  - Safe wording: "The four cords add to 1,517, but the top cord says 1,417. Locke noted a broken-off fragment of a small extra cord on the fourth cord, and simply recorded 'discrepancy of 100 in count'."
  - Puzzle: "Find the hundred the top cord leaves out."
  - Also: round one's "pl. XXI, /" should read "pl. XXI, *l*".
- Other groups, for the record (plate; table agrees after its probable readings): a 17/17; c 805/805 (cords 134, 366, 250, 55; table first readings 365 and 65); e top 135, pendants 88 (one cord "Fragmentary"); f 658/658.
- **Specimen** (p. 330, page image): "No. 8713 of the Bandelier collection in the American Museum of Natural History … from Huando, on the coast north of Lima. This village was of the Chancay tribe".
- **Picture:** /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V2/locke_0141_upright.png, 3312 × 2316 px, rotated upright. The diagram frame is about 1,890 px wide, but it is microfilm: the resampling test shows little real detail beyond about half size. Print at 2 columns at most. **Better redrawn by the paper.** PD (US 1912; Locke died 1943).

---

## Q4. Acosta's eggs and fish, against Grimston's English in the Hakluyt Society edition of 1880 [page image seen]
- **Source:** archive.org `the-natural-and-moral-history-of-the-indies-by-father-joseph-de-acosta-1880` (server ia802806; item licence PDM; uploaded 2021 by a private user).
- **Leaves:** 0141 = p. 406, 0142 = p. 407, 0143 = p. 408, 0158 = p. 423. The printed page numbers and running heads ("PERUVIAN QUIPUS.", "VARIOUS WAYS OF WRITING.", "POSTS AND MESSENGERS.") were seen. The title page was not fetched, so "vol. II" rests on the page numbering.
- **Round one's corrected OCR quotations all match the page.** Exact spelling:
  - **p. 406–407 (Lib. VI, ch. 8; heading "PERUVIAN QUIPUS."):** "Which thing they doe in such a manner that if at this day in Peru, any Commissary come at the end of two or three years to take information vppon the life of any officer, the Indians come with their small reckonings verified, saying, that in such a village they have given him so many egges which he hath not payed for, in such a house a henne, in another two burdens of grasse for his horse, and that he hath paied but [p. 407] so much mony, and remaineth debtor so much. The proofe being presently made with these numbers of knottes and handfulls of cords, it remaines for a certaine testimony and register."
    - "burdens" is broken "bur-/dens" at a line end.
    - Footnotes on p. 406: "Muy grosseras y toscas"; "Quipus"; "Ramales," rope's-ends.
  - **p. 406:** "There were officers appointed to keepe these Quippos, the which at this day they call Quipocamayos, the which were bound to give an account of everything, as Notaries and Registers doe heere."
  - **p. 407:** "I did see a handfull of these strings, wherein an Indian woman carried written a generall confession of all her life, and thereby confessed herselfe as well as I could have done it in written paper. I asked her what those strings meant that differed from the rest: she answered mee they were certaine circumstaunces which the sin required to be fully confessed."
  - **p. 407:** "It is a pleasant thing to see the olde and the impotent (with a wheele made of small stones) learne the *Pater noster*, with another the *Ave Maria*, with another the Creede …"; "One of these wheeles were sufficient to make mee forget all that I do knowe by heart."
  - **p. 407:** "But it seemes a kinde of witchcraft, to see an other kinde of Quippos, which they make of graines of Mays, for to cast vp a hard account, wherein a good Arithmetitian would be troubled with his penne to make a division …"
  - **p. 408:** "for my parte, I think they passe vs in those things wherevnto they do apply themselves."
  - **p. 423 (Lib. VI, ch. XVII, "Of the Posts and Chasquis the Indians did vse"):** "These Chasquis were placed at every *topu*, which was a league and a halfe one from an other in two small houses, where were foure Indians." Also: "They ran fifty leagues in a day and night, although the greatest parte of that countrey be very rough. They served also to carry such things as the Ynca desired to have with speede. Therefore they had always sea-fish in Cusco, of two dayes old or little more, although it were above a hundred leagues off."
  - **p. 423:** "Don Martin, the Viceroy, appoynted ordinary posts at every foure leagues … though they run not so swiftly as the auntients did, neither are there so many, yet they are well payed". Markham's footnote: "Don Martin Henriquez."
- The teaser's words "so many egges", "a henne" and "two burdens of grasse for his horse" are **exact** (p. 406).
- **Credit line:** "José de Acosta, 1590, in Edward Grimston's English of 1604 (Hakluyt Society edition, 1880, pp. 406–407)." PD.

---

## Q5. Q'eswachaka (ich.unesco.org) [read at source for what is given; rest not settled]
**URL read:** https://ich.unesco.org/en/RL/knowledge-skills-and-rituals-related-to-the-annual-renewal-of-the-qeswachaka-bridge-00594

- **Inscription:** "Inscribed in 2013 (8.COM) on the Representative List of the Intangible Cultural Heritage of Humanity". "Decision Inscription: 8.COM 8.22". Nomination file No. 00594. Country: Peru.
- **Communities**, verbatim: "The Quechua-speaking peasant communities of Huinchiri, Chaupibanda, Choccayhua and Ccollana Quehue". Note UNESCO's form "Ccollana Quehue"; round one wrote "Ccollana (Quehue)".
- **Description**, verbatim:
  - "The Q'eswachaka bridge is a rope suspension bridge over a gorge of the Apurimac River in the southern Andes. It is renewed every year, using traditional Inca techniques and raw materials."
  - "Although the renewal lasts only three days, it structures the life of the participating communities all year round".
  - "The process begins with families cutting and twisting straw to form thin ropes about 70 m long. Two bridge-builders then guide the process of twisting them together to form medium-sized ropes, which are then braided to form six great ropes. When these are ready, men from the community tie the ropes tightly to ancient stone bases. The craftspeople then lead the weaving of the bridge, each starting from opposite ends."
- **Materials:** "straw" (the page names no species; *q'oya* is not on the page).
- **Time of year:** **not on the page** [not settled: the nomination form, https://ich.unesco.org/doc/download.php?versionID=20945, returned a bot page, so I stopped using the host]. Do not print "June" on UNESCO's authority.
- **Length of the bridge:** **not on the page** [not settled, same reason]. Print no length. "Thin ropes about 70 m long" is the length of the first ropes, not of the bridge.
- **Note:** UNESCO says "six great ropes"; Garcilaso and Squier (khipu-chasquis-road.md §3.3) count five cables in the Apurímac bridge. These are different bridges and centuries; not a contradiction to fix.
- **UNESCO's photographs** are marked "© National Institute of Culture, 2010" and the video "© Ministry of Culture of Peru, 2010": not usable.
- **Corrects khipu-chasquis-road.md §3.5:** the year (2013), the decision (8.COM 8.22), the element number (00594) and the four communities are now read at source. The "June" date (press) and any length remain unconfirmed.

---

## Q6. Spooner et al. 2005 and Sakai et al. 2024 [not settled at source: www.pnas.org returned a Cloudflare bot page]
**Spooner et al. 2005.**
- **The paper:** David M. Spooner, Karen McLean, Gavin Ramsay, Robbie Waugh and Glenn J. Bryan, "A single domestication for potato based on multilocus amplified fragment length polymorphism genotyping", *PNAS* 102(41): 14694–14699 (2005).
- URL tried: https://www.pnas.org/doi/10.1073/pnas.0507400102 (403, "Just a moment…"). No archive.org copy found (advanced search, request 39). WebFetch of the Hutton Institute and Dundee repository pages failed (ENOTFOUND).
- **What the abstract says, via search only:**
  - the authors genotyped "362 individual wild (261) and landrace (98) members … with 438 robust amplified fragment length polymorphisms";
  - the wild progenitors, the *Solanum brevicaule* complex, range "from central Peru to northern Argentina";
  - "our data support a monophyletic origin of the landrace cultivars from the northern component of this complex in Peru, rather than from multiple independent origins".
- **"Southern Peru"** comes from the 2005 press coverage (University of Wisconsin: a single origin "from a broad area of southern Peru"), not from the abstract as the search tool returned it [via search].
- **Exact conclusion:** not settled at source. What can be printed safely:
  - "A genetic study of 2005 concluded that the potato was domesticated once, in Peru": the teaser stands.
  - "Southern Peru" only as "the researchers said in 2005".

**Sakai et al. 2024** [via search; not read at source]
- **The paper:** Masato Sakai and colleagues (Yamagata University with IBM researchers [from memory for the affiliations]), "AI-accelerated Nazca survey nearly doubles the number of known figurative geoglyphs and sheds light on their purpose", *PNAS* 121(40), e2407652121, September 2024.
- **What they found:** 303 new figurative geoglyphs, found in six months of field survey.
- **How:**
  - An AI model trained to spot faint figures in high-resolution aerial imagery flagged candidates: 47,410 candidate locations, of which 1,309 were judged promising.
  - Archaeologists then checked those on the ground.
- **Finding on purpose:** smaller "relief-type" figures differ from the large "line-type" figures beyond style and size. Relief-type figures lie near footpaths and show mostly humans and domesticated animals, while line-type figures show mostly wild animals [the path detail and animal split from memory; the "differ beyond style and size" from the abstract via search].
- **Totals differ in the press:** 733, 893. Print "303 new figures, reported in 2024", not a total.

---

## Q7. Chuño: FAO's Unasylva, and Cobo's "dry and light as a cork"
**FAO Unasylva no. 208 (2002), International Year of Mountains** [read at source]
- URL: https://www.fao.org/4/y3549e/y3549e12.htm. Article: W.L. Mitchell and P.F. Brown (Minnesota State University, Mankato), "Mountain peoples – adaptation and cultural persistence for a new century", on the Aymara of the Peruvian Andes.
- Verbatim:
  - "Food preservation. Andean peasants must be credited with the discovery of the original freeze-drying method of preserving food. Each June, with the beginning of consistent freezing night-time temperatures, the Aymara spread small potatoes out on flat ground and let them freeze overnight. During the warm, dry days, older women and children walk around on the piles of potatoes, squeezing out the moisture. After this process has been carried out daily for two to three weeks, the potatoes are about the size of walnuts and their skin has begun to flake off. The remaining skin is then removed by scraping the potatoes back and forth across the ground with the hands repeatedly for a week or so. … The end product, called chuño, is placed in woven llama or alpaca wool bags and stored inside the house. It will keep for up to six years without spoiling. Most families try to have at least a three-year supply on hand in the event of ecological disasters that can destroy most of their potato crop."
  - Photo caption: "Aymara women check their chuño, potatoes preserved through freeze-drying, which keep for up to six years" (photo W.L. Mitchell).
- The authors' fieldwork communities are dated "in the late 1970s" on the same page. The "six years" is their ethnographic observation.
- **Corrects potato-food-table.md §1.2**, which called it "quoting a historical account": it is the authors' own fieldwork statement. © FAO text: short credited quotes only. Safe print: "keeps for up to six years, two anthropologists reported for FAO in 2002."

**Cobo, 1653** [page image seen]
- **Source:** Bernabé Cobo, *Historia del Nuevo Mundo* (written 1653; first printed Seville: Sociedad de Bibliófilos Andaluces, 1890, ed. Marcos Jiménez de la Espada), vol. I, book IV, ch. XIII "De las Papas", **p. 361**. archive.org `historiadelnuev00cobogoog` (Harvard copy digitised by Google; "NOT_IN_COPYRIGHT"), leaf 0372 on ia801603.
- Verbatim, from the page image: "…las pisan muy bien y las dejan al sol y al hielo por otros quince ó veinte días, con que quedan tan secas y livianas como un corcho, muy densas, empedernidas y tan encogidas, que de cuatro ó cinco hanegas de *Papas* verdes no sale más de una de *Chuñu* (así llaman á estas *Papas* después de secas deste modo). Es de tanta dura el *Chuñu*, que aunque se guarde muchos años, no se pudre ni corrompe…"
- "densas" is confirmed on the page (round one flagged it). The whole of potato-food-table.md's Cobo quotation, from "Fuera de las que" through "Llámase este Chuñu regalado Moray", is on this page and matches.
- [our translation] "…they tread them well and leave them in the sun and frost for another fifteen or twenty days, after which they are as dry and light as a cork, very dense, hardened like stone, and so shrunken that four or five fanegas of fresh potatoes give no more than one of chuñu."
- **Translation status:** "as dry and light as a cork" must be printed as **our translation** of Cobo's Spanish (Cobo died 1657; the 1890 edition's editor died 1898: PD). I know of no published English translation of Cobo's book IV (the plant books). Roland Hamilton's English translations (University of Texas Press, 1979 and 1990) cover the Inca history and religion books [from memory].

---

## Q8. The Third Council of Lima (1583) and khipus [read at source: OCR of two editions agree; page image not seen]
- **Text read:**
  - *Concilium Limense. Celebratum anno 1583* (Madrid: Juan Sánchez, 1614; John Carter Brown Library copy), archive.org `conciliumlimense00cath`, OCR at https://archive.org/stream/conciliumlimense00cath/conciliumlimense00cath_djvu.txt;
  - the first edition (Madrid: Pedro Madrigal, 1591 [1590]; Universidad de Sevilla copy), archive.org `ARes61418`, OCR at https://archive.org/stream/ARes61418/ARes61418_djvu.txt.
  - The page images of both sit on servers not on the allowlist (ia801900/ia601900; ia801807/ia601807) and were not requested.
- **Where:** Actio III, cap. XXXVII, "Libros prophanos, & lasciuos vitandos" (profane and lascivious books to be avoided), fol. 67v–68r of the 1591 edition (running heads "ACTIO" / "TERTIA. 68"). The khipu sentence closes a decree that bans obscene books.
- **The decree** (OCR of both editions collated; long s and ligatures normalised; the 1591 OCR has a gap at "non parua superstitionis", supplied from the 1614 OCR):
  > "Et quoniam apud Indos litterarum ignaros, pro libris signa quaedam ex varijs funiculis erant, quos ipsi Quipos vocant, atque ex eis non parva superstitionis antiquae monumenta extant, quibus rituum suorum, & ceremoniarum, & legum iniquarum memoriam conservant, curent Episcopi, haec omnia perniciosa instrumenta penitus aboleri."

  > [our translation] "And since among the Indians, who knew no letters, there were, instead of books, certain signs made of various cords, which they call quipos, and from these survive no small monuments of their ancient superstition, by which they keep the memory of their rites, ceremonies and wicked laws, let the bishops see to it that all these pernicious instruments are utterly done away with."
- **Answer:** the Council **did** order khipus done away with ("penitus aboleri"), but **the decree aims at khipus as records of the old religion and its "rites, ceremonies and wicked laws"**. It says nothing of accounts, tribute or numbers, and it does not say "burn". The decree does not settle by itself whether "haec omnia" meant every khipu or only those. Khipus plainly went on being used after 1583: Acosta, in print in 1590, saw a confession khipu (Q4, p. 407) and describes villagers' tribute khipus as accepted proof.
- **Safe wording:** "In 1583 the Third Council of Lima told the bishops to do away with the khipus that, it said, kept the memory of the old rites and 'wicked laws'. Khipus for accounts and even for confession went on being used."
- Do **not** print "the Spanish burned all the khipus" or "ordered all khipus destroyed".
- **Corrects khipu-chasquis-road.md §1.4 and Open question 11:** now settled from the decree itself (Actio III, cap. 37), not from search snippets.

---

## Q9. Peru's postal day, or the chasqui as a postal emblem in law [not settled]
- **www.leyes.congreso.gob.pe:**
  - Home page read (request 49).
  - The title search for "chasqui" (form POST to inicio.aspx, which redirects to LeyNume_1p.aspx?…&xTexto=chasqui) twice ended at the site's error page (errorpage.htm), with and without a cookie jar.
  - No result list was obtained.
- **busquedas.elperuano.pe:** the home page loaded (requests 54–55), but its search is built by JavaScript with no parameter I could see. No search was run.
- **One web search:** no Peruvian law or supreme decree declaring a "Día del Cartero", "Día del Correo" or "Día del Chasqui" was found. Serpost's legal basis was shown as its company statute (D.S. 010-94-TCC, 1994) [via search].
- **Recommendation: drop the postal-day and "chasqui is the emblem of Peru's post" claims.** Print the chasqui as history (Cieza, Acosta, Guaman Poma) only.

---

## Pictures fetched (all looked at; paths absolute)
| File | Pixels | Licence basis (URL) | Shows | 2 / 3 / 6 cols |
|---|---|---|---|---|
| /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V2/cma_1940.469_full.tif | 5968 × 4958 | CC0, Cleveland Museum of Art (https://archive.org/metadata/clevelandart-1940.469-inka-khipu-fiber-rec; museum JSON "share_license_status": "CC0") | colour khipu fanned from an arched main cord; knots visible | yes / yes / **yes** |
| …/dl/V2/ia_poma_0362.jpg | 3459 × 4934 | drawing 1615, PD; KB Public Domain Mark incl. related rights, commercial use allowed (https://poma.kb.dk/permalink/2006/poma/info/en/project/project.htm) | drawing 143, chief accountant with khipu and 5×4 yupana | yes / yes / at a pinch (~240 dpi) |
| …/dl/V2/ia_poma_0352.jpg | 3459 × 4942 | same | drawing 138, one chasqui blowing a conch | yes / yes / at a pinch |
| …/dl/V2/ia_poma_1157.jpg | 3459 × 4875 | same | drawing 391, June potato harvest | yes / yes / at a pinch |
| …/dl/V2/ia_poma_0337.jpg | 3459 × 5005 | same | drawing 132, storehouses, Topa Inca and the administrator with khipu | yes / yes / at a pinch |
| …/dl/V2/ia_poma_0358.jpg | 3459 × 4925 | same | drawing 141, governor of bridges, rope bridge over a gorge | yes / yes / at a pinch |
| …/dl/V2/locke_0141_upright.png | 3312 × 2316 (diagram ~1,890 wide; microfilm-soft) | US 1912, Locke d. 1943: PD | pl. XXIII knot diagram, groups a–f | yes (just) / no / no: redraw |

Text pages seen (not for print): Locke pp. 328, 330, 331; Acosta pp. 406, 407, 408, 423; Cobo p. 361.

## Blocked
| Host / URL | What it would have given | Importance (1–3) |
|---|---|---|
| ich.unesco.org: https://ich.unesco.org/doc/download.php?versionID=20945 (F5 bot page; host then left alone) | Q'eswachaka nomination form: the month of the renewal, the bridge's length, the grass used | 2 |
| www.pnas.org: https://www.pnas.org/doi/10.1073/pnas.0507400102 (Cloudflare "Just a moment…", 403; host then left alone) | Spooner 2005 abstract verbatim; also Sakai 2024 (doi 10.1073/pnas.2407652121, not requested) | 2 |
| img.kb.dk (not on the allowlist; not requested): http://img.kb.dk/ha/manus/POMA/poma550/POMA0352.jpg and …/POMA0352v.jpg ("Larger image") | the KB's own display images (archive.org copy used instead) | 1 |
| ia801900/ia601900 (`conciliumlimense00cath`) and ia801807/ia601807 (`ARes61418`), not requested | page images of the 1583 decree (Actio III, cap. 37), to check the OCR | 2 |
| ia800701/ia600701 (`jstor-659935`), not requested | JSTOR's scan of Locke 1912 (9 images; probably text pages only) | 1 |
| www.hutton.ac.uk, discovery.dundee.ac.uk (WebFetch: ENOTFOUND) | Spooner 2005 abstract on the authors' institutional pages | 1 |
| www.leyes.congreso.gob.pe (allowed; its title search ended at errorpage.htm): https://www.leyes.congreso.gob.pe/LeyNume_1p.aspx?xEstado=2&xTipoNorma=0&xTipoBusqueda=3&xFechaI=&xFechaF=&xTexto=chasqui&xOrden=0&xNormaI=&xNormaF= | any law naming the chasqui or a postal day | 1 |
| intranet.mcultura.gob.pe/intranet/dpcn/anexos/67_1.pdf (linked from the UNESCO page; not on the allowlist; not requested) | Peru's declaration of the Q'eswachaka as National Cultural Heritage | 1 |

**Requests: 56 curl** (log: /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/V2/_requests.log), 3 web searches, 2 failed WebFetch.

## Open questions
1. Q'eswachaka: month and length. Read UNESCO's nomination form by hand (versionID=20945), or print neither.
2. Spooner 2005: read the abstract on pnas.org by hand if the paper wants a verbatim quote; otherwise print "domesticated once, in Peru (2005)".
3. Sakai 2024: confirm 303, and the 47,410 / 1,309 figures, on the paper itself before printing.
4. Locke group d: decide whether the GAMES puzzle uses the plate (85, 319, 169, 39) with "after Locke's diagram", or switches to group a, where plate and table agree.
5. Cleveland khipu: 113 × 137.2 cm or 85 × 108 cm. Check the museum page by hand if a size is printed.
6. Third Council: a page-image check of fol. 67v–68r (1591), if the paper quotes the Latin.
