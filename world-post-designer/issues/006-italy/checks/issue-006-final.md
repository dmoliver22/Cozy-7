# Issue 006 · Italy: final checks

Date: 29 December 2026. Build: `node issues/006-italy/merge.mjs && node issues/006-italy/build.mjs`, in the Society design. The issue is dated June 2027 and written under the evergreen rule:

- Nothing in it depends on being recent.
- Present-tense lines are in a timeless present ("The ruins now belong to cats").
- The only dated copy is the two panels on page 14, "The month ahead" and "What things cost". They carry their dates for that reason.

A search of the built issue for "2026", "2027", "this year", "last year", "recent", "currently", "current", "today", "now", "these days", "latest", "so far", "yet" and "ago" found two lines that would age:
- Page 9 said the average sea at Venice "now stands about 33 cm" above the 1897 zero. The figure is from the tide office's calendar for 2023, so it now reads "by 2023 the average sea was about 33 cm above it".
- Page 12's map caption said "Drawn on today's provinces". It now reads "Drawn on modern provinces".

Every other hit is one of these:
- words inside a quotation (Pliny, Galileo, the Etna merchants);
- history in the past tense ("Lincoln, not yet a month into a civil war");
- a fact with its own date ("On 25 June 2026 the team announced that it had read a roll", page 7);
- a source's date in a credit ("SCROLLPRIZE.ORG, 2024 AND 2026");
- the modern quantities in page 14's recipes ("Today: about 1 kg of ripe tomatoes");
- the colophon line "Issue 006 was researched and written in December 2026";
- page 14's two dated panels.

## Build

| Design | Overflows | Preflight errors | Warnings |
|---|---|---|---|
| Society | 0 | 0 | 0 |

- **Every picture frame is filled:** 37 frames, 37 pictures.
- **No template text is left.** Every default string in the designer's scripts was searched for in the issue file. The only matches are the section label page 3 uses on purpose ("STRANGE BUT TRUE") and the masthead patterns the designer fills in at print ("ISSUE NO. {issue} · {destination}" and the like).
- **Loose lines:** every justified column was scanned at proof size as the pages were made. Lines with gaps of 18 px or more were reworded, never inside a quotation. The final round found seven on page 2:
  - the four in the main story were reworded ("Pliny said", "the door of his room", "You could hear women shrieking…", "Luigi Settembrini, the writer");
  - the narrow two-column box on the date of the eruption could not be justified well at that width, so it is now set ragged-right, like the paper's other narrow boxes. "24 August", "17 October" and "XVI K NOV" are held together with non-breaking spaces.
- **A credit that was missing.** Page 14's facsimile of Artusi's dedication and his cat on the moon had no credit line. They now carry "FIRST EDITION, 1891 · PUBLIC DOMAIN" under the cat.

## Proofs looked at

- **Every page as it was built.** Proofs at 110 DPI, with close-ups of every box, caption and drawing.
- **The whole issue after the last change.** Two contact sheets, of pages 1–8 and 9–16, from the final build, and a third of the print PDF's own pages.
- **The wall map.** Both halves were checked at full size after its last change:
  - every page reference in the places list and on the map was rechecked against pages 10–16 as written;
  - no label straddles the fold. This final check found one that did: the last letter of "Lampedusa" lay across the cut. The name was moved to the west of its island, clear of both the coast and the fold. The map was redrawn, cut and rebuilt, and the strip either side of the fold was checked again from top to bottom.

## Print PDF

`node scripts/export-pdf.mjs issues/006-italy/issue-006-italy-society.json` was run after the last change, and the file was checked with Poppler:

- 16 pages, every page box exactly 332 × 475 mm (941.10 × 1346.46 pt).
- Title "THE WORLD POST — Issue 006 ITALY"; Producer "The World Post Designer".
- 8 fonts, all embedded and subset: Fraunces Black, Bold and Black Italic, Newsreader Regular and Italic, and Oswald Regular, Medium and Bold. There is no fallback font, so every accented letter prints in the paper's own type. The Greek of page 7 is in the drawing, not the text.
- 37 raster images, one per frame. Two embed a little under 300 DPI: page 4's Etna etching at 278 (the Wellcome file at full size) and page 11's Dunant portrait at 285. Both are line or halftone work that prints cleanly on newsprint. Every other picture is at 300 DPI or more.

The PDF is not committed: it regenerates from the issue file.

## The designer

- **Library entry.** Issue 006 was added to the designer's library (`js/core.js`, `WP.LIBRARY`), with a Society file only. Its edition key, `italy`, was already in `WP.EDITIONS`, with the front-page stat "8,300 km of coast" ("At least: round the boot and all its islands"), which ISPRA's figure of "more than 8,300 km" supports.
- **Script check.** `node --check` passes on every script in `js/`.
- **Load test.** A fresh browser was served the designer and opened from the Written issues dialog:
  - **Issue 006:** 16 pages and 37 pictures, none broken. The back page carries Peru and the Padua story.
  - **Issue 005:** 16 pages and 45 pictures, none broken; its back page still promises Italy.
  - No console errors and no failed requests.

## How the facts were checked

- **Sources in the page files.** Each page file in `pages/` opens with its sources, saying which were read directly and which only through search. The research and verification notes are in `research_notes/`.
- **The plan's rule.** Anything tagged "via search", "from memory" or CHECK in the research notes was handled in one of three ways:
  - re-read against a live source;
  - cut;
  - or printed hedged or attributed ("by tradition", "the park says", "the tide office notes").
- **Italian copyright and the Heritage Code.** No photograph of a work or site held by an Italian public body is printed, and no scan made by an Italian state library. The Pompeii casts, Galileo's finger, the tower of Pisa and the Iceman are drawn from published facts. The details are in `../images/CREDITS.md`.
- **In-copyright sources** (the Vesuvius Challenge's pages, the Getty's, the South Tyrol Museum of Archaeology's, Burland and colleagues' paper of 2003, the modern abstracts) are used for facts, with a few short quotations credited, or paraphrased. Translations from Italian, Latin and French are our own unless a translator is named. Italian official acts (the Gazzetta Ufficiale, the laws read on Normattiva) are public domain under L. 633/1941 art. 5.
- **Where sources disagree,** the copy says so or prints no figure. Examples:
  - the day of the eruption: page 2 gives the manuscripts' 24 August, the case for the autumn, and the park's charcoal test, and says the question is open;
  - Pozzuoli's ground rising in 1982–84: "thousands" of earthquakes, not the "16,000" or "10,000" of different sources, and no figure for how many people were moved, because there is no official one (page 9);
  - Montessori: the claim that she was Italy's first woman doctor is not printed, because it is not true and the sources for the correction were not read at source (page 13).
- **Cut, among others:** the population of Malpasso (an OCR figure not seen on the page), the date of Milton's visit to Galileo, the day the tower of Pisa closed, "the curse" of the Iceman, the title of the roll read in May 2025, the King's departure in June 1946, Latini's sauce of 1692 and Moriondo's espresso patent. Each page file lists what it left out and why.
- **Page 16, read at source in this round:**
  - Hiram Bingham, *Inca Land* (1922), ch. XVII, and *National Geographic*, April 1913, p. 433;
  - José de Acosta (1590; tr. Grimston 1604), Book VI, chs. 8 and 17; Cieza de León (1553); L. Leland Locke (1912);
  - Massimiliano Deza, *Vita di Helena Lucretia Cornara Piscopia* (Venice, 1686), for the degree of 25 June 1678, including the Latin of the diploma, printed with our translation.
- **Clarifications to Issue 005,** printed on page 16: Issue 005's back page said two things about Italy that this issue tells more fully (where the "Admiror, paries" couplet is written, and where Galileo's finger was kept before 1841). Neither was wrong, so Issue 005 itself is not changed.

## Before press

Two panels on page 14 are dated by design. They are the only copy to look at again in the last week before the pages lock.

### Page 14 · The month ahead · Italy in June 2027

| Printed | Check against | If it has changed |
|---|---|---|
| Times in Italian summer time, two hours ahead of Greenwich | The EU's clock-change rules | If Italy stops changing its clocks before June 2027, recompute every time |
| Wednesday 2 June, Festa della Repubblica; kept on the first Sunday in June from 1977; back on 2 June, a holiday again, from 2001 | Law 54 of 5 March 1977 and law 336 of 20 November 2000, read on Normattiva; the weekday computed | None |
| Moon new 9.40 pm Fri 4 June, first quarter Fri 11, full 2.44 am Sat 19, last quarter Sun 27 June | computed (PyEphem; `research_notes/almanac-june-2027.md`) | None |
| Solstice 4.10 pm Mon 21 June; Rome 15 h 17 min of daylight, 5.33 to 8.50; Milan 15 h 44; Palermo 14 h 52; Rome's earliest sunrise about 15 June, latest sunset about 27 June | computed | None |
| Thu 24 June, St John's day in Florence, and the calcio storico final "by tradition" | press reports found through search; printed as tradition | If the 2027 programme moves the final, say so or drop the clause |
| Tue 29 June, Saints Peter and Paul, Rome's patron saints | the calendar | None |
| Artusi's June menus and his proverb | the 1911 edition (fixed) | None |

### Page 14 · What things cost

Every figure carries its date in print, and the panel opens by saying the figures will have moved. Replace a figure only if a later publication of the same series is out before the pages lock, and keep a date beside whatever is printed.

| Printed | Check against |
|---|---|
| One euro bought $1.0695, or £0.837, on 24 December 2026 (European Central Bank) | Leave as printed. The panel dates it |
| Rome's BIT €1.50, 100 minutes, one metro ride; ten €15; a day €8.50; three days €22; a month €35 | ATAC's fare pages |
| BIT "about $1.60 or £1.26" | **Recompute if the fare or the rates are changed** |
| Prices in November 2026 5.4 per cent higher than a year before, by ISTAT's national index, pushed up by energy | ISTAT's next monthly release. Keep the month if changed |
| Naples, 1858: small pizzas at a grano each; a publisher's offer of 200 lire to Artusi | Fixed history |

### Page 16 · Back page

| Printed | Note |
|---|---|
| "Issue 007 climbs into the Andes on 1 July"; kicker "NEXT MONTH · ISSUE 007 · PERU" | True if Issue 007 ships as planned; otherwise change the date in the deck |
| "Also in Issue 007: what things cost in soles, and the map" | Keep in step with Issue 007's plan |
| "Issue 006 was researched and written in December 2026" | A fact with its own date. If work runs into January 2027, add "and January 2027" |
