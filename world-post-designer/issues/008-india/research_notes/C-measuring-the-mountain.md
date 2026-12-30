# Issue 008 India: fact ledger C. "The sums that found the highest mountain": Peak XV, the Great Arc, and the pundits who counted their steps

**Tags**
- [primary] the document itself
- [institutional] museum, university, government, UNESCO, national archive or library (archive.org and Wellcome catalogue records count here)
- [scholarly] a peer-reviewed paper or an academic book
- [press]
- [Wikipedia-only]
- [enthusiast/unverified]
- [from memory]: my own background knowledge, not checked in this session. Do not print it without a check.
- Suffix "via search": seen only in a search-engine snippet or summary; the page was not opened.
- Suffix "via WebFetch": read through WebFetch. My one WebFetch attempt failed (see Blocked), so no fact here rests on WebFetch.
- "[OCR]" after a quotation: read in archive.org's OCR text only, not checked against the page image. **Every text quotation in this file is [OCR]**: no page image of any text page could be opened (all their storage servers are off the allowlist; see Blocked). The JSTOR scans (Montgomerie 1868, Proc. RGS 1868) are clean 600-ppi OCR. Markham 1878, the 1851 report, the GTS *Account* vol. I and the *Modern Review* are dirty OCR: where I quote them I have corrected obvious letter-misreadings (e.g. "sewms" → "serious", "Tan] ore" → "Tanjore") and mark them "[OCR, normalised]". Numbers in dirty OCR are flagged where doubtful.
- "[derived]": my own arithmetic from the figures in the sources named.

Researcher C. Where sources disagree, both are given.

**Files**
- Downloads (untrusted data): /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-C/. Request log: /tmp/claude-0/s/504754327388/scratchpad/issue008/dl-C/_requests.log (60 requests).
- Reused without new requests: the OCR of *Proc. RGS* vol. 1 (archive.org `in.ernet.dli.2015.104535`) downloaded for Issue 007, /tmp/claude-0/s/504754327388/scratchpad/issue007/dl/P16/prgs.txt.
- Scripts: /tmp/claude-0/s/504754327388/scratchpad/issue008/scripts/C_get.sh, C_html2txt.py, C_view.py, C_iameta.py, C_search.py, C_wellcome.py, C_wwork.py.

## Method and limits

**Read directly (archive.org OCR through /stream/; all public domain unless stated)**
- A. S. Waugh, letter of 1 March 1856, B. H. Hodgson's reply of 27 Oct. 1856, and the RGS discussion: *Proc. RGS* 1 (1857), pp. 345–350 (`in.ernet.dli.2015.104535`, reused OCR).
- S. G. Burrard and H. H. Hayden, *A Sketch of the Geography and Geology of the Himalaya Mountains and Tibet*, Part I, *The High Peaks of Asia* (Calcutta: Government of India, 1907), pp. 7–28 (`sketchofgeograph00burr`). **The key new source:** its Table IX gives the six stations, years, distances and separate heights for Peak XV.
- C. R. Markham, *A Memoir on the Indian Surveys*, 2nd ed. (London: W. H. Allen, 1878) (`memoirontheindia025502mbp`).
- [Waugh], *Reports … of the Operations and Expenditure connected with the Great Trigonometrical Survey of India*, House of Commons paper 219, ordered printed 15 April 1851 (`dli.pahar.0417`).
- *Account of the Operations of the Great Trigonometrical Survey of India*, vol. I (Dehra Dun, 1870) (`in.ernet.dli.2015.176666`): introduction and base-line chapters.
- W. Lambton, "An account of the measurement of an arc on the meridian…", *Asiatick Researches* 12 (1816) (`in.gov.ignca.25090`): opening and station descriptions only.
- G. Everest, *A Series of Letters addressed to H.R.H. the Duke of Sussex* (London, 1839) (`seriesoflettersa00everrich`): Letter I.
- T. G. Montgomerie, "Report of a Route-Survey made by Pundit ——, from Nepal to Lhasa…", *Journal of the RGS* 38 (1868), pp. 129–219 (`jstor-1798572`, JSTOR Early Journal Content).
- Montgomerie's paper as read and discussed, *Proc. RGS* 12 (1868), read 23 March 1868 (`jstor-1798967`).
- "Presentation of the Royal and other Awards", *Proc. RGS* 21 (1877), pp. 397–401 (`dli.pahar.0863`).
- J. B. N. Hennessey, *Report on the Explorations in Great Tibet and Mongolia made by A—k in 1879–82* (Dehra Dun, 1884) (`india.history.resource.110376`): summary chapter.
- *The Modern Review* 53 (Calcutta, Jan.–June 1933) (`in.ernet.dli.2015.94954`): the February "Notes" item and Jogesh Chandra Bagal's article of April 1933, pp. 457–460. **In copyright** (see Quotations).
- **Wellcome Collection** (api.wellcomecollection.org, iiif.wellcomecollection.org): catalogue searches and four pictures, each looked at and zoomed.

**Searches:** 7 WebSearches (the Sikdar anecdote ×2, the theodolite's weight, Nain Singh's awards, the later heights, Commons index charts, Commons portraits). 1 WebFetch (failed).

**Requests:** 60 curl requests, one at a time with the brief's user-agents and 3-second pauses: 59 answered 200; one 400 was my own bad parameter to the Wellcome API; two archive.org searches returned query-syntax errors (my fault). No proxy refusals, no 429s.

**Not read: every page image of a text.** Each scan I needed sits on a storage server off the allowlist (listed under Blocked), so I did not request it. This matters most for Waugh's station table (p. 347), which is garbled in OCR; Burrard 1907 gives the same numbers in a clean table, which settles them (see Story 1, §2).

---

## STORY 1: PEAK XV. SIX TOWERS, SIX NUMBERS, ONE MOUNTAIN (awe; then a smile)

### 1. Waugh's letter and the name [primary, PD; Waugh d. 1878]
- Source: "Papers relating to the Himalaya and Mount Everest. A. By Lieutenant-Colonel A. S. Waugh, Surveyor-General of India, dated Dehra, March 1st, 1856; and B. By B. H. Hodgson, Esq., dated Darjiling, Oct. 27th, 1856", read 11 May 1857, *Proc. RGS* 1, pp. 345–350 [primary, OCR]. https://archive.org/details/in.ernet.dli.2015.104535
- Already in next-india.md (not repeated here): "I am now in possession of the final values for the peak designated XV…"; "most probably it is the highest in the whole world"; "Mont Everest"; 27° 59′ 16.7″ N, 86° 58′ 5.9″ E, 29,002 ft; "closer than could have been anticipated".
- **New from the same letter:**
  - Waugh had already overturned an earlier record: Dhaulagiri, "at one time supposed to be the highest mountain in the world, though my operation in 1847 proved Kunchinginga to be much higher" (p. 345) [OCR].
  - The heights of "all the principal peaks of the stupendous Himalaya, comprising 18½ degrees of longitude, from Assam to the Safed Kho, have been provisionally completed" (p. 345) [OCR; "18 J" in OCR read as 18½].
  - Why the accord was surprising: "because the mountain, though lofty and massive, is not a sharp well-defined peak and was observed from great distances" (p. 346) [OCR].
  - Credit given in 1856: "In justice to my able assistant J. Hennessey, Esq., it is proper to acknowledge, that I am greatly indebted to him for his cordial co-operation in revising these computations." (p. 346) [OCR]. **Waugh names Hennessey, not Sikdar.**
  - Waugh calls Everest "that eminent graduist" (p. 346) [OCR].
- **The attested table, p. 347** ("H. S. signifies Hill Station. T. S., Tower Station"): it lists four peaks with each station's separate result and the mean: Choomalari (I) 23,946 ft; Kunchinginga (IX) 28,156 ft; Mont Everest (XV) 29,002 ft; Dwalagiri (XLII in the OCR) 26,826 ft [OCR]. The OCR scrambles the columns; for Peak XV it reads six tower stations in this order, which pair with the six heights exactly as in Burrard's clean table below: Menai T.S. 28,990; Harpoor T.S. 29,026; Ladnia T.S. 28,999; Janjpati T.S. 29,002; Miriapoor T.S. 29,005; Jirol T.S. 28,992; mean 29,002 [OCR; page image not seen].
- A footnote under the table warns that the longitudes rest on "the old value for the Madras Observatory", and "a correction of 3′ 25.5″ is applicable to reduce to the value adopted by the Admiralty and Royal Astronomical Society" (p. 347) [OCR].

### 2. The six stations, their distances and their heights (Burrard 1907, Table IX) [primary/institutional, PD]
Source: Burrard and Hayden, *The High Peaks of Asia* (1907), Table IX "Height of Mount Everest", p. 26 [OCR; columns re-assembled by me; every row checked against the column means and ranges printed in the table]. https://archive.org/details/sketchofgeograph00burr

| Station (Tower) | Year observed | Station height (ft) | Distance (miles) | Height with no correction for refraction (ft) | **Waugh's height (ft)** | Recomputed 1905, refraction 0.0645 (ft) |
|---|---|---|---|---|---|---|
| Jirol | 1849 | 220 | 118.661 | 30,366 | **28,991.6** | 29,141 |
| Mirzapur | 1849 | 245 | 108.876 | 30,165 | **29,005.3** | 29,135 |
| Janjpati | 1849 | 255 | 108.362 | 30,141 | **29,001.8** | 29,117 |
| Ladnia | 1849 | 235 | 108.861 | 30,171 | **28,998.6** | 29,144 |
| Harpur | 1849 | 219 | 111.523 | 30,221 | **29,026.1** | 29,146 |
| Minai | 1850 | 228 | 113.761 | 30,282 | **28,990.4** | 29,160 |
| **Mean** | | | | | **29,002** | **29,141** |

- **Checks [derived]:** the six Waugh values average 29,002.3; they spread over 35.7 ft (28,990.4 to 29,026.1). Waugh's 1857 table, as far as the OCR can be read, gives the same six values rounded (28,990 to 29,026).
- **Six stations, not more.** Burrard: "This peak was discovered by the computers to have been observed from six different stations: on no occasion had the observer suspected that he was viewing through his telescope the highest point of the earth." (p. 20) [OCR].
- **The stations stood on the plains,** 219–255 ft above the sea, 108–119 miles from the summit [derived from the table]. All are "T.S." (tower stations) in Waugh's table.
- **Later hill-station observations** in the same table (heights computed in 1905 with refraction 0.05): Tiger Hill 1880 (8,507 ft station; 107.952 miles), Suberkum 1881 and 1883 (11,641 ft; 87.636 miles), Sandakphu 1883 (11,929 ft; 89.666 miles), Phallut 1902 (11,816 ft; 85.553 miles), Senchal 1902 (8,599 ft; 108.703 miles); mean 29,141 [OCR].
- **When:** "The elevation of Mount Everest was first observed in 1849, but its height was not computed till 1852." (Burrard, p. 7) [OCR]. The table gives 1849 for five stations and 1850 for Minai. **The brief's "1847–1850?" should read 1849–1850.** (Waugh did observe Kangchenjunga from the Darjeeling hills in 1847: Table X lists Senchal, Birch Hill and Tonglu, 1847.)
- **By whom:** not named in anything I read. Markham (1878, p. 105) says Charles Lane completed the eastern end of the series in 1848, "when Colonel Waugh himself joined the party, to carry on operations for fixing the heights of Himalayan peaks" [OCR, normalised]. That the 1849–50 observer was James Nicolson is [from memory]: check before printing.

### 3. Refraction: why the mountain looked 30,000 feet high [primary, PD]
- Without any correction for the bending of light through the air, every one of the six plains stations would have made the peak more than 30,000 ft: from 30,141 ft (Janjpati) to 30,366 ft (Jirol), i.e. 1,139–1,374 ft too high (Table IX) [OCR; differences derived].
- Burrard: "all the values of height in this column derived from observations taken at low-lying stations exceed 30000 feet, whereas those derived from observations taken at high altitudes are less than 30000 feet. The reason of this difference is that refraction tends to elevate a peak to a greater extent when the observation is made through the thick atmosphere of the plains than when the line of sight passes only through the rarefied air of hill stations." (pp. 26–27) [OCR].
- Waugh's own coefficients: Burrard's column heading says Waugh used "co-efficients of refraction varying from 0·0? to 0·08 from stations in the plains" [OCR; the first figure is lost; for Kangchenjunga the heading reads "0·07 to 0·09"].
- Burrard's estimate of the remaining error for the Great Himalaya: refraction "150 feet, too small"; deviation of gravity "60 feet, too small" (Table VIII, p. 26) [OCR].
- **Burrard kept 29,002 anyway:** "Though it is a more reliable result than 29002, the latter value is still to be retained in maps and publications of the Survey … we do not propose to substitute 29141 for the long adopted and well-known value 29002." (p. 27) [OCR]. He cites Survey of India Professional Paper No. 9 (1905).
- **[derived] the joke of history:** the 2020 figure, 8,848.86 m, is 29,031.7 ft. Waugh's 29,002 is about 30 ft short of it; Burrard's "more reliable" 29,141 is about 109 ft over it.

### 4. Who computed it: Radhanath Sikdar
**What primary and institutional sources say**
- **1851, Waugh's report to Parliament:** "A more loyal, zealous, and energetic body of men than the sub-assistants forming the civil establishment of the survey department is no where to be found … Among these may be mentioned, as most conspicuous for ability, Babu Radanath Sikhdar, a native of India, of Brahminical extraction, whose mathematical acquirements are of a high order" (HC paper 219, 1851, para. 67, p. 18) [primary, OCR]. https://archive.org/details/dli.pahar.0417
- **In the field, 1830s:** the *Account of the Operations of the GTS*, vol. I (1870) lists "Baboo Radhanath Sikdhar" among the assistants at both measurements of the Dehra Dun base line (the first under Major G. Everest; 7.42 miles) and among Everest's assistants at the re-measurement of the Sironj base (7.28 miles; latitude 24° 7′) [primary, OCR; his particular duty is lost in the OCR]. So he was a surveyor in the field as well as a computer. https://archive.org/details/in.ernet.dli.2015.176666
- **The title "chief computer" in 1852:** Burrard (1907, p. 20): "In 1852 the chief computer of the Trigonometrical Survey informed the Superintendent, Sir Andrew Waugh, that a peak designated XV had been found from the computations to be higher than any other hitherto measured in the world." [OCR]. Burrard gives no name and no contemporary document. He footnotes *Nature* nos. 1828 and 1830, vol. 71 (10 and 24 Nov. 1904). Bagal (1933) quotes the 1904 *Nature* article ("Mount Everest: the story of a long controversy") as saying "About 1852 the Chief computer of the office at Calcutta informed Sir Andrew Waugh…" [OCR, quoted in a 1933 article; *Nature* not opened: banned host].
- **What the Modern Review (1933) reports from older papers** [press 1933, quoting 19th-century documents not seen by me; OCR]:
  - He was born in 1813 in Calcutta, studied at the Hindu College, and was recommended to Everest by his teacher Dr Tytler; Everest appointed him at Rs 30 a month. In his autobiography he wrote that he left Calcutta in October 1831 to work on the "Serang" [Sironj] base line [OCR dates partly garbled].
  - Everest, refusing to recommend him for a deputy collector's post: "Of the qualifications of Radhanath I cannot speak too highly; in his mathematical attainments there are few in India whether European or Native that can at all compete with him, and it is my persuasion that, even in Europe those attainments would rank very high." (from the *Hindoo Patriot*, 18 April 1864, quoting *The Hills*) [OCR, normalised].
  - *The Friend of India* (11 Nov. 1852): the Superintendent of the Government Observatory in Calcutta had retired and "the office has been bestowed on Baboo Radhanath Sikdar. This native gentleman, lately Head Computer in the same establishment, has long been known the first among the few natives, whose scientific acquirements emulate those of Europeans." [OCR, normalised].
  - Walker's *General Report* for 1861–62 (p. 7): the Computing Office in Calcutta was "under the superintendence of Baboo Radhanath, Chief Computer"; "In March last, Baboo Radhanath retired on a pension, after 30 years service" [OCR, normalised]. So: retired March 1862.
  - The preface of Thuillier and Smyth's *Manual of Surveying for India* (1st ed. 1851; 2nd ed. "1852" per the OCR) credited him: chapters of Part III "and the whole of part V are entirely his own"; the preface was dropped from the 3rd edition (1875), and Lt-Col. MacDonald was suspended in 1876 for protesting in print ("robbery of the dead") [OCR].
  - *The Hills* called him "the Leviathan Baboo"; he co-edited a Bengali monthly for women and the general reader with Pyarichand Mitra (title garbled in the OCR; *Masik Patrika* is [from memory]); he signed the petition for widow remarriage [OCR]. Death date unreadable in the OCR ("May 1?, 18?0"); 17 May 1870 is [from memory].
- **Summary for the editor:** Sikdar was the head of the Computing Office in Calcutta ("Chief Computer") in the 1850s and later also Superintendent of the Calcutta Observatory; the office he ran reduced the 1849–50 observations. No document I read says in his own or Waugh's words that he personally first noticed Peak XV; the attribution rests on Burrard (1904/1907), who says "the chief computer".

### 5. The two rival names, and the picture of the wrong mountain [primary, PD]
- **Hodgson (27 Oct. 1856):** the mountain "does not lack a native and ascertained name; that that name is Devadhunga, Holy hill, or Mons Sacer", also "Bhairavthan"; "it were indeed a strange circumstance, if so remarkable a natural object had escaped the notice of the people of the country and thus remained unnamed. Nor would it have been very creditable to me after 20 years' residence in Nepal, had I been unable to identify that object." (pp. 348–349) [OCR].
- **The RGS discussion, 11 May 1857:** the President hoped "in England at least, it would always be known by the name of Everest" (p. 350) [OCR]. Mr Prinsep: "When we came to measure the mountains, in which the rivers of China rose, we should perhaps find some of them 30,000 feet high." (p. 350) [OCR].
- **Burrard's verdict (1907):** Hodgson "mistook another peak for Mount Everest and it is probable that he never saw Mount Everest at all"; Hermann de Schlagintweit in 1855 called it Gaurisankar, but in 1903 Captain Wood, sent by Lord Curzon to Kaulia, "found that Gaurisankar and Mount Everest were different peaks 36 miles apart", Gaurisankar being "peak XX (height 23440 feet)"; and Schlagintweit's painting from Phallut "is clearly Makalu and not Mount Everest" (pp. 20–21) [OCR]. Burrard also wrote that no reliable Tibetan name had been produced (p. 21).
- **Waugh preferred "Mont", the world said "Mount":** "Waugh wished to introduce the word 'Mont' in preference to 'Mount,' but 'Mont' never came into vogue." (Burrard p. 20) [OCR].
- **What Everest looks like from India,** Colonel Tanner (General Report 1883–84) quoted by Burrard: "from the south, Everest has all the appearance of a very moderate hill, not in the least imposing and hardly picturesque. It is interesting only because by trigonometrical operations its summit has been found to rise up further from the general level of the earth's surface than that of any other point." (p. 7) [OCR].
- **Nepal closed:** "Owing to the objections of the Nepalese Government Mount Everest cannot be approached by surveyors from the side of India within 80 miles" (p. 7) [OCR]. Markham: the series "was originally intended to have been carried along the Himalaya Mountains, but the Nepalese Government refused to allow the operations to enter their territory" (p. 105) [OCR, normalised].

### 6. The cost: the North-East Himalaya Series [primary, PD]
Markham (1878), pp. 104–106 [OCR, normalised]:
- The series "was the most desperate of these grand undertakings, and the average slaughter was greater than in many famous battles". (The OCR names it "North Western Himalaya Series" here, but it runs from Dehra Dun to Sonakhoda: the context is the North-Eastern series. Check on the page image.)
- "commenced in 1845, and completed in 1850, and was the longest series between measured bases in the world, being 1,690 miles long from the Dehra Dun base to that of Sonakhoda, in Purneah".
- "In one season 40 natives died of jungle fever"; Mr Logan "was himself prostrated, and in 1847 the whole surveying party was conveyed in a helpless condition from fever to Goruckpore". Lieutenant Reginald Walker "hurried towards Darjeeling, and was found dead in his dooly when it arrived, on April 24th, 1847". "Of the five officers who had charge of the series at different times, two retired, and two fell victims to the climate."
- "The heights of 79 peaks were fixed, of which 31 have names, and the rest only numbers"; the largest triangle to a peak was "about 1,706 square miles, with a side 151 miles long"; heights "probably true to within 10 feet, all being too low, if anything, owing to deflection due to mountain refraction" (p. 105).

### 7. Later heights (sources only)
- **29,028 ft (8,848 m):** Survey of India, from observations of the early 1950s; AP dates the survey 1954, Al Jazeera "the early 1950s" [press via search: https://www.aljazeera.com/news/2020/12/8/mt-everest-nepal-china-announce-revised-height-at-8848-metres ; https://www.washingtontimes.com/news/2020/dec/8/china-nepal-say-everest-a-bit-higher-than-past-mea/]. The brief's "1955" was not confirmed. B. L. Gulatee's Survey of India technical paper (1954) is [from memory].
- **8,848.86 m:** announced jointly by Nepal and China on 8 December 2020 (foreign ministers Pradeep Gyawali and Wang Yi, by video link) [press via search, same URLs; scmp.com and phys.org also]. 8,848.86 m = 29,031.7 ft [derived].

### Myth check
1. **"Sikdar burst into Waugh's room: 'Sir, I have discovered the highest mountain'."** Grade: **legend, not a record.** Earliest source found: Major Kenneth Mason's lecture "Himalayan Romances" at Simla, as reported in *The Englishman* (Calcutta), 12 November 1928, p. 17, 76 years after the event; quoted in *The Modern Review*, February 1933 (Notes, "Who Computed the Altitude of Everest?") and by Jogesh Chandra Bagal, April 1933, p. 458 [press 1933, OCR]. Mason's words do not name Sikdar ("a babu"). Bagal himself says Mason "accepted this version", i.e. built it on the 1904 *Nature* sentence that the chief computer "informed" Waugh. Nothing earlier than 1904 was found; Waugh's own 1856 letter names only Hennessey. Also unexplained: Sikdar worked in Calcutta, while Waugh's letter is dated from Dehra. Print it, if at all, as "a story first told in 1928".
2. **"29,002: they added two feet so that 29,000 would not look like a guess."** [from memory that the story circulates]. **False by the document:** 29,002 is the rounded mean of six separate results (28,990.4 to 29,026.1), mean 29,002.3 (Burrard Table IX; Waugh's table).
3. **"Everest found, climbed or measured the mountain."** Everest retired in 1843 (Markham p. 425) and was in England in 1852 (Bagal); Waugh named it for "my respected chief and predecessor" (Waugh 1856).
4. **"Sikdar discovered Everest" / "the British discovered Everest."** The observations were taken in 1849–50 by survey parties on six plains towers; the computations were done in the Computing Office (Burrard: "discovered by the computers"); the final values were revised by Waugh and Hennessey (1856). It was team arithmetic, and the head of the computing team was Sikdar.
5. **"Gaurisankar is Everest"** and Schlagintweit's famous view: false (Wood 1903, per Burrard 1907). The Wellcome print below is titled Everest but shows Makalu (Burrard).
6. **Burrard's "no native name exists" (1907)** is itself dated: the Tibetan name Chomolungma is widely accepted today [from memory: check before printing].
7. **"Measured in 1852."** Observed 1849–50, computed 1852 (Burrard), final values 1856 (Waugh), read in London 1857.

### Quotations
- Waugh 1856, Hodgson 1856, RGS discussion 1857: public domain (authors d. 1878, 1894). Quote at length.
- Burrard and Hayden 1907: published by the Government of India, Calcutta, 1907; Hayden d. 1923, Burrard d. 1943 [from memory for the death years]. India: a government work, 60 years from publication, so free since 1968; US: published before 1931. Public domain. Quote at length.
- Markham 1878 (d. 1916); the 1851 Parliamentary paper; the GTS *Account* vol. I (1870): public domain.
- *The Modern Review*, 1933: **in copyright.** Bagal (1903–1970 [from memory]) → India until 2030; US: published 1933, probably restored under the URAA, public domain on 1 January 2029. Paraphrase; short credited quotes only. The Mason sentence ("Sir, I have discovered the highest mountain on the earth"), 1928: Mason d. 1976 [from memory] → India life + 60; US public domain (1928). Use as a short quotation for criticism; G to confirm.
- Everest's letter on Sikdar (Everest d. 1866) is public domain as a text, but I have it only through the 1933 article.

### The emotion
Awe (six numbers from 110 miles away agreeing to 36 feet), with a smile at the myths.

### Five tests
1. Two sentences: yes.
2. Physical reaction: yes: the gasp at "every station made it over 30,000 feet" and the laugh at the "added two feet" myth.
3. Beyond page one: yes (refraction, the deaths in the Terai, Hodgson's quarrel, the wrong painting, Sikdar's career).
4. A real document to print: yes: the six-row table (Waugh 1857 / Burrard 1907) and Waugh's letter.
5. Evergreen: yes (give the 2020 height with its year).

**Retelling:** "From six towers on the plains of Bihar, more than a hundred miles away, surveyors sighted a peak they called XV; when the Calcutta office worked the sums, the six answers came out within 36 feet of each other, at 29,002 feet, and nobody had guessed it was the highest mountain on earth. And without correcting for the bending of light, every one of the six would have said it was over 30,000 feet."

### Pictures (ranked)
1. **Hermann von Schlagintweit, "Gaurisánkar, or Mount Everest, in the Himálaya of Nepál"**, chromolithograph after his watercolour of June 1855.
   - Item page: https://wellcomecollection.org/works/r7p2tx52 (Wellcome image b5nj8teh).
   - Largest file: https://iiif.wellcomecollection.org/image/L0038491/full/full/0/default.jpg, **4763 × 3922 px**.
   - What I saw (zoomed): a sunlit snow massif above brown foreground hills, a small camp under a rock in the foreground. Printed lines: "Original Aquarell by Hermann de Schlagintweit, June 1855", "LEIPZIG: F.A. Brockhaus. LONDON: Trübner & Co. The Copyright is reserved.", "Printed in Oil-colours by Storch & Kramer, Berlin"; title "Gaurisánkar, or Mount Everest, in the Himálaya of Nepál"; "Lat. North 27°59′17″ … Long. East of Green. 86°54′40″ … Height 29,000 Engl. feet"; text: "This is the highest mountain of our globe as yet measured. The drawing is taken from a mountain south east of Fálut, at a height of 11,035 Engl. feet." Header: "Panoramas and Views of India and High Asia".
   - Licence: Wellcome Public Domain Mark; drawn 1855, published in Germany in the 1860s (atlas to the Schlagintweits' *Results of a Scientific Mission to India and High Asia*, [from memory]); Hermann von Schlagintweit d. 1882. PD in India and the US. The 1860s "Copyright is reserved" notice has long expired.
   - **Caption warning:** per Burrard 1907 the peak shown is Makalu, not Everest. That is the story: "the most famous early picture of Everest isn't Everest".
2. **Drawn by the paper: the six-ray diagram.** Peak XV at the top; six rays from Jirol 118.7, Mirzapur 108.9, Janjpati 108.4, Ladnia 108.9, Harpur 111.5 and Minai 113.8 miles, each labelled with its height (28,991.6 … 29,026.1) and, faintly, the uncorrected "30,000+" value. Station positions are not in my sources: draw it schematically (a fan, no map, no border).
3. **Drawn: "How much the air lifts a mountain"**: two bars per station, uncorrected (30,141–30,366 ft) and corrected (≈29,000 ft).
4. **Burrard and Hayden 1907, Chart VI**: panoramas of Everest drawn by Captain H. Wood (1903, from Mahadeo Pokra and Kaulia) and Captain Harman (1882, from Darjeeling and Sandakphu). PD (Government of India 1907). **Not seen**: its server is off the allowlist (see Blocked).
5. Survey of India index charts on Commons: see Story 2.

---

## STORY 2: THE GREAT ARC. A THEODOLITE DASHED AGAINST A TEMPLE, AND MENDED IN A TENT (admiration)

### 1. Lambton's start [primary, PD]
- Waugh's 1851 report (paras. 2–4) [OCR]: Lambton joined HM 33rd Regiment at Calcutta in 1797 under Colonel Wellesley; after the fall of Seringapatam he "drew up his project for a trigonometrical survey across the Peninsula", recommended by Wellesley.
- **Two start dates.** Everest (1839, Letter I): "Lieut.-Col. Lambton commenced the Great Trigonometrical Survey of India in 1799" [OCR]. Markham (1878, p. 66): "The actual work of the Great Trigonometrical Survey of India was commenced on the 10th of April 1802, by the measurement of a base line near Madras" [OCR, normalised]. Use 1802 for the first measurement.
- **The Madras base:** "a flat plain near eight miles long, with St Thomas's mount near its northern, and Perumbauk hill near its southern end"; the chain was laid in "five coffers of wood, each 20 feet long", on tripods; "The base line was 7½ miles long, and the measurement was completed on the 22nd of May" 1802 (Markham p. 66) [OCR, normalised].
- **The chain** was "100 feet long, consisting of 40 steel links of 2½ feet each" and had been made as "a present to the Emperor of China, with Lord Macartney's Embassy, and refused" (Markham pp. 63–64) [OCR, normalised]. Markham's footnote gives "another account" that instruments were bought from Dinwiddie at Calcutta.
- **The great theodolite was captured at sea:** "The three foot theodolite, by Cary, was captured on the passage to India by the French frigate 'Piémontaise', and landed at Mauritius; but it was eventually forwarded to its destination by the chivalrous French Governor, De Caen, with a complimentary letter to the Governor of Madras" (Markham p. 63) [OCR, normalised].
- **The instruments** (Waugh 1851, para. 4): "a 36-inch theodolite, by Cary; an 18-inch repeating theodolite, by the same maker; a five feet zenith sector, by Ramsden; two steel chains, by the same maker; a standard brass scale, by Cary" [OCR].
- **First shock:** the peninsula's width "was found to be 360 miles; while the best maps had hitherto given it as 400 miles. Thus 40 miles had to be taken off the width of the peninsula at one swoop" (Markham p. 67) [OCR, normalised]; Waugh 1851: "Arcot was out 10 miles, and Hyderabad no less than 11′ in latitude and 32′ in longitude" [OCR].

### 2. The accident at Tanjore, 1808 [primary, PD]
- **Markham (1878, pp. 67–68):** "In this flat country Major Lambton availed himself of the gopurams or lofty towers of the pagodas, on which scaffoldings were erected … But, in hoisting the three foot Cary's theodolite to the summit of the Tanjore pagoda, a most serious accident occurred. One of the guys carried away, and the instrument was dashed with great force against the wall of the pagoda, the blow falling upon the tangent screw and clamp, and quite distorting the limb. Ordinary men would have been disheartened at such a mishap, but Lambton was endowed with indomitable resolution, and was full of resource. He hurried back with the theodolite to Bangalore … and shut himself up in his tent, refusing admittance to all comers except a few of the workmen who assisted him. He then took the instrument entirely to pieces, cut out a circle of the exact size on a flat plank, and gradually drew the limb out so as to fit into the circumference by using wedges, screws, and pullies. In six weeks he had brought it back nearly to its original form, and the same instrument was used for all the subsequent observations up to 1830." [OCR, normalised].
- **The official account (GTS *Account* vol. I, 1870, Introduction, §7, p. xxv):** "During the year 1808, Colonel Lambton's great theodolite met with a very serious misfortune; in being hoisted, in its case, to the summit of a lofty pagoda on the plains of Tanjore, the bearing rope, which kept the weight from striking against the side of the building, snapped, and the instrument, case and all, struck with a violent crash on the wall … so distorting the azimuthal circle as to render it to all appearance worthless. Colonel Lambton took the instrument to pieces, and after six weeks of anxious and unceasing exertion, he succeeded in drawing out the injured circle to its original shape, by means of wedges, screws and pullies." Footnote: "See Everest's Arc Book of 1830, page 46" [OCR, normalised]. **Not read:** Everest's 1830 account and Lambton's own words on the accident.
- Waugh 1851 (para. 4): "the great theodolite received an injury in the year 1808, while it was being hoisted to the summit of a lofty pagoda in Tanjore. This injury was repaired by Colonel Lambton himself, who, to the duties of astronomer and surveyor, had, throughout his operations, to combine those of a mathematical instrument maker." [OCR].
- **The temple is not named** beyond "the Tanjore pagoda" / "a lofty pagoda … in Tanjore". That it was the Brihadisvara temple's vimana is [from memory]: check. (A modern photograph of that temple would need "ASI: check".)
- **Afterlife of the instrument:** "the second great theodolite, known as Barrow's theodolite … was built out of old musket barrels, and parts of Colonel Lambton's trusty old theodolite that was damaged by a blow against the pagoda at Tanjore" (Markham p. 199) [OCR, normalised]; Barrow's theodolite was "partly composed of portions of the old instrument of Colonel Lambton" (p. 89) [OCR, normalised]; and it was with "Barrow's great theodolite" that Logan observed on the North-East Himalaya Series (p. 105). **So parts of the theodolite that hit the Tanjore temple may have gone into the instrument that worked on the series that observed the Himalayan peaks.** Markham does not say Barrow's instrument observed Peak XV.

### 3. Its weight and its bearers
- "About half a ton", "a dozen men" to carry it: **not found in any primary source I read.** Seen only in the Whipple Museum, Cambridge ("over half a tonne"; "a dozen men") [institutional via search: https://www.whipplemuseum.cam.ac.uk/node/301], an EBSCO summary and Wikipedia [Wikipedia-only via search]. John Keay's *The Great Arc* (2000) is the usual modern source [from memory]. Treat as unverified.

### 4. Lambton the man [primary, PD]
- Everest joined him in 1818 and described him (Markham's paraphrase, p. 70): "an old man with a bald head fringed with a few snow white hairs, about six feet high, erect, well formed, and muscular… Yet when he aroused himself to adjust the great theodolite, they [his eyes] shone with the lustre, and his limbs moved with the vigour of full manhood" [OCR, normalised].
- His fifth report: "In 20 years devoted to this work I have scarcely experienced a heavy hour. Such is the case when the human mind is absorbed in pursuits that call its powers into action." (Markham p. 69) [OCR, normalised].
- "His assistants and servants were affectionately attached to him and looked upon him as a father; and in 1822 he counted three generations of them in his camp." (Markham p. 71) [OCR, normalised].
- **Death:** "he died on the road at Hinganghat … on the 20th of January, 1823, aged 70" (Markham p. 71) [OCR]. Everest (1839): "until his death in 1823". (The OCR of the 1851 report reads "1828": an OCR error.)
- His last report: "I sincerely hope that, after I relinquish the work, somebody will be found possessing zeal, constitution, and attainments wherewith to prosecute it; and it would indeed be gratifying to me if I could but entertain a distant hope, that a work which I began should at some future day be extended over British India." (Markham p. 71) [OCR, normalised].
- Recognition: Everest (1839) complains that Lambton "never received from the Royal Society one word of encouragement, — of sympathy, — of assistance, — of advice" up to 1814 [OCR].

### 5. Everest and the arc to the Himalayas [primary, PD]
- The southern end: "Punnae station is the great station of observation at the southern extremity of the grand meridional arc, and is marked by a square building with two doors and two windows arched, and a solid pillar in the middle, on the top of which there is a large circular stone with a hole in the center … about eight miles N.E. from Cape Comorin, and nearly seven hundred yards from the sea shore." (Lambton, *Asiatick Researches* 12, 1816) [OCR, normalised]. Lambton spent 28 days and 236 observations fixing its latitude (Markham p. 68).
- Latitude of Punnae: 8° 9′ 38.39″ (Lambton's paper title, 1816) or 8° 9′ 32″ (Everest 1839) [OCR; both given].
- By 1823 the arc ran from Punnae to Damargida (18° 3′ 23″, Everest 1839), "near ten degrees".
- Everest's sections (Markham pp. 89–90): Kaliana–Kalianpur 5° 23′ 37″; Kalianpur–Damargida 6° 3′ 55.9″; simultaneous star observations at two observatories (36 stars, 25 Nov. 1839 – 23 Jan. 1840; 32 stars, 24 Nov. 1840 – 11 Jan. 1841); "Thus were brought to a close the operations of the great arc of India series, which extends from Cape Comorin to Banog in the Himalayas" [OCR, normalised].
- **Total [derived]:** about 21° 21′ of latitude, 8° 9′ to about 29° 31′ (Kaliana), roughly 1,470 miles north–south.
- The Dehra Dun base measured by Everest was "only 7·2 inches" different from its length computed through the triangles from the Sironj base (Markham p. 90) [OCR]. Everest allowed "no angles to be less than 30° or greater than 90°" (p. 91).
- Everest retired in 1843 and recommended Waugh: "He is beloved and respected by all the subordinate members of my department" (Markham p. 425) [OCR, normalised].

### Myth check
1. "The Great Theodolite weighed half a ton and needed twelve men": no primary source found (see §3).
2. "The theodolite fell from the temple tower": the sources say it swung against the wall when a guy rope or "bearing rope" snapped while it was being hoisted. They do not say it fell.
3. "The survey began in 1802": the first base was measured in 1802; Everest dates the survey to 1799 (the proposal).
4. "Lambton died 1828": no, 1823 (Markham; Everest).
5. "Everest measured the whole arc": Lambton measured Punnae to Damargida (about 10°); Everest the northern sections.

### Quotations
All public domain: Markham (d. 1916), Waugh (d. 1878), Everest (d. 1866), Lambton (d. 1823), the 1870 GTS *Account* (Government of India, 1870). Quote at length; re-check Markham's wording on a page image (dirty OCR).

### The emotion
Admiration (a man in a tent, six weeks, wedges and pulleys).

### Five tests
1. Two sentences: yes.
2. Physical reaction: yes (the crash against the temple wall; a sixty-year-old mending it himself).
3. Beyond page one: yes (the captured theodolite, the Chinese emperor's chain, the 40 miles taken off the peninsula, parts reused in Barrow's theodolite).
4. Document: yes (Markham; the 1870 *Account*), but no picture of Lambton's own instrument was found.
5. Evergreen: yes.

**Retelling:** "In 1808 the survey's great brass theodolite, the instrument the whole map of India hung on, was being hauled up a temple tower in Tanjore when a rope snapped and it smashed into the wall. William Lambton, sixty years old, shut himself in his tent for six weeks and bent the circle back into shape with wedges, screws and pulleys, and it went on measuring India for another twenty years."

### Pictures (ranked)
1. **"Surveying. Grand Theodolite by Ramsden."** Plate VIII from Rees's *Cyclopaedia*: "J. Farey del.", "Published as the Act directs, 1819, by Longman, Hurst, Rees, Orme & Brown, Paternoster Row", "W. Lowry sc." (zoomed and read).
   - Item: https://wellcomecollection.org/works/k6wb5nbf (image tecftx79; Wellcome 46726i).
   - Largest file: https://iiif.wellcomecollection.org/image/V0025105/full/full/0/default.jpg, **2300 × 2948 px**.
   - Shows a large theodolite on a braced stand: spoked horizontal circle with microscopes, central pillar, telescope on a vertical arc; detail figures 2–5.
   - Licence: Wellcome Public Domain Mark; published London 1819; Farey d. 1826, Lowry d. 1824.
   - **Caption must say** "a great theodolite of the same kind": it is Ramsden's instrument for the Ordnance Survey, not Lambton's Cary theodolite.
2. **Drawn: the chain of triangles** from Punnae (Cape Comorin, 8° 9′) north through the bases (Madras 1802; Bangalore 1804; Coimbatore 1806; Tanjore 1808; Tinnevelly 1809; Bidar/Damargida 1815; Takalkhera, Berar, 1822; Sironj, Kalianpur 24° 7′; Dehra Dun) to Kaliana and Banog. Base years from Markham pp. 66–68, 70, 90 [OCR]. Draw it as a strip of triangles against a latitude scale, **without a coastline or border**, to stay out of map law.
3. **Commons (licence pages not read; not requested by rule):**
   - "File:1870 Index Chart to GTS India-1.jpg" (7,308 × 7,006 px [via search]);
   - "File:Index chart of the Great Trigonometrical Survey of India.jpg" (Google Arts & Culture link [via search]);
   - "File:1922 Index of Great Trigonometrical Survey of India.jpg" (5,560 × 4,448 px; Commons featured picture [via search]).
   - **All three show India's outer borders: researcher G must decide.** A crop of the arc's strip alone, without borders, may be usable. The 1922 chart is a Survey of India publication of 1922: free in the US (before 1931) and in India (government work, 60 years). **Any Survey of India chart published in 1932 or later: "URAA: check"** (Indian government works stayed in copyright in India for 60 years, so a 1936–1966 chart was still protected there on 1 January 1996 and its US copyright may have been restored).
4. **GTS *Account* vol. I (1870), "Index Chart facing the title page"**, showing Lambton's principal triangles: PD. Not seen (server off the allowlist).
5. **Portrait of Lambton** by William Havell, 1822, Royal Asiatic Society [via search]: Commons file name not found. The painting is PD; the photograph's terms are unknown.

---

## STORY 3: THE PUNDIT WITH A ROSARY OF 100 BEADS (delight; wonder)

### 1. Who and when [primary, PD]
- **Nain Singh** ("Pundit A"): "a Bhutiya subject of the British Government, born at Milam in Kumaun"; in the service of "Messrs. Schlagintweit" (dates garbled in the OCR: "1856 and 1867"); "head master of a Government vernacular school in his native district of Milam from 1858 to 1863" (Markham p. 149) [OCR, normalised]. Montgomerie printed no names: "The two Pundits being still employed on explorations, their names are, for obvious reasons, omitted." (JRGS 38, p. 129).
- Recruited by Colonel Walker, recommended by Major Smyth of the Education Department; trained by Captain T. G. Montgomerie at Dehra Dun: "They were found to be very intelligent, and rapidly learnt the use of the sextant, compass, &c, and before long recognized all the larger stars without any difficulty." (JRGS 38, p. 129).
- **The journey:** left Dehra; Bareilly 23 Jan. 1865 (route survey begun there); Kathmandu 7 March 1865; turned back at Kirong; set out again "disguised as a native of Ladak" with a Tibetan merchant, 20 June 1865 (Markham p. 150); Tadum on the Brahmaputra; joined the Ladakhi merchant's caravan; Shigatse; **reached Lhasa on 10 January 1866**; left 21 April 1866; Tadum 1 June; Darchan (by Mansarowar) 17 June; crossed the Himalaya 26 June, "after an absence of eighteen months"; reached survey headquarters 27 October 1866 (JRGS 38, pp. 131–139) [OCR].
- At Lhasa: an audience with the Dalai Lama, "a fair and handsome boy of thirteen years of age … seated on a throne 6 feet high" (p. 136); he lived by "teaching Nepalese merchants the Hindee method of accounts" (p. 137); "two Mahomedans of Kashmiri descent managed to penetrate his disguise, and made him confess his secret. However they kept it faithfully, and assisted the poor Pundit with a small loan, on the security of his watch" (p. 137) [OCR].
- His equipment: "two large sextants, two box sextants, prismatic and pocket compasses, thermometers for observing temperature of air and of boiling water, pocket chronometer, and common watch" (p. 131); the instruments were "ingeniously secreted in a false compartment of a box" (p. 131) [OCR].

### 2. The rosary, the prayer-wheel and the pace [primary, PD]
All JRGS 38 (1868), pp. 139–140 [OCR, clean]:
- "During the regular survey of Ladak, Captain Montgomerie had noticed that the Tibetans always made use of the rosary and prayer-wheel, he consequently recommended the Pundit to carry both with him, partly because the character of a Budhist was the most appropriate to assume in Tibet, but, still more, because it was thought that these ritualistic instruments would (with a little adaptation) form very useful adjuncts in carrying on the route-survey."
- "When he saw any one approaching, he at once began to whirl his prayer-wheel round, and as all good Budhists whilst doing that are supposed to be absorbed in religious contemplation, he was very seldom interrupted."
- "instead of carrying a paper scroll with the usual Budhist prayer 'Om mani padmi hom,' the cylinder had inside it long slips of paper, for the purpose of recording the bearings and number of paces, &c. The top of the cylinder was made loose enough to allow the paper to be taken out when required."
- "The rosary, which ought to have 108 beads, was made of 100 beads, every tenth bead being much larger than the others. The small beads were made of a red composition to imitate coral, the large ones of the dark corrugated seed of the udras. The rosary was carried in the left sleeve; at every hundredth pace a bead was dropped, and each large bead dropped, consequently, represented 1000 paces."
  - **Discrepancy:** the version in *Proc. RGS* 12 (1868) reads "represented 2000 paces" [OCR, image not seen]. The arithmetic (100 paces a bead, every tenth bead large) gives 1,000, as the *Journal* prints.
- The prayer-wheel was never searched: "The Pundit found this prayer-wheel free of all examination by custom-house or other officials", and "several copper prayer-wheels have been made up in the G. T. S. workshop, fitted for compasses, &c." (p. 140 note).
- **The pace:** "The Pundit was practised to walk 2000 paces in a mile, or say a pace of 31½ inches, and he has certainly adhered very closely to it." (p. 145). The checks gave 2.61 ft (31 in) from his latitudes between Kathmandu and Tadum, 2.53 ft on the rough ground towards Kumaon and 2.75 ft on the easy road to Gyangze (pp. 144–145).
- Some paces were counted on the way home: the Pundit said "the paces of this portion, and of one or two other parts, were counted on his return journey" (p. 135 note).
- **[derived] for a drawing:** one bead = 100 paces; one large bead = 1,000 paces; a full turn of the 100-bead rosary = 10,000 paces = about 5 miles at 2,000 paces a mile. His 1,200-mile route survey is about 2.4 million paces, or about 240 turns of the rosary. **Montgomerie prints no grand total of paces;** do not print a "total paces" figure as his.

### 3. Fixing Lhasa [primary, PD]
- Latitude: observed at 31 places with "a large sextant, by Elliot, of 6-inch radius, reading to ten seconds", the sun or a star reflected in mercury; "the Pundit was directed to protect his quicksilver from the wind as he best could"; he poured it into his Bhotiya wooden drinking bowl, "as its deep sides prevented the wind from acting readily on the surface"; he carried it "by putting some into a cocoa-nut, and by carrying a reserve in cowrie shells closed with wax" (pp. 140–141) [OCR].
- At night he read the sextant by a bull's-eye lantern, until officials at Tadum admired it and he had to sell it; after that, "a common oil wick" (p. 141).
- "The Pandit's latitude of Lhasa is derived from twenty separate observations to the sun and stars. It is probably within half a minute of the correct value. From the above it is concluded that Lhasa is in north latitude 29° 39′ 17″, and east longitude 90° 59′ 43″." (p. 146) [OCR]. Longitude came from his paces and bearings, adjusted to known points (Kathmandu, Mansarowar, Turner's 1783 route), not from astronomy.
- Heights: "all determined thermometrically, that is, by observing the temperature of boiling water" (p. 152); 33 heights (p. 141). **Lhasa's height is given twice: "about 11,400 feet" (p. 136) and "11,700 feet" (p. 146)** [OCR].
- Results: latitudes at 31 points; "an elaborate route-survey, extending over 1200 miles"; heights of 33 points; notes (p. 141).
- The President of the RGS, 23 March 1868: before this journey no account "of the exact position or altitude of any place" in Tibet "had ever been brought before the Society"; "The latitude of Lhasa had now been accurately determined" (*Proc. RGS* 12, p. 165) [OCR]. The Prince of Wales "honoured the meeting with their attendance, and remained to the end of the discussion" (p. 146).

### 4. The medal [primary, PD]
- *Proc. RGS* 21 (1877), Anniversary Meeting, 28 May 1877, pp. 397–400 [OCR]: "The Victoria or Patron's Medal to the Pundit Nain Singh, for his great journeys and surveys in Tibet and along the Upper Brahmaputra, during which he has determined the position of Lhásá, and added largely to our positive knowledge of the map of Asia." The Founder's Medal that year went to Captain Sir George Nares (Arctic).
- The President (Sir Rutherford Alcock) to Colonel Yule, who received it on Nain Singh's behalf: the Council "have not failed to see that he has not worked as a mere topographical automaton"; the Society "in its awards knows no distinction of nationality, race or creed".
- Yule: "He is not a topographical automaton, or merely one of a great multitude of native employés with an average qualification. His observations have added a larger amount of important knowledge to the map of Asia than those of any other living man, and his journals form an exceedingly interesting book of travels."
- Markham (1878, pp. 164–165): on his retirement "He received from the Government of India the grant of a village in addition to his pension, and in 1877 he was awarded one of the royal gold medals" [OCR, normalised].
- **1868 gold watch:** an RGS gold watch in 1868, later stolen, is [via search only] (obituary-based pages). Not confirmed at source.
- His 1874–75 journey, Leh to Lhasa to Assam via Tawang: "the most important, as regards geographical discovery, that has been made by any native explorer" (Markham p. 162) [OCR, normalised].

### 5. Kishen Singh ("A—k")
- Hennessey's report (1884): the expedition was "dispatched … from India on their undertaking in April 1878" and returned "about the end of 1882"; the circuit "Lhasa to Gobi, thence down to Darchendo and via Sima &c., to Chetang is full 2,400 miles in length" (pp. 5, 8) [primary, OCR].
- **The horse's leg:** forced to ride for safety from robbers, A—k "at once set to work counting the beast's paces as indicated by his stepping with the right foreleg: in this way he reckoned his distances for nearly 230 miles … and the results do credit alike to the explorer's ingenuity and to the horse's equability of pace" (p. 6); "the result shows that a horse steps quite as equably as a man" (p. 19) [primary, OCR].
- In Mongolia he "was looked down upon as a particularly inferior individual, because unlike the Mongols he persisted in walking" (p. 6) [OCR].
- Map scale assumption: "2,000 paces = 1 mile" (p. 7).
- **A—k = Kishen Singh, Nain Singh's cousin**: [from memory]; the report does not name him. Burrard 1907 (p. 21) names "the explorer Kishen Singh" and quotes his narrative of an earlier journey [OCR].
- His awards (an RGS gold watch; medals from Paris and Italy): [Wikipedia-only via search]; not confirmed.

### Myth check
1. "His rosary had 108 beads": no, 100 (the normal rosary "ought to have 108").
2. "Thermometers hidden in his walking stick": not in Montgomerie 1868; there the instruments are hidden in "a false compartment of a box". (The stick story is [from memory] of popular retellings.)
3. "He counted 2.5 million / 31 lakh paces": no total is printed by Montgomerie; 1,200 miles × 2,000 ≈ 2.4 million is my arithmetic.
4. "Each large bead was 2,000 paces": a reading in *Proc. RGS*; the *Journal* and the arithmetic say 1,000.
5. "He was the first Indian to win the RGS gold medal": not checked; do not print "first".
6. "He walked alone": he travelled with a servant from Zaskar and in merchants' caravans (JRGS 38, pp. 137–138).

### Quotations
All public domain: Montgomerie (d. 1878), *Proc. RGS* 1868 and 1877, Markham (d. 1916), Hennessey (d. 1910). Quote at length.

### The emotion
Delight (a prayer-wheel used to avoid small talk, a horse's foreleg as a measuring tape), then warmth at the medal.

### Five tests
1. Two sentences: yes.
2. Physical reaction: yes, a laugh (the spinning prayer-wheel; mercury in a coconut).
3. Beyond page one: yes (the Dalai Lama; the Kashmiri friends who kept his secret; teaching accounts for butter; the medal; Kishen Singh's horse).
4. Document: yes (JRGS 38; *Proc. RGS* 1877).
5. Evergreen: yes.

**Retelling:** "In 1865 a schoolmaster from Kumaon walked to Lhasa disguised as a Ladakhi trader, counting every step on a Buddhist rosary he had re-strung with 100 beads instead of 108, and hiding his notes inside his prayer-wheel. His sums put Lhasa on the map for the first time, to within half a minute of latitude, and London gave him its gold medal."

### Pictures (ranked)
1. **Thomas Paar, "No 28 Mongal Lama She-rab"**, Darjeeling, c. 1900: an elderly hooded man holding a hand prayer-wheel (cylinder with a finial and a chain weight) in his right hand and a long string of beads in his left. Printed on the photograph: "No 28 MONGAL LAMA SHE-RAB" and "TH. PAAR. DARJEELING" (zoomed and read).
   - Item: https://wellcomecollection.org/works/hfe6yw9z (Wellcome 538520i).
   - Largest files: full print https://iiif.wellcomecollection.org/image/V0048576/full/full/0/default.jpg, **2672 × 3544 px**; second scan (head and wheel only) https://iiif.wellcomecollection.org/image/L0041491/full/full/0/default.jpg, 9180 × 11030 px.
   - Licence: Wellcome Public Domain Mark; a commercial studio print of about 1900. India: photograph, 60 years from publication. US: published before 1931. The photographer's death date is unknown to me.
   - **Caption:** this is not Nain Singh. Say "the prayer-wheel and rosary he carried looked like these".
2. **Pa-dma Ri-mo-mkhan ("Padma the Painter"), picture-plan of Lhasa, 1890**: gouache with watercolour, gold foil and collage, 57 × 70 cm, painted for L. A. Waddell; "each building was painted separately and then pasted onto the whole picture" (Wellcome description, quoting Winder 1989).
   - Item: https://wellcomecollection.org/works/u7dt5qz3 (Wellcome 580102i).
   - Largest file: https://iiif.wellcomecollection.org/image/V0046091/full/full/0/default.jpg, **3111 × 2595 px**.
   - What I saw (centre zoomed): a bird's-eye city of white flat-roofed houses; a great temple at the centre with a wheel emblem on its façade and rows of red-robed figures in yellow hats; two white stupas at left; hills and clouds above, a sun at upper left.
   - Licence: Wellcome PDM; made 1890 (unpublished; artist's dates unknown; US 120-year rule for unpublished anonymous works). Tibet: no Indian border.
   - Use: "the city Nain Singh paced his way to". It was made 24 years after his visit.
3. **Drawn: the rosary as a counter.** 100 beads, every tenth bead large: 1 bead = 100 paces, 1 large bead = 1,000, one turn = 10,000 paces ≈ 5 miles. Add the prayer-wheel with paper slips inside (4–6 in high, 3 in across, 4-inch handle: JRGS 38, p. 140).
4. **Montgomerie's "Map showing the Route Survey from Nepal to Lhasa and thence through the Upper Valley of the Brahmaputra, made by Pundit ——, from the map compiled by Capt. T. G. Montgomerie, R.E."** (JRGS 38, 1868, between pp. 129 and 130: OCR of its lettering seen). PD. Not seen (server off the allowlist). Shows Nepal and Tibet, perhaps the Kumaon frontier: G to check before use.
5. **Portrait of Nain Singh, 1869**, Société de géographie collection, BnF [via search: https://www.bnf.fr/fr/mediatheque/nain-singh-1830-1882-et-thomas-montgomerie-1830-1878]. BnF charges for commercial reuse: **not allowed** unless the publisher clears it.

---

## Blocked

**Hosts refused or failing**
- science.thewire.in (WebFetch: "ENOTFOUND", outside the allowlist): https://science.thewire.in/society/history/radhanath-sikdar-measure-height-mount-everest-first/ . Would give a modern summary of the Sikdar anecdote's history. Importance 1: I read its main source (Bagal 1933) directly.

**Not requested: storage server off the allowlist** (record for the publisher; "leaf" numbers are my guesses unless stated)
- Waugh's station table, *Proc. RGS* 1, p. 347. Would show the table's own per-station latitudes, longitudes and heights. Importance 2 (Burrard's Table IX supplies the six heights).
  - `in.ernet.dli.2015.104535`: servers ia801409 / ia601409; https://ia801409.us.archive.org/BookReader/BookReaderImages.php?zip=/30/items/in.ernet.dli.2015.104535/2015.104535.Proceedings-Of-The-Royal-Geographical-Society-Of-London-Vol1_jp2.zip&file=… (leaf for p. 347 not known).
  - Also: `in.gov.ignca.25264` (ia800505 / ia600505); `dli.pahar.0484` (the Waugh papers alone; ia600804 / ia800804); `proceedingsvolu00keltgoog` (ia800708 / ia600708).
- Burrard and Hayden 1907, `sketchofgeograph00burr` (ia800705 / ia600705): the page image of Table IX (p. 26) and **Chart VI, panoramas of Everest**. Importance 3 for the picture.
- Montgomerie's 1868 route map, `jstor-1798572` (ia801907 / ia601907), probably leaves 0002–0004: https://ia801907.us.archive.org/BookReader/BookReaderImages.php?zip=/5/items/jstor-1798572/1798572_jp2.zip&file=1798572_jp2/1798572_0002.jp2&id=jstor-1798572&scale=1 . Importance 3.
- GTS *Account* vol. I (1870), Index Chart, `in.ernet.dli.2015.176666` (ia600406 / ia800406). Importance 2.
- Everest, *An Account of the Measurements of Two Sections of the Meridional Arc of India* (1847), `dli.ernet.176669` (ia601002 / ia801002): OCR nearly empty (6 KB); plates of towers and instruments likely. Importance 2.
- Markham 1878, `memoirontheindia025502mbp` (ia802807 / ia902807): page images, to clean the dirty OCR of every Markham quotation. Importance 2.
- 1851 Parliamentary paper, `dli.pahar.0417` (ia801405 / ia601405): p. 18, the Sikdar sentence. Importance 1.

**Banned or not on the list, not requested**
- *Nature* 71 (10 and 24 Nov. 1904), "Mount Everest: the story of a long controversy"; and *Nature* 131 (1933), https://www.nature.com/articles/131010a0.pdf (www.nature.com is banned). Would give the 1904 wording on "the chief computer" at first hand. Importance 2.
- Himalayan Journal 17, "Mount Everest – its name and height": https://www.himalayanclub.org/hj/17/14/mount-everest-its-name-and-height/ (not on the list). Would give the 1950s height work. Importance 2.
- RGS list of gold medallists: https://www.rgs.org/media/a3whs0mj/gold-medalists-1832-2024.pdf (not on the list; the 1877 primary was read instead). Importance 1.
- Commons and Wikipedia: by rule.
- Survey of India (surveyofindia.gov.in): Phillimore's *Historical Records of the Survey of India* (vols. I–V, 1945–68) would cover Lambton's instruments and Sikdar; those volumes are in copyright (URAA: check). Importance 2.

## Open questions
1. **Who observed Peak XV in 1849–50?** No source read names the observer (James Nicolson is [from memory]).
2. **The theodolite's weight and bearers** ("half a ton", "twelve men"): find a primary source (Everest 1830, p. 46; Lambton's reports) or drop it.
3. **Which temple at Tanjore?** The sources say only "the Tanjore pagoda".
4. **Where was Waugh in 1852,** Dehra or Calcutta? It bears on the "rushed into his room" scene.
5. Sikdar's date of death and the *Manual of Surveying* edition years: unreadable OCR in Bagal; check a page image (Modern Review, `in.ernet.dli.2015.94954`, whose server ia801500 *is* allowed; the leaf for p. 459–460 was not found without spending requests).
6. Nain Singh's 1868 RGS gold watch, and Kishen Singh's awards: unconfirmed.
7. Burrard's column heading for Waugh's refraction coefficients: the lower figure is lost in the OCR.
8. The "1955" date for 29,028 ft: the sources seen say 1954 / the early 1950s.
9. The OCR of Markham p. 104 says "North Western Himalaya Series" for a series that runs from Dehra Dun to Sonakhoda: confirm "North-Eastern" on the page image.
10. Any India-border question about the GTS index charts and Montgomerie's map: for researcher G.
