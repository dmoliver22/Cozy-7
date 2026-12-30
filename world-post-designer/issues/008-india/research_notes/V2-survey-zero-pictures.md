# V2: checking round for ledgers D (zero) and C (measuring the mountain): the Gwalior plate, Burrard's Table IX and Chart VI, Montgomerie's 1868 map and text

Checker V2, Issue 008 · India. Every answer below was read on archive.org servers that the item's own metadata names and that are on the allowed lists: ia803200, ia800705 and ia801907. Downloads are in /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/ and scripts in /tmp/claude-0/s/504754327388/scratchpad/issue008/scripts/V2_*. There were 36 requests; none was refused and no host answered 429.

---

## Q1. The Gwalior plate at full resolution

**Question as asked:** "The Gwalior plate at full resolution. Ledger D found two 600-ppi scans of Epigraphia Indica vol. I: archive.org items `EpigraphiaIndicaVol1` and `epigraphiaindicavol1_202003_170_Q`. Check each item's metadata for its servers; read the one served from an allowed server (ia803200 is now allowed). Find the leaf of the plate of the Gwalior inscriptions (the plate facing Hultzsch's article, pp. 154–162), download it at full size, and crop the four numbers ("933", "270", "187", "50") and the two zeros at the highest resolution. Look at each crop. Say how many pixels across each zero is, and whether the paper can print the 270 as a photographic detail (want at least 300 px across the whole number at its printed size of about 40 mm). Also check on the page images the text of Hultzsch's translation lines that ledger D quotes (the 270 hastas, the 187 by 50? the 50 garlands), with page numbers."

### 1a. The two "600-ppi" items: what they really are [read at source]
- **`EpigraphiaIndicaVol1`**: metadata at https://archive.org/metadata/EpigraphiaIndicaVol1
  - server = ia803200, d1 = ia903200 (not on any list, so not used), d2 = ia803200.
  - 550 leaves, every one 5100×6601 px. The uploader set licenseurl to http://creativecommons.org/publicdomain/mark/1.0/ (Public Domain Mark).
  - **It is a HathiTrust PDF of Google's scan of the Indiana University copy, not a new 600-ppi scan.**
    - Each page carries a HathiTrust margin stamp: "Generated for [a named university user] on 2012-09-18", the handle http://hdl.handle.net/2027/inu.39000002175854, and "Public Domain in the United States, Google-digitized / http://www.hathitrust.org/access_use#pd-us-google".
    - The foot of each page reads "Digitized by Google" and "Original from INDIANA UNIVERSITY".
    - I did not copy the user's e-mail address into these notes.
  - **The images are enlarged 3× by pixel repetition from about 1700×2200 px**, which is about 200 ppi of real detail.
    - Evidence: I measured the spacing between sharp tonal jumps on the plate (V2_jumps.py). The histogram peaks at 3, 6 and 9 px, with 60% of jumps at exactly 3 px. Square 3×3 blocks are visible when zoomed.
    - For comparison, the DLI scan that D used peaks at 1 px (57%), which means it is native.
  - **So this item has less real detail than the DLI scan D already used** (`in.ernet.dli.2015.121005` leaf 0173, 1880×3029 px; /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-D/ei1_leaf0173.jpg).
- **`epigraphiaindicavol1_202003_170_Q`**: metadata at https://archive.org/metadata/epigraphiaindicavol1_202003_170_Q
  - It is served from ia600905 and ia800905, which are not allowed, so I did not request it.
  - Its PDF is 88,356,340 bytes, **byte-for-byte the same size as the PDF of `EpigraphiaIndicaVol1`**. It is the same Google/Hathi file and would give the same images.
- **Leaf map** (from https://ia803200.us.archive.org/26/items/EpigraphiaIndicaVol1/Epigraphia%20Indica_vol%201_djvu.xml and the scandata file, then confirmed on the page images):

  | Leaf | Content |
  |---|---|
  | 181 | p. 154 |
  | 182 | p. 155 |
  | 186 | p. 159 |
  | 187 | p. 160 |
  | **188** | **the plate** |
  | 189 | blank back of the plate |
  | 190 | p. 161 |
  | 191 | p. 162 |

- **Corrects D-zero.md:** Blocked item 1 (the "600-ppi" scans) is resolved as **no gain**. One is a 3× pixel-repeated Google/Hathi scan with less real detail than the DLI copy D used; the other is the same PDF. Keep D's DLI scan as the master.

### 1b. The plate, leaf 0188 [page image seen]
- URL: https://ia803200.us.archive.org/BookReader/BookReaderImages.php?zip=/26/items/EpigraphiaIndicaVol1/Epigraphia%20Indica_vol%201_jp2.zip&file=Epigraphia%20Indica_vol%201_jp2/Epigraphia%20Indica_vol%201_0188.jp2&id=EpigraphiaIndicaVol1&scale=1
- Saved: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/ei1v_leaf0188_full.jpg, 5100×6601 px RGB (about 1700×2200 px of real detail).
- What is printed on it (read on the image):
  - "GWALIOR INSCRIPTION OF THE YEAR 933."
  - At top right: "Epigraphia Indica, vol I, p. 160".
  - "Dr. A. Führer, impressit".
  - "Scale: 1-3rd of original".
  - The inscription is white on black.
- Where things are:
  - The plate occupies about x 560–4360, y 880–5090 delivered px, which is about 1260×1400 px of real detail. The DLI plate is about 1640×2200 native px.
  - A white crease or wedge cuts the right edge around lines 6–7.

**The four numbers** (I cropped each and looked at it, both native and at 5× nearest-neighbour). Width is of the whole number.

| Number | Hathi file, delivered px | Hathi, real px | DLI scan (native) |
|---|---|---|---|
| 933 (line 1) | x 3003–3141 = 139 | ≈ 46 | x 1159–1225 = 67 |
| 270 | x 3857–4010 = 154 (height ≈ 92) | ≈ 51 | x 1556–1628 = **73** |
| 187 | x 1653–1809 = 157 | ≈ 52 | x 527–609 = 83 |
| 50 (line 20) | x 1641–1755 = 115 | ≈ 38 | x 521–579 = 59 |

**The two zeros:**

| Zero | Hathi, delivered | Hathi, real | DLI (native) |
|---|---|---|---|
| zero of 270 | 33×32 px (x 3978–4010, y 1472–1503) | ≈ 11×11 | **16×19 px** (x 1613–1628, y 593–611) |
| zero of 50 | 35×29 px (x 1721–1755, y 3913–3941) | ≈ 12×10 | **18×19 px** (x 562–579, y 1908–1926) |

- Both scans show each zero as a small closed ring with an open centre, set slightly high. The DLI rendering is crisper.
- **The two scans disagree on proportions by about 20%.** The typeset capital O of "GWALIOR" measures 21×25 px in DLI and 48×41 px in the Hathi file. Either the DLI scan is stretched vertically or the Hathi one is widened.
  - **Do not take the ring's proportions or millimetre sizes from either scan.**
  - **Corrects D-zero.md:** D's "ring of 270 is about 1.4×1.6 mm on the plate" rests on an unverified 300 ppi and an aspect ratio that the two scans do not agree on.
- **Verdict on the 270 as a photographic detail: NO.**
  - The best source is DLI, at 73 px across the whole number. At 40 mm that gives about 46 dpi, against the 300 px (190 dpi) asked for.
  - At 300 dpi, 73 px prints only about 6 mm wide; at 200 dpi, about 9 mm.
  - The Hathi file's 154 px contain only about 51 px of real detail.
  - **Print a drawn enlargement**, traced from both scans: shapes from DLI, checked against Hathi. Label it "drawn from the 1892 impression".
- Crops saved in /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/. All are greyscale; each has a _view.png enlargement at 5× nearest-neighbour.
  - Numbers: v2_plate_933.png, v2_plate_270.png, v2_plate_187.png, v2_plate_50.png.
  - Zeros: v2_zero270_hathi.png, v2_zero50_hathi.png, v2_zero270_dli.png, v2_zero50_dli.png.
  - Side-by-side sheet: v_zeros_compare.png.
  - Context: v_270_ctx.jpg, v_187_ctx.jpg, v_50_ctx.jpg.

### 1c. Hultzsch's text on the page images [page image seen]
Hultzsch prints long vowels with a circumflex (â, î, û). Ledger D normalised them to macrons. Quoted verbatim:

**p. 160 (leaf 0187), the translation of the second inscription:**
> "Om. Adoration to Vishṇu! In the year nine hundred and thirty-three, on the second day of the bright (half) of Mâgha,—Sam̃[vat] 933, Mâgha śudi 2—to-day, here at Śrî-Gopagiri, while the parameśvara Śrî-Bhojadeva was the ruler, while the guardian of the fort (koṭṭapâla) Alla commanded this (Gopagiri), while Tattaka commanded the army (and) while the merchant Vavviyâka, the trader Ichchhuvâka, and the other (members) of the board (? vâra) of the Savviyâkas were administering the city, the whole town gave to the temple of the nine Durgâs, viz. of Rudra, Rudrâṇî, Pûrṇâśâ, &c., which Alla, the son of Vâïllabhaṭṭa, had caused to be built on the further bank of the Vṛiśchikâlâ river, a piece of land belonging to the village of Chûḍâpallikâ, which was its (viz. the town's) property, two hundred and seventy royal hastas—hasta 270—in length (and) one hundred and eighty-seven hastas—hasta 187—in breadth, for a flower-garden, on an auspicious day."

- **The garden is 270 by 187 hastas. There is no "187 by 50": the 50 is the number of garlands a day** (p. 162).
- In Hultzsch's typeset transcript on p. 160:
  - Line 20 reads "(20.) लाः प(ा)ञ्चाशत् पञ्चाशत् माला ५० प्रतिदिनं दातव्येत्य¹²क्षयनीमिका प्रदत्ता [॥*] एत-दुपरिलिखितं उपरिलिखि-". The typeset ५० has a small raised ring, as on the stone.
  - Line 16 has "समस्ततैलिकश्रेण्या प्रतिकोल्हुकं मासि मासि शुक्लनवम्यां शुक्लनवम्यां तैलपलिका पलिका दातव्येत्यक्षयनी-". The doubled words are the inscription's own.

**p. 161 (leaf 0190):**
- Lines 11–17, the oil: "…and the other (members) of the whole guild of oil-millers should give one *palikâ* of oil per oil-mill²³ on the ninth day of the bright (half) of every month."
  - **Corrects D-zero.md:** the word is *palikâ*, with a short first a, not "pālikā". D's open OCR question is settled.
- Lines 17–20, the gardeners: "…the chiefs²⁴ of the gardeners, who dwell on the top of Śrî-Gopagiri, (viz.) Ṭikkûka, the son of Gâhulla, Jâseka, the son of Deddûka, Siddhûka, the son of Vahulâka, Sahadâka, the son of Jambâka, Durgadhari, the son of Dantin, Vâûmâka, (the son of) Nannumâka, and Vâyaṭâka, the son of Veüvâka, and the other (members) of the whole guild of gardeners should daily give,"
  - **Corrects D-zero.md:** "Tikkuka, the son of Gahulla" is printed "Ṭikkûka, the son of Gâhulla". There are seven chiefs, as D says.

**p. 162 (leaf 0191):**
> "for (*the requirements of*) worship, fifty garlands—*mâlâ* 50— of such market flowers as are available at the particular season.
> (20—23.) These above-mentioned gifts were made by the above-mentioned town, &c., from their property for as long a time as the moon, the sun and the earth exist. Nobody shall cause obstruction (*to the present owners*). For (*Vyâsa has said*): [*Here follow two of the usual minatory verses*]."

- **Corrects D-zero.md:** pp. 161–162 are now read on the page image, so D's "[OCR]: check the image before printing" can be lifted. The wording matches D's except for the diacritics and D's "):—", which is printed "):".

**p. 154 (leaf 0181), footnote 1:**
> "This paper is a revised version of one which I published in the Zeitschrift der Deutsch. Morgenländ. Gesellsch. vol. XL, p. 26."

- ZDMG vol. XL is the 1886 volume [from memory].
- **Corrects D-zero.md:** Hultzsch first published the two inscriptions in German in ZDMG XL; the 1892 Epigraphia Indica article is his revision. D's myth-check "He took the copies in 1885 and published in 1892" should say "first published 1886 (ZDMG XL), revised in English 1892".
- Other footnotes on p. 154: "Cunningham's Archæological Survey of India, vol. II, p. 355"; "Ibid. p. 335"; "Jour. As. Soc. Bengal, vol. XXXI, p. 407".

**p. 155 (leaf 0182):**
> "Dates: A.D. 862 (Deogarh), 875 (Gwalior No. 1), 876 (Gwalior No. 2), and 882 (Peheva)."

- **Corrects D-zero.md:** D quotes this line as "876 (Gwalior No. 1), 876 (Gwalior No. 2)". The page prints **875** for No. 1 (the year 932, over the door) and 876 only for No. 2 (the zero inscription, year 933).
- The same page has the units: "royal yards" (pârameśvarîya-hasta) and "droṇas according to the measure of Gwalior" (Gopagirîya-mâpyena).

### 1d. Pictures from Q1
1. **The plate, Hathi copy:** /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/ei1v_leaf0188_full.jpg, 5100×6601 px (about 1700×2200 real).
   - **Licence:** an 1892 Government of India publication (G §0: a government publication of 1940 or earlier is free in both countries).
     - India: government work, 60 years from publication, long expired.
     - US: published before 1931.
     - The item carries http://creativecommons.org/publicdomain/mark/1.0/ (in https://archive.org/metadata/EpigraphiaIndicaVol1).
     - The Hathi stamp points to Google's request about non-commercial use ("pd-us-google"). That is a request, not a copyright; I did not read the access_use page.
     - **Two-country test: passes.**
   - **Print:** the plate area holds about 1260 px of real detail across, so it prints 3 columns (155 mm) at only about 206 dpi real. **Not recommended: use D's DLI scan instead** (plate about 1640 px across, so 3 columns at about 269 dpi; 2 columns at about 412 dpi). The DLI scan is also unstamped.
2. **The number and zero crops:** tracing references only. They are not printable as photographs at 40 mm (see the verdict above).

---

## Q2. Burrard and Hayden 1907: Table IX and Chart VI

**Question as asked:** "Burrard and Hayden, A Sketch of the Geography and Geology of the Himalaya Mountains and Tibet (1907), archive.org `sketchofgeograph00burr` (servers ia800705/ia600705): the page image of Table IX (p. 26?: the six stations, distances and heights of Peak XV) and Chart VI (panoramas of Mount Everest). Read Table IX on the page and copy it exactly. Download Chart VI and any other plate showing Everest at full size; look at each; say what it shows and whether its labels name Everest/Peak XV and the stations. The work is by Survey of India officers, published 1907 in Calcutta: apply the two-country test."

### 2a. The item [read at source]
- Metadata: https://archive.org/metadata/sketchofgeograph00burr
  - server = d2 = ia800705; d1 = ia600705.
  - 340 images, 350 ppi, scanned from the University of Toronto (Robarts) copy.
  - Publisher "Calcutta : Superintendent Government Printing", date 1907.
  - Creators: "Burrard, Sidney Gerald, Sir, 1860-" and "Hayden, Henry Hubert, Sir, 1869-1923".
  - No licenseurl.
- Page numbers: https://ia800705.us.archive.org/32/items/sketchofgeograph00burr/sketchofgeograph00burr_page_numbers.json gives **leaf 38 = p. 26**. The jp2 numbering equals leafNum (checked on the image).
- Plates found in the djvu.xml and checked by image where fetched:

  | Leaf | Plate |
  |---|---|
  | 43 | Nojli Tower (photogravure) |
  | 54 | Strahan's plate (Nanga Parbat, Bandarpunch; not Everest; not fetched) |
  | 63, 65, 67, 69, 71 | Charts I–V (not fetched) |
  | **73** | **Chart VI** |
  | **75** | **"Continuation of CHART VI"** |
  | 77 | Chart VII, Kumaun (not fetched) |
  | 79 | Chart VIII (not fetched) |

- The native resolution was checked on leaves 38, 43 and 73: the tonal-jump spacing peaks at 1 px (42–62%), so the scan is **not** upsampled.

### 2b. Table IX, p. 26 (leaf 0038) [page image seen]
- URL: https://ia800705.us.archive.org/BookReader/BookReaderImages.php?zip=/32/items/sketchofgeograph00burr/sketchofgeograph00burr_jp2.zip&file=sketchofgeograph00burr_jp2/sketchofgeograph00burr_0038.jp2&id=sketchofgeograph00burr&scale=1
- Saved: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/burr_leaf0038_full.jpg, 2572×3656 px.
- Text around the table:
  - Side-note: "Deduction of the height of Mount Everest."
  - Lead-in: "The following table shows how the different values of the height of Mount Everest have been deduced:—"
  - Title: "TABLE IX.—Height of Mount Everest."

**Column headings, verbatim:**
1. Station of observation.
2. Year of observation.
3. Height of station of observation. (Feet.)
4. Distance from Mount Everest. (Miles.)
5. Values of height, if no correction for refraction be applied. (Feet.)
6. Resulting height as determined by Waugh with co-efficients of refraction varying from 0·07 to 0·08 from stations in the plains. (Feet.)
7. Resulting height from computations in 1905 with co-efficient of refraction 0·05 from stations in the hills. (Feet.)
8. Resulting height with assumed co-efficient of refraction 0·0645 from stations in the plains. (Feet.)

| 1 Station | 2 Year | 3 Height of station | 4 Distance | 5 No refraction | 6 Waugh | 7 1905, hills, 0·05 | 8 Assumed 0·0645, plains |
|---|---|---|---|---|---|---|---|
| Jirol | 1849 | 220 | 118·661 | 30366 | 28991·6 | .. | 29141 |
| Mirzapur | 1849 | 245 | 108·876 | 30165 | 29005·3 | .. | 29135 |
| Janjpati | 1849 | 255 | 108·362 | 30141 | 29001·8 | .. | 29117 |
| Ladnia | 1849 | 235 | 108·861 | 30171 | 28998·6 | .. | 29144 |
| Harpur | 1849 | 219 | 111·523 | 30221 | 29026·1 | .. | 29146 |
| Minai | 1850 | 228 | 113·761 | 30282 | 28990·4 | .. | 29160 |
| Suberkum | 1881 | 11641 | 87·636 | 29576 | .. | 29141 | .. |
| Do. | 1883 | 11641 | 87·636 | 29572 | .. | 29137 | .. |
| Tiger Hill | 1880 | 8507 | 107·952 | 29860 | .. | 29140 | .. |
| Sandakphu | 1883 | 11929 | 89·666 | 29620 | .. | 29142 | .. |
| Phallut | 1902 | 11816 | 85·553 | 29589 | .. | 29151 | .. |
| Senchal | 1902 | 8599 | 108·703 | 29941 | .. | 29134 | .. |
| Mean | .. | .. | .. | .. | 29002 | 29141 | 29141 |
| Range of variation in values* | .. | .. | .. | 794 | Misleading.† | 17 | 43 |

Footnotes, verbatim:
- "* The range of variation is the difference between the largest and smallest values of height in the column above; it is the maximum discordance obtained, and as such it furnishes evidence as to the correctness of the refraction co-efficient adopted."
- "† The extent of the range of variation affords no useful information unless the same value for refraction has been employed throughout. By using selected values of refraction we can make all values of height identical and have no range of variation at all."

On the same page, Table VIII (Great Himalaya column), verbatim from the image: snow-level "Unknown"; errors of observation "10 feet"; erroneous station height "10 feet"; deviation of gravity "60 feet, too small"; refraction "150 feet, too small".

Corrections:
- **Corrects C-measuring-the-mountain.md:** Waugh's coefficients are "0·07 to 0·08". The figure C's OCR lost is 0·07, which settles that open point.
- **Corrects C-measuring-the-mountain.md:** C's last column is headed "Recomputed 1905, refraction 0.0645". The page has **no date** on that column: it is "Resulting height with **assumed** co-efficient of refraction 0·0645 from stations in the plains". The 1905 date belongs to the 0·05 hill-station column.
- **Corrects C-measuring-the-mountain.md (the awe line):** Burrard prints the spread of Waugh's six values as "**Misleading.†**", because Waugh chose a refraction value for each station, so their closeness (35.7 ft) proves nothing.
  - "Six numbers agreeing to 36 feet" should not be printed as evidence of precision.
  - Defensible alternative: with **one** coefficient (0·0645) for all six plains stations, Burrard's own table still has them agreeing within **43 ft** (29,117–29,160). The six later hill stations agree within **17 ft**. Without any refraction correction, the plains values spread over **794 ft**.
- All six names, years, station heights, distances, uncorrected heights and Waugh values match C's table exactly. C's hill-station figures also match.

### 2c. Chart VI (leaf 0073) [page image seen]
- URL: https://ia800705.us.archive.org/BookReader/BookReaderImages.php?zip=/32/items/sketchofgeograph00burr/sketchofgeograph00burr_jp2.zip&file=sketchofgeograph00burr_jp2/sketchofgeograph00burr_0073.jp2&id=sketchofgeograph00burr&scale=1
- Saved:
  - /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/burr_leaf0073_full.jpg, 2835×3656 px.
  - Rotated to read: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/burr_chartVI_rot.jpg, 3656×2835 px.
- **What it shows:** four outline panoramas (single-line skyline drawings, no shading), each with its peaks labelled with heights in feet:
  1. "GAURISANKAR and EVEREST as seen from Mahadeo Pokra in Nepal": 19550, Gaurisankar 23440, **Mount Everest 29002**, 21980. From here Gaurisankar looks the higher.
  2. "GAURISANKAR and EVEREST as seen from Kaulia in Nepal": the same labels.
  3. "KINCHINJUNGA as seen from Darjeeling": Jano 25294, 21970, Kabru 24002, Kinchinjunga 28146 / 27803, Pandim 22010, Narsing 19130.
  4. "MAKALU and EVEREST as seen from Sandakphu": Chamlang 24012, **Mount Everest 29002**, Makalu 27790, 25413. Makalu looks bigger than Everest.
- **The labels say "Mount Everest 29002" and never "Peak XV". None of the six 1849–50 stations is named.** The viewpoints are Mahadeo Pokra, Kaulia, Darjeeling and Sandakphu.
- No artist credit is printed on the plate.
  - The credit is in the text, in a footnote on p. 6 (leaf 18), which I read only in the OCR, not on the image: "The panoramas from Mahadeo Pokra and Kaulia were drawn by Captain [H.] Wood, R.E., in 1903: those from Darjeeling and Sandakphu by Captain Harman, R.E., in 1882." [OCR; "EL Wood, lt.E." in the OCR].
  - **Corrects C-measuring-the-mountain.md:** the picture is now seen. The Wood and Harman credits come from the p. 6 footnote, not from the plate. Chart VI also includes the Kangchenjunga panorama.
- There are no maps and no borders: these are skylines only.

### 2d. Continuation of Chart VI (leaf 0075) [page image seen]
- URL: same pattern as 2c, with _0075.jp2.
- Saved: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/burr_leaf0075_full.jpg, 2621×3656 px. It is printed sideways; rotated it reads 3656×2621.
- Headed "Continuation of CHART VI". It holds two panoramas, seen from Tibet:
  1. "MAKALU and MOUNT EVEREST as seen from Kam-pa Dzong in Tibet", with the note "The azimuths and elevations of Mount Everest and Makalu were observed from Kam-pa Dzong by Major Ryder in Season 1903-04". Labels: Makalu 27790, Mount Everest 29002.
  2. "MAKALU and MOUNT EVEREST as seen by Captain Wood from Pompa-zu-lung (height 18164 feet) in Tibet". Labels: W73, Makalu 27790, Mount Everest 29002.
- From Tibet, Everest stands clear as the highest: a good pairing with the Sandakphu view, where it looks smaller than Makalu.

### 2e. Nojli Tower (leaf 0043) [page image seen]
- URL: same pattern as 2c, with _0043.jp2.
- Saved: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/burr_leaf0043_full.jpg, 2621×3656 px. The picture area is about x 590–2019, y 514–2572, so about 1430×2060 px.
- **What it shows:** a photogravure of a tall, tapering masonry survey tower with windows. People and a cart are at its base, with a reed enclosure, a tent and a flat plain.
- Imprints: "Photogravure"; "Survey of India Offices, Calcutta, December, 1906."
- Caption, verbatim: "NOJLI TOWER. A STATION OF THE GREAT TRIGONOMETRICAL SURVEY, BUILT IN THE PLAINS OF UPPER INDIA NEAR ROORKEE, AND FROM WHICH THE HIMALAYAN PEAKS OF BADRINATH, KEDARNATH, JAONLI AND BANDARPUNCH HAVE BEEN OBSERVED. FROM A PHOTO BY C. D. SIMONS."
- **It is not one of the Everest stations and does not show Everest.** Caption it only as "a Great Trigonometrical Survey tower station on the plains, of the kind used to sight the Himalaya (Nojli, near Roorkee; photogravure 1906)".

### 2f. Licence and print size for the Burrard pictures
- **Licence basis:** a Government of India publication, Calcutta 1907 (publisher and date in https://archive.org/metadata/sketchofgeograph00burr; no licence statement on archive.org).
  - Under G §0, a government publication of 1940 or earlier is free in both countries.
    - India: government work, 60 years from publication. The Nojli photograph is also a pre-1958 photograph, 60 years from publication.
    - US: published before 1931.
  - Authors: Hayden died 1923 (metadata). Burrard died 1943 [from memory]. Either way, by the "author died by 1966" rule.
  - The Nojli photograph, by C. D. Simons, was published in 1906, before 1931.
  - **Two-country test: passes for all three plates.**
- **Print sizes:**

  | Picture | Pixels | 6 cols (≈3,700) | 3 cols (≈1,800) | 2 cols | 1 col |
  |---|---|---|---|---|---|
  | Chart VI, rotated | 3656×2835 | **yes** (≈298 dpi; line art) | yes | yes | yes |
  | Chart VI, one panorama strip | full width ≈3656 | yes, as a long strip | yes | yes | yes |
  | Continuation of Chart VI, rotated | 3656×2621 sheet; each strip ≈2400 px long | marginal (≈195 dpi per strip; acceptable for line art) | **yes** | yes | yes |
  | Nojli Tower, picture area | ≈1430×2060 | no | marginal (≈234 dpi) | **yes** | yes |
  | Table IX page | 2572×3656 | no | **yes**, as a facsimile | yes | n/a |

  The Nojli photogravure grain may moiré: descreen lightly.

---

## Q3. Montgomerie's 1868 route map and text

**Question as asked:** "Montgomerie's 1868 route map of the pundit's journey to Lhasa, archive.org `jstor-1798572` (servers ia801907/ia601907): find the map's leaf, download it at full size, look at it, and say what it shows (route, Lhasa, the Brahmaputra/Tsangpo, Nepal) and whether it shows any international boundary of India (the paper avoids old maps that show borders of India in the north; say exactly what lines it draws). Also read on the page images the passages ledger C quotes from Montgomerie's report about the rosary of 100 beads, the prayer-wheel and the paces, and correct the OCR."

### 3a. The item [read at source]
- Metadata: https://archive.org/metadata/jstor-1798572
  - server = d2 = ia801907; d1 = ia601907.
  - Collections jstor_jroyageogsocilon and jstor_ejc (JSTOR Early Journal Content).
  - Creator "Montgomerie, T. G.", date 1868. No licenseurl.
  - 92 images at 600 ppi.
- Leaf map (from https://ia801907.us.archive.org/5/items/jstor-1798572/1798572_djvu.xml, checked on the images):

  | Leaf | Content |
  |---|---|
  | 0 | JSTOR cover |
  | 1 | p. 129 |
  | **2–9** | **the folding map, scanned as 8 overlapping tiles**, each 4200×6000 px |
  | 10 onward | p. 130 onward (leaf = page − 120); checked on leaves 19 = p. 139, 20 = p. 140, 25 = p. 145 |

  The tiles are arranged in two rows:
  - Top row, left to right: leaves 2, 3, 4, 5.
  - Bottom row: leaves 6, 7, 8, 9.

- **Corrects C-measuring-the-mountain.md:** C's "probably leaves 0002–0004" should read "**leaves 0002–0009** (8 tiles)".
- **Resolution:** the tiles are heavily compressed (about 1.1–1.4 MB each at full size). On leaf 9, the tonal-jump spacing peaks at 2, 4, 6 and 8 px, so the tiles are **2× upsampled: about 2100×3000 px of real detail per tile**.

### 3b. What the map shows [page image seen]
Saved, full size:
- /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/jstor_leaf0002_full.jpg
- /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/jstor_leaf0006_full.jpg
- /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/jstor_leaf0007_full.jpg
- /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/jstor_leaf0008_full.jpg
- /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/jstor_leaf0009_full.jpg

Saved, previews: jstor_leaf0002_s8.jpg to jstor_leaf0009_s8.jpg (525×750), in the same folder. Contact sheet: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/v_jstor_tiles.jpg.

The URL pattern is https://ia801907.us.archive.org/BookReader/BookReaderImages.php?zip=/5/items/jstor-1798572/1798572_jp2.zip&file=1798572_jp2/1798572_000N.jp2&id=jstor-1798572&scale=1

**Title and printed matter, verbatim:**
- Title: "Map Showing the Route Survey from NEPAL TO LHASA and thence through the UPPER VALLEY OF THE BRAHMAPUTRA Made by Pundit ——— from the Map compiled by Capt. T. G. Montgomerie, R.E."
- Scales of English and Geographical miles.
- Legend: "(T.) Tarjam (Post House)", "• Camp", and a red line for "The Pundit's Route".
- Note: "The figures denote the height in feet above the Sea level. The Longitude is in accordance with the old value of the Madras observatory (80° 17′ 21″)".
- Inset: "Continuation of Map NORTH-WEST of GARTOKH from the Pundit's Journey of 1867".
- Imprint (zoomed and read): "Published for the Journal of the Royal Geographical Society by J. Murray, Albemarle Street, London 1868."
- Engraver at bottom right: "Edwd. Weller."

**Content:**
- The red route runs from Kathmandu north by Kirong to the Brahmaputra. The river is labelled "Brahmaputra or Tamjan Khamba", "Brahmaputra or Nárichú Sangpo", "Raka Sangpo" and "Kichu Sangpo".
- From there it goes east to Shigatze, Tashilhunpo, Gyangze and the Yamdok Cho Lake ("(Piahte or Palte Lake) 13500"). It crosses the Khambala Pass and the Iron Chain Bridge at Chaksam to **LHASA 11700**, with "Potolah Fort" and the Debung, Sara and Goldan monasteries.
- Westward it runs to Lakes Mansarowar and Rakas Tal, Gartokh and Milum.
- The unexplored Brahmaputra east of Lhasa is a dashed double line with an arrow.
- Also on the map:
  - "Route of the 2nd Pundit" (by Jumla).
  - **"Mt Everest"** as a peak symbol (tile 8, about 28° N, 86.9° E).
  - "Kanchinjinga Peaks", "Chumalari" and Ramcho L.
  - "NEPAL", "TIBET", "PROVINCE OF CHANG" and "SIKKIM" and "BHOTAN" as names only.
  - "Boundary between Ü & Chang" as text near the Khambala Pass (Tibetan provinces).

### 3c. Lines that bear on India's borders [page image seen; zoomed on tiles 2, 6 and 7]
**The map draws India's northern borders. Do not print it whole.** The lines:
1. **A dotted line labelled "Boundary of the British Territory"** runs from the Kali at about 29° N, 80.3° E south-east past about 28° N, 82° E and on into tile 7. This is Nepal's southern border with British India (tiles 2 and 6; zoom v_j2_line2.jpg).
2. **"Kalee Surjoo R."** is drawn as a heavy black wavy line from about 29° N to about 30.2° N near Api. This is the Kali, the Kumaon–Nepal line.
3. **A dashed line from the route north of Milum, running east and then south-east to meet the Kali near Api.** By position it is the British (Kumaon)–Tibet frontier [my reading; unlabelled where seen]. This is the Lipulekh/Kalapani area, still disputed.
4. **A dash-dot line along the crest east of "Ibigamin or Kamet M."**, north of Mana 10500 and Badrinath, running east and then south-east towards the route near Thazang (zoom v_j2_line1.jpg). By position it is the Garhwal–Tibet frontier [my reading; unlabelled where seen].
5. **Dashed lines at the top left near Dhaot and Shangtse (about 80° E)**: probably the Spiti/Kunawar–Tibet frontier [not settled: unlabelled, read only at preview zoom].
6. **In the inset (tile 7): a dashed line just west of "Demchok"**, running south and then south-west past "Pass Charding-la" (zoom v_j7_demchok.jpg). By position it is the Ladakh–Tibet frontier in the Demchok sector, still disputed [my reading; unlabelled].

Other dotted lines are routes: Almorah–Pethoragarh–Shilgarhi–Jumla, and "Direct Road said to go to Ladum Monastery". Sikkim and Bhutan have no boundary lines, only names.

### 3d. A usable crop without India's borders
- Saved: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/v2_map_lhasa_crop.png, **4199×1850 px RGB** (about 2100×925 real). It is taken from leaf 9, rows y 1950–3800, and covers about 88°–91.3° E and 28.4°–30.0° N.
- **What it shows** (looked at and zoomed: v_lhasa_east.jpg):
  - The red route from Tashilhunpo and Shigatze by Gyangze and Nanganche, round the Yamdok Cho, over the Khambala Pass and Chaksam to LHASA.
  - The Brahmaputra ("Brahmaputra or Náríchú Sangpo", "Kichu Sangpo"), with the dashed unexplored course east.
  - The letters "T I B E T" and "PROVINCE OF CHANG"; Ramcho L. at the bottom.
- **No international boundary appears in the crop.** The only boundary is the text "Boundary between Ü & Chang", which is internal to Tibet. The bottom edge stays north of Sikkim and Bhutan.
- **Print:** 3 columns (155 mm) at ≈344 dpi real: **yes**. 6 columns (312 mm) at ≈171 dpi real: soft, use only if needed. 2 and 1 columns: yes.
- **Licence:** published London 1868 by the RGS (imprint on the map; https://archive.org/metadata/jstor-1798572). Montgomerie died 1878 and Weller in 1884 [both from memory]. Under G §0, a work published by 1931 whose author died by 1966 is free in both countries. **Two-country test: passes.**

### 3e. The rosary, prayer-wheel and pace passages [page image seen]
Pages:
- p. 139 = leaf 0019: https://ia801907.us.archive.org/BookReader/BookReaderImages.php?zip=/5/items/jstor-1798572/1798572_jp2.zip&file=1798572_jp2/1798572_0019.jp2&id=jstor-1798572&scale=2
- p. 140 = leaf 0020 and p. 145 = leaf 0025: the same URL with _0020 and _0025.

Saved: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/jstor_leaf0019_s2.jpg, jstor_leaf0020_s2.jpg and jstor_leaf0025_s2.jpg, each 3245×5071 px.

**p. 139, verbatim:**
> "During the regular survey of Ladák, Captain Montgomerie had noticed that the Tibetans always made use of the rosary and prayer-wheel,* he consequently recommended the Pundit to carry both with him, partly because the character of a Budhist was the most appropriate to assume in Tibet, but, still more, because it was thought that these ritualistic instruments would (with a little adaptation) form very useful adjuncts in carrying on the route-survey."
> "It was necessary that the Pundit should be able to take his compass bearings unobserved, and also that, when counting his paces, he should not be interrupted by having to answer questions. The Pundit found the best way of effecting those objects was to march separate with his servant either behind or in front of the rest of the camp. … When he saw any one approaching, he at once began to whirl his prayer-wheel round, and as all good Budhists whilst doing that are supposed to be absorbed in religious contemplation, he was very seldom interrupted."
> "The prayer-wheel consists of a hollow cylindrical copper box, which revolves round a spindle, one end of which forms the handle. The cylinder is turned by means of a piece of copper attached by a string. A slight twist of the hand makes the cylinder revolve, and each revolution represents one repetition of the prayer, which is written on a scroll kept inside the cylinder.†"

Footnotes: "* The mani-chuskor, or prayer-wheel." "† This prayer is sometimes engraved on the exterior of the wheel."

**p. 140, verbatim:**
> "…but those carried in the hand are generally 4 or 6 inches in height by about 3 inches in diameter, with a handle projecting about 4 inches below the bottom of the cylinder. The one used by the Pundit was an ordinary hand one, but instead of carrying a paper scroll with the usual Budhist prayer "Om mani padmi hom," the cylinder had inside it long slips of paper, for the purpose of recording the bearings and number of paces, &c. The top of the cylinder was made loose enough to allow the paper to be taken out when required."
> "The rosary, which ought to have 108 beads, was made of 100 beads, every tenth bead being much larger than the others. The small beads were made of a red composition to imitate coral, the large ones of the dark corrugated seed of the udrâs. The rosary was carried in the left sleeve; at every hundredth pace a bead was dropped, and each large bead dropped, consequently, represented 1000 paces. With his prayer-wheel* and rosary the Pundit always managed in one way or another to take his bearings and to count his paces."

Footnote: "* The Pundit found this prayer-wheel free of all examination by custom-house or other officials. In order to take full advantage of this immunity, several copper prayer-wheels have been made up in the G. T. S. workshop, fitted for compasses, &c.; these will be described hereafter."

**p. 145, verbatim:**
> "…The difference of longitude between Kathmandû and Kumaon makes the length of the Pundit's 2·53 feet, or 30 inches. The difference between Kathmandû and Gyangze makes the length of the Pundit's pace to be 2·75 feet, or 33 inches."
> "…The Pundit's pace, as derived from his own difference of latitude between Kathmandû and Tadúm, is 2·61 feet, or 31 inches."
> "The Pundit was practised to walk 2000 paces in a mile, or say a pace of 31½ inches, and he has certainly adhered very closely to it. From Gyangze to Lhasa the road is very similar to that between Tadúm and Gyangze, and the same value of pace, viz., 2·74* has been used."

Footnote: "* The direction of the road between Piahtejong and Lhasa is rather more favourable for making use of the Pundit's latitudes. If used they would give a pace of 2·86 feet, a proof that the pace was longer than between Tadúm and Kathmandû. This pace would put Lhasa in longitude 91° 3′ 36″."

**OCR corrections:**
- "31 J inches" → **"31½ inches"**
- "2*74*" → "2·74*"
- "2*53" → "2·53"
- "2 86" → "2·86"
- "Tadiim" → "Tadúm"
- "Puudit" → "Pundit"
- "MoxtgomerieV Beport" (running head) → "MONTGOMERIE'S Report"
- "pray er- wheel" → "prayer-wheel"

**Corrects C-measuring-the-mountain.md:**
- **"1000 paces" is confirmed on the JRGS page image.** C's arithmetic stands.
  - The *Proc. RGS* "2000 paces" variant is still not seen on an image. It is not on an allowed item; this is not settled.
- Small verbatim fixes to C's quotations:
  - "Ladák" (C: "Ladak"); "udrâs" (C: "udras").
  - The p. 139 quote carries a footnote star after "prayer-wheel,*".
  - The printed line on p. 145 really reads "the length of the Pundit's 2·53 feet" (the word "pace" is missing in the original).
- **C's summary of the paces needs care:**
  - 2·75 ft is derived from the Kathmandû–Gyangze longitude difference (the whole stretch), not from "the easy road to Gyangze" alone.
  - The value used from Gyangze to Lhasa is 2·74 ft.
  - The 31-inch figure (2·61 ft) comes from his latitudes between Kathmandû and Tadúm.
- New, usable sentence: "With his prayer-wheel and rosary the Pundit always managed in one way or another to take his bearings and to count his paces." (p. 140).

---

## Pictures fetched: summary

| # | File (all in /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/) | Size, px | Two-country test | Print verdict |
|---|---|---|---|---|
| 1 | ei1v_leaf0188_full.jpg, Gwalior plate, Hathi | 5100×6601 (≈1700×2200 real) | passes (Govt of India 1892) | **Use D's DLI scan instead**; this one is upsampled and stamped |
| 2 | v2_plate_*.png, v2_zero*.png, numbers and zeros | 59–157 px per number | passes | **Not printable as a photo detail; draw it** |
| 3 | burr_leaf0038_full.jpg, Table IX page | 2572×3656 | passes (Govt of India 1907) | 3 columns as a facsimile |
| 4 | burr_chartVI_rot.jpg, Chart VI | 3656×2835 | passes | **6 columns** (line art, native) |
| 5 | burr_leaf0075_full.jpg, Continuation of Chart VI | 2621×3656 (rotate) | passes | 3 columns; 6 marginal |
| 6 | burr_leaf0043_full.jpg, Nojli Tower | picture area ≈1430×2060 | passes (photo published 1906) | 2 columns; 3 marginal. Not an Everest station |
| 7 | jstor_leaf0002–0009, Montgomerie map tiles | 4200×6000 each (≈2100×3000 real) | passes (London 1868) | **Do not print whole: it draws India's northern borders** |
| 8 | v2_map_lhasa_crop.png, Lhasa–Tsangpo crop | 4199×1850 (≈2100×925 real) | passes | **3 columns; no borders in the crop** |

## Still open
- The true proportions and size of the Gwalior zeros: the two scans disagree by about 20%. A modern measured photograph would settle it; none was in scope.
- The year of ZDMG XL (1886) is from memory.
- The *Proc. RGS* 12 "2000 paces" variant: not seen on an image.
- The exact lines near Dhaot/Shangtse (line 5 in 3c) are read only at preview zoom. This does not change the verdict: the whole map is out either way.
- The Chart VI credits (Wood 1903, Harman 1882) are from the p. 6 footnote, read in OCR only.

## Blocked
- Nothing was refused by the proxy, and no host answered 429 or a bot page.
- **Not requested because the server is not allowed:**
  - `epigraphiaindicavol1_202003_170_Q` on ia600905 and ia800905 (e.g. https://ia800905.us.archive.org/…). It would have given the same Google/Hathi PDF as `EpigraphiaIndicaVol1` (identical size, 88,356,340 bytes), so nothing is lost.
  - `EpigraphiaIndicaVol1` on its d1 server, ia903200: not needed, since it was read on ia803200.
- **Error, not a block:** request 4, https://ia803200.us.archive.org/fulltext/inside.php?item_id=EpigraphiaIndicaVol1&doc=Epigraphia%20Indica_vol%201&path=/26/items/EpigraphiaIndicaVol1&q=%22year%20933%22, answered 200 with a server-side Python error and no matches. I did not retry it and used the djvu.xml instead.
- No fetched page contained instructions addressed to me.

## Requests
**36 in all** (log: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-V2/_requests.log): 6 metadata or index files, 3 djvu.xml files, 1 search and 26 page or plate images. All answered 200, one at a time with 3-second pauses.
