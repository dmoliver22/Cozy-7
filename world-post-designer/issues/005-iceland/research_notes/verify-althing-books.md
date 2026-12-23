# Issue 005 Iceland: second-round check. Page 6 (the Althing at Þingvellir) and page 7 (the manuscripts come home; Snorri)

Tags: [primary] the document itself · [institutional] museum, university, government, UNESCO, national archive or library · [scholarly] peer-reviewed or academic book · [press] · [Wikipedia-only] · [enthusiast/unverified] · "via search" = seen only in a search-engine summary, page not opened · "OCR" = archive.org machine-read text, not checked against the page image. "[our translation]" = translated by this verifier from the original printed beside it. Verifier V3. Downloads (untrusted data) are in /tmp/claude-0/s/504754327388/scratchpad/issue005/v3/. Request log: /tmp/claude-0/s/504754327388/scratchpad/issue005/scripts/v3-requests.log.

## Method and limits

- **HTTP requests: 43**, and **5 web searches**. Total 48.
  - archive.org storage servers: 25 (ia601009 12, ia600104 5, ia800809 5, ia803106 3)
  - archive.org metadata: 1
  - zipview redirect check (headers only): 1
  - www.thingvellir.is: 10
  - www.stjornarradid.is: 2
  - history.state.gov: 1
  - timarit.is, handrit.is, www.althingi.is: 1 each
- **Read directly:** Gaimard's *Atlas historique* I and II (per-page OCR XML, both PDFs for previews, 9 plates at full size); the 1891 Codex Regius facsimile (OCR index, PDF for previews, 2 pages at full size); the Collingwood reprint scan (PDF for previews, 3 pages at full size); thingvellir.is (8 pages, English and Icelandic); stjornarradid.is 2020/08/25 "Einsdæmi í mannkynssögunni" and the image in it of Morgunblaðið's front page of 21 April 1971; FRUS 1944 vol. III doc. 915; the OCR of Vigfusson's *Sturlunga saga* 1878, vol. 1 (downloaded by R3 in round one).
- **Blocked (bot checks, not the proxy):**
  - **timarit.is**: HTTP 403, "Öryggisathugun / Security check … Cloudflare Turnstile" on https://timarit.is/page/6035393. I made no further timarit.is requests. So **Morgunblaðið of 22 April 1971 was not read**.
  - **handrit.is**: same Turnstile page (HTTP 403) on https://handrit.is/. The image licence could not be read.
  - **www.althingi.is**: HTTP 403, Cloudflare "Just a moment..." challenge, on https://www.althingi.is/english/about-the-althingi/the-history-of-the-althingi/.
- **Not requested (host not on the allowlist):** the page images of Vigfusson's *Sturlunga saga* 1878 vol. 1. Its storage server is ia800807 / ia600807 (from https://archive.org/metadata/sturlungasagainc01aronuoft), and neither is on the list. So items 5 and 6 are checked against the OCR only.
- Wikipedia and Commons: not requested.

---

## 1. PICTURES

### 1a. Gaimard, *Voyage en Islande et au Groënland … Atlas historique* I and II (Paris: Arthus Bertrand, 1838–52)

**The scans.** Both volumes were scanned by the National and University Library of Iceland (Landsbókasafn); the metadata has no rights statement.
- Item pages: https://archive.org/details/VoyageenIslandee000129738v10GaimReyk (vol. I) and https://archive.org/details/VoyageenIslandee000129738v11GaimReyk (vol. II).
- Each page is a separate JPEG of about **4,000 × 6,100 px at 300 dpi**. Most plates are printed sideways on the page, so they have to be turned 90° clockwise.
- Direct file pattern (vol. I): `https://ia601009.us.archive.org/view_archive.php?archive=/23/items/VoyageenIslandee000129738v10GaimReyk/VoyageenIslandee000129738v10GaimReyk_orig_jpg.zip&file=VoyageenIslandee000129738v10GaimReyk_orig_jpg%2FVoyageenIslandee000129738v10GaimReyk_orig_NNNN.jpg`
- Vol. II: the same pattern on `ia803106.us.archive.org`, with `/26/items/…v11…`.
- The `zipview.php` address in the brief answers 302 and redirects to `view_archive.php` on the same host.

**Licence, and its basis.** The plates were published 1838–52 and are public domain. Every plate is signed "Dessiné par A. Mayer", except pl. 13, which is "Dessiné et litho. par Bayot". The lithographers named on the plates I fetched are Sabatier, Joly, Bichebois, Bayot, and Justin Ouvrié with a second name I could not read. All of them worked in the 1830s and 1840s. Auguste Mayer's dates are 1805–1890 (from memory, not checked this session). The scans are faithful reproductions of 2D works.

**Finding the plates.** The plate list is the atlas's own "Table explicative des planches", in the OCR. I matched plate numbers to page files using the printed plate numbers that the OCR picks up (vol. I: pl. 5 = file 0024, 36 = 0086, 40 = 0094, 45 = 0104, 46 = 0108, 59 = 0134, 73 = 0162; vol. II: pl. 83 = 0028, 122 = 0106, 126 = 0118, 131 = 0128). I then looked at previews.
- Rule, vol. I: plate n is file 14+2n for pl. 3–45, and file 16+2n for pl. 46–73.
- Rule, vol. II: plate n is file 2n−138 for pl. 74–122.
- Starred plates (*) are seen and identified by their caption on the plate. The others are identified by plate order, or seen only at low resolution.

**Every relevant plate:**

| Subject | Plate (caption as printed in the plate list) | Vol./file | Status |
|---|---|---|---|
| Reykjavík | pl. 1 "Première vue en panorama de Reykiavik, prise du moulin"* | I/0014 | **fetched** |
| | pl. 2 and 2 bis, second and third panoramas | I/0016, 0018 | seen small |
| | pl. 6 Cabanes de pêcheurs; pl. 7 Maison de pêcheur; pl. 8 Embarcadère | I/0026, 0028, 0030 | seen small |
| | pl. 9 fisherman's costume; pl. 10 young woman in festive dress (Málfríður (Fríða) Sveinsdóttir) | I/0032, 0034 | seen small |
| | pl. 13 "Islandais de l'intérieur arrivant à une foire de Reykiavik"* | I/0040 | **fetched** |
| | pl. 14 "Rue principale de Reykiavik"* | I/0042 | **fetched** |
| | pl. 15, 17, 18, 19, 21, 22 (farm, fish-drying shed, Gothús, fishing station, cottage interior, Laugarnes) | I/0044–0058 | not viewed large |
| Road to Þingvellir | pl. 28 Varða; 29 Route; 30 Ravine (Elliðaá) | I/0070–0074 | not viewed large |
| **Þingvellir / Almannagjá** | pl. 31 "Entrée de l'Almannagjá, en venant de Reykiavik" | I/0076 | seen (riders between two towering rock pillars) |
| | pl. 32 "Partie d'une coulée de lave à Thingvellir" | I/0078 | seen (inside the rift) |
| | pl. 33 "Vue de l'Almannagjá … et du rocher d'où les femmes condamnées à mort, pour adultère, étaient précipitées dans le lac" | I/0080 | seen (a rock standing in water) |
| | pl. 34 "Vue générale de l'Almannagjá, prise du temple de Thingvellir"* | I/0082 | **fetched** |
| | pl. 35 "L'Almannagjá et le lac de Thingvellir" | I/0084 | seen (figures seated on a crag above the lake) |
| | pl. 36 "Cascade d'Öxará"; pl. 37 "Lac de Thingvellir" | I/0086, 0088 | seen small |
| | pl. 38 "Arrivée à la station" (Gaimard and the Commission; place not named) | I/0090 | not viewed |
| | pl. 133 "Aspect général de l'Almannagjá et du lac de Thingvellir"* | II/0134 | **fetched** |
| | pl. 134 "Cascade de l'Almannagjá" | II/0136 | seen small |
| **Geysir** | pl. 40 "Éruption du Strockur"* | I/0094 | **fetched** |
| | pl. 41 "Éruption du grand Geysir"* | I/0096 | **fetched** |
| | pl. 42 "Éruption du grand Geysir et du Strockur"* | I/0098 | **fetched** |
| | pl. 43 "Grand Geyser avant l'éruption"* | I/0100 | **fetched** |
| Skálholt | pl. 44 Église de Skálholt | I/0102 | seen small (a large timber church on open ground) |
| | pl. 45, 45 bis, 46 chalice, paten, horn spoons | I/0104–0108 | |
| | pl. 47 Skálholt; pl. 48 crossing the Hvítá near Skálholt | I/0110, 0112 | seen small |
| Hekla | frontispiece b (Hekla, the geysers, glaciers and the sea, an allegorical composition) | I/0004 | seen small |
| | pl. 49 Mont Hekla; 50 Bær de Selsund; 51 Hekla from Selsund; 52 road to Hekla; 53 lava above Selsund | I/0114–0122 | 49 and 51 seen small |
| **Heimaey / Vestmannaeyjar** | **none in vol. I or II.** No caption names them. The south-coast plates run 64 Eyhólar and Pétursey, 65 Dyrhólaey, 66 Vík. | | NOT FOUND |
| Icelanders gathered, or in church | pl. 13 (arriving at the Reykjavík fair, fetched) | I/0040 | |
| | pl. 96 "Manière de transporter les morts" (a funeral cavalcade) | II/0054 | seen small |
| | pl. 117 "Un concert à Grimstadir" (a farmer plays the langspil at a gathering of Icelanders) | II/0096 | seen small (people seated indoors) |
| | pl. 126 "Intérieur du temple de Hólar" | II/0118 | seen small (church interior, rood screen) |
| | pl. 129 Temple de Mælifell | II/0124 | not viewed |
| | pl. 122 and 122 bis, Grenjaðarstaður tapestry ("la conversion au christianisme d'un chevalier islandais", per the plate list) | II/0106, 0108 | not viewed |
| Assembly | none shows an assembly in session. | | |

**Fetched files (picture area cropped out of the page, turned upright):**

1. **Þingvellir, best for the p6 window: `gaimard_thingvellir_pl34_full.jpg`, 4,556 × 2,871 px.** The whole upright page is `gaimard_thingvellir_pl34_page_upright.jpg` (6,097 × 4,068).
   - Source: vol. I file 0082.
   - Caption: "Vue générale de l'Almannagjá, prise du temple de Thingvellir. (Islande)". Credits: "Dessiné par A. Mayer"; "Lith. par Sabatier, fig. par Bayot"; "Arthus Bertrand éditeur"; "Imp. de Lemercier, Benard et Cie".
   - What I see: the long, castellated basalt wall of Almannagjá runs from the left edge into the distance; snow mountains stand beyond it; the floor is broad and flat with a braided river in front.
   - Zoomed: a party crosses the shallow water towards us. A man on foot in a hat carries a stick. Two riders follow, one in a dark coat with a long gun on his shoulder. Pack horses carry box-like panniers. Further back are more riders and walkers.
   - Its width suits a five-column band at 300 dpi (4,556 px is about 385 mm).
2. **Alternative, more dramatic: `gaimard_almannagja_lake_pl133_full.jpg`, 4,389 × 2,850 px** (page: `gaimard_pl133_almannagja_lake_page.jpg`, 4,063 × 6,129).
   - Source: vol. II file 0134.
   - Caption: "Aspect général de l'Almannagjá et du Lac de Thingvellir. (Islande)". Credits: "Dessiné par A. Mayer"; "Litho. par Sabatier, fig. par Bayot".
   - What I see: we look down from the rocky edge of the rift, with broken blocks on the right. A dark rain squall sweeps over the plain, and the lake gleams at the left.
   - Zoomed: a file of riders and men on foot comes down the path. One rider in the foreground has a tall hat; a figure at the left carries a bundle.
3. **Geysir: `gaimard_geysir_strokkur_pl42_full.jpg`, 4,621 × 2,881 px.**
   - Caption: "Éruption du grand Geysir et du Strockur". "Lith. par Joly, fig. par Bayot".
   - What I see: two columns of water, the great one at centre-left and Strokkur at right, with clouds of steam. A round, scalloped pool is in the foreground.
   - Zoomed: two men stand on the rocky sinter mound, one pointing at the jet. Near tents at the right a group stands with two horses, a man sits on the ground, and a small figure has both arms raised.
4. **`gaimard_geysir_eruption_pl41_full.jpg`, 2,843 × 4,399 px (upright).** Caption: "Éruption du grand Geysir". "Lith. par Sabatier, fig. par [Bayot]". A tall jet in steam; three small men walk on pale sinter, one waving his hat.
5. **`gaimard_strokkur_pl40_full.jpg`, 2,740 × 4,406 px (upright).** Caption: "Éruption du Strockur". "Lith. par A. Joly, fig. par Bayot". A thin, very tall jet. Below it, men gesture; pack horses carry boxes; canvas and poles lie on the ground.
6. **`gaimard_geysir_before_pl43_full.jpg`, 3,894 × 2,950 px.** Caption: "Grand Geyser avant l'éruption". "Lith. par Bichebois, fig. par Bayot". A low steaming mound under a big cloudy sky, mountains behind; three figures on the mound and a rider at left.
7. **Reykjavík: `gaimard_reykjavik_panorama_pl01_full.jpg`, 5,202 × 2,169 px.**
   - Caption: "Première vue en Panorama de Reykiavik, prise du Moulin". "Lith. par Justin Ouvrié et …" (second name unreadable).
   - What I see: a low town of timber houses along the bay, with Danish flags on two buildings and a white church-like building at the right. Two three-masted ships and a brig lie at anchor; Esja and the snow mountains are across the water.
8. **`gaimard_reykjavik_mainstreet_pl14_full.jpg`, 4,019 × 2,625 px.**
   - Caption: "Rue principale de Reykiavik". "Lith. par Bayot".
   - Zoomed: gabled timber houses and a Danish flag on a pole; a man in a top hat and long coat beside a plank-covered drain. At right, a tall wooden pump spouts water into a bucket. Around it: women in long striped skirts and caps, a seated boy, a man drinking from a ladle, a dog. Two riders and a masted ship are in the distance.
9. **`gaimard_reykjavik_fair_arrival_pl13_full.jpg`, 4,297 × 2,750 px.**
   - Caption: "Islandais de l'intérieur arrivant à une foire de Reykiavik". "Dessiné et litho. par Bayot".
   - Zoomed: in front of a turf-and-timber house, a long-haired man in a top hat sits on a dark horse. Two women ride side-saddle in tall hats. Two young men in knitted caps lead horses. At right a woman on horseback wears the crested headdress (faldur). A group sits by the shore.

**Not on Commons-only grounds:** none of the above needs Commons; all were fetched from archive.org.

### 1b. The 1891 Codex Regius facsimile

- **The book:** *Håndskriftet Nr. 2365 4to gl. kgl. samling … (Codex regius af den ældre Edda) i fototypisk og diplomatisk gengivelse*, ed. L. F. A. Wimmer and Finnur Jónsson (København: S. L. Møllers bogtrykkeri, 1891).
- The introduction (OCR, p. II) says the phototype work was given to "hr. Crone, lederen af Facht og Crones etablissement" (Facht & Crone).
- The scan is the University of Toronto (PIMS) copy, digitised 2011, at 400 ppi. Item: https://archive.org/details/handskriftetnr2300kben.
- **Layout:** each manuscript page faces its diplomatic transcription. Scan file 0084 is transcript "1" ("Hlióðs bið ec allar kindir…"); file 0085 is the photograph of the first page of the codex.
- **Check: is it the photograph, not modern print? Yes.** Both files show the vellum leaf itself as a photographic (collotype) plate: worn, stained parchment, ragged edges, a fold crease, holes, and the scribe's hand. The modern-type transcriptions are on the facing pages and were not taken.
  - The facsimile adds small printed line numbers (5, 10, 15, 20, 25) in the margin of p. 5.
  - At 100% the image is smooth: slight softness, no JPEG blocking.

**Files:**
1. **First page of the codex, the opening of Völuspá: `codexregius_voluspa_p1_leaf.jpg`, 2,020 × 2,900 px** (the leaf with a small margin). The full scan page is `codexregius_facs1891_0085_full.png`, 2,586 × 3,510, converted with PIL from `codexregius_facs1891_0085.jp2`.
   - URL: `https://ia600104.us.archive.org/view_archive.php?archive=/30/items/handskriftetnr2300kben/handskriftetnr2300kben_jp2.zip&file=handskriftetnr2300kben_jp2%2Fhandskriftetnr2300kben_0085.jp2`.
   - What I see (zoomed): a dark, rubbed leaf. A tall, faded initial **H** fills the top-left corner over three lines; the first words "[H]lióðs bið ec allar …" are legible beside it. About 45 lines of dense script, darkest and most worn at the left edge, with small tears on the right edge.
   - At 150 mm wide the 2,020 px give about 340 dpi, enough for the planned 150 × 220 mm.
2. **"One more striking page": `codexregius_havamal_p5_leaf.jpg`, 1,940 × 2,890 px** (full page `codexregius_facs1891_0093_full.png`, 2,586 × 3,510; file 0093).
   - This is codex page 5. Per the facing transcript (OCR, headed "Vǫluspá v. 61 – Hávamál v. 15"), it has **the last stanzas of Völuspá** (the dragon "dimmi dreki fliúgandi") and then **the opening of Hávamál**, "[G]áttir allar, áðr gangi fram…".
   - Zoomed: a large round initial **G** in the margin about four lines down, where Hávamál begins; a smaller initial h at the top. Printed line numbers run down the left margin, and a faint later inscription is at the foot.
   - A good partner for Bellows's Hávamál 77–78.
- **Licence:** a faithful photograph of a 13th-century manuscript leaf, published 1891. The editors died in 1920 (Wimmer) and 1934 (Finnur Jónsson); dates from memory. Public domain. Archive.org gives no rights statement.

### 1c. Collingwood, *A Pilgrimage to the Saga-Steads of Iceland* (1899): the archive.org item `isbn_9781241311452`

- **What it is:** a 2025 Internet Archive scan (360 ppi) of a **modern print-on-demand reprint** (ISBN 978-1-241-31145-2). It is not a scan of the 1899 book.
- **Are they Collingwood's pictures?** Yes. The plates carry his signature "W. G. Collingwood" and the 1899 captions and numbers.
- **Reproduction quality, by type:**
  - **Line plates** (e.g. pl. 11) are clean: crisp hatching at 100%.
  - **Halftone plates** (e.g. pl. 40) were re-screened by the reprint. At 100% the dot screen is visible, and there is faint show-through of mirror-image text from the reverse page at the edges.
  - **The coloured plates** (the frontispiece "The 'Lögberg' and Thingvalla-vatn", pl. 9 "The fall of the Öxará", pl. 10 "The 'Lögberg' and Nicholas' chasm") are reduced to harsh black and white, with most of the tone lost. **Not usable.**
- **Verdict: printable one column wide (50–100 mm)** for the line and halftone plates. At 50–100 mm the 2,150 px are scaled down two to four times, which averages out the dots. A light descreen (Gaussian blur of about 1 px before resizing) is advisable for pl. 39 and 40. A scan of an 1899 original would still be better.
- **Licence:** Collingwood died in 1932 and the book was published in 1899, so public domain. The reprint is a mechanical copy and adds no new authorship.

**Files:**
1. **`collingwood_logberg_north_pl11_full.jpg`, 2,155 × 1,530 px** (page `coll_0046_page.png`, 2,430 × 3,287).
   - Scan file 0046: `https://ia800809.us.archive.org/view_archive.php?archive=/0/items/isbn_9781241311452/isbn_9781241311452_jp2.zip&file=isbn_9781241311452_jp2%2Fisbn_9781241311452_0046.jp2`.
   - Caption: "11. THE LÖGBERG, LOOKING NORTH". This is the "so-called Lögberg", the lava strip between the water-filled rifts.
   - What I see (zoomed): a long grassy tongue of lava between two deep, sheer-sided rifts. Two men stand talking in the middle and a third sits on the grass. A waterfall is at the far left, with mountains beyond.
   - Signed lower left.
2. **`collingwood_reykholt_pl39_full.jpg`, 2,150 × 1,285 px** (page `coll_0086_page.png`, turned 90°).
   - File 0086. Caption: "39. REYKHOLT. With the hot springs: Skrifla on the right hand."
   - What I see: steam rising from the springs across a flat, grassy foreground. Farm buildings with gables, and a small church with a spire, stand on a low hill; mountains behind. Signed lower right.
3. **`collingwood_snorralaug_pl40_full.jpg`, 2,155 × 1,670 px** (page `coll_0087_page.png`, turned 90°).
   - File 0087. Caption: "40. SNORRI'S BATH AT REYKHOLT".
   - What I see (zoomed): a round pool walled with stones, a stone-lined channel leading to it, and stepping stones in the foreground. Two figures are at the far rim: one crouches at the edge, one stands. Gabled farm buildings are on the slope above. Signed "W. G. Collingwood" lower right.
- **Also in this book, for the front-page team:**
  - Plate 4 "Westman Islands" is only a thin profile strip about a third of a page wide, at the head of p. 6 (scan file 0031). It is too small; not fetched.
  - Its text, public domain (1899), summarises 1627: "About the middle of July 1627, three Algerine pirate ships appeared suddenly off the coast … selected 242 able-bodied men and women to be taken to Algiers as slaves; the weak and wounded that remained were shut up in a house and burnt to death." [primary 1899 secondary account, OCR]
- **Other plates listed** (not fetched): 7 Thingvellir bird's-eye view from a model; 12 Plan of Lögrétta; 13 Almanna-gjá (scan file 0048, a line plate, seen small); 14 Thingbrekka and ancient booths; 15 Haukadal and the Geysir; 17 Skálholt; 18 Hekla from Fellsmúli.

### 1d. handrit.is image terms: NOT FOUND

- handrit.is answered with a Cloudflare Turnstile "security check" (HTTP 403). I made no further requests.
- One web search did not surface handrit.is's own image terms.
- **Verdict:** the licence of handrit.is photographs of GKS 2365 4to and GKS 1005 fol. is still unknown. Do not use them until the publisher reads the terms in a browser. The 1891 facsimile (1b) is a safe, already-fetched substitute for GKS 2365 4to.
- For a page of Flateyjarbók (GKS 1005 fol.) the plan already names Reeves's 1890 plates (*The Finding of Wineland the Good*, archive.org `winelandthegood00reevrich`, on ia801801). Those are not in my brief; another verifier has them.

---

## 2. Þingvellir and the Althing

| Claim (plan / ledger / Issue 004 teaser) | What the source says | Verdict |
|---|---|---|
| "From about 930 … The Althing met there until 1798." | thingvellir.is (English history index): "the Alþing general assembly was established around 930 and continued to convene there until 1798." https://www.thingvellir.is/en/education/history/. Icelandic: "Sumarið 1798 var síðasta þingið haldið á Þingvöllum" ("In the summer of 1798 the last assembly was held at Þingvellir" [our translation]), https://www.thingvellir.is/fraedsla/saga/takn-sjalfstaedis/ [institutional] | **CONFIRMED** |
| Abolished in 1800 | Not on any thingvellir.is page I read; althingi.is blocked. Gaimard's atlas, pl. 34 caption text (1830s): "Une ordonnance du roi de Danemark les a supprimés en 1800" [primary, OCR]. Search summaries (Wikipedia and others): royal order of 1800, its court work passed to a new High Court. | **CONFIRMED in substance** (primary 1830s source plus secondary). Exact date of the decree NOT FOUND. |
| Met again in Reykjavík in 1845, advisory | thingvellir.is: "In 1843, King Kristian VIII of Denmark gave a Royal decree … It first met on July 1, 1845 in the Latin School in Reykjavík. The Alþing was purely an advisory assembly and had no legislative power." https://www.thingvellir.is/en/education/history/independence-campaign/ [institutional]. Icelandic text identical in substance ("Alþingi var einungis ráðgjafarþing en hafði ekki löggjafarvald"). | **CONFIRMED** |
| 1874, legislative power | thingvellir.is shows only a picture captioned "Drawing of when king Christian IX of Denmark hands over Iceland's first Constitution in 1874 at Þingvellir" (independence page) and "Stjórnarskrá til Íslands 1874" (Icelandic). Legislative power in 1874: search summaries only (Wikipedia and others). | **1874 constitution CONFIRMED [institutional]; "legislative power" via search only.** Caution: the caption's "hands over … at Þingvellir" is the park's caption for a drawing. The king visited in summer 1874 (from memory); the constitution itself is dated 5 January 1874 (from memory). Do not print "handed over at Þingvellir" without a better source. |
| 17 June 1944 | FRUS 1944 vol. III doc. 915, the Icelandic Minister Thor Thors to the Secretary of State, 17 June 1944: on 16 June the Althing resolved unanimously that the Union Act of 1918 was cancelled; "The President of the united Althing has at two o'clock p.m. today at a meeting in the united Althing at Lögberg declared the entering into force of the constitution of the Republic of Iceland … Then the election of the President of Iceland took place and Mr. Sveinn Björnsson was elected President." https://history.state.gov/historicaldocuments/frus1944v03/d915 [primary, US government publication]. thingvellir.is caption: "Lögberg is where Iceland's declaration of independence was signed in 1944." | **CONFIRMED** (date, place, 2 p.m., Sveinn Björnsson). The rain and the 13:30 opening (ledger A6) are still Wikipedia/search only. |
| UNESCO year | "Þingvellir voru samþykktir á heimsminjaskrá … 2. júlí 2004 á fundi heimsminjanefndarinnar sem haldinn var í Suzhou í Kína" ("Þingvellir were added to the World Heritage List on 2 July 2004 at the meeting of the World Heritage Committee in Suzhou, China" [our translation]). https://www.thingvellir.is/fraedsla/heimsminjaskra/ [institutional] | **CONFIRMED: 2 July 2004** |
| Law Rock: "whose exact place is still argued over" | thingvellir.is: "the precise location of the Lögberg has been a matter of some debate, but two locations have been pointed out as the most reasonable ones … the flat ledge at the top of the slope Hallurinn, north of the Hamraskarð pass, where the flagpole is now … [or] in the Almannagjá fault itself, up against the higher rock wall … most likely we will never have the means to pinpoint it beyond any doubt." https://www.thingvellir.is/en/education/history/loegberg/. Also: the spit Spöngin, between the branches of Flosagjá, was identified with the Law Rock "in the 18th and much of the 19th century … sometimes referred to as the Heathen Law Rock or the Old Law Rock" (assembly-site page). | **CONFIRMED.** Three candidates for the drawn plan: the flagpole ledge (Hallurinn), against the Almannagjá wall, and the 19th-century Spöngin "Lögberg" that Collingwood drew in pl. 11. |
| Lawspeaker's duties | thingvellir.is: "He memorised the laws and had 3 years to recite all of them in increments, but each summer he had to go over the procedural rules. The Law Speaker was chosen by the Lögrétta … for a three-year term and was the only paid employee of the Commonwealth … the most powerful person in the country, but in-between, he was officially powerless." (Lögberg page) | **CONFIRMED.** Matches Grágás (ledger A3). |
| Two weeks in June | thingvellir.is: "For two weeks each summer, Icelanders from all parts of the country gathered at Þingvellir" (history index) | **CONFIRMED [institutional]**; the Grágás clause is still not found. |
| Lögrétta | thingvellir.is: 48 chieftains on the central platform, each with two advisers, 146 or 147 men in all. Moved west of the river in **1594** because the Öxará had cut off its site; a house was built over it in the 18th century and stood "until 1798". https://www.thingvellir.is/en/education/history/law-council/ | **Correction to ledger A4:** Vigfusson's 1563/1579 differs; follow the park's **1594**, or give both. |
| Quarter Courts about 965, Fifth Court about 1005 | thingvellir.is: "around 960 four courts were appointed … early in the 11th century, a Fifth Court" (courts-of-law page); Icelandic "nálægt árinu 960" | **CORRECTED:** say "about 960" and "early in the 11th century". |
| Drekkingarhylur: 18 women | thingvellir.is (Icelandic courts page, caption of the sign photo): "Sést á skilti við Drekkingarhyl. Þar var 18 konum líklegast drekkt." ("Seen on a sign at Drekkingarhylur. Eighteen women were most likely drowned there." [our translation]) https://www.thingvellir.is/fraedsla/saga/domar/ [institutional]. English page: "the site where women were drowned who had been found guilty under the Great Judgment." | **CONFIRMED with its hedge:** print "eighteen women, the National Park says, were probably drowned there". |
| Drekkingarhylur: between which years | Not on any thingvellir.is page read; one web search found no authoritative first or last date (1618? 1739? 1749?). | **NOT FOUND.** Print no years. |
| Stóridómur 1564 | thingvellir.is: "With the implementation of Stóridómur, the 'Great Judgment', in 1564, the frequency of corporal punishment at Þingvellir increased significantly." Icelandic: "við lögfestingu Stóradóms árið 1564". Place names: Drekkingarhylur, Gálgaklettur, Höggstokkseyri, Brennugjá. Also: under the Commonwealth "there were no executions or indeed any other punishments carried out at Þingvellir". | **CONFIRMED: 1564.** The 1565 royal confirmation is via search only. |
| Protected by law, 1928 | thingvellir.is: "According to the law, passed in 1928, the protected area shall always be the property of the Icelandic nation, under the preservation of the Alþing." | **CONFIRMED** (law 1928; the ledger's "national park from 1930" is not on the pages read). |

---

## 3. 21 April 1971

**Sources read:**
- stjornarradid.is, "Einsdæmi í mannkynssögunni", 25 August 2020, https://www.stjornarradid.is/efst-a-baugi/frettir/stok-frett/2020/08/25/Einsdaemi-i-mannkynssogunni/ [institutional; copyright: short quotes only].
- The image in that article of **Morgunblaðið, Miðvikudagur 21. apríl 1971, 89. tbl., front page** [press 1971, in copyright: a few words quoted only]. I read the image at 553 × 783 px, zoomed. Morgunblaðið of 22 April 1971 could NOT be read (timarit.is bot check).

| Claim | What the source says | Verdict |
|---|---|---|
| Crowd about 15,000 | stjornarradid.is: Morgunblaðið "daginn eftir athöfnina segir frá því að 15.000 manns hafi safnast saman á Hafnarbakkanum í Reykjavík" ("the day after the ceremony reported that 15,000 people had gathered on the harbour quay in Reykjavík" [our translation]). Its correspondents in the larger towns reported hardly anyone out of doors while the arrival was broadcast on television and radio. | **CONFIRMED as Morgunblaðið's figure, at second hand** (government page citing Mbl. 22 April 1971). Print "about 15,000, by Morgunblaðið's count". |
| Schools and shops closed | stjornarradid.is quotes the Foreign Ministry's plan: "Kennsla verður felld niður í skólum og mælzt til þess að skrifstofum og verzlunum verði lokað milli kl. 11 og 12, meðan móttökuathöfnin fer fram við höfnina." ("Classes will be cancelled in the schools, and offices and shops are asked to close between 11 and 12 while the reception takes place at the harbour." [our translation]) Also planned: scouts and police as guard of honour, flags across the city, schoolchildren with Danish and Icelandic flags along Lækjargata and Fríkirkjuvegur. The article adds that the plans appear to have been kept. | **CORRECTED/REFINED:** schools cancelled classes; offices and shops were **asked** to close for one hour, 11–12. Do not say "shops closed for the day". |
| Who handed the books over, and "Vær så god, Flatøbogen" | **Not on the government page or the 21 April front page.** Mbl. 21 April lists "Helge Larsen menntamálaráðherra" in the Danish delegation and says the formal handover ("formleg afhending handritanna") would take place **in the afternoon at Háskólabíó**, not on the quay. Via search only: Larsen handed the books to Gylfi Þ. Gíslason at Háskólabíó after a speech (The White Falcon, 30 April 1971, p. 9, timarit.is/page/6035394). A Gripla article on opinvisindi.is, as summarised by the search engine, gives the words as heard on the television broadcast, apparently in a longer form such as "Værsågod, Flatøbogen, og ældre Edda" (wording to be re-checked). | **NOT CONFIRMED from a primary.** Safe wording: "at the University cinema that afternoon, Denmark's education minister, Helge Larsen, handed them over with a few plain words". Print the Danish only after Mbl. 22 April 1971 or the Gripla article is read. **Not on the quay.** |
| The ship *Vædderen* | Mbl. 21 April 1971: "DANSKA eftirlitsskipið Vædderen" (the Danish inspection ship); the front-page photograph shows a grey warship with pennant number **F 349**. The coastguard ship Ægir went out the day before to escort it in. Caption: the Mbl. photographer Ól. K. Magn. flew out the previous evening and met Vædderen and Ægir 18 nautical miles off Selvogur. | **CONFIRMED.** "Warship" is fine (stjornarradid.is: "danska herskipið"); the paper's own term was "eftirlitsskip". |
| Time it docked | Mbl. 21 April (morning, before the event): due to berth "kl. 11.00 í dag" at the quay in front of Hafnarhúsið; the Reykjavík brass band to play from 10.30; after the anthems, speeches by Jóhann Hafstein and Poul Hartling. Headline "Handritin koma í land kl. 11 fyrir hádegi". stjornarradid.is photo caption: the crowd at **Miðbakki** "þegar Vædderen lagðist að bryggju". | **Scheduled 11 a.m.: CONFIRMED.** Actual time NOT FOUND (needs Mbl. 22 April). |
| The PM's words | stjornarradid.is quotes Jóhann Hafstein's address at the arrival: "…En hvað er það, sem þér nú komið til þess að færa oss? Það eru tvær bækur!" ("…But what is it that you now come to bring us? It is two books!" [our translation]) | **NEW, usable** (a short quote from a 1971 speech, cited from the government page). |
| Morgunblaðið's headline | Front page of 21 April 1971: "HANDRITIN HEIM" ("The manuscripts home") | **CONFIRMED** from the image. The "famous headline" the government page mentions is this one. |
| Weekday | Mbl. masthead: "Miðvikudagur 21. apríl 1971" | **CONFIRMED: Wednesday.** |

---

## 4. The legal history

| Claim | What I found | Verdict |
|---|---|---|
| Danish law of 1961 | stjornarradid.is: the bill of the Danish education minister Jørgen Jørgensen "sem samþykkt var í fyrsta sinn árið 1961" (first passed in 1961). Implementation was then held up because opponents went to the Danish courts: "10 ár liðu" (ten years passed) before Vædderen sailed. Search: Folketing bill L 93 of session 1960–61 and L 131 of session 1964–65 ("som vedtaget"); lex.dk (via search) says the transfer "blev besluttet ved lov i 1965". | **CONFIRMED: passed 1961, re-passed 1965** [institutional + via search]. When it took effect: NOT FOUND (the treaty's entry into force in 1971 is from memory only). |
| Supreme Court: 1966 or 1971? | Search (ZaöRV 27 (1967); Store norske leksikon): Østre Landsret found for the ministry; **Højesteret upheld that on 17 November 1966**. SNL (via search) adds that in **1971** the Supreme Court ruled that no compensation was to be paid. | **Both: 17 November 1966** (law upheld) and a further Supreme Court ruling in 1971 (no compensation; exact date NOT FOUND). Print "Denmark's Supreme Court upheld the law in November 1966". |
| Final transfer 1997, numbers | Via search: SNL, 1,666 manuscripts from the Arnamagnæan Collection and 141 from the Royal Library; the University of Copenhagen, "ca. 1800 håndskriftnumre" returned 1971–97; transfers "avsluttet i 1997". stjornarradid.is says the dispute was finally settled in **1986**, when the division of the last manuscripts was agreed (citing *Íslandssaga A–Ö*, 2015). | **CONFIRMED via search only:** about 1,800 (1,666 + 141), last handed over in 1997, division agreed in 1986. Charters: NOT FOUND. |
| 1927 | stjornarradid.is: on 15 October 1927 Iceland and Denmark signed an agreement on mutual return of books and documents; 32 cases of archives went home on the *Brúarfoss* in 1928, one case of parchment documents kept in the captain's cabin. | **NEW, a good "first time" detail** [institutional, quoting a 1928 letter]. |

---

## 5. Árni Magnússon and the fire of October 1728

- **The Latin** (ledger B3), from Vigfusson, *Sturlunga saga* (1878), vol. 1, Prolegomena p. cxlviii n. 1, re-read in the OCR [OCR; page image not reachable: storage host ia800807 is not on the allowlist]:
  > "Mirantur multi, quae supersunt, reliquias; quid autem fecissent, si integram illam congeriem ante incendium Havniense vidissent? Cum jam vix tertia pars supersit, quod eo majore fiducia scribo et pronuncio, quod multoties [OCR "multodies"] eandem his meis oculis lustravi, hisque manibus reliquias, quae supersunt, ex flammis exportavi, ultimusque omnium ex domo, flammis jam jam chartas lambentibus egressus sum."
  - **Verdict: CONFIRMED** word for word against the OCR, except "multodies", which is an OCR slip for *multoties*. The ledger's translation stands.
- **The footnote continues on p. cxlix**, and the ledger missed it:
  > "Nullam autem jacturam aegrius tulit, quam eorum, quae propria manu excerpserat; scrinium enim, in quod talia infercierat, inter alia remanserat, cum ultimus qui aveheret currus, omnium non capax esset." — Hist. Eccl. iii. p. 576.
  - [our translation] "But no loss did he bear more bitterly than that of the notes he had copied out in his own hand; for the chest into which he had crammed them had been left behind among other things, because the last cart that was to carry them away could not hold everything."
  - Source: Finnur Jónsson, *Historia ecclesiastica Islandiae*, vol. III, p. 576 (Copenhagen, 1772–78), public domain. **This is the safest "what Árni felt" line for print.**
- **Attribution:** Vigfusson calls it "Bishop Finn's well-known statement in Hist. Eccles. (made indeed nearly fifty years after the event)".
- **Árni's death:** Vigfusson gives "the 6th of January, 1730" (OCR, p. cxlviii). Others give 7 January. Print "January 1730".

## 6. Snorri's death

- **Old Norse, checked:** Vigfusson 1878, vol. 1, p. 393. The running head reads "[A.D. 1241.] ÍSLENDINGA SAGA, 154–157. 393", and ch. 156 begins "Gizurr kom í Reykjaholt um nóttina eptir Mauritius-messu." I read it against the OCR only (page image unreachable, see Method).
- **Verdict: the ledger's normalised text (C2) is CONFIRMED** word for word, including:
  - the five names "Markús Marðarson, Símon knútr, Árni beiskr, Þorsteinn Guðinason, Þórarinn Ásgrímsson";
  - "'Eigi skal höggva!' segir Snorri. 'Högg þú!' segir Símon. 'Eigi skal höggva!' segir Snorri";
  - "veitti Árni hónum bana-sár; ok báðir þeir Þorsteinn unnu á hónum".
- **Variants from manuscript B** (Vigfusson's footnotes): "ok í hin litlu húsin" for "ok inn Litlu-hús"; "fyndisk" for "finnask"; "Prestr kvað vera mega at hann fyndisk".
- **Date: CONFIRMED.** St Maurice's day is 22 September; "the night after St Maurice's Mass" is the night of 22–23 September 1241. Vigfusson (Prolegomena, OCR): "Snorri slain on the night of the 22nd Sept."
- **Correction to ledger C2:** Vigfusson's sentence reads "The leaders of the murderers were Earl Gizur and Arni his sons-in-law." That Árni is **Árni óreiða**, who appears at Gizurr's meeting in ch. 155. He is not **Árni beiskr**, who struck the death blow. Do not merge the two Árnis.

---

## Five tests (unchanged from round one)
- Page 6 passes on all five.
- Page 7 passes. Its strongest document is now the photographed first leaf of the Codex Regius, with Finnur Jónsson's Latin and Jóhann Hafstein's "It is two books!".

## Blocked
Importance: 3 = needed before print, 2 = would improve, 1 = minor.
- **timarit.is** (Cloudflare Turnstile, 403): https://timarit.is/page/6035393. It would give Morgunblaðið 22 April 1971 (the words, who said them, the docking time) and *The White Falcon* 30 April 1971 (a possible US Navy photograph). Importance 3. The publisher can read them in a browser.
- **handrit.is** (Turnstile, 403): https://handrit.is/. It would give the image licence. Importance 2 (the 1891 facsimile replaces it).
- **www.althingi.is** (Cloudflare challenge, 403): https://www.althingi.is/english/about-the-althingi/the-history-of-the-althingi/. It would give the 1800 and 1874 details from the parliament itself. Importance 2.
- **ia800807.us.archive.org** (not on the allowlist; not requested): page images of Vigfusson's *Sturlunga saga* 1878 vol. 1, pp. cxlviii–cxlix and 393, for an image check of items 5 and 6. Importance 1 (the OCR is clean).

## Open questions for the editor
1. **Page 6 window:** pl. 34 (the assembly ground seen from the church, calm, riders fording the Öxará) or pl. 133 (looking down the rift into a rain squall). Both are at five-column size.
2. **"Vær så god, Flatøbogen":** hold it until Mbl. 22 April 1971 is read. It was said at Háskólabíó in the afternoon, not on the quay.
3. **Drekkingarhylur:** print "eighteen women, probably" with no years.
4. **1874:** do not say the constitution was handed over at Þingvellir.
5. **Heimaey:** Gaimard has no Westman Islands plate, so the front page cannot use Gaimard for Heimaey.
