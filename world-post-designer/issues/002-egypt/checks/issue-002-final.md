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

Sources and licences for all 25 files are in `images/CREDITS.md`. Wikimedia Commons could not be read by this session (rate-limited throughout), so the three Commons files were downloaded by the publisher and handed over on 14 December: the 1906 court photograph for the Dinshaway page, Nic McPhee's photograph of the Tarkhan dress (CC BY-SA 2.0) and the Cleveland Museum of Art's CC0 copy of the Roberts plate, which replaces the softer Library of Congress scan. The rest come from the Library of Congress, the Metropolitan Museum of Art and NASA, and six pictures are drawings made for the issue. Every subject on the pages is pictured (the butterfly story that could not be was replaced; see the page 5 notes below).

## Published

Designer artifact republished with Issue 002 in the issue library (`js/core.js`), the four issue files, the pictures and credits, and the Issue 001 files with the rewritten back-page teaser. Checked in the viewer: the page loads without errors and both issues appear under Written issues.

## Page 5, the butterfly (14 December, later)

A field-guide plate of the Sinai baton blue drawn for the page was tried in place of the 7 km² stat and the "Two scales" box, and withdrawn the same day at the publisher's request; the stat and the box are back, and the page is again the one with an unpictured subject (the only photographs found, four on iNaturalist, are CC BY-NC, outside the paper's picture rule). What stays from the attempt: M. James's 2006 paper was read in full, and the copy corrected by it. The paper does not argue that the species is the smallest butterfly in the world; it ranks it joint sixth smallest by median forewing length (9.5 mm) and notes that its smallest individual (6.25 mm) is smaller than any species' median. Paragraph four of the story now says that, the "Two scales" box says "a forewing under a centimetre" where it said "a wingspan", and the text was trimmed to length. Checked after the change: merge and build (all four designs), the page 5 proofs in each design.

## Page 5, the meteorite (14 December, later still)

The butterfly story was replaced the same day, at the publisher's decision, because the paper will be sold and the only photographs of the Sinai baton blue are CC BY-NC. The lower half of page 5 is now the Nakhla meteorite, the piece of Mars that fell on the western Delta on 28 June 1911, from the new ledger `research_notes/nature-nakhla-meteorite.md`; the claim-by-claim check of the printed copy is `checks/factcheck-nakhla.md`. The picture is NASA's Viking mosaic of Mars (PIA00407, public domain), printed in colour as the issue's other colour originals are; the 1913 Safsaf stereograph was removed. Changed with it: the contents line on page 1 ("a piece of Mars"), the map key on page 8 and marker 11 on the wall map (moved from Gebel Safsafa to the fall site at 31.15° N, 30.35° E, both map variants redrawn), the "How high" and "How old" paragraphs on page 9, and quiz question 8 on page 15. Checked: merge and build CLEAN in all four designs (the first dateline overflowed in Society and Expedition and was shortened to "EL NAKHLA EL BAHARIA · 28 JUNE 1911, MORNING"); the page 5 proofs in all four designs (the whole disc in the frame, the stat, the "Two ages" box, no overflow); the Society proofs of pages 1, 8, 9 and 15; the Delta on the redrawn map at full size (marker 11 and its number both on the page 8 side of the fold, clear of Alexandria and Kafr el-Sheikh). Before press: Prior 1912 and Hume 1911 should be read in the original, as the sources file says.

## Page 5, the stone (14 December, last)

At the publisher's request the stone itself joins the page: Daderot's CC0 photograph of a Nakhla stone at the Natural History Museum, London, which the publisher downloaded from Wikimedia Commons and handed over (2000 × 1934 px, the same proportions as the 2350 × 2272 original). It sits at the top of the lower story's left column, with Mars below it, shortened, and the stat beneath; the "Two ages" box went, its best line into the stone's caption. Done with a `_layout` block in `pages/p05.mjs` (remove the fourth body box; move the Mars image to y 333, h 88; move the stat to y 425; add the stone at y 250, h 79). Checked: merge and build CLEAN in all four designs; the page 5 proofs in each (both pictures whole in their frames, the stat clear of the foot); the print PDF with three pictures embedded on page 5. `images/CREDITS.md` and `checks/factcheck-nakhla.md` updated.

## Page 16, the address (15 December)

The paper has no address inside its front cover, so page 16's two references to one are changed. The subscription box now ends "…are on our website." The letters column now says "write to us at the address on our website", as Issue 003 does. The colophon says the issue was researched and written in December 2026; it had said "and January 2027", which was not the case.

The same subscription sentence is corrected in Issue 001. A bracketed note to the publisher, "[Publisher: add website and price here.]", was also removed from Issue 001's page 16, where it would have printed.

`merge.mjs` now reads the page files and the picture manifest (`images/images.json`, added) from this folder instead of a temporary working copy.

Checked: Issues 001 and 002 merged and built CLEAN in all four designs; page 16 proofs of both looked at.

## Page 12, the dress credit (16 December)

The CC BY 2.0, CC BY-SA 2.0 and CC BY-SA 3.0 licences ask for the title of the work, where one is supplied, alongside the author and the licence. On 16 December 2026 the title was added to the printed credit line of the one picture in this issue under them, taken from the file name with the suffix Commons adds (a Flickr number, "panoramio (2)") left off:

- Page 12: Nic McPhee, "2008-04-05 (London, Petrie and British Library) - 078", 2008, CC BY-SA 2.0. The credit now wraps to three lines in its 60 mm column and still fits.

Rebuilt CLEAN in all four designs; nothing else changed.
