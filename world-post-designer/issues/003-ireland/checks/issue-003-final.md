# Issue 003 · Ireland: final checks

Date: 15 December 2026. Build: `node issues/003-ireland/build.mjs`, all four designs. Issue dated March 2027, written under the evergreen rule: nothing in it depends on being recent, present-tense lines are in a timeless present, figures that age carry their year, and the only dated copy is the two panels on page 14 ("The month ahead" and "What things cost").

## Build

| Design | Overflows | Preflight errors | Warnings |
|---|---|---|---|
| Society | 0 | 0 | 0 |
| Expedition | 0 | 0 | 0 |
| Field Notes | 0 | 0 | 0 |
| Headline | 0 | 0 | 0 |

Result line: `CLEAN`, with no console errors. Body text across the sixteen pages comes to about 18,000 words, by `merge.mjs`'s count.

**Sixteen picture frames are still placeholders.** Each frame shows the designer's grey "PICTURE CHOSEN, NOT YET DOWNLOADED" panel, giving the planned file name and the pixel size it needs. The files are listed under Pictures below. The issue must not go to press until every frame is filled.

## Proofs looked at

All four designs were proofed after the last round of corrections.

- **Society:** pages 1–16. Pages 1–7 and 10–11 were looked at after the fact-check and readability edits; pages 8, 9 and 12–16 were looked at again from the final build.
- **Expedition, Field Notes and Headline:** front pages.
- **Close-ups:** the page 2 stat, the page 3 headlines, and both halves of the wall map at full size in each layout. The map was checked for the Choctaw route label beside New York, the "UNITED STATES" label, and the Blasket panel's labels and divider.

Fixed on the way:

- The Headline design's front headline overflowed and was shortened to "In 1907 the Crown Jewels of Ireland went missing from Dublin Castle. They have never been found."
- On the map, the Choctaw label, the "UNITED STATES" label, the islands-panel subtitle, the "Dún Chaoin · Dunquin" and "Slea Head" labels, and the redundant "THE MAINLAND" label were moved, re-anchored, shortened or removed, so that none is clipped or overlaps.

The quiz answers on page 15 were checked against the corrected pages after the edits, including answer 9 (Michael Cleary's house at Carrowdoty, page 6) and answer 12 (twenty-one people, four of them women, page 11).

## Print PDF

`node scripts/export-pdf.mjs issues/003-ireland/issue-003-ireland-society.json` was run, and the file was checked with Poppler and pypdf:

- 16 pages, every page box exactly 332.0 × 475.0 mm.
- Producer "The World Post Designer".
- All 8 fonts embedded, none missing.
- 12 raster images, none narrower than 600 px. These are the drawings, the maps, the gentian and the Queenstown photochrom; the placeholder frames are drawn, not raster.

The PDF is not committed: it regenerates from the issue file. It must be exported again once the pictures are in.

## Readability edit

After the fact-check, a readability pass went over every page:

- Long sentences were split, and paragraphs over about 120 words were broken.
- No fact, figure, name, date or quotation was changed, and no paragraph was made longer.

The sentences still over 45 words are quotations, lists, or openings written to run long on purpose. The build was CLEAN in all four designs after the pass.

## Before press

`before-press.md` in this folder lists every dated or priced fact on pages 14 and 16 and how to re-check each one in the week before the pages lock.

Two items were confirmed on 15 December 2026:

- **Good Friday.** The Intoxicating Liquor (Amendment) Act 2018 is Number 1 of 2018, dated 31 January 2018 on the Irish Statute Book. Pubs opened on Good Friday, 30 March 2018. Page 14's "only since 2018" stands.
- **Minimum wage.** The National Minimum Wage Order 2026 (S.I. No. 533 of 2026, made 15 October 2026) sets €14.94 an hour from 1 January 2027. Page 14 now prints that rate. The "measured in work" line is recomputed from it: a pint 25 minutes, two litres of milk nine and a half, a bus fare eight, and the median home about 26,800 hours, more than thirteen years of 39-hour weeks. Rebuilt CLEAN in all four designs, and the panel was looked at in the proof.

## Fact-check

Three reports are in this folder:

- `factcheck-A.md`, pages 1–5
- `factcheck-B.md`, pages 6–11
- `factcheck-C.md`, pages 12–16

Every must-fix item has been applied to the page files, after each finding was checked again against the research notes and the saved sources (Hansard, the Dictionary of Irish Biography, CELT, O'Rourke). These choices are worth recording:

- **Pages 1, 2 and 14, the Crown Jewels.** A £1,000 reward appeared in the first draft. No saved source supports it, so it was removed. In its place, page 2's stat and page 14 give the valuation the Dublin police notice of July 1907 put on the star and the badge: "£30,000". The box is said to have come back empty in 1928, as the DIB has it, and Mahony's death in County Waterford in 1914 is stated without further detail.
- **Page 4, Captain Wynne's letter.** The heading names the recipient, Lieutenant-Colonel Harry Jones, Chairman of the Board of Works, and the place, Clare, as O'Rourke prints it. The letter runs to 127 words (counted). The closing paragraph says plainly that the record does not show whether he got his answer, and that his forename is uncertain.
- **Pages 4 and 8, the Choctaw gift.** The map arrow now runs from Skullyville to New York, where the $170 was received, not to Ireland. The label reads "$170 from the Choctaw Nation to New York, 1847".
- **Pages 6 and 15, Kilrush.** "About twenty families", not a firmer number. The bailiffs' furniture quotation is given exactly as it appears in Hansard (26 and 30 July 1888). Kerr's telegram is attributed to the Commons and The Star (HC Deb 2 August 1888). Balfour's "more utterly deceptive" is dated March 1888. The lead caption says "probably" the house of Thomas Bermingham.
- **Page 7, Newgrange.** Lhwyd's reading (older than any Danish invasion) and Molyneux's later Danish attribution are now set out in order. O'Kelly's 1969 timings are given to the minute (8.58, 9.09, 9.15). The lottery is drawn by local schoolchildren each autumn.
- **Pages 9 and 11, Skellig Michael.** The Viking raid is dated AD 823: the Annals of Ulster year 824 converts to 823. The lighthouses are given as finished in 1827 at a cost of £41,651, first shown in December 1826.
- **Page 5, the giant deer.** The DNA work is dated "since 2005". The largest antlers are claimed only among deer known. Barnosky's conclusion is attributed to him. The Molyneux quotation is restored in full.
- **Page 3.** The wolf is "Ireland's last recorded wolf … or so Carlow says", after Hickey and Fairley. The Leviathan was the largest telescope in the world until 1917, not "ever built".
- **Pages 12–16.** The Ardagh Chalice superlatives are attributed or softened ("one of the finest"). The bronze cup and the brooches are described as lying inside the chalice. The £50 sale price is given as "a sum usually given as £50", and the Academy's price as "usually given as £500".

These items are left hedged in the copy because they could not be read in full: the Dáil wording of 18 February 1953 (only a snippet was seen), the pull-quote from O'Kelly, p. 124, the count of 97 kerbstones, the paraphrase of Lhwyd (from memory of the letter), and Boycott's leaving Ireland on 1 December.

## Pictures

Sources and licences are in `images/CREDITS.md`.

**In hand (16 files):**

- Thirteen files drawn for the issue: the giant deer, the Newgrange section, the wall map (four files: two halves in each of its two layouts), the hurling pitch, the rainfall chart, the soda loaf, road bowling and the ogham chart.
- The CC0 iNaturalist gentian.
- The Library of Congress photochrom of Queenstown.
- NASA's photograph of Popocatépetl from the International Space Station, 7 February 2009 (ISS018-E-028898, public domain), for page 16. It was found in NASA's image library on 16 December 2026 in place of a Commons photograph, and cropped to the frame.

**Still to come (16 frames).** Wikimedia Commons rate-limits this session, so the publisher is to download these from Commons. They are listed in `images/CREDITS.md` under PENDING, one row per frame:

- p01-castle, p02-jewels, p02-vicars
- p04-skibbereen, p04-kindred
- p05-skeleton, p06-ram
- p07-entrance, p07-solstice
- p10-crean
- p11-tomas, p11-skellig, p11-village
- p12-chalice, p12-semple
- p13-wrecks

When they arrive:

- Re-read each licence on its file page.
- Copy the author's name into the credit line.
- Prep each file to its frame.
- Rebuild, look at the pages with pictures in all four designs, and export the PDF again.

## Published

The designer artifact is republished with Issue 003 in the issue library: the four issue files, the maps, the drawings and the credits. The pictures are added when they arrive.

Checked in a local copy of the designer: Issue 003 appears under Written issues, opens in Society, Expedition and Headline without console errors, and Issue 002 still opens as before.

The notice shown when a written issue opens used to say that every picture frame carried a picture. It now counts the empty frames instead; for Issue 003 it now reads "16 of its 28 picture frames are still waiting for their pictures". The Issue 003 library note says the same.
