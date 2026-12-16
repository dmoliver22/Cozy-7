# Issue 003 · Ireland: final checks

Date: 15 December 2026; pictures placed 16 December 2026. Build: `node issues/003-ireland/build.mjs`, all four designs. Issue dated March 2027, written under the evergreen rule: nothing in it depends on being recent, present-tense lines are in a timeless present, figures that age carry their year, and the only dated copy is the two panels on page 14 ("The month ahead" and "What things cost").

## Build

| Design | Overflows | Preflight errors | Warnings |
|---|---|---|---|
| Society | 0 | 0 | 4 |
| Expedition | 0 | 0 | 3 |
| Field Notes | 0 | 0 | 3 |
| Headline | 0 | 0 | 3 |

The warnings are all picture resolution, between 158 and 172 DPI, which is enough for newsprint: p01-castle in the Society front only, p02-jewels, p04-kindred and p13-wrecks (see "Low-resolution pictures" in `images/CREDITS.md`).

Result line: `CLEAN`, with no console errors. Body text across the sixteen pages comes to about 18,000 words, by `merge.mjs`'s count.

**Every picture frame is filled:** 28 frames, 28 pictures.

## Proofs looked at

All four designs were proofed after the last round of corrections.

- **Society:** pages 1–16. Pages 1–7 and 10–11 were looked at after the fact-check and readability edits; pages 8, 9 and 12–16 were looked at again from the final build.
- **Expedition, Field Notes and Headline:** front pages.
- **After the pictures went in (16 December):** all four designs were rendered in full, and the pages with photographs were looked at: Society and Headline pages 1, 2, 4–7, 10–13 and 16; Expedition 1, 2, 4–7 and 10–13; Field Notes 1, 2, 4–7, 11 and 12. Close-ups of the page 1 gate, the page 5 deer, the page 7 solstice and the Headline front. Pages 3, 8, 9, 14 and 15 did not change.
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
- 28 raster images, one per frame, none narrower than 1,189 px as embedded.
- 8 fonts, all embedded. A fallback font (Liberation Serif) appeared once, for the "⅝" in the police-notice quotation on page 2, which the paper's fonts lack; the fractions are now set as "4 5/8 by 4 1/4" and the fallback is gone.

Exported again on 16 December 2026 with every picture in place; checked as above. The other three designs were exported too: 16 pages each, every font embedded. The only fallback is in Expedition: DejaVu Sans for the ✦ ornament in that design's masthead (`css/paper.css`), present since Issue 001, embedded, so it prints.

The PDF is not committed: it regenerates from the issue file.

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

**All 28 frames are filled:**

- Thirteen files drawn for the issue: the giant deer, the Newgrange section, the wall map (four files: two halves in each of its two layouts), the hurling pitch, the rainfall chart, the soda loaf, road bowling and the ogham chart.
- The CC0 iNaturalist gentian, the Library of Congress photochrom of Queenstown, and NASA's photograph of Popocatépetl from the International Space Station (ISS018-E-028898, public domain).
- Fifteen pictures from Wikimedia Commons, downloaded by the publisher on 16 December from the links given in chat (a sixteenth, the Commons copy of Vicars, was superseded): the castle guard, the jewels, Skibbereen, Kindred Spirits, the deer skeleton, the battering ram, the Newgrange entrance stone and the solstice beam, Crean, Tomás Ó Criomhthain, the Skellig priest, the Blasket in 1960, the Ardagh Chalice, Semple Stadium and the 1839 wrecks.
- Sir Arthur Vicars, page 2: the Library of Congress glass negative (Bain News Service, LC-DIG-ggbain-00685), the same photograph as the Commons file but scanned at 4,222 × 5,772 instead of 670 × 907.

Each was cropped and sized to its frame with `scripts/prep-picture.py` (the manifest and the crops are recorded in `images/CREDITS.md`).

**What changed when the pictures arrived.** Three files did not show what their names or our captions said, so the captions now describe the photographs:

- **Page 1.** The castle photograph shows the guard at the Gate of Justice, with the statue of Justice (sword and scales) on top, not the Bedford Tower and its clock. Caption rewritten, and the frame set to keep the statue in view. Credit: the Lawrence studio, plate 6809, from the inscription on the plate.
- **Page 11.** The Blasket photograph shows two walkers on the hill looking out to sea, not the village. Caption rewritten. The Skellig caption now mentions what the photograph shows on looking closer: the priest has a camera on his knee.
- **Page 12.** The file is called "Semple Stadium hurling", but the match is Gaelic football (round ball, no hurleys, no helmets). The caption now says so, and says that hurling is played on the same pitch to the same posts. A hurling photograph would suit the page better; `images/CREDITS.md` names the first choice.

Layout changes:

- **Page 2.** Vicars, sharp enough at last, takes the large frame under the headline. The police notice, a 630-pixel file, moves to the right-hand column, in a frame cut to its own shape. Under it, a new box, "What the notice said", quotes the notice word for word, from "STOLEN from a Safe in the Office of Arms" to "Value about £14,000", read off the notice itself.
- **Page 4.** The Skibbereen engraving is twice as wide as it is tall, so its frame was shortened to show all of it, and Elihu Burritt's quotation now runs across the page beneath it. Kindred Spirits (640 pixels) has a frame cut to its own shape. The letter box moved up, and the letter is set larger (10.5 point) to fill it.
- **Page 7.** The solstice photograph is a phone picture taken in the dark (69 per cent of it near-black). Its shadows were opened up and its grain softened for newsprint, and it prints in colour in every design, since Society's engraving treatment turned it to solid black.

**Credit lines.** The CC 2.0 and 3.0 licences ask for the title of the work where one is supplied, so the four credits under those licences now carry it (Kindred Spirits, the entrance stone, the Blasket, the chalice). The CC 4.0 licences ask us to say when we changed a picture: the deer skeleton's credit says "cropped" and the solstice's "lightened for print". Wikimedia Commons refused automated requests again on 16 December (HTTP 429), so the licences are as the research notes recorded them from each file page, except the castle guard's, whose page was never read: its public-domain status rests on its date and the Lawrence studio's authorship; the three marked "to confirm" in the old ledger (Ceoil, Dentp, Sheila1988) had been read and recorded there.

## Published

The designer artifact is republished with Issue 003 in the issue library: the four issue files, the maps, the drawings, every photograph and the credits.

Checked in a local copy of the designer: Issue 003 and Issue 002 open from the library without console errors, and the notice for each now reads "Every picture frame carries a sourced picture or a drawing made for the issue." The Issue 003 library note says every frame is filled and names the collections.

On 16 December the designer itself would not load: the Issue 003 library note in `js/core.js` contained a straight apostrophe ("NASA's") inside a single-quoted string. It was fixed (a typographic apostrophe), republished at once, and every script is now syntax-checked with `node --check` before publishing.
