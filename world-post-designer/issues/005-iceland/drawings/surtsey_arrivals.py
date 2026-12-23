"""Page 5: who came to Surtsey, and when. First arrivals, from surtsey.is (Skordýr, Háplöntur, Lágplöntur, Fuglar,
Selir pages), Magnússon et al. 2020 (Surtsey Research 14: 115-130) and Auhage 2025 (Surtsey Research 16: 73-83).
See research_notes/verify-laki-surtsey.md, item 4f.
"""
import os, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text, INK, RED, SOFT, PALE, SAND, CRUMB

W, H, o = start('48.67x276')
o.pop(2)
rows = [
    ('1963', 'November: the island rises out of the sea. Nothing lives on it.'),
    ('1964', 'May: the first insect is found.'),
    ('1965', 'The first flowering plant, sea rocket, on the beach. The island is protected while still erupting.'),
    ('1967', 'The first mosses, at the warm steam vents. The eruption ends in June.'),
    ('1970', 'The first nests: two of black guillemots and one of a fulmar.'),
    ('1974', 'The first gull nests, great black-backed gulls.'),
    ('1975', 'Kittiwakes and Arctic terns.'),
    ('1983', 'About now, grey seals begin to have their pups here.'),
    ('1986', 'Lesser black-backed gulls nest. A colony grows, and the plants follow the gulls.'),
    ('1993', 'The first earthworm, in the gull colony.'),
    ('1995', 'The first willow, a dwarf willow.'),
    ('2004', 'Puffins nest.'),
    ('2008', 'A pair of ravens starts to breed here regularly.'),
    ('2019', 'The 75th kind of flowering plant or fern is found. 62 are growing that year.'),
]
text(o, 0, 5.0, 'WHO CAME,', size=4.6, fam='Oswald', weight=600, ls=0.4)
text(o, 0, 10.6, 'AND WHEN', size=4.6, fam='Oswald', weight=600, ls=0.4)
text(o, 0, 15.6, 'First arrivals on Surtsey,', size=2.6, italic=True)
text(o, 0, 19.0, 'where no one may land', size=2.6, italic=True)
text(o, 0, 22.4, 'without a permit for research', size=2.6, italic=True)
X0 = 11.5   # the line
TX = 14.5   # the text
y = 31.0
FS, LH = 2.65, 3.45
wrapw = 21
pos = []
for yr, s in rows:
    lines = textwrap.wrap(s, wrapw)
    pos.append((y, yr, lines))
    y += len(lines) * LH + 4.6
total = y
# stretch to fill the column evenly
extra = (H - 3.0 - total) / (len(rows) - 1) if total < H - 3.0 else 0
o.append(f'<line x1="{X0:.2f}" y1="27.5" x2="{X0:.2f}" y2="{pos[-1][0] + (len(rows) - 1) * extra:.2f}" stroke="{PALE}" stroke-width="0.5"/>')
for i, (yy, yr, lines) in enumerate(pos):
    yy += i * extra
    o.append(f'<circle cx="{X0:.2f}" cy="{yy - 0.9:.2f}" r="1.1" fill="{RED if i in (0, 2, 4, 13) else INK}" stroke="#ffffff" stroke-width="0.4"/>')
    text(o, X0 - 2.6, yy, yr, size=2.9, anchor='end', fam='Oswald', weight=600, fill=RED if i in (0, 2, 4, 13) else INK)
    for k, s in enumerate(lines):
        text(o, TX, yy + k * LH, s, size=FS)
finish(o, sys.argv[1] if len(sys.argv) > 1 else 'surtsey_arrivals.svg', 'surtsey_arrivals')
