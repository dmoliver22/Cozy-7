# Issue 007 · Peru: final checks

- **Date:** 29 December 2026.
- **Build:** `node issues/007-peru/merge.mjs && node issues/007-peru/build.mjs`, in the Society design.
- **Dating:** the issue is dated July 2027 and written under the evergreen rule. Nothing in it depends on being recent. The only dated copy is in the two panels on page 14, "The month ahead" and "What things cost", and they say so.

## Evergreen wording

The built pages were searched for these words: this/last/next year, this/last/next month, this week, recent, currently, nowadays, today, tonight, at present, so far, still, now, latest, new, soon and ago. Every hit is one of these:
- words inside a quotation (Carrión's "From today", Fuentes's "They soon return");
- history in the past tense;
- a fact with its own date (the frog die-off of 17 October 2015, page 12);
- a timeless present ("Peruvians still say it", "Peru still keeps both days as its national holiday");
- "Today" in the sense of the modern day, with the fact it introduces true whenever the paper is read ("Today Huayna Picchu is the name of the sharp peak"; the Q'eswachaka bridge "still happens every year");
- page 14's two dated panels and its recipe "in today's measures";
- the colophon line "Issue 007 was researched and written in December 2026".

The front page's stat ("3,000+ varieties of potato … by the agriculture ministry's count in 2023") carries its own date.

## Build

| Design | Overflows | Preflight errors | Warnings |
|---|---|---|---|
| Society | 0 | 0 | 0 |

- **Every picture frame is filled:** 55 frames, 55 pictures, none broken.
- **No template text is left.** The designer's default strings were searched for in the issue file. The only matches are labels the issue uses on purpose: "PLACES IN THIS ISSUE" (page 8) and "SUBSCRIBE, AND COLLECT EVERY EDITION" (page 16).
- **Loose lines.** Every justified column was scanned at proof size. Lines with gaps of 18 px or more were reworded, never inside a quotation. The last round fixed two on page 8:
  - "the department around Pucallpa" became "the department of Ucayali, around Pucallpa";
  - "he thought" became "thought Acosta".
  Pages 15 and 16 have none.

## Changes made in the final round

- **The front page at the fold.** The headline and deck sat under the photograph, below the fold. On a folded paper the reader would have seen only the masthead and the picture. They now sit above the photograph, as on the fronts of Issues 004–006.
- **The colophon's claim about photographs.** It said every photograph was "either old or taken by the United States government". The Cleveland Museum of Art's photograph of the khipu (page 4) is neither: it is a modern museum photograph released as CC0. The sentence now names that third kind: "or, like the khipu on page 4, given to everyone by the museum that took it". Every other photograph was checked:
  - old: Bingham 1912, Eaton 1916, Peck 1908, Negretti 1860s–70s, Underwood 1910;
  - US government: NASA and USGS.
- **Page 8's places list against the map.** Each place was checked against the pages that tell its story. Cusco's line now reads "2–6, 12, 13", as the map does; page 12 tells of Maria Reiche teaching in Cusco. Passing mentions (the weather in Cusco on page 14, the puzzles on page 15) are not listed.
- **The cinchona engraving (page 3)** was a 900-pixel preview printing at 233 DPI. It was replaced by the Wellcome Collection's 1,800-pixel file of the same engraving, with the same crop, and now prints at about 309 DPI.

## Proofs looked at

- **Every page as it was built:** proofs at 110 DPI, with close-ups of every box, caption and drawing.
- **The whole issue after the last change:** a contact sheet of the print PDF's own 16 pages.
- **The map (page 9):** checked at full size after its last change.
  - The Cusco inset and the north were looked at close up.
  - The Q'eswachaka marker was moved off the inset's bottom edge.
  - Pacasmayo (12) and Tungasuca (14) were added.
  - Every number on the map matches page 8's list.

## Print PDF

`node scripts/export-pdf.mjs issues/007-peru/issue-007-peru-society.json` was run after the last change. The file was checked with Poppler:

- **Pages:** 16, every page box exactly 332 × 475 mm (941.10 × 1346.46 pt).
- **Metadata:** Title "THE WORLD POST — Issue 007 PERU"; Producer "The World Post Designer".
- **Fonts:** 8, all embedded and subset: Fraunces Black, Bold and Black Italic; Newsreader Regular and Italic; Oswald Regular, Medium and Bold. There is no fallback font, so every accented letter (ñ, á, the Quechua apostrophes) prints in the paper's own type.
- **Images:** 55 rasters, one per frame. Two embed a little under 300 DPI; both are listed in `images/CREDITS.md`:
  - page 2's Harper's bridge, at 277 (the microfilm at full size);
  - page 12's Landsat Nazca, at 261 (NASA's own 1,000 × 1,000 file).
  Every other picture is at 300 DPI or more.

The PDF is not committed, because it regenerates from the issue file.

## The designer

- **Library entry.** Issue 007 was added to the designer's library (`js/core.js`, `WP.LIBRARY`), with a Society file only. Its edition key, `peru`, was already in `WP.EDITIONS`, with the stat "3,000+ varieties of potato". That figure is MIDAGRI's "más de 3 mil variedades de papa en el país" (29 May 2023), read at source (research_notes/potato-food-table.md §2).
- **Script check:** `node --check` passes on every script in `js/` and every page script of the issue.
- **Load test.** A fresh browser was served the designer and opened issues from the Written issues dialog:
  - **Issue 007:** 16 pages and 55 pictures, none broken. The back page carries India.
  - **Issue 006:** 16 pages and 37 pictures, none broken. Its back page still promises Peru: who got there first (page 1), the knotted strings (page 4), the runners (page 5) and the potato (page 6).
  - **Issue 001:** 16 pages and 23 pictures, none broken.
  - No console errors and no failed requests.

## Before press (July 2027)

Re-check these at source, and change page 14 if they have moved:
1. **The minimum wage's second step.** Page 14 says a decree "due in the first half of 2027 is to take it to S/ 1,300". If the decree has been issued, give its date and the new figure.
2. **The Air Force Day bill.** Page 14 says a bill sent to Congress in December 2026 "would move the day off" from Friday 23 July to Monday 26 July. If it has passed or failed, say so.
3. **The Machu Picchu fares for 2027.** S/ 64 and S/ 112 for Peruvians and residents.
4. **The exchange rates and the inflation figure.** Both are labelled November and October 2026. Leave them as dated, or update them and change the dates.
