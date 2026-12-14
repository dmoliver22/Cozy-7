# Issue 002 · Egypt — final checks

Date: 14 December 2026. Build: `node issues/002-egypt/build.mjs` at FILLS=85, all four designs.

## Build

| Design | Overflows | Preflight errors | Warnings |
|---|---|---|---|
| Society | 0 | 0 | 0 |
| Expedition | 0 | 0 | 0 |
| Field Notes | 0 | 0 | 0 |
| Headline | 0 | 0 | 0 |

Result line: `CLEAN`. Every picture frame carries a picture at 300 DPI or better at its frame size (the Roberts lithograph on page 13 is the one exception, at about 240 DPI from the Library of Congress master, which is the best copy available).

## Proofs looked at

Society design, every page 1–16, after the last build; the front page in all four designs. Fixed on the way: the front-page picture moved down 6 mm to clear the headline descenders; the page 13 deck and opening shortened to fit the new two-picture layout; the page 10 headline shortened to two lines in every design; the datelines on pages 4 and 7 shortened to fit their box; the page 16 strip caption shortened so it no longer runs into the "In Issue 003" header; the hieroglyph alphabet panel on page 15 set to fit inside its frame instead of being cropped.

## Fact-check

Three reports in this folder (`factcheck-A.md`, pages 1–5; `factcheck-B.md`, pages 6, 7, 10, 11 and 16; `factcheck-C.md`, pages 8, 9 and 12–15). Every item marked must-fix has been applied to the page files, with these choices worth recording:

- Page 13 headline keeps "Twelve, and it starved": the body now gives al-Baghdadi's reading of twelve cubits and twenty-one fingers for the failed flood of 1200, which is the source for it.
- Page 13: the first nilometer on Roda dates from 715 and the present column from 861; the deck now says "twelve centuries" for the keeper's readings and gives AD 622 only as the start of the written record. The street criers are attributed to Edward Lane's account of the 1830s. "Wafaa El-Nil" is called a festival, not a fortnight's holiday. The record is described as continuous to 1470 and gappy after.
- Page 15 quiz answer 5 now reads "Four; another eight were flogged and twelve imprisoned", matching page 6.
- Page 9: Hassanein's 3,500 kilometres are given Sollum to El Obeid; the Nile's length in Egypt as "some 1,550 kilometres"; the Great Pyramid as having lost "about eight metres"; the Geniza letters as "mostly between the eleventh and thirteenth centuries"; Mount Catherine's height marked "by the usual figure".
- Page 8: the Khalil Museum is placed in Dokki, as on page 1; the map note describes the fold where it actually falls, west of Cairo.
- Page 14: the Shali and tram briefs attribute their criticisms to "some Siwans" and "one report" rather than to a named quotation; the Merer headline says "the oldest written papyri".
- Page 15: the senet copy no longer claims it is the oldest board game whose rules can be seen, and the Nefertari caption gives the museum's acquisition date instead of a decade for the copy.
- January 2027 items (Ramadan dates, the book fair, the Beheira cash pilot, museum prices, the Tarkhan dress display) are worded as reports and expectations, not as facts witnessed.

## Pictures

Sources and licences for all 24 files are in `images/CREDITS.md`. Wikimedia Commons could not be used for this issue (the client was rate-limited throughout), so every photograph comes from the Library of Congress, the Metropolitan Museum of Art or NASA, and six pictures are drawings made for the issue. Three subjects could not be pictured and the copy says so: the Sinai baton blue butterfly, Dinshaway village in 1906 and the Tarkhan dress itself (its tomb-mate linen is shown instead).

## Published

Designer artifact republished with Issue 002 in the issue library (`js/core.js`), the four issue files, the pictures and credits, and the Issue 001 files with the rewritten back-page teaser. Checked in the viewer: the page loads without errors and both issues appear under Written issues.
