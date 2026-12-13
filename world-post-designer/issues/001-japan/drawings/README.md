# Drawings made for Issue 001

Three frames carry drawings generated from public-domain data rather than photographs. The scripts here reproduce them.

- `mapgen.py` draws the wall map of pages 8–9 as one 624 × 308 mm SVG from Natural Earth 1:10m GeoJSON files (`ne_10m_admin_0_countries`, `ne_10m_admin_1_states_provinces`, `ne_10m_minor_islands`, `ne_10m_lakes`, from github.com/nvkelso/natural-earth-vector). Run `SIZE=624x308 ROT=-43 MARGINS=58,16,16,14 python3 -I mapgen.py <dir with the geojson files> map.svg` for the captioned designs (cut the rendered PNG in half at the fold for `p08-map.jpg` and `p09-map.jpg`), and `SIZE=624x425 ROT=-31 LAYOUT=tall MARGINS=58,18,16,16 …` for the Headline design's taller frames (`p08-map-tall.jpg`, `p09-map-tall.jpg`).
- `strip.py` draws the wallet-route diagram of page 12 (206 × 29.25 mm).
- `chart.py` draws the Kyoto full-bloom chart of page 13 (206 × 44 mm) from `data/kyoto.csv` in github.com/GMU-CherryBlossomCompetition/peak-bloom-prediction, the competition's mirror of Yasuyuki Aono's Kyoto series (812–2026 as of December 2026); the script rings the earliest date in the file.
- `fonts_css.py` embeds the designer's fonts as data URIs; `render.mjs <svg> <width mm> <height mm> <out.png>` renders an SVG at 300 DPI with Playwright's Chromium (set `DPI` for previews).
