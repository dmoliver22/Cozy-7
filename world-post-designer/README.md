# The World Post — Newspaper Designer

A browser-based layout tool for designing issues of **The World Post** and exporting a
print-ready PDF for PRINTNEWSPAPER. No build step and no account: open `index.html` in
Google Chrome (or Microsoft Edge) and start laying out pages.

Everything is set up for the printer's exact single-page sizes:

| Format | Size | Inches | At 300 DPI | Column grid |
|---|---|---|---|---|
| **Broadsheet** (default) | **332 × 475 mm** | 13.07 × 18.70 in | 3921 × 5610 px | 6 columns |
| Tabloid | 260 × 370 mm | 10.24 × 14.57 in | 3071 × 4370 px | 5 columns |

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
4. Click an empty part of the page for **issue settings**: title, tagline, issue number,
   destination, date, price, accent colour, format, margin and column grid.
5. Use **Preflight** to check the issue against the printer's requirements, then **Export PDF**.

The editor autosaves in your browser. Use **Save** to download a `.json` project file you can
back up, send to someone else, or open again with **Open**.

## Building pages

- **Add to page** (left panel): masthead, section head, page header/footer, headline, deck,
  kicker, **date & place label** (`TOKYO, JAPAN — SEPTEMBER 1923`), byline, multi-column
  body text with drop caps, pull quote, big number, image with caption and credit, rules,
  shaded boxes, and a word search generator for the games pages.
- **Templates** (▤ button): Front page, Lead story, Two stories, Photo feature, Strange but
  True short items, People profile, Games & activities, Back page, Blank. Applying a template
  replaces the page; pick the section name first.
- **Tokens**: `{title}`, `{tagline}`, `{issue}`, `{destination}`, `{date}`, `{price}`,
  `{page}` and `{pages}` are replaced automatically in any text, so the masthead and the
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

Two starter projects are in `examples/`.

## Notes for the printer

- Upload **single pages in reading order in one PDF**, not spreads.
- PDFs from a browser are RGB; most newspaper printers convert to CMYK themselves. Keep body
  text pure black (the default "Ink" colour) so it prints as solid black.
- Newsprint absorbs ink: avoid body text below 8 pt and very fine grey tints.
- Check the final page count is offered by the printer (16 is the usual starting point).

## Fonts

Playfair Display (headlines), PT Serif (body), Oswald (labels) and UnifrakturCook (optional
blackletter masthead) are bundled in `fonts/` under the SIL Open Font License as static
instances, so the tool works offline and PDFs embed proper TrueType fonts.

## Files

```
index.html          the app
css/paper.css       how the printed page looks (shared by editor, thumbnails and PDF)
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
