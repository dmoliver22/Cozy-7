# Issue 009 · Kenya: final checks

- **Date:** 30 December 2026.
- **Build:** `node issues/009-kenya/merge.mjs && node issues/009-kenya/build.mjs`, in the Society design.
- **Reviews:** first 7 out of 10; second, by another reader, **8.2, lowest page 7.5: passed.** Answers in `review-response.md`.
- **Dating:** September 2027, under the evergreen rule. The only dated copy is on page 14, in "The month ahead" and "What things cost", and it says so.

## Evergreen wording

The built pages were searched for this/last/next year, month and week, today, currently, recent, so far, still is, now is, nowadays, latest, ago, and any year from 2020 to 2030. Every hit outside page 14 is one of these: words inside a quotation ("they may as well come today"), a date in the past ("When the news came out in 2021"), "ago" of 78,000 years, 1.5 million years or nineteen centuries, "today" in the sense of the modern day (the size of a running track, the heights of boys), or the section title NEXT MONTH.

## Words

Body text: 8,863 words. Page by page: 547, 686, 831, 545, 709, 493, 720, map, map, 759, 558, 644, 529, 663, 642, 537. The rule is 800 a page; page 3 is over it by 31, in nine stories.

## Build

- **Society:** overflows 0, preflight errors 0, warnings 2 (the two pictures under 175 DPI, below).
- **Every picture frame is filled:** 69 frames, 69 pictures, none broken. No drawing is cut by its frame (`crops.py`).
- **Layouts:** no story page repeats another's, in this issue or in 005–008 (`layouts.mjs`).
- **Text sizes:** 8.4, 9.4, 10, 10.7, 11, 11.6 and 12.

## Print PDF

Exported with `scripts/export-pdf.mjs` and checked with Poppler:

- **Pages:** 16, every page box exactly 332 × 475 mm.
- **Fonts:** Fraunces Black; Newsreader Regular and Italic; Oswald Regular, Medium and Bold. All embedded, no fallback.
- **Pictures under 290 DPI**, each the largest file we could get: page 10, the peaks 169 and the east face 245; page 7, Turere 171, the falling stone 233, the camp 243; page 16, the princess 236 and the sutra 250; page 4, the giraffe 265; page 15, Kipchomber 285; page 3, the satellite 286.
- **Softer than the number says:** page 12's plan of 1635, enlarged from a file of 1,024 pixels, about 155 DPI in truth; page 5's lake, from a satellite that sees nothing smaller than 250 metres, about 219.

## The designer

- `node --check` passes on every script in `js/`.
- **Load test:** 16 pages, 69 pictures, none broken, no console errors, no failed requests.

## Acknowledgement

Page 5: we acknowledge the use of imagery provided by services from NASA's Global Imagery Browse Services (GIBS), part of NASA's Earth Science Data and Information System (ESDIS). MODIS, Terra, corrected reflectance, true colour, 3 January 2025.

## Before press (August 2027)

1. **Pictures.** If the portraits of Wangari Maathai and Kipchoge Keino, the plate of githeri, the larger photograph of the peaks and the colour picture of the sutra have come, place them and look at pages 1, 2, 10, 13, 14 and 16 again.
2. **The address and price** on pages 1 and 16.
3. **Page 14, prices.** They are of November 2026, and the page says so. Change the date if the prices are changed. The wage is the lowest legal rate reported for 2026.
4. **The border at sea and the Ilemi Triangle** (pages 8–9): the note says "as they were run on the ground in 2027". Read the news of both once more.
5. **Page 16's promises for China:** the princess, the dragons, the promise at the tomb, the book of 868.
6. **A full-size printed proof on newsprint**, looked at by a person.
