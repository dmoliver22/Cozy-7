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

- **Every picture frame is filled:** 72 frames, 72 pictures, none broken.
- **Layouts.** `layouts.mjs` was run over Issues 004–008. No story page of Issue 008 repeats another page's layout, in this issue or in 004–007.
- **Text setting.** All body text is ragged-right, so there are no loose justified lines to scan for.

## Pages 8 and 9, the map

- **One poster** across both pages at 1:8,500,000, with 28 numbered places, each with a line from its story and its page numbers. The frontier is the one India claims; the Line of Control is dashed, the Line of Actual Control dotted, and the ground held by Pakistan or China is hatched and labelled. The Siachen Glacier is labelled "held by India, claimed by Pakistan".
- **Three lines in the north** (page 9) keeps only what was read at source: the Karachi agreement of 27 July 1949 (Lakhanpal 1965, pp. 177–179), "thence north to the glaciers", and the government's words to the Lok Sabha of 26 April 2000, "differences in perception". Not printed, because not read at source: "since 1984", the name NJ9842, the Shaksgam date and the McMahon Line's date.
- **Sunrise on Independence Day** is our calculation (NOAA algorithm, level horizon), for 2027, rounded to the nearest minute (2030 and 2035 differ by less than a quarter of a minute): eastern tip 4.30 a.m. and 5.40 p.m., western tip 6.33 and 7.31, New Delhi 5.50 and 7.01. The third review recomputed them.
- **The rains:** "about three-quarters", from MoSPI's "more than 75 %", as V4 read it at source.

## Type

The first export used a fallback font (Liberation Serif) for five characters the paper's type does not have, on pages 4, 6 and 14: ḥ, ṣ, ṭ, superscript ⁴ and ⅓. Each was replaced:
- Āryabhaṭa, ṣifr, Muḥammad became Āryabhata, sifr (Skeat's own spelling), Muhammad;
- "⅓ s. salt" became "1/3 s. salt";
In the drawings, ⁴ is now a raised 4, ⅓ is 1/3, and ṣifr is sifr. A combining dot below was tried first: the font has it, but the stylesheet's character ranges do not send it to Newsreader, so it fell back too.

## Proofs looked at

- **Every page as it was built:** proofs at 110 DPI, with close-ups of every box, caption and drawing.
- **The whole issue after the last change:** a contact sheet of the print PDF's own 16 pages.
- **After the second review:** every page again at 150 DPI, in halves, with the map and each drawing enlarged.
- **After the fourth review:** pages 9, 13, 14 and 16 enlarged again.
- **After the third review:** every changed page at 150 DPI, with each new drawing enlarged. That look caught two faults the rework had made, a label over a title on page 2 and one over another on page 16's map. Both were fixed.

## Print PDF

`node scripts/export-pdf.mjs issues/008-india/issue-008-india-society.json` was run after the last change. The file was checked with Poppler:

- **Pages:** 16, every page box exactly 332 × 475 mm (941.10 × 1346.46 pt).
- **Metadata:** Title "THE WORLD POST — Issue 008 INDIA"; Producer "The World Post Designer".
- **Fonts:** 8 subsets, all embedded: Fraunces Black and Black Italic; Newsreader Regular (two subsets, Latin and Latin Extended) and Italic; Oswald Regular, Medium and Bold. There is no fallback font.
- **Images:** one raster per frame, none under 263 DPI. The lowest are old scans used at their full size, noted in `images/CREDITS.md`.

The PDF is not committed, because it regenerates from the issue file.

## The designer

- **Library entry.** Issue 008 was added to the designer's library (`js/core.js`, `WP.LIBRARY`), with a Society file only. Its edition key, `india`, was already in `WP.EDITIONS`, with the stat "29,002 feet", the mean of the six stations in Burrard and Hayden (1907), Table IX (ledger C; V2).
- **Script check:** `node --check` passes on every script in `js/` and every page script of the issue.
- **Load test.** A fresh browser was served the designer and opened issues from the Written issues dialog:
  - **Issue 008:** 16 pages and 72 pictures, none broken (30 December 2026, after the fourth review's fixes). The back page carries Kenya.
  - **Issue 007:** 16 pages and 55 pictures, none broken. Its back page promises India: the clock strikes twelve (page 1), a letter from a clerk (page 4), Peak XV (page 10) and zeros in stone (page 6). All four are in this issue.
  - **Issue 001:** 16 pages and 23 pictures, none broken.
  - No console errors and no failed requests.

## Before press (August 2027)

Re-check these at source, and change page 14 if they have moved:
1. **Milad-un-Nabi.** Page 14 puts it on Sunday 15 August with Independence Day, from the central government's holiday list of 16 July 2026. Its date "depends on the sighting of the Moon", as the page says; if the government moves it, change the sentence about three holidays on one Sunday.
2. **Delhi's minimum wage.** Page 14 gives the order in force from 1 April 2025. Delhi revises the rates from time to time; if a later order is on the labour department's website, give it with its date.
3. **Issue 009's promises.** Page 16 promises snow on the equator, the pilot from Malindi, the siege of Fort Jesus, the Tsavo bowl, the map, and prices in Kenyan shillings.
