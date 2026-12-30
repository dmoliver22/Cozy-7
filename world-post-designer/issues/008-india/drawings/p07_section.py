"""Issue 008 · page 7: the well at Adalaj cut in half lengthways, to true scale. Measurements from Burgess, The Muhammadan Architecture
of Ahmadabad I (1905), pp. 10–13 (page images: "every fifth step being of double breadth", galleries "about 11 feet 6 inches" floor to
floor, shaft "17 feet", depth "fully 53 feet", 251 ft overall, turrets "14 feet 4 inches") and from Cousens's section, Plate XXII,
measured in ledger V3 Q3c (distances in feet from the north face of the draw-well; levels in feet from the entrance platform). Water at
the cold-season level of 1874 ("about the level of the platform or floor of the last" gallery). Mirrored so that the reader enters at
the left. People 5 ft tall for scale. Usage: p07_section.py out.svg (SIZE=WxH in mm)."""
import sys
from common import *

W, H, o = start('312x100')
o[2] = ''
S = 1.12                       # mm per foot, both ways
GY = 31.0                      # ground / entrance-platform level
def X(f): return 14 + (253.6 - f) * S
def Y(l): return GY - l * S

# floor profile, from the entrance (south) to the reservoir
PROFILE = [(253.6, 0), (244, 0), (220, -11.7), (185, -11.7), (162, -22.9), (144, -22.9), (121, -34.1), (102.7, -34.1),
           (90.4, -40.6), (59.2, -40.6)]
BOT = -50.7
# the earth
o.append(f'<rect x="{X(258):.2f}" y="{GY:.2f}" width="{X(-4) - X(258):.2f}" height="{Y(BOT - 3) - GY:.2f}" fill="{CLAY}"/>')
o.append(f'<line x1="{X(262):.2f}" y1="{GY}" x2="{X(-8):.2f}" y2="{GY}" stroke="{SOFT}" stroke-width="0.35"/>')
# the void of the stair and the reservoir
pts = [(X(f), Y(l)) for f, l in PROFILE] + [(X(59.2), Y(BOT)), (X(36.9), Y(BOT)), (X(36.9), GY)]
o.append('<path d="M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in pts) + ' Z" fill="#fff"/>')
# the draw-well
o.append(f'<rect x="{X(20):.2f}" y="{GY:.2f}" width="{X(2.5) - X(20):.2f}" height="{Y(BOT) - GY:.2f}" fill="#fff"/>')
# water, cold season
WL = -42.0
for a, b in ((59.2, 36.9), (20, 2.5)):
    o.append(f'<rect x="{X(a):.2f}" y="{Y(WL):.2f}" width="{X(b) - X(a):.2f}" height="{Y(BOT) - Y(WL):.2f}" fill="{GRAVEL}"/>')
    o.append(f'<line x1="{X(a):.2f}" y1="{Y(WL):.2f}" x2="{X(b):.2f}" y2="{Y(WL):.2f}" stroke="{SOFT}" stroke-width="0.3"/>')


# stairs: risers of about 0.6 ft; every fifth tread double width
def flight(f0, l0, f1, l1):
    n = max(1, round((l0 - l1) / 0.62))
    units = n + n // 5
    run = (f0 - f1) / units
    rise = (l0 - l1) / n
    f, l, path = f0, l0, [(X(f0), Y(l0))]
    for i in range(1, n + 1):
        f -= run * (2 if i % 5 == 0 else 1)
        path.append((X(f), Y(l)))
        l -= rise
        path.append((X(f), Y(l)))
    path.append((X(f1), Y(l1)))
    o.append('<path d="M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in path) + f'" fill="none" stroke="{INK}" stroke-width="0.3"/>')
for (f0, l0), (f1, l1) in zip(PROFILE, PROFILE[1:]):
    if l0 != l1:
        flight(f0, l0, f1, l1)
    else:
        o.append(f'<line x1="{X(f0):.2f}" y1="{Y(l0):.2f}" x2="{X(f1):.2f}" y2="{Y(l1):.2f}" stroke="{INK}" stroke-width="0.45"/>')
o.append(f'<line x1="{X(59.2):.2f}" y1="{Y(-40.6):.2f}" x2="{X(59.2):.2f}" y2="{Y(BOT):.2f}" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<path d="M{X(59.2):.2f},{Y(BOT):.2f} L{X(36.9):.2f},{Y(BOT):.2f} L{X(36.9):.2f},{GY:.2f}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<path d="M{X(20):.2f},{GY:.2f} L{X(20):.2f},{Y(BOT):.2f} L{X(2.5):.2f},{Y(BOT):.2f} L{X(2.5):.2f},{GY:.2f}" fill="none" stroke="{INK}" stroke-width="0.35"/>')


# the frieze and parapet round the mouth of the well: 2.3 ft above the platform, which makes Burgess's "fully 53 feet" to the bottom
FR = 2.3
for f in (59.2, 36.9):
    o.append(f'<rect x="{X(f) - 0.9:.2f}" y="{Y(FR):.2f}" width="1.8" height="{FR * S:.2f}" fill="{SOFT}"/>')
dx_ = X(36.9) + 3.4
o.append(f'<line x1="{dx_:.2f}" y1="{Y(FR):.2f}" x2="{dx_:.2f}" y2="{Y(BOT):.2f}" stroke="{RED}" stroke-width="0.35"/>')
for lv in (FR, BOT):
    o.append(f'<line x1="{dx_ - 1.1:.2f}" y1="{Y(lv):.2f}" x2="{dx_ + 1.1:.2f}" y2="{Y(lv):.2f}" stroke="{RED}" stroke-width="0.35"/>')
text(o, dx_ + 1.6, Y(-24), '53 ft', 3.0, 'start', fam='Oswald', weight=600, fill=RED)
# pillared galleries: one storey more at each step down. Slabs are SOFT bands; each pillar gets a small capital and base
def slab(fa, fb, lv):
    o.append(f'<rect x="{X(fa):.2f}" y="{Y(lv):.2f}" width="{X(fb) - X(fa):.2f}" height="1.0" fill="{SOFT}"/>')
def pillar(f, lo, hi):
    o.append(f'<line x1="{X(f):.2f}" y1="{Y(lo):.2f}" x2="{X(f):.2f}" y2="{Y(hi):.2f}" stroke="{SOFT}" stroke-width="0.7"/>')
    o.append(f'<rect x="{X(f) - 0.9:.2f}" y="{Y(hi) + 1.0:.2f}" width="1.8" height="0.55" fill="{SOFT}"/>')
    o.append(f'<rect x="{X(f) - 0.75:.2f}" y="{Y(lo) - 0.5:.2f}" width="1.5" height="0.5" fill="{SOFT}"/>')
def pavilion(fa, fb, floor, n_cols):
    n = round(abs(floor) / 11.5)
    levels = [floor + k * abs(floor) / n for k in range(n + 1)]
    for lv in levels[1:]:
        slab(fa, fb, lv)
    for i in range(n_cols):
        f = fa - (fa - fb) * (i / (n_cols - 1))
        for a, b in zip(levels, levels[1:]):
            pillar(f, a, b)
# the first landing: "partially roofed over at the corners, leaving an octagonal opening above" (1874); twelve pillars,
# "a square 22½ feet across, between their centres" (1905)
mid = (220 + 185) / 2
for fa, fb in ((220, mid + 11.25), (mid - 11.25, 185)):
    slab(fa, fb, 0)
for f in (220, mid + 11.25, mid - 11.25, 185):
    pillar(f, -11.7, 0)
pavilion(162, 144, -22.9, 3)
pavilion(121, 102.7, -34.1, 3)
pavilion(90.4, 59.2, -40.6, 4)


# people, 5 ft tall, with water-pots
def person(f, l, pot=True):
    h = 5 * S; x, y = X(f), Y(l)
    o.append(f'<circle cx="{x:.2f}" cy="{y - h + 0.45:.2f}" r="0.45" fill="{INK}"/>')
    o.append(f'<path d="M{x - 0.55:.2f},{y - h + 1.0:.2f} L{x + 0.55:.2f},{y - h + 1.0:.2f} L{x + 0.9:.2f},{y:.2f} L{x - 0.9:.2f},{y:.2f} Z" fill="{INK}"/>')
    if pot:
        o.append(f'<circle cx="{x:.2f}" cy="{y - h - 0.55:.2f}" r="0.6" fill="{RED}"/>')
person(249, 0)
person(197, -11.7)
person(111, -34.1)
person(66, -40.6)

# labels above ground, with leaders down to the parts
def label(fx, ly, lines, tx=None, ty=None, anchor='start'):
    x = X(fx)
    text(o, x, ly, lines[0], 2.8, anchor, fam='Oswald', weight=700, fill=RED, ls=0.3)
    for i, ln in enumerate(lines[1:]):
        text(o, x, ly + 3.4 + i * 3.0, ln, 2.55, anchor, italic=True, fill=INK)
    if tx is not None:
        o.append(f'<line x1="{X(tx):.2f}" y1="{ly + 3.6 + (len(lines) - 1) * 3.0 - 1.4:.2f}" x2="{X(tx):.2f}" y2="{Y(ty):.2f}" stroke="{RED}" stroke-width="0.25" stroke-dasharray="0.8,0.6"/>')
text(o, 0.5, 5.0, 'THE WELL AT ADALAJ, CUT IN HALF', 4.2, 'start', fam='Oswald', weight=700, fill=INK, ls=0.4)
text(o, 0.5, 9.4, 'To scale. Walk in at the left and down to the water.', 2.9, 'start', italic=True, fill=SOFT)
label(240, 16.0, ['1 · IN HERE', 'a few steps up to the', 'platform, then down 11 feet'])
label(206, 16.0, ['2 · THE FIRST LANDING', '35 feet from stair to stair,', 'roofed only at the corners'], 202.5, -11.7)
label(155, 16.0, ['3 · DOWN, STOREY BY STOREY', '“about 11 feet 6 inches” floor to', 'floor; every fifth step double width'], 153, -22.9)
label(98, 16.0, ['4 · THE OCTAGONAL WELL', '“fully 53 feet” from its frieze down. In', '1874 the winter water stood here'], 48, -42)
label(31, 16.0, ['5 · THE DRAW-WELL', 'the water “drawn up in', 'skins, by bullocks”'], 11, -42)
# scale bars
sx, sy = X(253.6), 95.2
o.append(f'<line x1="{sx:.2f}" y1="{sy}" x2="{sx + 100 * S:.2f}" y2="{sy}" stroke="{INK}" stroke-width="0.4"/>')
for v in (0, 50, 100):
    o.append(f'<line x1="{sx + v * S:.2f}" y1="{sy - 1.2}" x2="{sx + v * S:.2f}" y2="{sy + 1.2}" stroke="{INK}" stroke-width="0.4"/>')
    text(o, sx + v * S, sy + 3.9, f'{v} ft', 2.4, 'middle', fill=INK)
mx = sx + 120 * S
o.append(f'<line x1="{mx:.2f}" y1="{sy}" x2="{mx + 30 / 0.3048 * S:.2f}" y2="{sy}" stroke="{INK}" stroke-width="0.4"/>')
for v in (0, 10, 20, 30):
    o.append(f'<line x1="{mx + v / 0.3048 * S:.2f}" y1="{sy - 1.2}" x2="{mx + v / 0.3048 * S:.2f}" y2="{sy + 1.2}" stroke="{INK}" stroke-width="0.4"/>')
    text(o, mx + v / 0.3048 * S, sy + 3.9, f'{v} m', 2.4, 'middle', fill=INK)
text(o, W - 0.5, 5.0, 'After H. Cousens’s section and James Burgess’s measurements, 1905.', 2.5, 'end', fill=SOFT)
text(o, W - 0.5, 9.0, 'Figures 5 feet tall. Drawing: The World Post', 2.5, 'end', fill=SOFT)
text(o, 0.5, GY - 1.4, 'SOUTH', 2.4, 'start', fam='Oswald', weight=600, fill=SOFT, ls=0.4)
text(o, W - 0.5, GY - 1.4, 'NORTH', 2.4, 'end', fam='Oswald', weight=600, fill=SOFT, ls=0.4)
finish(o, sys.argv[1], 'p07_section')
