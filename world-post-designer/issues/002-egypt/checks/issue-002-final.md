# Issue 002 · Egypt — final checks

Date: 14 December 2026. Build: `node issues/002-egypt/build.mjs` at FILLS=85, all four designs.

## Build

| Design | Overflows | Preflight errors | Warnings |
|---|---|---|---|
| Society | 0 | 0 | 0 |
| Expedition | 0 | 0 | 0 |
| Field Notes | 0 | 0 | 0 |
| Headline | 0 | 0 | 0 |

Result line: `CLEAN`. Every picture frame carries a picture at 300 DPI or better at its frame size (the Tarkhan dress on page 12 is the one exception, at about 250 DPI from the only free photograph, which is 680 px wide).

## Proofs looked at

Every page 1–16 in all four designs (Society first, then Expedition, Field Notes and Headline page by page). Two faults showed only outside Society and are fixed: the back-page strip picture is now 114 mm tall so its caption clears the Issue 003 header in every design, and on the Headline wall map the template's "Places in this issue" box, which sat across Hassanein's route between Kufra and Arkenu, is moved to the empty desert east of the Gilf Kebir, while the template's key box and Nile statistic on the right half are removed, because the drawing carries its own key and footer there. Earlier in the same round, looking at Society: Fixed on the way: the front-page picture moved down 6 mm to clear the headline descenders; the page 13 deck and opening shortened to fit the new two-picture layout; the page 10 headline shortened to two lines in every design; the datelines on pages 4 and 7 shortened to fit their box; the page 16 strip caption shortened so it no longer runs into the "In Issue 003" header; the hieroglyph alphabet panel on page 15 set to fit inside its frame instead of being cropped.

## Print PDF

`node scripts/export-pdf.mjs issues/002-egypt/issue-002-egypt-society.json` was run and the file checked with Poppler and pypdf: 16 pages, every page box exactly 332.0 × 475.0 mm, producer "The World Post Designer", every font embedded (none missing), 22 raster images and none narrower than 600 px. The PDF itself is not committed (it is 37 MB and regenerates from the issue file in about a minute).

## Readability edit

After the fact-check, a readability pass went over every page: long sentences split, paragraphs over about 120 words broken, no fact, figure, name, date or quotation changed, and no paragraph made longer. The build was CLEAN in all four designs after it, and the pages whose text moved were looked at again.

## Before press

`before-press.md` in this folder lists every dated or priced fact on pages 12, 14 and 16 (Ramadan, the book fair, the Coptic dates, prices, the minimum wage, the obituary dates) and how to re-check each one in the week before the issue is printed.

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

Sources and licences for all 26 files are in `images/CREDITS.md`. Wikimedia Commons could not be read by this session (rate-limited throughout), so the three Commons files were downloaded by the publisher and handed over on 14 December: the 1906 court photograph for the Dinshaway page, Nic McPhee's photograph of the Tarkhan dress (CC BY-SA 2.0) and the Cleveland Museum of Art's CC0 copy of the Roberts plate, which replaces the softer Library of Congress scan. The rest come from the Library of Congress, the Metropolitan Museum of Art and NASA, and six pictures are drawings made for the issue. One subject could not be pictured and the copy says so: the Sinai baton blue butterfly.

## Published

Designer artifact republished with Issue 002 in the issue library (`js/core.js`), the four issue files, the pictures and credits, and the Issue 001 files with the rewritten back-page teaser. Checked in the viewer: the page loads without errors and both issues appear under Written issues.

## The butterfly plate (14 December, later)

Page 5 had been the one page with an unpictured subject. It now carries a field-guide plate of the Sinai baton blue drawn for the issue (`drawings/butterfly.py`, in the ink-and-red palette of the other drawings), in place of the 7 km² stat and the "Two scales" box in the lower-left column. The plate was drawn after reading M. James's 2006 paper in full, which also corrected the copy: the paper does not argue that the species is the smallest butterfly in the world; it ranks it joint sixth smallest by median forewing length (9.5 mm) and notes that its smallest individual (6.25 mm) is smaller than any species' median. Paragraph four of the story now says that, and the closing paragraph points to the plate instead of apologising for its absence. Checked after the change: the merge and the build (CLEAN in all four designs), the page 5 proofs in Society, Expedition, Field Notes and Headline, and the plate's own type at 300 DPI (the smallest is 1.6 mm, about 4.5 pt, in the key's red labels).
