# Issue 008 · India: final checks

- **Date:** 30 December 2026.
- **Build:** `node issues/008-india/merge.mjs && node issues/008-india/build.mjs`, in the Society design.
- **Dating:** the issue is dated August 2027 and written under the evergreen rule. Nothing in it depends on being recent. The only dated copy is in the two panels on page 14, "The month ahead" and "What things cost", and they say so.

## Evergreen wording

The built pages were searched for these words: this/last/next year, this month, this week, today, currently, at present, recent, recently, so far, still is/are, now is/has, nowadays, these days, latest, ago, and any year from 2020 to 2030. Every hit is one of these:
- words inside a quotation (Prasad's "stands divided today", Nehru's "Long years ago", Mountbatten's "today's events", Gandhi's "such as today's");
- history in the past tense ("the last year's floods", "The next year the rules changed");
- "today" in the sense of the modern day, true whenever the paper is read ("no mathematician would accept today", "A story told at the well today", "Today the mountain also goes by Chomolungma");
- a fact with its own date (page 9: "Natural Earth's data of 2022"; the eclipse of 2 August 2027, which points to page 14);
- page 14's two dated panels and its recipe "in today's measures";
- the colophon line "Issue 008 was researched and written in December 2026".

## Build

| Design | Overflows | Preflight errors | Warnings |
|---|---|---|---|
| Society | 0 | 0 | 0 |

- **Every picture frame is filled:** 62 frames, 62 pictures, none broken.
- **Layouts.** `layouts.mjs` was run over Issues 004–008. No page of Issue 008 repeats another page's layout, in this issue or in 004–007. The only shared layout is the known one, 004 p1 = 007 p1.
- **Loose lines.** Every justified column was scanned at proof size as each page was built; lines with a gap of 22 px or more were reworded, never inside a quotation. The last round fixed three:
  - page 9: "agreed at Simla, on 2 July 1972, that" lost its commas;
  - page 9: the 2007 trekking sentence was added to the Siachen paragraph, which also closed an 11 mm gap above the boxes;
  - page 14: "A share for the dervishes" became "The dervishes' share".

## Pages 8 and 9, the map

- **Page 8:** India at 1:10,000,000, 312 × 414 mm, with the 30 places of the issue numbered in page order. The frontier is the one India claims; the Line of Control is dashed and the Line of Actual Control dotted; the areas each neighbour holds are hatched (plan option E). The map box was sized so the drawing fills it edge to edge.
- **Page 9:** the far north at about 1:3,700,000, with three lines, and the story "Three lines in the north". Every fact was read at source this round:
  - the Karachi agreement of 27 July 1949 (Lakhanpal 1965, pp. 177–179): "Chalunka (on the Shyok River) Khor thence north to the glaciers"; the one-inch map, "(where available)"; "so as to eliminate any no-man's-land";
  - the Simla Agreement, 2 July 1972, clause 4(ii);
  - Rajya Sabha, 14 August 1986 (Siachen talks "in accordance with the Simla Agreement");
  - Lok Sabha, 19 November 2007 (the trekking protest and India's reply), 26 April 2000 ("differences in perception of LAC") and 10 August 2016 (Pakistan's letter of 2 May 2016 against the draft geospatial bill);
  - the Criminal Law Amendment Act 1961, ss. 2 and 4 (V5).
  Not printed, because not read at source: "since 1984", the name NJ9842, the Shaksgam date and the McMahon Line's date.
- **The places list** was checked line by line against the pages it names. Five lines were corrected to match their pages: the Assembly's "midnight sitting" (it met at eleven); Khulna, "the district"; Jaipur, "whose two halves disagree"; Adalaj, "a queen built"; Fatehpur Sikri, "the story of a courtyard board" (page 15 says Abu'l-Fazl does not tell it).
- **The rains:** "about three-quarters", from MoSPI's "more than 75 %", as V4 read it at source; the Normal, Deficient and Excess bands from the same book.
- **One clock:** sunrise and sunset on 15 August at India's two tips are our calculation (NOAA algorithm, level horizon), the same to the minute in 2027, 2030 and 2035: east tip 4.30 a.m. and 5.39 p.m., west tip 6.32 a.m. and 7.30 p.m., Delhi 5.50, Kanyakumari 6.12. "82½ degrees east" is the clock of UT + 5.30 (5.5 × 15°).

## Type

The first export used a fallback font (Liberation Serif) for five characters the paper's type does not have, on pages 4, 6 and 14: ḥ, ṣ, ṭ, superscript ⁴ and ⅓. Each was replaced:
- Āryabhaṭa, ṣifr, Muḥammad became Āryabhata, sifr (Skeat's own spelling), Muhammad;
- the samosa line now reads "The samosa, or qutab, “which the people of Hindústán call sanbúsah …”", so the quotation is untouched;
- "⅓ s. salt" became "1/3 s. salt";
- page 4's caption no longer quotes Hardy's fourth powers; it says "In 1927 he added that Euler had found the pair drawn at the top of the page".
In the drawings, ⁴ is now a raised 4, ⅓ is 1/3, and ṣifr is sifr. A combining dot below was tried first: the font has it, but the stylesheet's character ranges do not send it to Newsreader, so it fell back too.

## Proofs looked at

- **Every page as it was built:** proofs at 110 DPI, with close-ups of every box, caption and drawing.
- **The whole issue after the last change:** a contact sheet of the print PDF's own 16 pages.
- **The map (page 8)** at full size, with every label checked for collisions; **the north (page 9)** at full size.

## Print PDF

`node scripts/export-pdf.mjs issues/008-india/issue-008-india-society.json` was run after the last change. The file was checked with Poppler:

- **Pages:** 16, every page box exactly 332 × 475 mm (941.10 × 1346.46 pt).
- **Metadata:** Title "THE WORLD POST — Issue 008 INDIA"; Producer "The World Post Designer".
- **Fonts:** 9 subsets, all embedded: Fraunces Black, Bold and Black Italic; Newsreader Regular (two subsets, Latin and Latin Extended) and Italic; Oswald Regular, Medium and Bold. There is no fallback font.
- **Images:** 62 rasters, one per frame. One embeds well under 300 DPI: page 7's nine planets from Burgess (1905), at 279, the scan at full size; it is noted in `images/CREDITS.md`. Nine others are at 294–300.

The PDF is not committed, because it regenerates from the issue file.

## The designer

- **Library entry.** Issue 008 was added to the designer's library (`js/core.js`, `WP.LIBRARY`), with a Society file only. Its edition key, `india`, was already in `WP.EDITIONS`, with the stat "29,002 feet", the mean of the six stations in Burrard and Hayden (1907), Table IX (ledger C; V2).
- **Script check:** `node --check` passes on every script in `js/` and every page script of the issue.
- **Load test.** A fresh browser was served the designer and opened issues from the Written issues dialog:
  - **Issue 008:** 16 pages and 62 pictures, none broken. The back page carries Kenya.
  - **Issue 007:** 16 pages and 55 pictures, none broken. Its back page promises India: the clock strikes twelve (page 1), a letter from a clerk (page 4), Peak XV (page 10) and zeros in stone (page 6). All four are in this issue.
  - **Issue 001:** 16 pages and 23 pictures, none broken.
  - No console errors and no failed requests.

## Before press (August 2027)

Re-check these at source, and change page 14 if they have moved:
1. **Milad-un-Nabi.** Page 14 puts it on Sunday 15 August with Independence Day, from the central government's holiday list of 16 July 2026. Its date "depends on the sighting of the Moon", as the page says; if the government moves it, change the sentence about three holidays on one Sunday.
2. **Delhi's minimum wage.** Page 14 gives the order in force from 1 April 2025. Delhi revises the rates from time to time; if a later order is on the labour department's website, give it with its date.
3. **Issue 009's promises.** Page 16 promises snow on the equator, the pilot from Malindi, the siege of Fort Jesus, the Tsavo bowl, the map, and prices in Kenyan shillings.
