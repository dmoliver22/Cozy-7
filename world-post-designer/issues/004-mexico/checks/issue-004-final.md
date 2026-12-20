# Issue 004 · Mexico: final checks

Date: 20 December 2026. Build: `node issues/004-mexico/merge.mjs && node issues/004-mexico/build.mjs`, in the Society design (the one design since Issue 004). The issue is dated April 2027 and written under the evergreen rule:

- Nothing in it depends on being recent.
- Present-tense lines are in a timeless present ("the stone now called the Sun Stone").
- The only dated copy is the two panels on page 14, "The month ahead" and "What things cost". They carry their dates for that reason.

A search of the built issue for "2026", "2027", "this year", "recently", "currently", "today" and "now" found nothing else that ages. The one hit, the colophon line "Issue 004 was researched and written in December 2026", carries its own date.

## Build

| Design | Overflows | Preflight errors | Warnings |
|---|---|---|---|
| Society | 0 | 0 | 1 |

- **The warning:** p02-paricutin-watcher prints at about 208 DPI. It is the largest file NOAA holds, and that is enough for newsprint (see `../images/CREDITS.md`).
- **Every picture frame is filled:** 44 frames, 44 pictures.
- **No template text is left:** no default headline, caption, credit, kicker or byline appears anywhere in the issue file. The seven small codex sheets on page 6 had the template's caption and credit in their hidden caption fields; these now hold real text.
- **Loose lines:** justified columns were checked for loose lines as the pages were made, and lines with gaps of 18 px or more at proof size were reworded.

## Proofs looked at

- **Every page as it was built.** Proofs at 110 DPI, with close-ups of every box, caption and drawing.
- **The whole issue after the last change.** Two contact sheets of pages 1–8 and 9–16, from the final build.
- **The wall map.** Both halves were checked at full size:
  - no label is clipped at an edge or by a text box;
  - no place or label straddles the fold at about 101° W;
  - the Valley of Mexico inset and the North America inset were checked label by label.
- **The numbers box on page 9.** It was set at 9.6 pt and fitted to its text.

## Print PDF

`node scripts/export-pdf.mjs issues/004-mexico/issue-004-mexico-society.json` was run, and the file was checked with Poppler and pypdf:

- 16 pages, every page box exactly 332.0 × 475.0 mm.
- Title "THE WORLD POST — Issue 004 MEXICO"; Producer "The World Post Designer".
- 8 fonts, all embedded and subset: Fraunces Black, Bold and Black Italic, Newsreader Regular and Italic, and Oswald Regular, Medium and Bold. There is no fallback font.
- 44 raster images, one per frame. The six lowest print at 219 to 247 DPI, and none lower. The narrowest (98 px) is a codex sheet 8 mm wide on page 6, at 303 DPI.

The PDF is not committed: it regenerates from the issue file.

## The designer

- **Library entry.** Issue 004 was added to the designer's library (`js/core.js`, `WP.LIBRARY`), with a Society file only.
- **Script check.** `node --check` passes on every script in `js/`.
- **Load test.** A fresh browser was served the designer and opened from the Written issues dialog:
  - **Issue 004:** 16 pages and 44 pictures, none broken.
  - **Issue 003:** 16 pages and 28 pictures. Its back page now carries the Angel of Independence sentence in place of the cathedral and opera-house sentence, as Issue 004's correction promises.
  - No console errors and no failed requests.

## How the facts were checked

- **Sources in the page files.** Each page file in `pages/` opens with its sources, saying which were read directly and which only through search.
- **The plan's rule.** Anything tagged "via search", "Wikipedia-only" or CHECK in the research notes was handled in one of three ways:
  - re-read against a live source;
  - cut;
  - or printed hedged or attributed ("as usually given", "by one account").
- **Where sources disagree,** the copy prints no figure, or says the sources differ. Examples:
  - Pico de Orizaba's height: "by INEGI's figure. Other surveys differ";
  - the area of Mexico: not printed;
  - the year of the first friendly whale (1972 or 1973): "remembered in the lagoon rather than written down";
  - the date gray whales were protected: not printed.
- **Charles Scammon's 1874 book (page 11)** was read at source on 20 December 2026, in the archive.org text of the Smithsonian Libraries copy (*The Marine Mammals of the North-western Coast of North America … together with an Account of the American Whale-Fishery*). It confirmed:
  - the brig *Boston*, with a small schooner, entering a lagoon "heretofore unknown to whalers" in the winter of 1857;
  - the name Scammon's Lagoon, which the book itself uses;
  - six more ships finding their way in the next winter;
  - the boats smashed and men hurt;
  - the name "devil-fish";
  - the whale louse *Cyamus scammoni*, named by Dall;
  - his warning that the gray whale might soon be extinct.

  Two things page 11 had printed from secondary sources are not in the book, and were cut: the twenty whales of the first season, and the whalers reaching Laguna San Ignacio in 1859–60 and sweeping it "clean". The timeline's 1859–60 item was replaced with the book's 1858 season. Page 11 now quotes Scammon's own words. They are public domain: it was published in 1874, and Scammon died in 1911.

## Before press

Two panels on page 14 are dated by design. They are the only copy to look at again in the last week before the pages lock.

### Page 14 · The month ahead · Mexico in April 2027

| Printed | Check against | If it has changed |
|---|---|---|
| Easter Sunday 28 March 2027, so April begins in Easter week | computed (Western Easter) | None |
| New moon 6 April, full moon 20 April | computed (Meeus); any almanac | None expected |
| Mexico City sunrise 6.30 and sunset 6.51 on 1 April; 6.09 and 6.59 on 30 April | computed (NOAA method) for Mexico City, which has kept standard time all year since 2022 | If Mexico brings back summer time before April 2027, add an hour to every time |
| Zapata shot dead at Chinameca on 10 April 1919 | fixed history (CNDH, INEHRM) | None |
| The monarchs gone from Michoacán by April, laying in the southern United States | fixed pattern (page 10) | None |
| Jacarandas from late winter, many streets still purple in early April | press, so worded loosely | None |
| The noon sun overhead at Tapachula around 30 April, Mexico City around 17 May | computed | None |
| Día del Niño, Friday 30 April, made official in 1924 | weekday computed; 1924 from the CNDH | None |

### Page 14 · What things cost

Every figure carries its date in print, and the panel opens by saying the figures will have moved. Replace a figure only if a later publication of the same series is out before the pages lock, and keep a date beside whatever is printed.

| Printed | Check against |
|---|---|
| Minimum wage from 1 January 2027: 348.12 pesos a day, 10.5 per cent more than in 2026; 462.91 pesos in the northern border free zone (CONASAMI, December 2026) | The resolution in the Diario Oficial de la Federación, usually published in late December. Reported by several outlets on 7 December 2026, not yet read in the DOF |
| Metro 5 pesos; Metrobús 6 pesos; "the city's budget for 2027 proposed keeping both" | Mexico City's 2027 budget as passed, and the Metro's fare page |
| Tortillas 24.27 pesos a kilo, national average, April 2026 (Profeco); about 14 pesos in a supermarket | A later Profeco survey, if published. Keep its month in print |
| One dollar 20.09 pesos: the Bank of Mexico FIX for 18 December 2026; a day's minimum wage about 17 dollars | Leave as printed. The panel dates it |
| "Measured in work at the minimum wage, 43.52 pesos an hour for an eight-hour day": Metro 7 minutes, tortillas 33 minutes, a dollar 28 minutes | Computed from the printed figures (348.12 ÷ 8 = 43.515). **Recompute if the wage, the fare, the tortilla price or the dollar rate is changed** |
| Tlaxcala, 1545: a good turkey hen 100 cacao beans, a tomato one | Fixed history; keep in step with the drawing and story above it |

### Page 16 · Back page

| Printed | Note |
|---|---|
| Correction to Issue 003, page 16 (the cathedral and the opera house) | Done in Issue 003 itself: its back page was rewritten and rebuilt, so "Later printings of Issue 003 carry the corrected sentence" is true. Add any further correction received before the pages lock |
| "Issue 005 goes north on 1 May" | True if Issue 005 ships as planned; otherwise change the date in the deck and in the kicker "ISSUE 005 · 1 MAY 2027" |
| "Issue 004 was researched and written in December 2026" | A fact with its own date. If work runs into January 2027, add "and January 2027" |
