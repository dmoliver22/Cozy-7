# The World Post — Newspaper Designer

A browser-based layout tool for designing issues of **The World Post** and exporting a
print-ready PDF for PRINTNEWSPAPER. No build step and no account: open `index.html` in
Google Chrome (or Microsoft Edge) and start laying out pages.

Everything is set up for the printer's exact single-page sizes:

| Format | Size | Inches | At 300 DPI | Column grid |
|---|---|---|---|---|
| **Broadsheet** (default) | **332 × 475 mm** | 13.07 × 18.70 in | 3921 × 5610 px | 6 columns |
| Tabloid | 260 × 370 mm | 10.24 × 14.57 in | 3071 × 4370 px | 6 columns |

Portrait, single pages (not spreads), **10 mm safe margin** on all sides, no bleed, page
count a multiple of four. The dashed red line on the canvas is the safe margin; keep all text
and essential picture content inside it.

## Quick start

1. Open `index.html` in Chrome. A 16-page starter issue (Issue 001 · Japan) loads with
   every page already laid out from a template.
   - If your browser refuses to load the fonts from a local file, run `npm start` and open
     `http://localhost:8787/` instead (Node.js 18 or newer, no dependencies).
2. **Double-click any text to edit it in place.** Drag blocks to move them; drag the handles to
   resize. Blocks snap to the margins, the column grid and other blocks (hold Alt to override).
3. **Double-click a picture frame** (or drag a file onto it) to place a photo. The panel on the
   right shows the resolution it will print at. Aim for 300 DPI; the tool warns below 220.
4. Click an empty part of the page for **issue settings**: pick the **edition** (the issue
   number, destination, date and accent colour fill in together), or set the title, tagline,
   number, destination, date, price, colour, format, margin and column grid yourself.
5. Use **Preflight** to check the issue against the printer's requirements, then **Export PDF**.

The editor autosaves in your browser. Use **Save** to download a `.json` project file you can
back up, send to someone else, or open again with **Open**.

## The twelve editions

The first year is planned as one country a month. Each edition has its own accent colour, and the
templates use its places for sample datelines and its figure on the map page. Choose an edition
when you start an issue or under **Issue settings → Edition**; any other destination can be typed
by hand and given any colour.

| No. | Month | Edition | Accent colour |
|---|---|---|---|
| 01 | January 2027 | Japan | Vermilion `#B5121B` |
| 02 | February | Egypt | Nile blue `#0E5C8C` |
| 03 | March | Ireland | Bottle green `#0F6A3A` |
| 04 | April | Mexico | Marigold `#C98A12` |
| 05 | May | Iceland | Lava `#C2410C` |
| 06 | June | Italy | Terracotta `#A3442A` |
| 07 | July | Peru | Cochineal `#9C1F4B` |
| 08 | August | India | Indigo `#2F3A86` |
| 09 | September | Kenya | Turkana `#0E7C7B` |
| 10 | October | China | Plum `#6B2D5C` |
| 11 | November | Australia | Eucalypt `#4F7A5B` |
| 12 | December | Ethiopia | Coffee `#5A3A22` |

The colours are chosen to stay apart from one another on newsprint and to avoid flag clichés.
Edit `WP.EDITIONS` in `js/core.js` to change a month,
a colour, the sample places or the map figure.

## The four designs

Every issue is set in one of four designs. Choose one when you start an issue (**New**) and switch
at any time under **Issue settings → Design**: typefaces, rules, labels, section heads and picture
treatments follow the design, while your layout and text stay where they are. Anything you have
set by hand on a block is left alone. Each design has its own front page: re-apply the **Front page**
template after switching to get it.

| | 1 · Expedition | 2 · Field Notes |
|---|---|---|
| Brief | An explorer's field newspaper: vintage discovery meets modern editorial design | A classic broadsheet with one bold colour per country, illustrated like an explorer's field notes |
| Masthead | Playfair Display Black between double rules, small ornaments either side of the tagline | Libre Caslon Bold nameplate with an edition line (*Edition No. 001: Japan*) over a heavy accent bar |
| Headlines | Noto Serif Display, extra-condensed Black: tall and dramatic | Frank Ruhl Libre Black: big, bold, readable in a second |
| Body | PT Serif, Playfair italic decks and drop caps | Noticia Text, drop caps in the accent colour |
| Dates & places | Letterspaced condensed capitals under a rule | Serif small capitals with a small accent square |
| Section heads | Capitals between double rules with ◆ ornaments | A solid accent tab on thin rules, subtitle in small capitals |
| Kickers | Condensed capitals over an accent rule | White lettering on a solid accent tab |
| Pictures | "Engraving" treatment by default (crisp black and white) with a 0.25 mm plate line | As supplied; "poster duotone" in the accent colour and high-contrast archival black and white available |
| Paper on screen | Lightly textured off-white | Plain off-white |

| | 3 · Society | 4 · Headline |
|---|---|---|
| Brief | A modern explorer's newspaper: historic in spirit, iconic in execution | A classic broadsheet whose front page is one giant sentence, with a pull-out wall map in the middle |
| Masthead | Oversized Fraunces Black wordmark, left-aligned, one thin rule under it | Libre Caslon nameplate with an edition line, as in Field Notes |
| Front page | Monumental Fraunces headline, one oversized illustration and the **edition number** block (*01 — JAPAN*) | One "wait, that happened?" sentence in extra-condensed black type filling half the page, a short opening paragraph and one small drawing |
| Headlines | Fraunces Black, generous white space | Noto Serif Display extra-condensed Black |
| Body | Newsreader, Newsreader italic decks | Noticia Text |
| Dates & places | Filled accent tags | Serif small capitals with an accent square |
| Section heads | Condensed capitals over a heavy accent rule | Capitals between thin rules |
| Pull quotes | Shaded box with an accent bar | Between rules, condensed black italic |
| Pictures | Engraving treatment by default | As supplied, duotone and archival options |
| Centre spread | The illustrated map spread | The **pull-out wall map**: no page furniture, a title strip, the map to the margins, a small key laid over one corner, the same format every issue |
| Paper on screen | Lightly textured off-white | Plain off-white |

No design prints a paper tint or texture: the PDF is black ink and the accent colour on white,
so the real newsprint supplies the paper. All four share the same grid and templates, including
the **Map spread** template for the centre pages (8 and 9 of 16). **Front page with accent band**
lays a solid band of the country's colour across the top of any design's front page with white
lettering on it; the brief for design 4 suggests it only if a test copy shows the ink prints cleanly.

## Building pages

- **Add to page** (left panel): masthead, section head, page header/footer, edition number
  (`01 — JAPAN`, using the `{issue2}` token), headline, deck,
  kicker, **date & place label** (`TOKYO, JAPAN — SEPTEMBER 1923`), byline, multi-column
  body text with drop caps, pull quote, big number, image with caption and credit, rules,
  shaded boxes, and a word search generator for the games pages.
- **Templates** (▤ button): Front page, Front page with accent band, Lead story, Two stories,
  Photo feature, Strange but True short items, People profile, Map spread (one half), Games &
  activities, Back page, Blank. The front page and the map spread follow the current design.
  Applying a template replaces the page; pick the section name first. The map template gives
  the left half on any page and the right half on the page just after the middle of the issue.
- **Picture treatments**: as supplied, engraving (black and white, crisp), archival photo
  (high-contrast black and white) or poster duotone in the accent colour. Boxes can be
  rectangles, circles, arches or pills, filled with the accent colour for poster-style shapes.
- **Tokens**: `{title}`, `{tagline}`, `{issue}`, `{issue2}` (two digits), `{destination}`,
  `{date}`, `{price}`, `{page}` and `{pages}` are replaced automatically in any text, so the masthead and the
  page headers update when you change the issue settings.
- **Page header/footer**: edit it once and use "Copy this header/footer to all pages".
- A red **TEXT OVERFLOWS** marker appears on any block whose text does not fit. Preflight lists
  them too.

### Keyboard

| Keys | Action |
|---|---|
| Double-click | Edit text / choose picture |
| Arrow keys | Nudge 1 mm (Shift 5 mm, Alt 0.1 mm) |
| Delete | Remove block |
| Ctrl+D | Duplicate block |
| Ctrl+C / X / V | Copy, cut, paste blocks (works across pages); paste a picture from the clipboard |
| Ctrl+Z / Ctrl+Shift+Z | Undo / redo |
| Ctrl+S | Download project file |
| Ctrl+P | Export PDF |
| Page Up / Page Down | Previous / next page |
| + / − / 0 | Zoom in / out / fit |

## Exporting the print-ready PDF

### Inside Claude (the hosted artifact)

When the designer runs as a Claude artifact, the browser's print dialog is not available, so
**Export PDF → Build & save PDF** renders every page in the browser itself (the browser's own
layout engine, via SVG) at 300, 200 or 150 DPI and packs the pages into one PDF with every page
box set to exactly 332 × 475 mm. Text and pictures are rasterised at that resolution; 300 DPI
prints crisply on newsprint. "PNG of page N" saves a single page at 300 DPI for social media.
Your issue autosaves to your Claude account on every change, and photos you place are stored
with the artifact, so you can come back to it from any device.

### In a normal browser

**Export PDF → Open print dialog**, then in Chrome's dialog choose *Save as PDF*, margins
*None*, scale *100 %*, *Background graphics* on, headers and footers off. The page size is set
by the document (`@page { size: 332mm 475mm }`), so each PDF page is a single broadsheet page
with fonts embedded. Chrome rounds the page box to 331.98 × 474.81 mm, about a fifth of a
millimetre short, which is far inside newspaper trimming tolerance.

### From the command line (exact size, plus 300 DPI PNGs)

```bash
npm install
npx playwright install chromium
npm run export -- path/to/issue.json path/to/issue.pdf --png
```

This renders the saved project in headless Chromium, sets every page box to exactly
332 × 475 mm (or 260 × 370 mm for tabloid), embeds the fonts, and with `--png` also writes a
300 DPI PNG of every page (handy for social media previews). Use `--chrome /path/to/chrome` or the
`WP_CHROME` environment variable to use an installed Chrome instead of downloading one.

Starter projects are in `examples/`: Issue 001 · Japan in each of the four designs, and a tabloid version.

## Notes for the printer

- Upload **single pages in reading order in one PDF**, not spreads.
- PDFs from a browser are RGB; most newspaper printers convert to CMYK themselves. Keep body
  text pure black (the default "Ink" colour) so it prints as solid black.
- Newsprint absorbs ink: avoid body text below 8 pt and very fine grey tints.
- Check the final page count is offered by the printer (16 is the usual starting point).

## Fonts

All typefaces are bundled in `fonts/` under the SIL Open Font License as static instances, so
the tool works offline and PDFs embed proper TrueType fonts: Playfair Display, Noto Serif Display
(extra-condensed instances), PT Serif and Oswald for Expedition; Libre Caslon Text, Frank Ruhl
Libre, Noticia Text and Oswald for Field Notes; Fraunces and Newsreader for Society; Headline
shares Field Notes' faces with the extra-condensed headlines; UnifrakturCook for an optional
blackletter masthead.

## Files

```
index.html          the app
css/paper.css       how the printed page looks (shared by editor, thumbnails and PDF)
js/designs.js       the four designs: typefaces per role, block defaults, how to switch
css/ui.css          the editor chrome
js/core.js          page sizes, block definitions, column grid
js/render.js        renders a page to DOM in millimetres and points
js/templates.js     page templates and the default 16-page issue
js/editor.js        canvas, selection, drag/resize, inline editing, panels, undo
js/export.js        print-ready export and preflight checks
js/storage.js       autosave (IndexedDB) and project import/export
scripts/export-pdf.mjs   headless exact PDF/PNG export
scripts/serve.mjs        tiny local web server (npm start)
```
