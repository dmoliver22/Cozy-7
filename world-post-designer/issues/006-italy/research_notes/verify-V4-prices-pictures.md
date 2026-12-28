# Issue 006 Italy: checking round, V4. The euro, the Rome ticket, the Naples pictures, Bingham for the Peru teaser

Tags: [read at source] the official page or file itself was opened and read · [page image seen] the printed page was downloaded as an image and read with my own eyes (zoomed where it matters) · [not settled: why] · inherited round-one tags where quoted: [primary] [institutional] [scholarly] [press] [Wikipedia-only] [enthusiast/unverified], "via search", "via WebFetch" · [unverified: memory] = from general knowledge, not checked this session · "[our translation]" = translated by V4 from the public-domain original given beside it.

Checker V4. Ledgers checked: `regulars-strange-table-prices-games.md` (prices, The Table, Naples pictures) and `peru-teaser.md` (Bingham).
Downloads (untrusted data, never executed, read only with `python3 -I`): `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/`.
Request log: `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/_requests.log`.
Scripts: `/tmp/claude-0/s/504754327388/scratchpad/issue006/scripts/V4_get.sh` (one logged request, 3 s pause, no redirects except Met images), `V4_pages.py` (prints the OCR text of each scanned leaf from an item's hOCR page index), `V4_crop.py` (crops and zooms).

## Method and limits

- **64 requests** (63 × HTTP 200, 1 × HTTP 410), one at a time with a 3-second pause each, so the Met was never asked more than once every 3 s. There were no proxy refusals, no 429s and no 403s. No WebFetch, no WebSearch.
- Hosts used: www.ecb.europa.eu (2), www.atac.roma.it (2), archive.org metadata (5), archive.org storage servers ia800400 (7), ia803208 (5), ia800801 (6), ia800700 (6), ia801506 (3), and the Met API and images (28).
- **The Met's old search endpoint has been retired.** `https://collectionapi.metmuseum.org/public/collection/v1/search?...` answered **HTTP 410**: "/public/collection/v1/search was retired on 2026-10-01 ... use /public/collection/v1.1/search ... paginated via offset and limit". I used the replacement on the same host, `/public/collection/v1.1/search?...&offset=0&limit=N`. That is the API's own documented successor and asks nothing else of the client. **Tell the other checkers and the template:** "v1/search" no longer works. `/v1/objects/<id>` still works.
- **How the plates were found.** archive.org's "search inside" (`/fulltext/inside.php` on the storage server), plus each item's `_hocr_pageindex.json.gz` and `_hocr_searchtext.txt.gz`, give the OCR text of every leaf. Picture leaves show up as leaves with almost no text. Page images then came from `/BookReader/BookReaderImages.php?...&scale=1`, which gives the full-resolution JPEG. Every leaf number below was checked against the printed page number on the image.

---

## Q1. THE EURO

**Question, as asked:** from www.ecb.europa.eu, the euro foreign exchange reference rates (daily XML and, if needed, the 90-day XML): give the latest date and the rates for USD, GBP, CHF and JPY, and the rates for 16 December 2026 if present (round one's figure was €1 = $1.0704 and £0.83885: does it match?).

**Answer [read at source]:**
- https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml (read 28 Dec 2026, 11:43 UTC; saved `ecb_daily.xml`)
- https://www.ecb.europa.eu/stats/eurofxref/eurofxref-hist-90d.xml (saved `ecb_hist90d.xml`, 64 fixing days, 28 Sep to 24 Dec 2026)

| Date | USD | GBP | CHF | JPY |
|---|---|---|---|---|
| **24 Dec 2026 (latest published)** | **1.0695** | **0.83718** | **0.9249** | **173.21** |
| 23 Dec 2026 | 1.0678 | 0.8367 | 0.9249 | 172.73 |
| 18 Dec 2026 | 1.0704 | 0.83648 | 0.9293 | 172.87 |
| 17 Dec 2026 | 1.0711 | 0.83848 | 0.9302 | 172.65 |
| **16 Dec 2026** | **1.0704** | **0.83885** | **0.9326** | **173.42** |
| 10 Dec 2026 | 1.0855 | 0.83418 | 0.9324 | 174.98 |

- Verbatim from the 90-day file: `<Cube time="2026-12-16"><Cube currency="USD" rate="1.0704"/><Cube currency="JPY" rate="173.42"/> ... <Cube currency="GBP" rate="0.83885"/> ... <Cube currency="CHF" rate="0.9326"/>`. Each figure is the number of units of that currency that one euro buys.
- **Round one matches exactly.** The ECB's own file gives 16 Dec 2026 as $1.0704 and £0.83885. Round one's other dates also match: 17 Dec £0.83848, 18 Dec £0.83648 and 10 Dec $1.0855. The ledger's tag "[institutional via search]" can become [read at source].
- No fixings for 25 and 26 Dec (holidays). The 28 Dec rate was not yet out when I read the file (the ECB publishes in the afternoon, Central European time).
- 90-day context (28 Sep to 24 Dec 2026):
  - USD: from 1.1378 (28 Sep) down to 1.0678 (23 Dec); mean 1.1045.
  - GBP: 0.8329 to 0.85785.
  - CHF: 0.9085 to 0.9478.
  - JPY: 172.65 to 178.50.
  - The euro fell about 6% against the dollar over the quarter, so print one dated figure and never "now".

Corrects regulars-strange-table-prices-games.md: nothing to correct. Upgrade the tag on the €/$ and €/£ rows to [read at source: ECB XML]. The ECB itself also gives CHF 0.9326 and JPY 173.42 for 16 Dec 2026.

---

## Q2. A ROME BUS AND METRO TICKET (BIT)

**Question, as asked:** from www.atac.roma.it, the price of the BIT (the 100-minute single ticket) today, and whether it went up (round one heard of a planned rise to €2.00 in July 2026). Quote the page.

**Answer [read at source]: €1.50, valid 100 minutes. The rise to €2.00 had not happened by 28 December 2026.**

**English page,** https://www.atac.roma.it/en/tickets-and-passes/bit (read 28 Dec 2026; saved `atac_bit_en.html`):
> "INTEGRATED TIME TICKET — Valid for 100 minutes from first validation. On the Metro, it is valid for a single journey, even using different lines, but without passing through the turnstiles if you change between lines A-B-B1-C; passing the turnstiles is permitted only to change between line A and C. On Trenitalia vehicles it is valid for a single journey." … "Price € 1.50 · Validity 100 minutes"

The same page also gives:
- MULTIBIT (10 tickets of 100 minutes): €15.00;
- ROMA 24 hours: €8.50; 48 hours: €15.00; 72 hours: €22.00;
- weekly card (CIS): €29.00.

**Italian page,** https://www.atac.roma.it/biglietti-e-abbonamenti/bit (read 28 Dec 2026; saved `atac_bit_it.html`):
> "BIT · Biglietto Integrato a Tempo · Prezzo: € 1,50 · Validità: 100 minuti" … "Valido per 100 minuti dalla prima timbratura. In metropolitana vale per una sola corsa, anche su più linee, senza uscire dai tornelli per effettuare il cambio di linea A-B-B1-C."

[our translation] "Integrated time ticket. Price €1.50. Valid 100 minutes … Valid for 100 minutes from the first validation. On the metro it is good for one ride only, even across several lines, as long as you do not go out through the turnstiles to change between lines A-B-B1-C."

The Italian page also lists:
- Rome monthly personal pass: €35.00;
- Rome annual pass: €250.00, "Validità: 365 giorni".

**Evidence that the page was current when read:**
- Its menu offers the "Christmas Mobility Pass 2026/2027".
- Its live-news box lists "DAL 28 DICEMBRE LINEA BUS 280 MODIFICATA" and "31 DICEMBRE CONCERTO AL CIRCO MASSIMO …".
- The 10-ride MULTIBIT at €15.00 is consistent with a €1.50 single ticket.
- Residual risk: the page has no "last updated" date.
- I found no ATAC page about a planned €2.00 fare, so I can neither confirm nor deny that such a plan existed. All I can say is that it was not in force on 28 Dec 2026.

Corrects regulars-strange-table-prices-games.md: the BIT row can drop its "Check". The price is €1.50 at 28 Dec 2026, read on ATAC's own pages in English and Italian. The July 2026 rise to €2.00 did not happen, or at least was not in force on that date. Print the price as "€1.50 (2026)".

---

## Q3. NAPLES PICTURES

### 3a. De Bourcard, *Usi e costumi di Napoli e contorni descritti e dipinti*, vol. 2

**Question, as asked:** find the leaves of the plates "I mangia-maccaroni" and "Il pizzajuolo" on ia800400, download them and LOOK.

**Item:** `rcin.org.pl.WA248_143354_F-24166-2_neapol2_o_116709`.
- Metadata: https://archive.org/metadata/rcin.org.pl.WA248_143354_F-24166-2_neapol2_o_116709
- It reads:
  - title "Usi e costumi di Napoli e contorni descritti e dipinti. T. 2";
  - date 1858;
  - contributor "Library of the Institute of Literary Research PAS" (Polish Academy of Sciences);
  - **rights "Public Domain"**;
  - ppi 300;
  - description: "Na okładce data: 1866; Ryciny sygnowane przez m. in.: Filippo Palizzi, Pasquale Mattej, Teodoro Duclère, Saro Cucinotta, Francesco Pisante, Francesco Di Bartolo; 340 stron, 50 kart tablic kolorowanych" [our translation: "Cover dated 1866; plates signed by, among others, Filippo Palizzi, Pasquale Mattej, Teodoro Duclère, Saro Cucinotta, Francesco Pisante, Francesco Di Bartolo; 340 pages, 50 leaves of coloured plates"].
- **Holder:** a library in Poland, outside Italy, so the Cultural Heritage Code does not apply to this copy.
- Item page: https://archive.org/details/rcin.org.pl.WA248_143354_F-24166-2_neapol2_o_116709 (not opened; leaf pages are /page/n112 and /page/n169).

#### Picture 1: "I MANGIA-MACCARONI" (leaf 112, after p. 76, in Dalbono's chapter "La taverna")
- **File:** https://ia800400.us.archive.org/BookReader/BookReaderImages.php?zip=/28/items/rcin.org.pl.WA248_143354_F-24166-2_neapol2_o_116709/WA248_143354_F-24166-2_neapol2_o_jp2.zip&file=WA248_143354_F-24166-2_neapol2_o_jp2/WA248_143354_F-24166-2_neapol2_o_0112.jp2&id=rcin.org.pl.WA248_143354_F-24166-2_neapol2_o_116709&scale=1&rotate=0
- **Saved:** `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/bourcard2_leaf0112_mangiamaccaroni.jpg`, **1843 × 2923 px** (the whole leaf; the picture itself is about 1,800 × 2,550 px above the caption). [page image seen]
- **Signed and captioned** (zoomed): lower left "Fil. Palizzi dis.", lower right "Cucinotta inc.", printed caption "I MANGIA-MACCARONI".
- **Licence basis:** published Naples 1858 (cover 1866); "Public Domain" in the archive.org record above. Designer Filippo Palizzi and engraver Saro Cucinotta both died in the 19th century [death years 1899 and 1871: unverified: memory].
- **What it shows** (looked, and zoomed on the heads):
  - A hand-coloured print of two young men standing on a stone floor beside a rough wooden stool or table, on which stands a glass carafe of red wine.
  - The taller man tips his head back and lowers a long hank of pale pasta from his raised right hand into his open mouth. He wears a brown cap, a red neckerchief, a grey waistcoat over a blue sleeve, and brown trousers with a torn patch at the knee; he has shoes.
  - The younger one is barefoot. He wears a round dark-red cap with a knob on top, a white shirt, a yellow waistcoat and green trousers torn at the back. He bends over a plate held up at his chest, strands of pasta between plate and mouth.
- **Warning:** the library has printed a digital watermark, "http://rcin.org.pl", in grey below the caption, over a pencilled name. Crop above it: the caption line itself is clean.
- **Print verdict:** 2 columns yes; 3 columns yes (about 1,800 px across ≈ 300 dpi at 154 mm); 6 columns no (≈150 dpi).
- **Recommended first choice for the Naples macaroni sidebar.** It illustrates Dalbono's own words, printed in the same chapter: the true macaroni-eater "makes a fork of two fingers, lifts the macaroni ... half a span above his mouth" (round-one ledger B7).

#### Picture 2: "Il pizzajuolo" plate (leaf 169, facing the start of Rocco's chapter at leaf 170 = p. 123)
- **File:** the same URL pattern with `_0169.jp2`.
- **Saved:** `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/bourcard2_leaf0169.jpg`, **2866 × 1948 px**, landscape; the picture is about 2,400 × 1,700 px. [page image seen]
- **Caption:** printed in small capitals inside the grey ground-shadow. It is largely covered by the same "http://rcin.org.pl" watermark. Contrast-enhanced, the upper halves of the letters read "IL PIZZA…UOLO", consistent with "IL PIZZAJUOLO"; I cannot read every letter.
- **Signatures** (zoomed, faint): lower left "F. Pali[…] dis." (presumably Palizzi), lower right "F.P. inc." (perhaps Francesco Pisante, who is named in the catalogue [inference]).
- **Pencil:** a handwritten word at lower right, perhaps "Ciastare" (illegible).
- **What it shows** (looked, and zoomed on the table):
  - A man sits behind a plain wooden table with a grey-green top. He is wrapped in a heavy brown cloak over a coat and an apron, with a long red-and-white striped scarf and a dark cap.
  - He rests his cheek on his left hand and looks up wearily. His right hand holds a knife upright on a long, flat, golden pizza dotted with dark specks.
  - Three smaller pieces or pizzas lie at the right of the table.
  - A tin lantern on a pole stands at the left: he is selling at night.
- **Caption and quotation to go with it.** This is not the shop with its oven. It is one of the street "outposts" Rocco describes in the facing text, which reads on leaf 171 (p. 124; [read at source: OCR of the same scan], the image not downloaded):

  > "Ogni bottega ha i suoi posti avanzati, cioè dei venditori di piccole pizze di un grano o di grosse pizze tagliate in più pezzi sopra tavolini leggerissimi con cui cangiano agevolmente di luogo. Il grido ordinario di costoro è nu ra una e meza (un grano una e mezza) … I monelli o i fanciulli che vanno a bottega fan colazione colla pizza, e per lo più hanno la pasta inacetita rimasta dal dì innanzi. Più tardi, a misura che le pizze si fanno più fredde, i pezzi si fanno più grandi per allettare il compratore." (E. Rocco, "Il pizzajuolo", 1858; Rocco d. 1892 per round one; PD)

  [our translation] "Every shop has its outposts: sellers of small pizzas at one *grano* [a small coin], or of big pizzas cut into several pieces, on very light little tables that let them move easily from place to place. Their usual cry is *nu ra una e meza* (one grano and a half) … The street boys, and the lads on their way to work, breakfast on pizza, mostly made from the soured dough left over from the day before. Later, as the pizzas grow colder, the pieces grow bigger, to tempt the buyer."
- **Print verdict:** 2 columns yes; 3 columns yes (≈2,400 px); 6 columns no. The watermark sits under the picture, so crop just below the table legs and shadow.

Corrects regulars-strange-table-prices-games.md (B Pictures 1 and B7 Pictures 1): both plates are now **seen**; storage server ia800400 is allowed this round. The pizzajuolo plate shows a night street-seller at a portable table, not a shop or oven. Both scans carry a digital watermark that must be cropped out.

### 3b. Artusi, *La scienza in cucina*, first edition, 1891 (item `artusi-1891`, ia803208)

**Question, as asked:** the title page, and the dedication to his cats if it is on a page image: download and LOOK.

- **Metadata:** https://archive.org/metadata/artusi-1891
  - creator "Artusi, Pellegrino, 1820-1911";
  - **licenseurl http://creativecommons.org/publicdomain/mark/1.0/** (Public Domain Mark);
  - uploaded 2020 by a private uploader; the copy's owner is not named.
  - HERITAGE CODE: not applicable as far as known (no state collection named; a typographic page in any case).
- **"Search inside" failed** for this item: a server-side Python traceback in the JSON. So I located the leaves from the item's DjVu XML (`Artusi 1891_djvu.xml`, one request): leaf 0 is the cover, leaf 2 the title page, leaves 4–5 the dedication.

#### Picture 3: title page (leaf 2)
- **File:** https://ia803208.us.archive.org/BookReader/BookReaderImages.php?zip=/11/items/artusi-1891/Artusi%201891_jp2.zip&file=Artusi%201891_jp2/Artusi%201891_0002.jp2&id=artusi-1891&scale=1&rotate=0
- **Saved:** `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/artusi1891_leaf0002_title.jpg`, **1462 × 2136 px, greyscale**. [page image seen]
- **Text, verbatim** (zoomed on the verses):
  > IGIENE ★ ECONOMIA ★ BUON GUSTO / LA SCIENZA IN CUCINA / E / L'ARTE DI MANGIAR BENE / MANUALE PRATICO PER LE FAMIGLIE / COMPILATO / DA / PELLEGRINO ARTUSI / "Un pasto buono ed un mezzano / Mantengon l'uomo sano." "Molto cibo e mal digesto / Non fa il corpo sano e lesto." "Piglia il cibo con misura / Dai due regni di natura." "*Prima digestio fit in ore.*" / IN FIRENZE / PEI TIPI DI SALVADORE LANDI / Direttore dell'*Arte della Stampa* / 1891
- **[our translation]** "Hygiene · Economy · Good taste / Science in the kitchen and the art of eating well / A practical handbook for families / compiled by Pellegrino Artusi.
  - "One good meal and one modest one keep a man healthy."
  - "Much food, badly digested, does not make the body healthy and nimble."
  - "Take your food in moderation from the two kingdoms of nature."
  - (Latin) "Digestion begins in the mouth."
  - Florence, printed by Salvadore Landi, director of *L'Arte della Stampa*, 1891."
- **What it looks like:** clean typography with a rule and a fan-shaped ornament. The paper's fine horizontal ribbing shows across the whole page.
- **Licence:** PDM per the record above; Florence 1891; Artusi d. 1911.
- **Print verdict:** 2 columns yes; 3 columns acceptable (≈240 dpi at 154 mm); 6 columns no.

#### Picture 4: the dedication, pp. V–VI (leaves 4 and 5)
- **Saved:**
  - `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/artusi1891_leaf0004_dedica.jpg` (1478 × 2170);
  - `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/artusi1891_leaf0005_dedica2.jpg` (1475 × 2165).
  - [page image seen] on both.
- **Text, verbatim.** Under the heading "DEDICA", with a large decorated initial "A":
  > "A due de' miei migliori amici dalla candida pelle, BIANCANI e SIBILLONE, dedico questo libro.
  > A voi che, scevri d'invidia e rancore, senza annoiarvi mai, mi tenete assidua compagnia: a voi che quando stavo in cucina a provar questi piatti, soffregandovi alle mie gambe a codino ritto, smaniavate dirmi pei primi il vostro parere: a voi che, dirazzando dalla vostra stirpe, non si può dar taccia di traditori, e se di qualche raro ladrocinio siete colpevoli, sola, sola la forza irresistibile per un pezzo di cacio o per un quarto di pollo arrosto vi ha fatti prevaricare: a voi che con [p. VI] la vostra concordia insegnate agli uomini l'amor fraterno e intenti a lisciarvi e a farvi belli, non volgete la mente alle insidie.
  > A voi infine che, coi vostri lazzi e coi salti snelli e graziosi esilarandomi spesso, non mi avete mai lasciato sulle mani le impronte del disamore."
- **[our translation]**
  > "To two of my best friends, with snow-white coats, Biancani and Sibillone, I dedicate this book.
  > To you who, free of envy and spite, and never bored, keep me constant company; to you who, when I was in the kitchen trying out these dishes, rubbed against my legs with your little tails in the air, longing to be the first to give me your opinion; to you who, unlike the rest of your kind, cannot be called traitors, and who, if you are guilty of the odd theft, were led astray only by the irresistible pull of a piece of cheese or a quarter of roast chicken; to you who by your harmony teach men brotherly love and, busy grooming yourselves and making yourselves handsome, never turn your minds to scheming.
  > To you, finally, who often make me laugh with your antics and your nimble, graceful leaps, and have never left on my hands the marks of unkindness."
- **The word "gatti" (cats) does not appear.** Round one's point stands: the 1922 "Sibillone" remark settles it.
- **A find for the page designer.** Below the text on p. VI is a small printer's vignette: a **black cat sitting on a crescent moon**, its tail hanging below the moon's horn (zoom: `view_artusi_cat.jpg`). It is black, though the dedicatees were white. It is tiny, about 80 px wide in the scan, so it is far too small to reproduce; **a drawing by the paper after it** would make a charming ornament for The Table.
- **Licence:** as for Picture 3.
- **Print verdict:** both pages 2 columns at most, as page facsimiles.

Corrects regulars-strange-table-prices-games.md B1 item 8: the dedication's first word is **"A"** (the decorated initial, missed by the OCR), so it reads "A due de' miei migliori amici …" ("To two of my best friends …"). The sentence the ledger left out as "…" is now given in full above. The page image confirms the wording otherwise (checked line by line).

### 3c. The Met: 19th-century photographs of macaroni eaters or pasta drying in Naples

**Question, as asked:** search the Met (isPublicDomain true) for 19th-century photographs of macaroni eaters or pasta drying in Naples ("macaroni", "maccheroni", "Naples street", Sommer); record the best two with object ids, sizes and what they show.

**Searches** (v1.1 endpoint; see Method):
- `departmentId=19` (Photographs) `&q=macaroni` → **0**.
- `q=maccheroni` (all departments) → **0**.
- `departmentId=19&artistOrCulture=true&q=Sommer` → 15 objects. Six are by Frederick Sommer (20th century, not public domain). Nine are by Giorgio Sommer: 299472, 305832, 742731, 742736, 885051, 886081–886084, 943455, 943456.
- `departmentId=19&q=Naples%20street` → 6: 771693 and 771694 (1950s, not PD), 742731, 742736, 629811 (Pompeii), 285836.
- `departmentId=19&q=Naples` → 29 IDs. Not all were read; the unread ones are listed in "Open".

**Result [read at source]: the Met's Open Access collection has no photograph of macaroni eaters or of pasta drying** that its search can find. All nine Giorgio Sommer objects were read or seen; none shows pasta. Sommer's famous "macaroni eaters" are not at the Met under any title the search matches. This confirms round one.

**Best two Naples photographs instead (both seen):**

#### Picture 5: Met 305832, "Napoli Tarantella", Giorgio Sommer (Italian, born Germany, 1834–1914), ca. 1870, albumen silver print
- **Record:** https://collectionapi.metmuseum.org/public/collection/v1/objects/305832 (**isPublicDomain: true**; Met Open Access CC0).
- **Page:** https://www.metmuseum.org/art/collection/search/305832
- **File:** https://images.metmuseum.org/CRDImages/ph/original/DP312921.jpg (served from images2).
- **Saved:** `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/met_305832_tarantella.jpg`, **3534 × 2629 px** including the mount. The print alone is about **2,440 × 1,950 px**; the Met gives the image size as 19.7 × 25 cm.
- **What it shows** (looked, and zoomed on the caption):
  - A **staged studio tableau**, not a street.
  - Under a wooden pergola with a vine, a man in a short braided jacket and a woman in a striped skirt and white headcloth dance with arms raised.
  - At right, a man with a guitar, a girl with a tambourine, and two men at a table.
  - At left, a hooded friar, an old man in a cloak and a young man watch; a seated man leans against a basket with vegetables on the ground.
  - Two children lie on the ground in front.
  - Behind, a **painted backdrop of the bay with Vesuvius smoking**.
  - Printed on the mount: "11604 [or 1604: the first figures are unclear] NAPOLI Tarantella" and "G. Sommer · Napoli".
- **Caption rule:** it was made in Sommer's studio with a painted backdrop. Do not caption it as a street scene.
- **HERITAGE CODE:** not applicable (a photograph of people, held in New York).
- **Print verdict:** 2 columns yes; 3 columns yes; 6 columns no.

#### Picture 6: Met 285836, "Santa Lucia, Naples", Calvert Richard Jones (British, 1802–1877), 1845–46, salted paper prints from paper negatives (two prints joined as a panorama)
- **Record:** https://collectionapi.metmuseum.org/public/collection/v1/objects/285836 (**isPublicDomain: true**; Gilman Collection, 2005).
- **File:** https://images.metmuseum.org/CRDImages/ph/original/DP143018.jpg
- **Saved:** `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/met_285836_santalucia.jpg`, **1941 × 1221 px** (both prints).
- **What it shows** (looked, and zoomed):
  - Naples' Santa Lucia waterfront in brown tones.
  - In front, washing hangs on lines along a curving sea wall with steps.
  - Behind, tall many-storeyed houses with balconies, shutters and awnings, and street lamps.
  - Above them, a fortified building on a rock cliff.
  - Ghostly blurred figures in the street: people moved during the long exposure.
  - Scratched into the negatives: "42. S. Lucia" and "43. S. Lucia" with further faint script.
- **HERITAGE CODE:** not applicable (a street view, held in New York).
- **Print verdict:** 2 columns yes; 3 columns yes (≈320 dpi at 154 mm); 6 columns no.

**Also seen (all Giorgio Sommer, isPublicDomain true, hand-coloured cartes de visite, image 9.2 × 6 cm, gift of Martha M. Habermann 2022, Met title "[Neapolitan Folk Scene]", 1867–73):**
- **885051** (DP-42438-001.jpg, 1748 × 2676 incl. mount; studio no. 2798): one ragged boy picks through the hair of another, who lies across his knees.
- **886081** (DP-42440-001.jpg, 1789 × 2688; no. 2769): two barefoot boys beg from a tall gentleman in a top hat. A strong, funny picture of the "lazzaroni" type.
- **886082** (DP-42441-001.jpg, 1749 × 2686): two barefoot boys in tattered white clothes carry baskets on their heads and arms.
- **886083** (DP-42442-001.jpg, 1777 × 2723; no. 2790): a young man calling out, a basket of rags or cloth on his shoulder and a tray in his hands.
- All four saved in dl-V4 as `met_<id>.jpg`. Each is good for 2 columns.

Titles only, not downloaded: 886084 "[Fruit Seller, Italy]", 943455 "[Basket Weavers, Italy]", 943456 "[Water Seller, Italy]" (all ca. 1870, PD), and 299472 "[Plaster Casts of Bodies, Pompeii]" (ca. 1875; HERITAGE CODE: check, because it shows objects at Pompeii).

Corrects regulars-strange-table-prices-games.md (B7 Pictures 6): nothing. "No Sommer macaroni eaters at the Met" now rests on a full list of the Met's Giorgio Sommer holdings, not just two keyword searches. For a macaroni picture, **use the De Bourcard plate (Picture 1)**.

---

## Q4. BINGHAM, FOR THE PERU TEASER

**Copyright, for all of Q4:**
- *In the Wonderland of Peru* was published by the National Geographic Society, Washington, in April 1913 (https://archive.org/metadata/inwonderlandofpe00bing : date 1913, publisher "Washington, D.C. : National Geographic Society").
- *Inca Land* was published in Boston by Houghton Mifflin in 1922 (https://archive.org/metadata/incalandexplorat00bing_0 : date 1922). Its copyright page (leaf 12, OCR) reads "COPYRIGHT, 1912, 1913, AND 1914, BY HARPER & BROTHERS / COPYRIGHT, 1913, 1915, AND 1916, BY NATIONAL GEOGRAPHIC SOCIETY / COPYRIGHT, 1922, …".
- Both were published in the US before 1931, so **both are public domain in the US**.
- **Bingham died in 1956** (the archive.org creator field reads "Bingham, Hiram, 1875-1956"). Under life + 70, his rights run to **31 December 2026**, so his own text and photographs are public domain in life + 70 countries (Italy, the EU, and Peru per round one) **from 1 January 2027**, before the June 2027 issue date.
- Photographs credited to others in the same article (H. L. Tucker, E. T. Nelson, Paul Bestor, etc.) need their own check; **every picture recommended below is credited "Photo by Hiram Bingham"** or comes under *Inca Land*'s note "Except as otherwise indicated the illustrations are from photographs by the author".
- PERU HERITAGE: check (round one's note on the commercial use of the image of Machu Picchu still applies).

### 4a/4b. *National Geographic*, April 1913, "In the Wonderland of Peru": the payment to the guide (p. 403)

**Question, as asked:** find the page with the payment to Melchor Arteaga (about p. 403) and read it on the page image: "50 cents"? "two and one-half times"? Quote it. Do the same on `inwonderlandofpe00bing` if that is the better scan.

**Which scan.**
- **The full April 1913 issue** (`sim_national-geographic_the-national-geographic-magazine_1913-04_24_4`, ia801506):
  - Its OCR is nearly empty (djvu.txt 11 KB, page_numbers.json all blank), so it cannot be searched.
  - Its scandata (one request) shows 192 portrait leaves of about 7,830 × 11,610 px at 800 ppi, with no fold-out leaf.
  - I tested one leaf: leaf 48 is p. 433. It is a **microfilm** copy: greyscale, washed-out, with an "XUM" film label at the corner, and much blurrier than the paper scan (compare `view_natgeo_0048_detail.jpg` with `view_inw_0057_detail.jpg`).
- **The offprint** `inwonderlandofpe00bing` (ia800801; a 1913 National Geographic Society offprint with the magazine's own page numbers, scanned from paper at 400 ppi by BYU-Idaho) **is the better scan.** Everything below comes from it.

**p. 403 = offprint leaf 27.**
- **File:** https://ia800801.us.archive.org/BookReader/BookReaderImages.php?zip=/26/items/inwonderlandofpe00bing/inwonderlandofpe00bing_jp2.zip&file=inwonderlandofpe00bing_jp2/inwonderlandofpe00bing_0027.jp2&id=inwonderlandofpe00bing&scale=1&rotate=0
- **Saved:** `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/inwonder_leaf0027.jpg` (3105 × 4886). [page image seen, zoomed]
- **Text, verbatim:** running head "IN THE WONDERLAND OF PERU 403"; section "I. THE CITY OF MACHU PICCHU, THE CRADLE OF THE INCA EMPIRE"; right column:
  > "On the sixth day out from Cuzco we arrived at a little plantation called Mandorpampa. We camped a few rods away from the owner's grass-thatched hut, and it was not long before he came to visit us and to inquire our business. He turned out to be an Indian rather better than the average, but overfond of "fire-water." His occupation consisted in selling grass and pasturage to passing travelers and in occasionally providing them with ardent spirits. He said that on top of the magnificent precipices near by there were some ruins at a place called Machu Picchu, and that there were others still more inaccessible at Huayna Picchu, on a peak not far distant from our camp. He offered to show me the ruins, which he had once visited, if I would pay him well for his services. **His idea of proper payment was 50 cents for his day's labor. This did not seem unreasonable, although it was two and one-half times his usual day's wage.**
  > Leaving camp soon after breakfast I joined the guide, and, accompanied by a soldier that had been kindly loaned me by the Peruvian government, plunged through the jungle to the river bank, and came to a shaky little bridge made of four tree trunks bound together with vines and stretching across a stream only a few inches above the roaring rapids."
- **"50 cents" and "two and one-half times": both confirmed on the page image.**

Corrects peru-teaser.md (Machu Picchu facts, line beginning "Bingham's earliest popular account"): **the 1913 article never names Arteaga.** He is only "the owner" of the hut, "an Indian rather better than the average, but overfond of 'fire-water'". The name is absent from p. 403 and from the whole offprint's OCR (searched: 0 hits for "Arteaga"). The name comes from *Inca Land* (1922). The two accounts also differ in who did the asking:
- **1913:** the owner offers to guide them "if I would pay him well", at 50 cents. The escort is "a soldier".
- **1922:** Bingham offers, and Arteaga demurs because of the cold drizzle until offered a *sol*. The escort is "Sergeant Carrasco".

So a teaser that says "Melchor Arteaga asked for 50 cents" mixes the two sources.

**The 1912 view of Machu Picchu.**
- **The fold-out panorama is not in either scan.** The article itself says (offprint leaf 98, about p. 474–475, OCR): "THE PANORAMIC VIEW — The beautiful panoramic view of Machu Picchu, which accompanies this article as a Supplement, gives a good idea of the grand Cañon of the Urubamba as seen from Machu Picchu, of the sacred Plaza, and Intihuatana Hill, and of the East City." The Supplement was a separate sheet.
  - The sim_ scandata has no fold-out leaf.
  - The offprint's leaf-by-leaf OCR shows no leaf captioned as the panorama. The offprint's scandata was not read, so [not settled] for the offprint.
- **Best full-page 1912 views, both credited "Photo by Hiram Bingham":**

#### Picture 7 (recommended first): p. 433, "MACHU PICCHU A MONTH LATER" (offprint leaf 57)
- **File:** the URL pattern above with `_0057.jp2`.
- **Saved:** `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/inwonder_leaf0057.jpg`, page 3105 × 4886, photo printed sideways. Rotated, **the photo is about 4,130 × 2,420 px.** [page image seen; rotated preview `view_inw_0057_rot.jpg`, detail `view_inw_0057_detail.jpg`]
- **Plate caption, verbatim:** "MACHU PICCHU A MONTH LATER / A nearer view of the same place one month later, showing the terraces of the upper city and the rows of windowed houses that had been hidden for centuries beneath the tropical forest (see page 449)" · "Photo by Hiram Bingham".
- **What it shows:**
  - Tiers of stone walls climbing a slope to the left, pierced by many small rectangular niches and windows, with steep triangular gable ends standing up without roofs.
  - At right, lower houses with doorways, a short stair, and a curved stone wall.
  - In the foreground, cut stumps, felled branches, and leafy shrubs left from the clearing.
  - A bare tree at far left, and mountains and a rocky peak behind under a pale sky.
- At 100% the halftone dots are smoothed and the stonework is clear.
- **Print verdict:** 2 and 3 columns yes. 6 columns: the pixel count is enough (≥3,700), but it is a scan of a printed halftone, so it will be soft. Descreen it, and prefer 4–5 columns.

#### Picture 8: p. 432, "MACHU PICCHU AFTER TEN DAYS' CLEARING" (offprint leaf 56), the "before" of the pair
- **Saved:** `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/inwonder_leaf0056.jpg`, page 3215 × 4842. Rotated, **the photo is about 4,180 × 2,420 px.** [page image seen; `view_inw_0056_rot.jpg`]
- **Caption, verbatim:** "MACHU PICCHU AFTER TEN DAYS' CLEARING / General view of the west side of Machu Picchu, showing our camp in the upper left-hand corner and a portion of the city after ten days of clearing. Under the old tropical forest was one of the most important portions of the city. The effect of clearing this forest is shown in the next picture." · "Photo by Hiram Bingham".
- **What it shows:**
  - A steep slope still mostly covered in trees and thick scrub, with felled trunks.
  - In the middle distance, a row of pale, roofless stone buildings emerging from the green.
  - At right, a rocky knoll with a structure on top, and cloud on the mountains behind.
  - At upper left, a standing figure in a hat beside a stone wall; I cannot make out a camp at this size.
- **Print verdict:** as for Picture 7.
- Pictures 7 and 8 together are a natural before-and-after pair: "after ten days' clearing / a month later".

### 4c. *Inca Land* (1922), `incalandexplorat00bing_0` (ia800700; Princeton Theological Seminary copy, 350 ppi)

**Question, as asked:** the Machu Picchu chapter's payment ("a sol") and the Lizárraga year; quote them; record the best Machu Picchu photograph, its plate caption and its size.

**The payment: p. 315, ch. XVII "Machu Picchu" (leaf 425).**
- **File:** https://ia800700.us.archive.org/BookReader/BookReaderImages.php?zip=/12/items/incalandexplorat00bing_0/incalandexplorat00bing_0_jp2.zip&file=incalandexplorat00bing_0_jp2/incalandexplorat00bing_0_0425.jp2&id=incalandexplorat00bing_0&scale=1&rotate=0
- **Saved:** `incaland_leaf0425.jpg`, 1840 × 2799. [page image seen]
- **Text, verbatim:**
  > "We had camped at a place near the river, called Mandor Pampa. Melchor Arteaga, proprietor of the neighboring farm, had told us of ruins at Machu Picchu, as was related in Chapter X.
  > The morning of July 24th dawned in a cold drizzle. Arteaga shivered and seemed inclined to stay in his hut. I offered to pay him well if he would show me the ruins. He demurred and said it was too hard a climb for such a wet day. When he found that we were willing to pay him a *sol*, three or four times the ordinary daily wage in this vicinity, he finally agreed to guide us to the ruins. No one supposed that they would be particularly interesting. Accompanied by Sergeant Carrasco I left camp at ten o'clock and went some distance upstream."

  ("sol" is in italics on the page.)

**Lizárraga: two different years in the same book, both seen on page images.**
- **p. 324, ch. XVII (leaf 436; saved `incaland_leaf0436.jpg`).** [page image seen]
  > "When the Count de Sartiges was at Huadquiña in 1834 he was looking for ruins; yet, although so near, he heard of none here. From a crude scrawl on the walls of one of the finest buildings, we learned that the ruins were visited in **1902** by Lizarraga, lessee of the lands immediately below the bridge of San Miguel. This is the earliest local record. Yet some one must have visited Machu Picchu long before that; because in 1875, as has been said, the French explorer Charles Wiener heard in Ollantaytambo of there being ruins at "Huaina-Picchu or Matcho-Picchu." He tried to find them."
- **p. 221, ch. XI "The Search Continued" (leaf 307; saved `incaland_leaf0307.jpg`).** [page image seen]
  > "Their neighbor, Lizarraga, near the bridge of San Miguel, had reported the presence of the ruins which he first visited in **1904**, but, like our friends in Cuzco, they had paid little attention to his stories."
- p. 219 (leaf 303), also ch. XI [read at source: OCR only]: "passed the house of Señor Lizarraga, first of modern Peruvians to write his name on the granite walls of Machu Picchu".
- The book spells the name "Lizarraga", without an accent.

Corrects peru-teaser.md (line beginning "Others had been there"): the contradiction 1902/1904 is real and confirmed on the page images. The "1904" and "first of modern Peruvians" passages are in **ch. XI, "The Search Continued" (pp. 219, 221)**, not ch. X (ch. X, "Searching for the Last Inca Capital", is pp. 198–216 and holds the first Arteaga passage on p. 215). The **wall scrawl gives 1902**, so "a name and the date 1902 scrawled on a wall, Bingham wrote" remains the safe wording.

#### Picture 9: the *Inca Land* Machu Picchu plate, a double-page plate facing p. 338 (leaf 456)
- **File:** the URL pattern above with `_0456.jp2`.
- **Saved:** `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/incaland_leaf0456_plate.jpg`, **2455 × 1798 px** (the whole spread); **the photo is about 2,220 × 1,550 px.** [page image seen, foreground zoomed]
- **Plate caption, verbatim:** "THE GORGES, OPENING WIDE APART, REVEAL UILCAPAMPA'S GRANITE CITADEL, THE CROWN OF INCA LAND: MACHU PICCHU". The list of illustrations gives "… Machu Picchu 338" and "Except as otherwise indicated the illustrations are from photographs by the author."
- **What it shows:**
  - A dramatic aerial-style view down onto a sharp, forested granite peak and a lower ridge, with a river looping through the deep gorge on both sides.
  - A second steep, rounded peak at right, and high mountains with cloud filling the back.
  - Zoomed: on the lower saddle there are a few tiny rectangular structures or terraces; the ruins are only a few dozen pixels.
  - A bright vertical strip runs down the middle where the spread folds into the binding; it needs retouching.
- I do not name the peaks from the picture.
- **Print verdict:** 2 columns yes; 3 columns yes (just); 6 columns no. It is the most scenic view, but smaller than Pictures 7 and 8 and spoiled by the gutter.

**The best Machu Picchu photograph overall: Picture 7** (NatGeo 1913, p. 433, "MACHU PICCHU A MONTH LATER", Photo by Hiram Bingham, about 4,130 × 2,420 px), paired with Picture 8 as "before". Use Picture 9 if the page wants the whole mountain setting at three columns.

---

## Pictures fetched: summary (all looked at)

| # | Saved file (in dl-V4) | Pixels | Licence basis | Verdict (2 / 3 / 6 cols) |
|---|---|---|---|---|
| 1 | bourcard2_leaf0112_mangiamaccaroni.jpg | 1843 × 2923 | PD: Naples 1858; "Public Domain" in archive.org record; Polish library copy | yes / yes / no |
| 2 | bourcard2_leaf0169.jpg (Il pizzajuolo) | 2866 × 1948 | same | yes / yes / no |
| 3 | artusi1891_leaf0002_title.jpg | 1462 × 2136 grey | PDM (archive.org); 1891; Artusi d. 1911 | yes / just / no |
| 4 | artusi1891_leaf0004_dedica.jpg, _0005_dedica2.jpg | ≈1475 × 2165 | same | facsimile only, ≤ 2 |
| 5 | met_305832_tarantella.jpg | 3534 × 2629 (print ≈2440 × 1950) | Met API isPublicDomain true (CC0) | yes / yes / no |
| 6 | met_285836_santalucia.jpg | 1941 × 1221 | Met API isPublicDomain true (CC0) | yes / yes / no |
| — | met_885051, 886081, 886082, 886083 .jpg | ≈1760 × 2690 each | Met CC0 | yes / no / no |
| 7 | inwonder_leaf0057.jpg (p. 433) | photo ≈4130 × 2420 | US pub. 1913; Bingham d. 1956 | yes / yes / soft |
| 8 | inwonder_leaf0056.jpg (p. 432) | photo ≈4180 × 2420 | same | yes / yes / soft |
| 9 | incaland_leaf0456_plate.jpg | 2455 × 1798 (photo ≈2220 × 1550) | US pub. 1922; Bingham d. 1956 | yes / yes / no |
| — | natgeo1913_leaf0048.jpg (p. 433, microfilm) | 7831 × 11611 | same as 7 | do not use: blurred microfilm |

Text pages seen, not for printing as pictures:
- inwonder_leaf0027.jpg (p. 403);
- incaland_leaf0425.jpg (p. 315), incaland_leaf0436.jpg (p. 324), incaland_leaf0307.jpg (p. 221).

## Blocked

- **No proxy refusals this round.**
- https://collectionapi.metmuseum.org/public/collection/v1/search?hasImages=true&departmentId=19&q=macaroni → **HTTP 410**, endpoint retired on 2026-10-01. This is not a block. I used `/public/collection/v1.1/search` on the same host. Importance 1 (just a change of endpoint).
- https://ia803208.us.archive.org/fulltext/inside.php?item_id=artusi-1891&doc=Artusi%201891&path=/11/items/artusi-1891&q=Sibillone → HTTP 200 but a server-side error (Python traceback in the JSON). I worked round it with the DjVu XML. Importance 1.

## Open

1. The NatGeo 1913 **panoramic Supplement** (Machu Picchu, the Sacred Plaza, Intihuatana Hill and the East City) is in neither scan checked. A copy of the Supplement sheet would be the finest picture; the publisher should look for one separately. The offprint's scandata (`inwonderlandofpe00bing_scandata.xml`, ia800801) was not read.
2. Unread Met "Naples" photographs (titles unknown):
   - 771693 and 771694 were read: 1950s, not PD.
   - Not read: 281962, 291951, 272566, 272788, 272899, 700106, 764752–764761, 748255, 282766, 286574, 287727, 287956, 629811 (read: Pompeii), 285455, 306203 (read in round one).
   - One of these might show a street with pasta, though the "macaroni" search says no.
3. The pizzajuolo plate's caption is half hidden by the watermark; another copy of De Bourcard vol. 2 would show it clean.
4. Life years of Palizzi (1818–1899) and Cucinotta (1830–1871) are from memory; both are certainly 19th-century deaths.
5. The ATAC page carries no "updated" date. €1.50 is what ATAC showed on 28 Dec 2026.

Requests: **64** (log: `/tmp/claude-0/s/504754327388/scratchpad/issue006/dl-V4/_requests.log`).
