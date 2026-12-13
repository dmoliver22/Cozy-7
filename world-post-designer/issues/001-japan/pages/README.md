# Copy sources for Issue 001 · Japan

One file per page, `p01.mjs` to `p16.mjs`. Each exports the page's copy by slot
(headline, deck, dateline, body, image captions and credits, pull quote, stat),
with long and short variants where a design needs them. A merge script resolves
`img: '<name>'` entries against the processed-picture manifest and writes
`../copy.json`, which `../build.mjs` lays out into the four design files.

The text was rewritten for readability in December 2026: shorter sentences and
paragraphs, fewer figures per sentence. Facts were trimmed, never changed; every
remaining claim is covered by `../sources.md` and the notes in `../checks/`.
