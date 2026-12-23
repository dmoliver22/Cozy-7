"""Page 6: two drawings for the Althing.
  dates  the Althing in nine dates (Ari, Íslendingabók, in Origines Islandicae 1905; thingvellir.is history, Lögberg,
         Law Council, Independence Campaign and World Heritage pages; FRUS 1944 vol. III doc. 915; Gaimard's atlas caption
         for 1800). See research_notes/verify-althing-books.md, item 2, and althing-manuscripts-snorri.md, A2-A6.
  rift   a section across the assembly plain from west to east, not to scale: the higher wall of Almannagjá, the two
         likeliest places for the Law Rock (thingvellir.is, Lögberg page), the booths and the church by the Öxará
         (Assembly Site page), Flosagjá "with clear water up to 25 metres deep" (same page), Hrafnagjá and the sunken floor
         (Bisiker 1902), and the plates (USGS, This Dynamic Earth: "North America moves westward relative to Eurasia").
Usage: python3 p06_drawings.py dates|rift out.svg
"""
import os, sys, textwrap
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB

CLAY, GRAVEL = '#e6dcc6', '#d3cbbb'
mode = sys.argv[1]
out = sys.argv[2]

if mode == 'dates':
    W, H, o = start('48.67x143')
    o.pop(2)
    rows = [
        ('c. 930', 'The first Althing meets at Þingvellir, by Ari the Learned’s count.', True),
        ('999/1000', 'Iceland becomes Christian, by the lawspeaker’s ruling.', True),
        ('1262', 'Iceland accepts the king of Norway. The Law Rock falls silent.', False),
        ('1564', 'The Great Judgment. Punishments grow harsher.', False),
        ('1798', 'The last assembly at Þingvellir.', False),
        ('1845', 'The Althing meets again, in a Reykjavík school, to advise the king.', False),
        ('1874', 'Iceland’s first constitution.', False),
        ('1944', '17 June: the republic is declared at the Law Rock.', True),
        ('2004', 'Þingvellir joins the World Heritage List.', False),
    ]
    text(o, 0, 5.0, 'THE ALTHING', size=4.6, fam='Oswald', weight=600, ls=0.4)
    text(o, 0, 10.6, 'IN NINE DATES', size=4.6, fam='Oswald', weight=600, ls=0.4)
    X0, TX = 13.2, 16.0
    FS, LH = 2.6, 3.35
    y = 19.5
    pos = []
    for yr, s, red in rows:
        lines = textwrap.wrap(s, 20)
        pos.append((y, yr, lines, red))
        y += len(lines) * LH + 3.2
    extra = (H - 2.0 - y) / (len(rows) - 1) if y < H - 2.0 else 0
    last = pos[-1][0] + (len(rows) - 1) * extra
    o.append(f'<line x1="{X0:.2f}" y1="16.5" x2="{X0:.2f}" y2="{last:.2f}" stroke="{PALE}" stroke-width="0.5"/>')
    for i, (yy, yr, lines, red) in enumerate(pos):
        yy += i * extra
        col = RED if red else INK
        o.append(f'<circle cx="{X0:.2f}" cy="{yy - 0.9:.2f}" r="1.1" fill="{col}" stroke="#ffffff" stroke-width="0.4"/>')
        text(o, X0 - 2.4, yy, yr, size=2.75 if len(yr) < 7 else 2.45, anchor='end', fam='Oswald', weight=600, fill=col)
        for k, s in enumerate(lines):
            text(o, TX, yy + k * LH, s, size=FS)
    finish(o, out, 'p06_dates')

elif mode == 'rift':
    W, H, o = start('154x84')
    o.pop(2)
    text(o, 0, 4.6, 'THE ASSEMBLY IN THE RIFT', size=4.4, fam='Oswald', weight=600, ls=0.4)
    text(o, 0, 8.9, 'A section across Þingvellir from west to east. Not to scale.', size=2.6, italic=True, fill=SOFT)
    G = 56.0          # level of the sunken floor
    # ground profile, west to east
    prof = [(0, 31), (21, 31), (21.6, 47.5), (29.4, 47.5), (30, 39.5), (38, 39.5), (52, G), (61, G), (61.8, G + 2.4),
            (65.8, G + 2.4), (66.6, G), (94, G), (94, G + 10), (96.6, G + 10), (96.6, G), (100, G), (100, G + 10),
            (102.6, G + 10), (102.6, G), (128, G), (128.5, 33), (154, 33)]
    poly = prof + [(154, H - 10), (0, H - 10)]
    o.append(f'<path d="M {P(poly)} Z" fill="{GRAVEL}" stroke="none"/>')
    # the sunken block, shaded between the two boundary faults
    block = [(21.6, 47.5), (29.4, 47.5), (30, 39.5), (38, 39.5), (52, G), (128, G), (128.5, G), (132, H - 10), (17, H - 10)]
    o.append(f'<path d="M {P(block)} Z" fill="{SAND}" stroke="none"/>')
    # water in the two cracks of Flosagjá
    for x0, x1 in ((94, 96.6), (100, 102.6)):
        o.append(f'<rect x="{x0:.2f}" y="{G + 1.2:.2f}" width="{x1 - x0:.2f}" height="8.8" fill="#ffffff" stroke="none"/>')
        o.append(f'<line x1="{x0:.2f}" y1="{G + 1.2:.2f}" x2="{x1:.2f}" y2="{G + 1.2:.2f}" stroke="{SOFT}" stroke-width="0.35"/>')
    o.append(f'<path d="M {P(prof)}" fill="none" stroke="{INK}" stroke-width="0.55" stroke-linejoin="round"/>')
    # boundary faults run down into the ground
    for x0, y0, x1 in ((21.3, 47.5, 17.5), (128.3, G, 132)):
        o.append(f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{H - 10:.2f}" stroke="{INK}" stroke-width="0.4" stroke-dasharray="1.6 1"/>')
    # the break: the plain is several kilometres wide
    for dx in (0, 2.2):
        o.append(f'<path d="M {113 + dx:.2f} {G - 3:.2f} l 1.4 2 l -1.4 2 l 1.4 2 l -1.4 2" fill="none" stroke="{INK}" stroke-width="0.35"/>')
    o.append(f'<rect x="{113.2:.2f}" y="{G - 0.4:.2f}" width="1.8" height="0.8" fill="#ffffff"/>')
    # booths: low turf walls
    for bx in (54, 57.5, 69, 72.5, 80):
        o.append(f'<rect x="{bx:.2f}" y="{G - 1.6:.2f}" width="2.6" height="1.6" fill="{GRAVEL}" stroke="{INK}" stroke-width="0.3"/>')
    # the church
    cx = 75.0
    o.append(f'<path d="M {P([(cx, G), (cx, G - 3.2), (cx + 2.2, G - 5.0), (cx + 4.4, G - 3.2), (cx + 4.4, G)])} Z" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>')
    o.append(f'<path d="M {P([(cx + 4.4, G - 3.2), (cx + 4.4, G - 6.4), (cx + 5.4, G - 7.6), (cx + 6.4, G - 6.4), (cx + 6.4, G)])}" fill="#ffffff" stroke="{INK}" stroke-width="0.35"/>')
    o.append(f'<line x1="{cx + 4.4:.2f}" y1="{G:.2f}" x2="{cx + 6.4:.2f}" y2="{G:.2f}" stroke="{INK}" stroke-width="0.35"/>')
    # the flagpole on the ledge, and the two likeliest places for the Law Rock
    o.append(f'<line x1="33.5" y1="39.5" x2="33.5" y2="31.0" stroke="{INK}" stroke-width="0.35"/>')
    o.append(f'<path d="M 33.5 31.0 L 37.2 32.1 L 33.5 33.2 Z" fill="{RED}"/>')
    for n, (lx, ly) in enumerate(((35.2, 37.2), (23.6, 45.2)), 1):
        o.append(f'<circle cx="{lx:.2f}" cy="{ly:.2f}" r="1.75" fill="{RED}" stroke="#ffffff" stroke-width="0.35"/>')
        text(o, lx, ly + 0.95, str(n), size=2.5, anchor='middle', fam='Oswald', weight=600, fill='#ffffff')
    # labels
    def lead(x0, y0, x1, y1):
        o.append(f'<line x1="{x0:.2f}" y1="{y0:.2f}" x2="{x1:.2f}" y2="{y1:.2f}" stroke="{SOFT}" stroke-width="0.25"/>')
    text(o, 0.5, 16.6, '← NORTH AMERICAN PLATE', size=2.7, fam='Oswald', weight=600, fill=RED, ls=0.2)
    text(o, 153.5, 16.6, 'EURASIAN PLATE →', size=2.7, fam='Oswald', weight=600, fill=RED, ls=0.2, anchor='end')
    text(o, 0.5, 20.4, 'moving west, relative to Eurasia', size=2.3, italic=True, fill=SOFT)
    text(o, 0.5, 28.6, 'Almannagjá, the higher wall', size=2.5, fam='Oswald', weight=500)
    text(o, 40.5, 30.4, 'THE LAW ROCK: no one knows', size=2.5, fam='Oswald', weight=500, fill=RED)
    text(o, 40.5, 33.6, 'exactly where. ① the ledge', size=2.4, italic=True)
    text(o, 40.5, 36.6, 'with the flagpole, or ② against', size=2.4, italic=True)
    text(o, 40.5, 39.6, 'the higher wall', size=2.4, italic=True)
    text(o, 55.5, G - 8.2, 'booths', size=2.4, italic=True, anchor='middle')
    lead(55.5, G - 7.3, 55.5, G - 2.0)
    text(o, 63.8, G + 6.6, 'the Öxará', size=2.4, italic=True, anchor='middle')
    text(o, 63.8, G + 9.4, 'river', size=2.4, italic=True, anchor='middle')
    text(o, cx + 3.2, G - 9.6, 'church', size=2.4, italic=True, anchor='middle')
    text(o, 98.3, G - 7.4, 'Flosagjá:', size=2.5, fam='Oswald', weight=500, anchor='middle')
    text(o, 98.3, G - 4.4, 'clear water up to 25 m deep', size=2.3, italic=True, anchor='middle')
    text(o, 153.5, 30.0, 'Hrafnagjá', size=2.5, fam='Oswald', weight=500, anchor='end')
    text(o, 62.0, G + 14.0, 'THE SUNKEN FLOOR OF THE RIFT VALLEY', size=2.6, fam='Oswald', weight=600, anchor='middle', ls=0.3, fill=INK)
    text(o, 62.0, G + 17.4, 'Between the two walls the land has dropped as the plates pull apart.', size=2.35, italic=True, anchor='middle')
    text(o, 115.0, G + 6.4, 'several km', size=2.3, italic=True, anchor='middle', fill=SOFT)
    text(o, 0, H - 4.2, 'The Mid-Atlantic Ridge opens on average about 2.5 cm a year (USGS). The assembly met on the floor of the rift.',
         size=2.35, italic=True, fill=SOFT)
    finish(o, out, 'p06_rift')
