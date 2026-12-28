# Issue 005 · Iceland: final checks

Date: 28 December 2026. Build: `node issues/005-iceland/merge.mjs && node issues/005-iceland/build.mjs`, in the Society design. The issue is dated May 2027 and written under the evergreen rule:

- Nothing in it depends on being recent.
- Present-tense lines are in a timeless present ("Icelanders still call those years Móðuharðindin").
- The only dated copy is the two panels on page 14, "The month ahead" and "What things cost". They carry their dates for that reason.

A search of the built issue for "2026", "2027", "this year", "last year", "recent", "currently", "current", "today", "now", "these days", "latest", "so far" and "ago" found one line that would age. Page 14's "in one recent study" now reads "in a study of 2023". Every other hit is one of these:
- history in the past tense ("the worst was still to come");
- a fact with its own date ("394,324 people on 1 January 2026", page 9);
- a source's date in a credit ("Drug and Alcohol Review (2026)", page 3);
- the colophon line "Issue 005 was researched and written in December 2026";
- page 14's two dated panels.

## Build

| Design | Overflows | Preflight errors | Warnings |
|---|---|---|---|
| Society | 0 | 0 | 2 |

- **The two warnings:** p01-seawater-jets prints at about 174 DPI and p16-pyrrhus at about 187 DPI. The first is the best copy the USGS booklet holds; the second is the 1871 line plate at its full scanned size. Both are enough for newsprint (see `../images/CREDITS.md`).
- **Every picture frame is filled:** 45 frames, 45 pictures.
- **No template text is left.** Every default string in the designer's scripts was searched for in the issue file. The only matches are the section labels the pages use on purpose ("INSIDE THIS ISSUE", "STRANGE BUT TRUE", "PLACES IN THIS ISSUE") and the Iceland edition's own front-page stat unit ("volcanic systems").
- **Loose lines:** every justified column was scanned at proof size as the pages were made. Lines with gaps of 18 px or more were reworded, or proper nouns were given soft hyphens; Chrome hyphenates lowercase words only.
- **Years in drawings** are set in Oswald, not Fraunces, whose 3 reads as a 5 at small sizes. No stat number with a 3 is set small: the front page's "30" is at 44 pt.

## Proofs looked at

- **Every page as it was built.** Proofs at 110 DPI, with close-ups of every box, caption and drawing.
- **The whole issue after the last change.** Two contact sheets, of pages 1–8 and 9–16, from the final build.
- **The wall map.** Both halves were checked at full size after its last change:
  - no label is clipped at an edge or by a text box;
  - no label straddles the fold. This final check found three that did: HOFSJÖKULL, MÝRDALSJÖKULL and Katla, whose ice caps lie across 19° W. The two ice-cap names were moved wholly onto one page each, and Katla's name was moved to the west of its triangle. The map was redrawn, cut and rebuilt, and the strip either side of the fold was checked again from top to bottom;
  - every page reference in the key was rechecked against pages 10–16 as written;
  - Reykjavík's page list sits over open sea, and Reykjanes keeps pages 4 and 5 only, because a third number ran into the dashed line.

## Print PDF

`node scripts/export-pdf.mjs issues/005-iceland/issue-005-iceland-society.json` was run, and the file was checked with Poppler:

- 16 pages, every page box exactly 332 × 475 mm (941.10 × 1346.46 pt).
- Title "THE WORLD POST — Issue 005 ICELAND"; Producer "The World Post Designer".
- 8 fonts, all embedded and subset: Fraunces Black, Bold and Black Italic, Newsreader Regular and Italic, and Oswald Regular, Medium and Bold. There is no fallback font, so Þ, ð, æ and ö print in the paper's own type.
- 45 raster images, one per frame. The two lowest are the warnings above (172 and 184 DPI as embedded); the next is page 16's Admiror plate at 236 DPI, then the two Heimaey street photographs on page 2 at 246 and 247.

The PDF is not committed: it regenerates from the issue file.

## The designer

- **Library entry.** Issue 005 was added to the designer's library (`js/core.js`, `WP.LIBRARY`), with a Society file only. Its edition key, `iceland`, was already in `WP.EDITIONS`.
- **New feature used by this issue.** Any block may now carry `rotate` (degrees); page 15 uses it for the upside-down answers. The overflow check measures rotated blocks upright.
- **Script check.** `node --check` passes on every script in `js/`.
- **Load test.** A fresh browser was served the designer and opened from the Written issues dialog:
  - **Issue 005:** 16 pages and 45 pictures, none broken. The back page carries the corrections to Issue 004.
  - **Issue 004:** 16 pages and 44 pictures. Its back page now carries the corrected Heimaey sentence ("By morning all but two or three hundred…") in place of "Within six hours nearly all…", as Issue 005's correction promises.
  - No console errors and no failed requests.

## How the facts were checked

- **Sources in the page files.** Each page file in `pages/` opens with its sources, saying which were read directly and which only through search. The research and verification notes are in `research_notes/`.
- **The plan's rule.** Anything tagged "via search", "Wikipedia-only", "memoir" or CHECK in the research notes was handled in one of three ways:
  - re-read against a live source;
  - cut;
  - or printed hedged or attributed ("Icelandic accounts say", "by the organisers' estimate").
- **In-copyright sources** (Reagan's diary, the memoirs of Gorbachev and Shultz, Linklater's *Northern Garrisons*, modern abstracts) are quoted in a few words or paraphrased. Translations from Icelandic, Danish and Latin are our own unless a translator is named.
- **Where sources disagree,** the copy prints no figure, or says whose figure it is. Examples:
  - the share of women who stopped work in 1975: "9 in 10 … by the organisers’ estimate" (page 12);
  - the date of the first settlement: the copy gives the tephra layer and the genetic studies, and says archaeologists still argue;
  - the Greenland shark's age: "at least 272 years", the study's own lower bound, not its larger central estimates.
- **Page 16, read at source in this round:**
  - *Foreign Relations of the United States* 1940, vol. II, docs 792 and 795: the US consul's cable of 29 May 1940 and Lord Lothian's note;
  - Linklater, *The Northern Garrisons* (HMSO, 1941), pp. 24 and 33, in short quotations;
  - the *Department of State Bulletin*, 12 July 1941: the invitation, the conditions and "have today arrived in Iceland";
  - Conn, Engelman and Fairchild (1964): 41,000 troops by midsummer 1943, 120,000 Icelanders and 39,000 in Reykjavík in 1941;
  - *CIL* IV (1871), the plates and the inscription numbers; Mau's *Pompeii* for "about three thousand" inscriptions; Pliny's letter VI.16.
- **Cut from page 16:** the date the last American forces left Iceland (found only through search) and an unverified troop figure for 1942.
- **Corrections to Issue 004,** printed on page 16, were checked against this issue's own pages 1, 2 and 12, and made in Issue 004 itself. Issue 004 was then rebuilt: 0 overflows, 0 errors, 1 warning, as before.

## Before press

Two panels on page 14 are dated by design. They are the only copy to look at again in the last week before the pages lock.

### Page 14 · The month ahead · Iceland in May 2027

| Printed | Check against | If it has changed |
|---|---|---|
| Iceland keeps Greenwich time all year | Iceland has no summer time | If Iceland adopts summer time before May 2027, add an hour to every time |
| Reykjavík sunrise and sunset: 1 May 5.01 and 9.51; 15 May 4.14 and 10.37; 31 May 3.26 and 11.27. Highest at about 1.25 pm | computed (NOAA method and PyEphem) | None |
| No civil darkness from the night of 19 May to the night of 24 July | computed | None |
| Moon new Thu 6 May, first quarter Thu 13, full Thu 20, last quarter Fri 28 May | computed (PyEphem; Meeus mean phases agree) | None |
| Labour Day Sat 1 May, Ascension Thu 6 May, Whit Monday 17 May; Mothers' Day Sun 9 May | dates computed from Easter (28 March 2027) and the calendar; which days are holidays from published calendars and the Nordic Council's list, found through search | None expected; confirm against the Government of Iceland's list of public holidays |
| Grímsey: sun up all night from about 6 June to about 6 July | computed | None |
| The golden plover back; "Lóan er komin" (title only); puffins on their cliffs | fixed pattern | None |
| Seamen's Day Sun 6 June; National Day Thu 17 June | computed | None |

### Page 14 · What things cost

Every figure carries its date in print, and the panel opens by saying the figures will have moved. Replace a figure only if a later publication of the same series is out before the pages lock, and keep a date beside whatever is printed.

| Printed | Check against |
|---|---|
| One dollar 127.18 krónur, one euro 135.80, one pound 162.30 (Central Bank of Iceland, end of December 2026) | Leave as printed. The panel dates it |
| Single bus fare 700 kr from early January 2027, up from 690; children 11 and under free; monthly pass 12,400 | Strætó's fare page |
| Reykjavík city pools: adult 2,100 kr; 10–17 400; younger with an adult free; ten swims 7,000; a year 34,000 | reykjavik.is pool prices, if a 2027 list is out |
| Inflation 5.2 per cent against a target of 2½; key rate 8 per cent | The Central Bank's next figures. Keep the month if changed |
| Dollar and pound equivalents ("about $5.50 or £4.30"; "about $16.50 or £13") | **Recompute if the fare, the pool price or the rates change** |
| June 1844: eighty rigsbank-dollars, about £9, for the last two great auks | Fixed history; keep in step with page 13 |

### Page 16 · Back page

| Printed | Note |
|---|---|
| Corrections to Issue 004, page 16 (the evacuation, the day off, the act of 1976) | Done in Issue 004 itself, so "Later printings of Issue 004 carry the corrected sentences" is true. Add any further correction received before the pages lock |
| "Issue 006 goes south on 1 June"; kicker "NEXT MONTH · ISSUE 006 · ITALY" | True if Issue 006 ships as planned; otherwise change the date in the deck |
| "Issue 005 was researched and written in December 2026" | A fact with its own date. If work runs into January 2027, add "and January 2027" |
