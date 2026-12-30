# Issue 008 India: fact ledger for "Zeros cut in stone". The Gwalior inscriptions of 876 and how the Indian numerals travelled

**Tags**
- [primary] the document itself (an inscription, a printed edition or facsimile of it, or an old book read as a source)
- [institutional] museum, university, government, national archive or library (archive.org catalogue records count here)
- [scholarly] a peer-reviewed paper or an academic book
- [press]
- [Wikipedia-only]
- [enthusiast/unverified]
- Suffix "via search": seen only in a search-engine snippet or summary. The page itself was not opened.
- Suffix "via WebFetch": read through WebFetch. My one WebFetch attempt failed (see Blocked), so no fact here rests on WebFetch.
- [from memory]: my own background knowledge, not checked in this session. Do not print it without a check.
- "[OCR]" after a quotation: read only in archive.org's OCR text, not checked against the page image. Quotations without that mark were read on the page image or in a clean Gutenberg transcription.
- "[our translation]": my own translation of a public-domain original. The original is printed beside it.

Where sources disagree, both are given. Researcher D.

**Files**
- Downloads (untrusted data) are in /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-D/. The request log there is _requests.log (59 requests).
- Key images:
  - ei1_leaf0173.jpg: the Gwalior plate.
  - d_plate_933.png, d_plate_270.png, d_plate_187.png, d_plate_50.png: native-pixel crops of the four numbers. The _x4 versions are enlarged with nearest-neighbour.
  - d_plate_lines1to5_right.png.
  - kaye_0201.jpg: the Bakhshālī plate.
  - alg_0002.jpg and alg_0004.jpg: Algoritmi pp. 1 and 3.
  - cma_1971.118.8.a.jpg: the Cleveland palm leaf.
  - sk_h/images/*.png: the Smith & Karpinski tables.
  - View crops are named v_*.jpg.
- Per-page OCR:
  - pages121005/ is Epigraphia Indica vol. 1, with the leaf number as file number.
  - pageskaye/ is Kaye's *Bakhshali Manuscript*.
  - pagesbu/ is Bühler's *Indische Palaeographie*.
- I reused, without new requests:
  - the Epigraphia Indica OCR in /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/P16/epi.txt;
  - the Liber abbaci OCR in /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-E/fib.txt (archive.org `bub_gb_CrdUBgtAZFoC`);
  - Skeat's *Etymological Dictionary* OCR in /tmp/claude-0/s/504754327388/scratchpad/issue006/dl-E/skeatED.txt (archive.org `etymologicaldict00skea`).
- Scripts are in /tmp/claude-0/s/504754327388/scratchpad/issue008/scripts/:
  - D_get.sh: logged fetch.
  - D_view.py: crop and zoom.
  - D_cc.py: measures glyphs as connected components.
  - D_djvupages.py: splits OCR into pages.
  - D_stack.py.

## Method and limits

**Read directly (all public domain in India and the US unless marked)**
- **E. Hultzsch, "The two inscriptions of the Vāillabhaṭṭasvāmin temple at Gwalior"**, *Epigraphia Indica* vol. I (Calcutta: Government of India, 1892), pp. 154–162, with one plate facing p. 160. Hultzsch died in 1927.
  - Scan: archive.org `in.ernet.dli.2015.121005`, https://archive.org/details/in.ernet.dli.2015.121005 (Banasthali Vidyapith copy, 513 leaves, each 1880×3029 px).
  - Read on the page images: the plate (leaf 173), p. 154 (leaf 166), pp. 159–160 (leaves 171–172).
  - pp. 155–158 and 161–162 were read in the OCR of the same scan only. Leaf = page + 12 up to p. 160; the plate is leaf 173; after the plate, leaf = page + 13.
- **A. Cunningham, *Archaeological Survey of India: Four Reports Made during the Years 1862–63–64–65*, vol. II** (Simla: Government Central Press, 1871). OCR only, archive.org `india.history.resource.87434`, https://archive.org/details/india.history.resource.87434. Cunningham died in 1893. Two earlier requests fetched vol. I by mistake (Google scans `fourreportsmade01cunngoog` and `fourreportsmade00cunngoog` are both vol. I).
- **Rājendralāla Mitra, "Vestiges of the Kings of Gwalior"**, *Journal of the Asiatic Society of Bengal* XXXI (1862), no. IV, pp. 391ff. OCR only, archive.org `journalofasiati311862asia`. Mitra died in 1891.
- **D. E. Smith and L. C. Karpinski, *The Hindu-Arabic Numerals*** (Boston and London: Ginn, 1911). Gutenberg #22599, https://www.gutenberg.org/ebooks/22599. I read the HTML, and the illustration zip was extracted. Smith died in 1944 and Karpinski in 1956, so the book is PD in India from 2017 and PD in the US (published 1911).
- **G. Bühler, *Indische Palaeographie*** (Strassburg: Trübner, 1896; Grundriss der indo-arischen Philologie I.11). OCR of the DLI scan, archive.org `in.ernet.dli.2015.340669`. Bühler died in 1898. **The Tafeln (plates) are not in this scan.** The two leaves I looked at (0104, 0530) are blank pages.
- **H. T. Colebrooke, *Algebra, with Arithmetic and Mensuration, from the Sanscrit of Brahmegupta and Bháscara*** (London: John Murray, 1817). OCR only, archive.org `algebrawitharith00brahuoft`. Its page images are on servers that are not allowed, so I did not request them.
- **W. E. Clark, *The Āryabhaṭīya of Āryabhaṭa*** (Chicago: University of Chicago Press, 1930). OCR only, archive.org `in.ernet.dli.2015.61416`. Clark died in 1960, so the book is PD in India from 2021 and in the US from 2026 (published 1930).
- **B. Boncompagni (ed.), *Trattati d'aritmetica* I: *Algoritmi de numero Indorum*** (Rome: Tipografia delle scienze fisiche e matematiche, 1857). Page images of pp. 1–3 and OCR, archive.org `bub_gb_Jyat9f1pSIYC`, https://archive.org/details/bub_gb_Jyat9f1pSIYC (Google scan of the Biblioteca Provinciale di Napoli copy).
- **B. Boncompagni (ed.), *Scritti di Leonardo Pisano* I: *Il Liber abbaci*** (Rome, 1857). OCR only, archive.org `bub_gb_CrdUBgtAZFoC` (from the Issue 006 cache). The page images are on servers that are not allowed.
- **G. R. Kaye, *The Bakhshālī Manuscript: A Study in Mediaeval Mathematics*, Parts I and II** (Calcutta: Government of India, 1927). Plate XII on the page image (leaf 201) and the OCR of the text. archive.org `mpl.091.kay.1105`, https://archive.org/details/mpl.091.kay.1105. Published 1927 as a government work, so it is PD in India (60 years from publication) and in the US (published before 1931).
- **Bodleian Library, "Carbon dating reveals Bakhshali manuscript is centuries older than scholars believed…"**, research statement by David Howell, 3 July 2017, 6 pp. OCR of a copy uploaded to archive.org, `BodleianBakshaliStatement2017`, https://archive.org/details/BodleianBakshaliStatement2017. This is a modern work. The uploader's "Public Domain Mark" on archive.org is not a licence I would rely on: treat it as in copyright, paraphrase it and use only short credited quotes.
- **Cleveland Museum of Art 1971.118.8.a** (CC0): the archive.org mirror and its metadata.
- **Wellcome Collection catalogue API**: five searches. Nothing usable (see Pictures).
- **Web searches: 11** (budget about 12):
  - the Bakhshālī critique and the press release (three searches);
  - K-127;
  - the Chaturbhuj temple photograph;
  - copper plates and forgery;
  - Casselman and the Smithsonian;
  - Führer;
  - Coedès 1931;
  - the Codex Vigilanus.

**Not read**
- Plofker, Keller, Hayashi, Montelle and Wujastyk, "The Bakhshālī Manuscript: A Response to the Bodleian Library's Radiocarbon Dating", *History of Science in South Asia* 5.1 (2017), pp. 134–150. Seen via search only; the journal site is not on the allowlist.
- Coedès 1931 (BSOS VI, p. 323): via search only.
- The Bodleian press release page (WebFetch failed).
- No proxy refusals and no 429s. One request returned 404 because of my own typo (#12, "jpg" for "jp2" in the file name); I repeated it correctly as #13.

---

## STORY 1: GWALIOR, 876. THE TEMPLE THAT ORDERED FIFTY GARLANDS A DAY (wonder)

### 1. The place and the two inscriptions

- The temple is "a small monolithic temple, which is situated on a turn of the road leading up to the Gwalior Fort. The temple was described by General Cunningham, according to whom it is now called the Chatur-bhuja Temple." (Hultzsch, EI I p. 154, page image) [primary]. URL: https://archive.org/details/in.ernet.dli.2015.121005
- Its ancient name, from the second inscription, is "the Vishnu temple called Vāillabhaṭṭa-svāmin". It was named after the founder's father, Vāillabhaṭṭa (Hultzsch p. 154, page image) [primary].
- Gwalior Fort is called Gopagiri and Gopādri in the inscriptions ("Śrī-Gopagiri (i.e. the Gwalior Fort)", p. 154) [primary].
- Cunningham, 1871: "Before reaching the Lakshman gate there is a small temple cut out of the solid rock, which is known as the Chatur-bhuji-mandar, or 'temple of the four-armed god.' Inside the temple, on the left hand, there is a long inscription, No. IV., dated in S. 933, or A. D. 876" (ASR II p. 335) [primary] [OCR]. URL: https://archive.org/details/india.history.resource.87434
- Cunningham's description of the building: "excavated from the solid rock close to the Lakshman gate of the eastern entrance. It is of small size, only 12 feet square, with a portico in front, 10 feet by 9, which is supported on 4 pillars". It has a low pyramid roof "so like the roof of the rock-cut Brahmanical temple at Dhamnar". It holds a four-armed statue of Vishnu (ASR II p. 355) [primary] [OCR].
- **Two inscriptions** (Hultzsch p. 154, page image) [primary]:
  - **First inscription.** It is "engraved over the front door of the temple" and "seems to have hitherto remained unnoticed". It has 27 Sanskrit verses and says the temple was "consecrated in the year 932 (in words)". **It has no numerals in figures.**
  - **Second inscription.** It is "found inside the temple on the left wall". It is "written in incorrect Sanskrit prose and dated in the year 933 (in words and figures)". **This is the one with the zeros.**
- Hultzsch made his "transcripts … from mechanical copies taken during a visit to Gwalior in 1885" (p. 154, page image) [primary].
- **The earlier publication.** "A rough transcript and translation of the second inscription … was published by Dr. Rājendralāla Mitra" (p. 154), i.e. JASB XXXI (1862). Mitra says the inscription is "marked No. 4 on Col. Cunningham's plates, (pl. II. fig. 4)" [primary] [OCR]. So the earliest printed facsimile of the zero inscription is Cunningham's plate in JASB 1862. I could not see it (see Blocked).
- Mitra's 1862 reading, for contrast: "measuring in length 270 cubits of the Lord paramount … and in breadth 187", dated "(in figures) S 933" [primary] [OCR]. He misread the fort-guardian's name as "Malla". Hultzsch corrected this to Alla.
- **Dates in the Christian era.**
  - Hultzsch's list of Bhojadeva's dates gives "A.D. 862 (Deogarh), 876 (Gwalior No. 1), 876 (Gwalior No. 2), and 882 (Peheva)" (p. 155) [primary] [OCR]. Cunningham also gives "S. 933, or A. D. 876".
  - See Open questions: a month-exact conversion of Māgha śudi 2 of Vikrama 933 may fall in early 877. That is [from memory] and unverified.

### 2. Where the four numbers are on the plate (looked at, cropped, measured)

**The plate**
- Plate facing p. 160. Heading: "GWALIOR INSCRIPTION OF THE YEAR 933." Bottom left: "Dr. A. Führer impressit". Bottom centre: "Scale 1-3rd of original".
- The rubbing prints as **white letters on black**. The scan is close to pure black and white (only about 8.5% mid-tones).
- About 23 lines of text are legible, followed by a scrawl. Hultzsch, footnote to line 23: "There follows an illegible scrawl, which fills the remainder of line 23 and four further lines".
- Leaf `2015.121005.Epigraphia-Indica-Vol-i_0173.jp2`, 1880×3029 px.
- Measurements are white connected components from my script D_cc.py. Coordinates are x and y in pixels on that leaf.

| Number | Where in the text | Position on leaf (x, y) | What the digits look like |
|---|---|---|---|
| **933** (the date) | Line 1, after "saṃ" and before "Māgha sudi 2 adyeha Śrī-Gopagirau" | x 1150–1234, y 360–414; three glyphs, each about 21–33 px wide and 44–49 px tall | The 9 is a loop with an inner curl; the two 3s have horizontal strokes. **No zero.** |
| **270** (garden length) | Line 4, near the right end, before "vistareṇa" ("in length") | 2 at x 1556–1582; 7 at x 1587–1613 (y 586–636, with a separate tail stroke); **0 at x 1613–1628, y 593–611** | **The zero is a small closed ring, about 16×19 px with a visible hole.** It is less than half the height of the 7 (about 45 px) and stands high in the line, level with the upper half of the 7, not on the baseline. It reads like a raised "°" after "27". |
| **187** (garden breadth) | Line 5, left part, after "hasta" | x 515–609, y 655–710 | The 1 is a hooked stroke and the 7 is the same arched form as in 270. **No zero.** |
| **50** (garlands a day) | Line 20, early in the line, after "mālā" | 5 at x 521–556, y 1891–1949 (36×59 px); **0 at x 562–579, y 1908–1926** | **The zero is again a small ring, about 18×19 px with a hole**, about a third of the height of the 5, set at mid-height. |

- Transcript to check against (Hultzsch pp. 159–160, page images) [primary]:
  - L1: "…saṃ ९३३ Māgha sudi २ …"
  - L4 ends: "…hasta २७० vistareṇa"
  - L5: "hastaśatamekaṃ saptāśītyadhikaṃ hasta १८७ puṣpavāṭikārthaṃ"
  - L20: "pañcāśat mālā ५०". The number fifty is written in words twice before the figure.
- **On the size on the stone.** The plate says it is 1/3 of the original. The scan's true resolution is not known (the DLI metadata says 300 ppi, but I have not checked this against the printed page size). If 300 ppi is right, the ring of 270 is about 1.4×1.6 mm on the plate, so about 4–5 mm on the wall, and the 7 is about 1 cm tall. **Do not print these sizes** until they are checked against a modern photograph or measurement.
- The plate is the work of an impression-maker, so it shows the cut letters as the paper took them. Strokes may be thickened or broken by the rubbing. That is why the shapes above are given only as "looks like".
- Smith & Karpinski (1911, p. 52) reproduce the two Gwalior numbers as tiny drawings (Gutenberg images 058a.png "50", 101×63 px; 058b.png "270", 115×63 px). Both are drawn with a small raised circle, which agrees with the plate [primary].

### 3. What the inscriptions say (both translations read in full)

**First inscription (over the door; dated 932 in words only)**

Hultzsch's translation, ending on p. 159 [primary]. Verses 1–25 read in the OCR; vv. 26–27 and Hultzsch's introduction read on the page image.
- **The family.** Nāgarabhaṭṭa of the Varjara family "had immigrated from Ānandapura in Lāṭamaṇḍala, i.e. Vaḍnagar in Gujarat" (p. 154, page image). His son Vāillabhaṭṭa was "chief of the boundaries … or margrave in the service of (king) Rāmadeva" (v. 7). Vāillabhaṭṭa's son Alla "was appointed to the guardianship of Gopādri, i.e. of the Gwalior Fort, by (king) Śrīmad-Ādivarāha (v. 22)".
- Alla's wives are named in vv. 23–25 (names not recorded here).
- **The poet.** Hultzsch on him: "an ingenious pandit, who was well versed in alaṃkāra. His extravagant hyperboles will appear startling and amusing even to one accustomed to the usual kāvya style." (p. 154, page image).
- v. 26: "As long as the oceans will contain unfathomable water and as long as this lofty mountain will bear on its head a mass of peaks, which touch the clouds, so long may this beautiful temple stand on earth and cover the two worlds (with its fame)." (p. 159, page image).
- v. 27: "In the year nine hundred and thirty-two, in Vaiśākha, (a statue of) Vishnu was reverently placed in this lovely temple, which consists of a single piece of rock." (p. 159, page image).
- **Ruler names, [from memory].** Rāmadeva is the Gurjara-Pratīhāra king Rāmabhadra. Ādivarāha is a title of Bhoja I ("Mihira Bhoja"). Hultzsch himself identifies "paramesvara Bhojadeva … or Śrīmad-Ādivarāha" (p. 155) [primary] [OCR].

**Second inscription (inside, left wall; 933 in words and figures)**

- **The date and the officials.** Hultzsch's translation, p. 160, read on the page image [primary]:
  > "Om. Adoration to Vishnu! In the year nine hundred and thirty-three, on the second day of the bright (half) of Māgha,—Saṃ[vat] 933, Māgha śudi 2—to-day, here at Śrī-Gopagiri, while the parameśvara Śrī-Bhojadeva was the ruler, while the guardian of the fort (koṭṭapāla) Alla commanded this (Gopagiri), while Tattaka commanded the army (and) while the merchant Vavviyāka, the trader Ichchhuvāka, and the other (members) of the board (? vāra) of the Savviyākas were administering the city, the whole town gave to the temple of the nine Durgās, viz. of Rudra, Rudrāṇī, Pūrṇāśā, &c., which Alla, the son of Vāillabhaṭṭa, had caused to be built on the further bank of the Vṛiśchikālā river, a piece of land belonging to the village of Chūḍāpallikā, which was its (viz. the town's) property, two hundred and seventy royal hastas—hasta 270—in length (and) one hundred and eighty-seven hastas—hasta 187—in breadth, for a flower-garden, on an auspicious day."
- **Two fields** (pp. 160–161) [primary] [OCR]. "on the first day of the dark half of Phālguna" the town gave two fields, "the seed required for which two (fields) is eleven droṇas of barley according to the measure of Gopagiri". The boundaries include "a piece of rock" and "a water-channel".
- **Oil for the lamps** (p. 161) [primary] [OCR].
  - Date: "on the ninth day of the dark half of Phālguna".
  - The chiefs of the oil-millers are named place by place: Śrī-Sarveśvarapura, Śrīvatsasvāmipura, Chachchikāhaṭṭikā and Nimbādityahaṭṭikā.
  - Ten men are named with their fathers, for example "Sarvasvaka, the son of Bhochchaka".
  - The guild "should give one pālikā of oil per oil-mill on the ninth day of the bright (half) of every month". The OCR reads "oTXQpaliM", so the word is to be checked on the image.
- **Garlands** (pp. 161–162) [primary] [OCR]. On the same day, the chiefs of the gardeners "who dwell on the top of Śrī-Gopagiri" are named (seven men, e.g. "Tikkuka, the son of Gahulla"). With "the other (members) of the whole guild of gardeners" they "should daily give, for (the requirements of) worship, fifty garlands—mālā 50—of such market flowers as are available at the particular season."
- **Forever** (p. 162) [primary] [OCR]: "These above-mentioned gifts were made by the above-mentioned town, &c., from their property for as long a time as the moon, the sun and the earth exist. Nobody shall cause obstruction (to the present owners). For (Vyāsa has said):— [Here follow two of the usual minatory verses]."
- **Units** (Hultzsch p. 155) [primary] [OCR]: "the measure of length was 'royal yards' (pārameśvarīya-hasta) and that of capacity 'droṇas according to the measure of Gwalior'".
- Mitra (1862) translated hasta as "cubits".
- [from memory] A hasta is roughly a forearm, about 45 cm. Even a "royal" hasta is uncertain, so **do not convert 270×187 hastas to metres in print** without a source.

### 4. Other numbers "in words and in figures" (Cunningham)
- Cunningham reports a Bhoja Deva inscription at Pehoa "dated in Samvat 276, both in words and in figures" (ASR II p. 224) [primary] [OCR]. That is the Harsha era, = A.D. 882 (Hultzsch's "882 (Peheva)").
- 276 has no zero. So the Gwalior 270 and 50 are not the only numerals of Bhoja's reign, but they are the ones with zeros.

### Myth check (Story 1)
- **"The world's oldest zero is in Gwalior."** False. It is still repeated by Indian travel and press sites (via search: thebetterindia.com/270912/…, organiser.org/2026/08/08/373932/…, newsbharati.com 2022) [press, via search].
  - Older zeros written as digits survive in South-East Asia. The Sambor stele K-127 from Cambodia is dated Śaka 605 = 683 CE (Story 2).
  - [from memory, unverified] Śaka-dated inscriptions from Sumatra of 682–683 are also often cited.
- **What can be said.** In 1910 G. F. Hill of the British Museum called it "The earliest undoubted occurrence of a zero in India" (quoted in Smith & Karpinski 1911, p. 52) [primary]. Hill's words, 1910, can be printed as a quotation with the date. Many historians still treat it as the oldest securely dated zero in India written as a digit; see Story 2 for careful wording.
- **"The temple was built in 876 BC"** (one web source, via search). Wrong. It is A.D. 876.
- **"The temple is 876 CE because the inscription says so."** Only partly true. The first inscription says Vishnu was installed in Vaiśākha of the year 932 (in words). The zero inscription is dated 933.
- **"The 270 is 270 feet."** Wrong (one web source, via search). It is 270 hastas ("royal yards").
- **"Hultzsch translated it in 1883."** Wrong (one web source, via search). He took the copies in 1885 and published in 1892. Mitra had published a translation in 1862.

### Quotations (source, date, copyright)
| Quotation | Source and date | Status |
|---|---|---|
| The garden passage, the garland passage and "as long a time as the moon, the sun and the earth exist" (all above) | Hultzsch, EI I (1892), pp. 160–162 | PD (Hultzsch d. 1927; 1892 government publication). Quote at length. pp. 161–162 are OCR: check the image before printing. |
| v. 26, v. 27 and "extravagant hyperboles…" | Hultzsch 1892, pp. 154, 159 | PD; read on the page image |
| "a small temple cut out of the solid rock…" and "only 12 feet square" | Cunningham, ASR II (1871), pp. 335, 355 | PD; OCR |
| "The earliest undoubted occurrence of a zero in India is an inscription at Gwalior, dated Samvat 933 (876 A.D.). Where 50 garlands are mentioned (line 20), 50 is written [fig]. 270 (line 4) is written [fig]." | G. F. Hill, letter quoted in Smith & Karpinski (1911), p. 52; also Hill, *Archaeologia* LXII (1910), p. 137, as S&K's fn. 187 cites it | PD (Hill d. 1948 [from memory]; published 1910/1911) |

### Emotion in one word
Wonder. A town's paperwork about flowers, oil and garden plots holds two tiny rings that changed how the world counts.

### Five tests
1. **Two sentences?** Yes (below).
2. **Physical reaction?** Yes. A ring a few millimetres wide, raised beside a 7, and fifty garlands every day "for as long a time as the moon, the sun and the earth exist".
3. **Enough beyond page one?** Yes:
   - the guild names and the oil-millers' streets;
   - the over-the-top poet of the first inscription;
   - the first inscription giving 932 in words only;
   - Cunningham's rock-cut temple, 12 feet square;
   - the plate itself.
4. **A real document?** Yes. The 1892 plate (PD) shows exactly where the zeros are.
5. **Evergreen?** Yes. Only the "oldest" claim needs dating (see Story 2).

**Retelling.** In 876 the people of Gwalior gave a rock-cut temple a flower garden 270 royal yards long and made the gardeners' guild promise 50 garlands every day, and the stone-cutter wrote both numbers in figures with a small ring for nought. Those two rings, a few millimetres across on the temple wall, are the zeros that a British Museum expert in 1910 called "the earliest undoubted occurrence of a zero in India".

### Pictures (Story 1), ranked

1. **The EI plate: "Gwalior inscription of the year 933"** (Epigraphia Indica I, 1892, facing p. 160).
   - Item: https://archive.org/details/in.ernet.dli.2015.121005
   - Largest file seen: https://ia801502.us.archive.org/BookReader/BookReaderImages.php?zip=/35/items/in.ernet.dli.2015.121005/2015.121005.Epigraphia-Indica-Vol-i_jp2.zip&file=2015.121005.Epigraphia-Indica-Vol-i_jp2/2015.121005.Epigraphia-Indica-Vol-i_0173.jp2&id=in.ernet.dli.2015.121005&scale=1
   - Size: **1880×3029 px**, greyscale but almost pure black and white.
   - Creator and date: impression by A. Führer ("Dr A Führer impressit"); published by the Government of India, 1892.
   - What it shows: the whole inscription in white on black, about 23 lines plus the scrawl. Header and scale line are printed on the plate.
   - **Licence and basis: PD in India** (government publication of 1892, more than 60 years; also the author's life + 60) **and in the US** (published before 1931).
   - Print:
     - Whole plate: 159 mm wide at 300 dpi, or 239 mm at 200 dpi. **Usable full width.**
     - The detail of the numbers is small: the "270" group (x 1540–1640) is about 100 px wide, so about 13 mm at 200 dpi.
     - Recommended detail crop: x 1300–1880, y 540–660, which gives 580×120 px, about 74 mm at 200 dpi. Enlarge it as line art, or redraw it.
   - Better scans exist at 600 ppi, but they are on servers that are not allowed (see Blocked):
     - archive.org `EpigraphiaIndicaVol1`, 600 ppi, on ia903200 and ia803200;
     - archive.org `epigraphiaindicavol1_202003_170_Q`, 600 ppi, on ia600905 and ia800905.
   - **Not a photograph**, so no URAA question. No ASI question, because it is a 19th-century impression, not a modern photograph.
2. **Native-pixel crops already made from (1):**
   - d_plate_270.png (280×90 px) and d_plate_50.png (220×85 px), in /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-D/.
   - Same licence as (1).
   - Use them as tracing references for a drawn enlargement (see the drawing spec under Story 3), not as printed photographs.
3. **Modern photograph of the inscription: Commons "File:0121521 Chaturbhuj Temple, Gwalior Fort, Madhya Pradesh 67.jpg".**
   - Seen only through a mirror in search: https://wiki.riteme.site/wiki/File:0121521_Chaturbhuj_Temple,_Gwalior_Fort,_Madhya_Pradesh_67.jpg. The mirror reports **CC0 1.0** [via search]. **Licence page not read.** Pixel size not known; the image was not looked at.
   - The mirror's description mentions the 270 and 50 with "O"-shaped digits.
   - **ASI: check** (a modern photograph of an ASI monument).
   - It is needed to show the real stone. Only use it after someone opens the Commons licence page and we look at the file.
4. **Not usable:** the much-reproduced Flickr photograph of the "270" by user ccarlstead, used by the MAA and the Smithsonian, is **CC BY-NC-ND 2.0** (via search: old.maa.org/node/3540334). Non-commercial and no-derivatives, so not allowed.
5. **Not relevant (found, not looked at):**
   - archive.org `hdl-met-photo-266884`, "Large Shrine Figure in the Happy Valley, Gwalior" (c. 1860), Met. This shows the Jain colossi, not our temple.
   - archive.org `clevelandart-2018.218-gwalior-urwai`, Photoglob, c. 1890, "Gwalior. Urwai". Urwahi is the western valley; Cunningham puts our temple by the Lakshman gate on the eastern road.
   - Wellcome "Gwalior": ten works, none of the temple. A battle gouache is CC BY-NC (not allowed).

---

## STORY 2: WHICH ZERO IS OLDEST? WHAT IS KNOWN, AND HOW TO SAY IT (suspense)

### 1. Zero as a number: Brahmagupta, 628
- **Colebrooke's English** (1817), from the *Brāhmasphuṭasiddhānta*, ch. XVIII ("Algebra"), section II "Algorithm", §§19–24, pp. 339–340 [primary] [OCR]. URL: https://archive.org/details/algebrawitharith00brahuoft
  - §19: "The sum of cipher and negative is negative; of affirmative and nought is positive; of two ciphers is cipher."
  - §20–21: "Negative, taken from cipher, becomes positive; and affirmative, becomes negative. Negative, less cipher, is negative; positive, is positive; cipher, nought."
  - §22: "The product of cipher and negative, or of cipher and affirmative, is nought; of two ciphers, is cipher."
  - §23–24: "Cipher, divided by cipher, is nought. … Positive, or negative, divided by cipher, is a fraction with that for denominator: or cipher divided by negative or affirmative."
  - p. 340: "The square of negative or affirmative is positive; of cipher, is cipher."
  - Colebrooke's footnote on division by zero: "Tach-ch'héda, having that for denominator: having, in this instance, cipher for denominator, to a finite quantity for numerator."
- **The date.** Brahmagupta wrote in Śaka 550 = A.D. 628. This is in Colebrooke's introduction [primary] [OCR]. The Bodleian statement also gives "written in 628 CE" [institutional].
- **Myth-check note.** Brahmagupta's rule "cipher, divided by cipher, is nought" (0 ÷ 0 = 0) is **not** accepted today; modern mathematics leaves 0 ÷ 0 undefined. This is a nice point for print. Do not print Brahmagupta's rules as if they were all modern arithmetic.
- These are rules for zero as a quantity, in words. The text does not show what sign he used.

### 2. Place value without a zero sign: Āryabhaṭa, 499
- Clark's translation (1930), Gaṇitapāda 2, p. 21 [primary] [OCR]: "The numbers eka [one], daśa [ten], śata [hundred], sahasra [thousand], ayuta [ten thousand], niyuta [hundred thousand], prayuta [million], koṭi [ten million], arbuda [hundred million], and vṛnda [thousand million] are from place to place each ten times the preceding."
- Clark's comment, pp. 7–8 [scholarly] [OCR]: "it is still disputed whether a symbol for zero was actually in use in Aryabhata's time… a blank column may have served to represent zero".
- The date comes from Kālakriyā 10, p. 54: "When three yugapādas and sixty times sixty years had elapsed … then twenty-three years of my life had passed". Clark (p. 55) explains this as 499 A.D. [primary] [OCR].
- **Clark's copyright:** he died in 1960. That gives India PD from 2021 and the US PD from 2026, so the book can be quoted at length. Check the death year before relying on this.

### 3. A zero in a poem: Subandhu (before c. 620)
- Bühler 1896, p. 78 [scholarly/primary] [OCR]. Subandhu's *Vāsavadattā* was praised by Bāṇa around 620. It compares the stars to noughts drawn by the Creator.
  - Original: "Nullen (śūnyabindavaḥ), die der Schöpfer bei der Berechnung (des Wertes) des Alls wegen der absoluten Wertlosigkeit des Saṃsāra mit seiner Kreide – der Mondsichel – überall auf das Firmament einzeichnete"
  - [our translation]: "noughts (śūnyabindavaḥ) which the Creator, when reckoning (the value of) the universe, drew all over the sky with his chalk, the crescent moon, because of the utter worthlessness of saṃsāra".
  - Bühler adds: "Die Null, welche Subandhu beschreibt, bestand natürlich aus einem Puncte". [our translation]: "The nought that Subandhu describes was, of course, a dot."
- Smith & Karpinski, ch. IV, footnote 195, quoting Bühler's *On the Origin of the Indian Alphabet*, p. 53 [primary]: "The Hindus call the nought explicitly śūnyabindu 'the dot marking a blank,' and about 500 A.D. they marked it by a simple dot, which latter is commonly used in inscriptions and MSS. in order to mark a blank, and which was later converted into a small circle." Their main text, p. 43, says that the tenth symbol "was called the śūnyabindu, generally shortened to śūnya (the void)."
- **The Subandhu image is PD.** Bühler died in 1898, so it can be printed in our translation with the German beside it. Name it as Bühler's reading.

### 4. The Bakhshālī manuscript (birch bark, found 1881)

**What the Bodleian said in 2017.** Research statement, 3 July 2017 [institutional]. URL: https://archive.org/details/BodleianBakshaliStatement2017. Read in full, OCR of a born-digital PDF.
- The manuscript "consists of 70 leaves of birch bark" and "was discovered in 1881 in a region of what is now Pakistan, not far from … Taxila".
- Three samples were dated:
  - Folio 16: 224–383 AD.
  - Folio 17: 680–779 AD in the statement's text, but **680–868** in its own Table 1 (OxA-35,406, 1247 ± 27 BP, 95.4%). **The statement contradicts itself here; print the table figure or neither.**
  - Folio 33: 885–993 AD.
- Five samples were taken; two were kept intact.
- In the statement's essay section, du Sautoy writes that the zero in the manuscript is "not yet a number in its own right" but a placeholder, "represented by a dot". He calls the dot "the seed from which the concept of zero as a number in its own right emerged". He credits Brahmagupta (628) with the first discussion of zero as a number. He also notes the Babylonian double wedge and the Maya shell placeholder.
- The headline claim in the press, that this is the oldest recorded origin of the zero symbol, came from this release. Examples [press, via search]:
  - www.nationalgeographic.com/history/article/origin-zero-bakhshali-manuscript-video-spd
  - archaeology.org/news/2017/09/14/170914-bakhshali-manuscript-dates/
- **Copyright: modern.** Paraphrase it. Short quotes are fine with credit ("Bodleian Libraries, 2017").

**The scholars' response** (Plofker, Keller, Hayashi, Montelle and Wujastyk, HSSA 5.1, 2017, pp. 134–150) [scholarly, via search]. URLs: https://journals.library.ualberta.ca/hssa/index.php/hssa/article/view/22 ; https://doaj.org/article/362904e31c7c466e910bb18389a6dcf6
- A bark date is not a writing date.
- The manuscript appears to be written by one scribe in one hand and one project. So the **latest** date (10th century) is the best guide to when it was written.
- The zeros in the manuscript are already numbers in their own right, not only placeholders.
- They criticise announcing results by press release without peer review.
- **Copyright: modern.** Paraphrase only.

**Later work.**
- Chivall et al., a 2024 report in the Oxford University Research Archive. It mentions further dating of folios 15, 16, 23, 33 and 55 [institutional, via search; not read]. URL: https://ora.ox.ac.uk/objects/uuid:5a6d1dd7-f20c-4209-adb6-33849f5b08f4
- Houben 2018 [Wikipedia-only].

**Kaye 1927** [primary].
- Kaye, p. 24 [OCR]: the zero sign is called "nought" or "zero", and the text also refers to it as śūnya ("empty", "a cypher") and śūnya-sthāna ("empty place"). It "occurs some twenty times but only in sections B, C, F, G, H, K". On p. 98: "The symbol for zero besides being used as such is also occasionally employed as a sort of symbol for an unknown quantity." [OCR]
- Kaye floated a 12th-century date (p. 9: "this would place the Bakhshali manuscript about the twelfth century of our era at the earliest") [OCR]. Plofker et al. and others say his view was refuted (via search).

### 5. Cambodia, 683: the Sambor stele K-127 [press and enthusiast, via search; to be checked]
- Found in 1891 at Sambor (Sambaur), on the east bank of the Mekong, in Kratié province.
- Published by George Cœdès in 1931: "À propos de l'origine des chiffres arabes", *Bulletin of the School of Oriental Studies* VI (1930–32), p. 323. Title and page are from the volume's front matter [institutional, via search]: https://core-cms.cambridgecore.org/core/services/aop-cambridge-core/content/view/0A571BBA6ADA32DB410B5EB35D2535CE/S0041977X00093071a.pdf/bso-volume-6-issue-3-cover-and-front-matter.pdf
- **The date.** The text is dated Śaka 605. Śaka 605 = A.D. 683; one source says 687, probably in error. The zero of 605 is written as **a dot** (via search; e.g. seasia.co/2017/01/18/cambodia-showcases-world-s-oldest-zero).
- It was lost after the Khmer Rouge years. The mathematician Amir Aczel found it again in an Angkor Conservation storehouse, and it is now in the National Museum, Phnom Penh [press, via search]. **Write "in 2017" or "since 2017"** for the museum display, because this will age. One search source says it was lost in the Second World War instead.
- Commons file "File:First_zero_1.jpg" (licence page not read; not looked at).

### 6. Copper plates and the forgery problem
- Bühler 1896, p. 78 [OCR]: "Das älteste epigraphische Beispiel des Gebrauches der decadischen Ziffern findet sich in der Gurjara-Inschrift von Samvat, d. h. Cedi-samvat 346 oder 595 p. Chr."
  - [our translation]: "The oldest epigraphic example of the use of the decimal figures is found in the Gurjara inscription of Saṃvat, i.e. Cedi-saṃvat, 346, or A.D. 595."
- Smith & Karpinski (p. 49, row b) draw these "Sankheda" numerals of 595 [primary].
- A scholarly note seen via search argues that "the Māṅkaṇī plates of Taralasvāmin" (the Sankheda find, Kalachuri 346 = 595) were "forged some time in the second half of the eighth century". It says they give "no sure proof that the decimal notation was in vogue for Indian inscriptions as early as the sixth century". Candidate sources: https://zenodo.org/record/375819/files/Gaur%201975.pdf and https://whatisindia.com/inscriptions/kalachuri-chedi/… ; neither was opened. **Do not print the forgery claim without opening the source.**
- Smith & Karpinski 1911, p. 52, on another early claim (a grant and coin of 738 reported by Bayley): "the reliability of Bayley's work is questioned" [primary].
- **The general point.** Copper-plate land grants were valuable title deeds and were sometimes forged centuries later. That is why historians prefer stone inscriptions on buildings, like Gwalior, whose date is tied to the monument. This general point is [scholarly, via search and Hill 1910 "undoubted"]; the explanation is mine.
- Smith & Karpinski, p. 52, note that the Bakhshālī MS "probably antedates this, using the point or dot".

### 7. Older placeholders elsewhere
- Babylonian (a double wedge as placeholder) and Maya (a shell sign): from the Bodleian statement (du Sautoy) [institutional]. Smith & Karpinski (p. 53) also note the Babylonian placeholder was not used in calculation [primary].
- **Exact dates not checked here. Do not print dates for them from this ledger.**

### 8. Before zero: the circles in Brahmi numerals are not zeros
- In the early Brahmi numeral table (Smith & Karpinski p. 25; Gutenberg images 031*.png), signs that look like circles or rings stand for 10 or 20, not zero. Those systems had separate signs for 10, 20, 100 and so on, and no place value [primary; my reading of the table, checked on the images].

### Suggested wording the paper can print (careful)
- "The Gwalior zeros of 876 are the oldest in India that are cut in stone and securely dated. In 1910 a British Museum scholar called them 'the earliest undoubted occurrence of a zero in India'."
- "Older zeros, written as dots, survive in a Cambodian inscription of 683. A mathematical manuscript on birch bark, found at Bakhshali in present-day Pakistan in 1881, has dots for zero too. Radiocarbon tests in 2017 dated some of its bark to the third or fourth century, but many historians think it was written much later, perhaps in the eighth to tenth centuries."
- "The Indian astronomer Brahmagupta, writing in 628, was the first known to give rules for calculating with zero as a number. Not all his rules survive in modern arithmetic: he held that zero divided by zero is zero."
- "Āryabhaṭa, in 499, described numbers that are 'from place to place each ten times the preceding', the idea of place value. Whether he had a sign for zero is unknown."

### Myth check (Story 2)
- **"India invented zero."** Too simple.
  - **Known:**
    - Place-value numerals with a zero sign are attested in India and in Indian-influenced South-East Asia by the 7th century.
    - Brahmagupta (628) is the earliest known text to treat zero as a number with rules.
    - The decimal digits used worldwide descend from Indian forms.
  - **Not known or not Indian alone:**
    - The placeholder idea is older elsewhere (Babylonian, Maya).
    - The single "first" zero cannot be named with certainty.
    - The oldest surviving dated zeros are in Cambodia (683) and possibly Sumatra ([from memory]), not India. Those inscriptions used Indian eras and scripts.
- **"Bakhshālī is the oldest zero, 3rd century."** Not established. The bark of one leaf is that old. When the dots were written is disputed.
- **"Āryabhaṭa invented zero."** No. His surviving text shows place value in words, and no zero sign.
- **"The circle in old Brahmi numerals is a zero."** No (see §8).

### Emotion in one word
Suspense. A 2017 radiocarbon headline, a scholarly rebuttal, a stone lost and found in Cambodia.

### Five tests
1. **Two sentences?** Yes.
2. **Physical reaction?** Moderate. The Cambodian stone rediscovered in a storehouse; the bark 1,700 years old.
3. **Enough beyond page one?** Yes, as a sidebar or fact box. It is weaker as a page lead.
4. **A real document?** Yes: the Kaye 1927 plate of folios 16–17, and the Bodleian statement.
5. **Evergreen?** Partly. The dating argument can change, so every claim should carry its year ("in 2017").

**Retelling.** Gwalior's zeros of 876 are not the world's oldest. A stone in Cambodia has a dot for zero in the year 683, and an Indian birch-bark manuscript has dots that may be older still, though scholars have argued since 2017 about when they were written. What India gave the world beyond doubt is the full system: nine digits and a zero, place value, and from Brahmagupta in 628 the rules for treating nothing as a number.

### Pictures (Story 2), ranked
1. **Kaye 1927, Plate XII: Bakhshālī folios 16 recto, 16 verso and 17 recto.**
   - Item: https://archive.org/details/mpl.091.kay.1105
   - Direct: https://ia803102.us.archive.org/BookReader/BookReaderImages.php?zip=/22/items/mpl.091.kay.1105/mpl.091.kay.1105_jp2.zip&file=mpl.091.kay.1105_jp2/mpl.091.kay.1105_0201.jp2&id=mpl.091.kay.1105&scale=1
   - Size: **3137×4546 px**, colour scan of a monochrome photographic plate. Each folio is about 2,200 px wide. (Leaf 0200 is a blank tissue page; the plate is 0201.)
   - Creator and date: G. R. Kaye (ed.), Government of India, 1927. The photographer is not named.
   - **Licence: PD in India** (photographs and government works 60 years from publication, 1927) **and in the US** (published before 1931). Not 1936–66, so no URAA flag.
   - What it shows:
     - Three ragged birch-bark leaves in Śāradā script. Folio 16 is the leaf the Bodleian dated 224–383; folio 17 the leaf it dated 680–779 or 680–868.
     - On 16 verso, bottom line, at about x 1773–1813, y 2646–2681, there is **a solid round dot about 40 px across after a curved sign**. It is the kind of dot this manuscript uses for zero; Kaye says the same dot also marks an unknown quantity. I cannot read whether it is a zero here.
     - On 16 verso there is also a decorative flower-like ornament (about x 1180–1400, y 1700–1900).
   - **Ask a Sanskritist before captioning any dot as "a zero".**
   - The original is in the Bodleian ([from memory] MS. Sansk. d. 14). Modern Bodleian photographs are not needed.
2. **Cambodia K-127: Commons "File:First_zero_1.jpg".** Licence page not read; not looked at; pixel size unknown; photographer unknown. Needed only if the paper shows the Cambodian stone; check the licence first.
3. **A drawn comparison** (paper's own drawing). Bakhshālī dot · Gwalior ring 270 · Brahmi 10 sign "that is not a zero". Trace from Kaye Plate XII, the EI plate, and S&K p. 25.

---

## STORY 3: THE JOURNEY. ŚŪNYA → ṢIFR → ZEPHIRUM → ZERO AND CIPHER (delight)

### 1. From India to Baghdad
- Smith & Karpinski (1911), p. 92 [primary; a 1911 view]. "The first definite trace that we have of the introduction of the Hindu system into Arabia dates from 773 A.D., when an Indian astronomer visited the court of the caliph, bringing with him astronomical tables which at the caliph's command were translated into Arabic by Al-Fazārī." They add that al-Khwārizmī based his tables on al-Fazārī's work.
- Smith & Karpinski, p. 97 [primary]: Muḥammad ibn Mūsā al-Khwārizmī was called to Baghdad and wrote "an arithmetic based upon these numerals". He gave, "through the Latin transliteration of his name, algoritmi, the name of algorism to the early arithmetics using the new Hindu numerals." The original Arabic text was written about 825 (p. 92: "before 825 A.D., about which time the original of the Algoritmi de numero Indorum was written").
- **Caution.** S&K say the Latin translation was made "in the time of Adelhard of Bath (c. 1180)" (p. 97). Adelard of Bath was active c. 1116–1150 [from memory], so S&K's "c. 1180" is doubtful. **Print only "a 12th-century Latin translation"** after a check.
- **Word origin [from memory].** "Algorithm" comes from "algorism" (from Algoritmi), with the spelling later influenced by Greek *arithmos*. The Skeat OCR I had has no entry for it; check it in the OED or Skeat before printing.

### 2. The Latin al-Khwārizmī: *Algoritmi de numero Indorum*

Boncompagni 1857, from Cambridge University Library MS Ii.6.5, fols. 102r–109v. Page images read [primary]. URL: https://archive.org/details/bub_gb_Jyat9f1pSIYC

- **The opening** (p. 1, page image):
  > "DIXIT algoritmi: laudes deo rectori nostro atque defensori dicamus dignas … et ut auxilietur nobis super bona uoluntate in his que decreuimus exponere ac patefacere de numero indorum per .IX. literas, quibus exposuerunt uniuersum numerum suum causa leuitatis atque abreuiationis…"

  [our translation]: "Algoritmi said: let us give due praise to God, our ruler and defender … and may He help us in our good purpose in what we have decided to set out and make plain about the numbering of the Indians by nine letters, with which they expressed all their numbers, for the sake of ease and brevity…"
- **Why he wrote** (p. 1, page image):
  > "Dixit algoritmi: Cum uidissem yndos constituisse .IX. literas in uniuerso numero suo, propter dispositionem suam quam posuerunt, uolui patefacere de opere quod fit per eas aliquid quod esset leuius discentibus, si deus uoluerit."

  [our translation]: "Algoritmi said: when I saw that the Indians had set up nine letters for all their numbering, because of the arrangement they gave them, I wished to make plain something of the work that is done with them, so that it would be easier for learners, God willing."
- **The blank where the digits should be** (p. 1, page image):
  > "Fecerunt igitur .IX. literas, quarum figure sunt he .... (1). est quoque diuersitas inter homines in figuris earum: fit autem hec diuersitas in figura quinte litere et sexte, septime quoque…"

  [our translation]: "So they made nine letters, whose shapes are these: …. There is also variety among people in their shapes; this variety is in the shape of the fifth letter and the sixth, and also of the seventh…"

  Boncompagni's footnote (1):
  > "La lacuna indicata con quattro punti nella linea 25 della presente pagina trovasi anche nel sopraccitato Codice Ii. 6. 5 della Biblioteca dell' Università di Cambridge (carta 102 recto, lin. 18)."

  [our translation]: "The gap shown by four dots in line 25 of this page is also in the Cambridge University Library manuscript Ii. 6. 5 cited above (folio 102 recto, line 18)."

  **The medieval scribe left the space for the Indian digits empty.**
- **The little circle** (p. 3, page image):
  > "Proposuerunt igitur ei unam differentiam, et posuerunt in ea circulum paruulum in similitudine .o. litere, ut per hoc scirent quod differentia unitatum esset uacua, et nichil numeri esset in ea preter circulum paruulum, quem diximus occupare eam"

  [our translation]: "So they set aside one place for it, and put in that place a little circle like the letter o, so that by this they would know that the place of the units was empty and that there was no number in it except the little circle which, as we said, occupies it."
- On p. 6 [OCR]: "nisi circulus sit qui nichil est" — [our translation] "unless it is the circle, which is nothing".

### 3. Fibonacci, *Liber abbaci* (incipit dated 1202)

Boncompagni 1857, OCR only [primary] [OCR]. Page numbers are from the OCR page markers (prologue p. 1, ch. 1 p. 2): check them on the images.

- **Incipit:** "Incipit liber Abaci Compositus a leonardo filio Bonaci Pisano In Anno M°cc°ij°" — [our translation] "Here begins the Book of the Abacus, composed by Leonardo, son of Bonacci, of Pisa, in the year 1202". The OCR reads "M * cc* ij.°".
- **Which edition this is [from memory].** The text that survives is Leonardo's revision addressed to Michael Scot (c. 1228). The dedication "magister Michael Scotte" opens the prologue in this edition [OCR]. Print "1202" as the date of the first version.
- **His first sentence about the Indian figures** (prologue):
  > "Cum genitor meus a patria publicus scriba in duana bugee pro pisanis mercatoribus ad eam confluentibus constitutus preesset, me in pueritia mea ad se uenire faciens, inspecta utilitate et commoditate futura, ibi me studio abbaci per aliquot dies stare uoluit et doceri. Vbi ex mirabili magisterio in arte per nouem figuras indorum introductus, scientia artis in tantum mihi pre ceteris placuit…"

  I silently corrected the OCR errors ("hugee", "iu", "ucuire", "noucm", "milii"). The exact spelling must be checked on the page image.

  [our translation]: "When my father, appointed by his homeland as public scribe in the customs house at Bugia for the Pisan merchants who gathered there, was in charge, he had me come to him in my boyhood and, with an eye to usefulness and future advantage, wanted me to stay there some days to study the abacus and be taught. There, introduced to the art through the nine figures of the Indians by a wonderful teaching, I liked the knowledge of that art so much more than any other…"
- **The other methods, compared** (prologue):
  > "Sed hoc totum etiam et algorismum atque arcus pictagore quasi errorem computaui respectu modi indorum."

  [our translation]: "But all this, and even algorism and the arcs of Pythagoras, I counted almost a mistake compared with the method of the Indians."
- **The first sentence of chapter 1**, the one usually quoted:
  > "Nouem figure indorum he sunt 9 8 7 6 5 4 3 2 1. Cum his itaque nouem figuris, et cum hoc signo 0, quod arabice zephirum appellatur, scribitur quilibet numerus, ut inferius demonstratur."

  [our translation]: "The nine figures of the Indians are these: 9 8 7 6 5 4 3 2 1. With these nine figures, and with this sign 0, which in Arabic is called zephirum, any number whatever is written, as is shown below."
- **Sigler's English (2002) is in copyright.** I used none of it.
- Bugia is Béjaïa in present-day Algeria [from memory].

### 4. The names of zero
- Smith & Karpinski, pp. 55–59 [primary]:
  - Sanskrit śūnya ("empty") became Arabic aṣ-ṣifr or ṣifr.
  - Leonardo wrote "zephirum" (1202). Maximus Planudes wrote "tziphra" (c. 1330).
  - Italian forms followed: "zeuero" (Jacob of Florence, 1307), "çeuero" (1370) and "zepiro", and finally "zero". S&K date the earliest printed "zero" in an arithmetic to Calandri, 1491.
  - "Cipher" and French "chiffre" come from the same Arabic ṣifr.
- Skeat, *Etymological Dictionary* [primary] [OCR]. Skeat died in 1912, so this is PD.
  - **CIPHER**: "the figure o in arithmetic … OF. cifre … Span. cifra … Arab. sifr, a cipher … lit. 'an empty thing;' … (A translation of Skt. śūnyam, a cipher, neut. of śūnya-, empty.) Cipher is a doublet of zero".
  - **ZERO**: "A late word, added by Todd to Johnson … Ital. zero … A contracted form of zefiro … Low L. zephyrum … Arab. sifr … the old Latin treatises on arithmetic wrote zephyrum for Arab. sifr, which became, in Italian, zefiro, and (by contraction) zero."
- **So "zero" and "cipher" are the same word, twice borrowed**, and both translate the Sanskrit for "empty".

### 5. First European appearance of the nine digits (no zero)
- The Codex Vigilanus (Albelda, Spain, finished 976) shows the digits 1–9 and **not zero**. It is held at El Escorial (via search; [Wikipedia-only]/enthusiast sources). Commons "File:Codex_Vigilanus_Primeros_Numeros_Arabigos.jpg" — licence page not read; not looked at.

### Myth check (Story 3)
- **"The Arabs invented our numerals."** No. The Arabic and Latin sources themselves name India:
  - "de numero indorum" (Algoritmi);
  - "nouem figure indorum" (Leonardo).
  The Arabs carried and developed them.
- **"Fibonacci introduced zero to Europe."** He made the system famous through the Liber abbaci. But Latin translations of al-Khwārizmī (12th century) already described the "circulus", and the Codex Vigilanus has the nine digits in 976.
- **"Algorithm is from Greek arithmos."** Only the spelling was influenced. The word is from al-Khwārizmī's name ([from memory]; S&K p. 97 for "algorism").

### Emotion in one word
Delight. The scribe's blank where the digits should go; "zero" and "cipher" being one word; a boy in a customs house falling for "the nine figures of the Indians".

### Five tests
1. **Two sentences?** Yes.
2. **Physical reaction?** Yes. The gap of four dots in a 12th-century manuscript where nobody drew the digits.
3. **Enough beyond page one?** Yes, with the drawing of how the digits changed.
4. **A real document?** Yes. Algoritmi p. 1 and p. 3 (1857 print of the Cambridge MS); the Liber abbaci.
5. **Evergreen?** Fully.

**Retelling.** The Sanskrit word for zero, śūnya, "empty", was translated into Arabic as ṣifr, written in Latin as zephirum and worn down in Italian to zero, while the same Arabic word gave English "cipher". In the oldest Latin book on the Indian numerals, which gave us the word "algorithm", the scribe left a blank where the digits should have been drawn, and the text explains the "little circle like the letter o" that marks an empty place.

### Pictures (Story 3), ranked
1. **Drawing of how the digits changed, by the paper** (allowed: drawn by the paper; trace from PD sources). Spec:
   - **Row 1, Brahmi numerals** (1st–3rd centuries): trace 1–9 from Smith & Karpinski p. 25 (Gutenberg images 031.png–031l.png, each row 1157×72 px; rows labelled Aśoka, Śaka, Nāgarī, Nasik, Kṣatrapa, Kuṣana, Gupta, Valabhī…). Caption: no zero, and separate signs for 10, 20, etc. **The circles here mean 10 or 20, not zero.**
   - **Row 2, Gwalior 876**: trace from the EI plate (leaf 0173). Digits present: 9 and 3 (line 1), 2 (line 1, "sudi 2", and line 4), 7 and 0 (line 4), 1, 8 and 7 (line 5), 5 and 0 (line 20). **4 and 6 are missing**; take them from S&K p. 49 row d (Asni, 917) and label them as such. Show the 270 and 50 whole, with the raised small ring.
   - **Row 3, Arabic forms**: S&K p. 69 (images 075a–075f, 1103×104 px each) for the West Arabic (ġubār) and East Arabic forms. Check the labels in S&K before captioning which is which.
   - **Row 4, European 12th–14th centuries**: S&K p. 49 rows h–k (055h–055k, 1210×153 px) and the apices forms on p. 88 (094a–094i, 1162×120–144 px).
   - **Row 5, the modern digits 0–9.**
   - **Bühler 1896, Tafel IX**, would be the best scholarly table, but **it is not in the scan I could reach**.
   - **No maps** (rule against outer borders of India). If a route is wanted, use a plain arrow diagram "India → Baghdad → Spain/North Africa → Pisa" with no outlines.
2. **Algoritmi de numero Indorum, p. 1 (1857)**, showing "Fecerunt igitur .IX. literas, quarum figure sunt he …." and the footnote.
   - Item: https://archive.org/details/bub_gb_Jyat9f1pSIYC
   - Direct: https://ia800800.us.archive.org/BookReader/BookReaderImages.php?zip=/25/items/bub_gb_Jyat9f1pSIYC/bub_gb_Jyat9f1pSIYC_jp2.zip&file=bub_gb_Jyat9f1pSIYC_jp2/bub_gb_Jyat9f1pSIYC_0002.jp2&id=bub_gb_Jyat9f1pSIYC&scale=1
   - Size: **1803×2500 px** greyscale. p. 3 (the circulus passage) is leaf _0004, 1799×2500.
   - Creator and date: B. Boncompagni, Rome, 1857. **PD everywhere.**
   - What I saw: typeset Latin, heading "ALGORITMI DE NUMERO INDORUM", with the margin note "car. 102 recto".
   - **Crop out** the round stamp "Biblioteca Provinciale di Napoli" at top right and the "Digitized by Google" mark at bottom right.
   - Typeset text, not a manuscript, so it is visually plain. Best used as a small crop of the line "quarum figure sunt he …. (1)" with the footnote.
3. **Cleveland Museum of Art 1971.118.8.a: colophon leaf from *The Story of Kālakācārya*, Gujarat, 1279, palm leaf, 5.6 × 33 cm.**
   - Item: https://archive.org/details/clevelandart-1971.118.8.a-leaf-from-a-jain-man ; museum page https://www.clevelandart.org/art/1971.118.8.a
   - Direct: https://ia800802.us.archive.org/1/items/clevelandart-1971.118.8.a-leaf-from-a-jain-man/1971.118.8.a_full.jpg
   - Size: **7152×1456 px**, colour.
   - **CC0** (Cleveland Open Access, stated in the mirror's metadata).
   - What I saw:
     - Black Devanagari text on a brown palm leaf, with red ruled margins.
     - In the right margin, inside a faded red disc, a three-digit folio number in decimal Nagari digits. **It contains no zero.** I read the first digit as 1; the rest is uncertain.
     - The left margin has letter-numerals stacked vertically.
   - It shows Indian decimal digits in daily use in 1279. **It does not show a zero**, so it is only a secondary picture. It prints well: 7152 px gives 600 mm at 300 dpi.
4. **Codex Vigilanus, 976**: Commons "File:Codex_Vigilanus_Primeros_Numeros_Arabigos.jpg". Licence page not read; not looked at; pixel size unknown. The manuscript is PD by age, but the photograph's status (Escorial, Spain) is not known.
5. **Liber abbaci page images**: not reachable (servers not allowed; see Blocked).

---

## Pictures: overall ranking for the editor
1. EI plate, Gwalior 933 (1892): PD in India and the US. 1880×3029 px. Full-page use is fine; the zero detail is small, so redraw it.
2. Drawing of how the digits changed, by the paper, traced from S&K 1911 (pp. 25, 49, 52, 69, 88) and the EI plate.
3. Kaye 1927 Plate XII (Bakhshālī folios 16–17): PD in India and the US. 3137×4546 px.
4. Algoritmi p. 1 (1857): PD. 1803×2500 px.
5. Cleveland 1971.118.8.a (1279): CC0. 7152×1456 px. No zero in it.
6. Commons Chaturbhuj photograph (CC0 per a mirror; licence page not read; ASI: check). This is the only candidate showing the real stone.

---

## Blocked

Nothing was refused by the proxy. Everything below was **not requested** because its servers or hosts are outside the brief's lists, or was a failed WebFetch.

| Host / URL | What it would have given | Importance (1 = most) |
|---|---|---|
| archive.org `EpigraphiaIndicaVol1` (ia903200 / ia803200) and `epigraphiaindicavol1_202003_170_Q` (ia600905 / ia800905): 600-ppi scans of EI I | The Gwalior plate at double resolution, so the zeros could be printed as a photographic detail | **1** |
| archive.org `journalofasiati311862asia` page images (ia600601 / ia800601); `journalofasiati3111asia_2` (ia601407 / ia801407) | Cunningham's 1862 plate II fig. 4 in JASB XXXI, the earliest facsimile of the zero inscription | 2 |
| archive.org `bub_gb_CrdUBgtAZFoC` (ia902800 / ia802800), `bub_gb_w86fLKi88pYC` (ia600501 / ia800501), `bub_gb_G4IL1D5PUsoC` (ia600102 / ia800102) | Page images of the Liber abbaci (Boncompagni 1857): the "Nouem figure indorum" line with Boncompagni's printed digits, and a check of my OCR-corrected Latin | 2 |
| archive.org `algebrawitharith00brahuoft` page images (ia601001 / ia801001) | Check of Colebrooke pp. 339–340 against the image | 3 |
| archive.org `in.ernet.dli.2015.69993` (ia601403 / ia801403) and `in.ernet.dli.2015.147423` (ia600100 / ia800100), other EI I copies | Alternative plates | 3 |
| archive.org `onbakshalimanusc00hoeruoft` (ia600704 / ia800704), Hoernle 1887 | Hoernle's first account of the Bakhshālī MS | 3 |
| archive.org `clevelandart-1976.27-folio-40-from-a-kalp` (ia600406 / ia800406), Kalpa-sūtra folio 40, c. 1400, CC0, file 1976.27_full.jpg | Possibly a folio number containing a zero, which would be a CC0 museum object with a zero | 2 |
| WebFetch https://www.glam.ox.ac.uk/node/218481 (ENOTFOUND) | The Bodleian 2017 press release. Mostly replaced by the research statement read on archive.org | 3 |
| journals.library.ualberta.ca (HSSA), erudit.org, ora.ox.ac.uk, zenodo.org: not on the allowlist | Plofker et al. 2017 in full; Chivall et al. 2024; the Sankheda forgery note | **1** for the wording of Story 2 |
| commons.wikimedia.org / upload.wikimedia.org (banned) | Licence pages and files for the Chaturbhuj photograph, "First_zero_1.jpg" (K-127) and the Codex Vigilanus | 2 |
| en.wikipedia.org (banned) | — | — |

---

## Open questions
1. **876 or 877?** Māgha śudi 2 of Vikrama 933 may fall in January–February 877 by a month-exact conversion ([from memory]). Hultzsch and Cunningham say A.D. 876, and so does every popular source. Recommend printing "876" credited to the 1892 edition, or "876/877".
2. **Real size of the 270 zero on the wall.** The plate is 1/3 scale, but the scan's resolution is uncertain. My estimate of about 4–5 mm needs a modern measurement or photograph.
3. **Is the inscription still in place and visible?** Modern photographs suggest so (via search). ASI permission applies to new photographs.
4. **Bakhshālī folio 17 date:** 680–779 (statement text) or 680–868 (statement table)?
5. **Sankheda / Māṅkaṇī 595 forgery:** the source of the claim was not opened. Also not settled: whether Bühler's "Gurjara inscription of 346" is the same grant.
6. **K-127 date:** 683 is standard (Śaka 605 + 78). One source says 687. Cœdès 1931 was not read.
7. **Sumatran 682–683 zeros:** [from memory] only.
8. **Bakhshālī dot on folio 16v** (Kaye Plate XII): is it a zero or an unknown-quantity mark? This needs a specialist before captioning.
9. **Cleveland folio number:** reading not confirmed.
10. **Führer.** "Dr A Führer impressit" is on the plate. Führer resigned in disgrace in 1898 over forged inscriptions and antiquities elsewhere (Mathura, Nepal) [Wikipedia-only, via search]. This does not affect Gwalior: the inscription is on the wall, and Mitra (1862), Cunningham (1871) and Hultzsch's own 1885 copies agree on 270, 187 and 50. Mentioning him in print would need that context; I suggest not naming him.
11. **The Algoritmi Latin translation's date and translator** (S&K's "c. 1180" is doubtful); the Liber abbaci 1202 versus 1228 text.
12. **"Algorithm" etymology** with the arithmos influence: [from memory]. Check a dictionary.
13. **Hultzsch's footnote** gives Cunningham "vol. II, p. 355" for the temple and "p. 335" for the inscription. Both are right according to the OCR page headers.
