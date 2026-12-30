"""Issue 008 · page 10: six tower stations on the plains and their rays to Peak XV, with the six answers on one height scale.
Numbers from Burrard and Hayden, A Sketch of the Geography and Geology of the Himalaya Mountains and Tibet (Calcutta, 1907), Table IX,
p. 26 (page image read in ledger V2 Q2b): station, year, station height, distance in miles, height with no correction for refraction,
Waugh's height (coefficients 0.07 to 0.08), and the height with one assumed coefficient (0.0645) for all six plains stations.
The towers' true positions are not in our sources: they are drawn in a row, in the table's order, and the drawing is not to scale.
Today's height: 8,848.86 m (China and Nepal, 2020) = 29,031.7 ft. Usage: p10_rays.py out.svg (SIZE=WxH in mm)."""
import sys
from common import *

import os
PART = os.environ.get('PART', 'fan')
W, H, o = start('206.67x86' if PART == 'fan' else '101.33x128')
o[2] = ''
T = [  # name, year, station height ft, miles, no refraction, Waugh, one coefficient
    ('Jirol', 1849, 220, 118.661, 30366, 28991.6, 29141),
    ('Mirzapur', 1849, 245, 108.876, 30165, 29005.3, 29135),
    ('Janjpati', 1849, 255, 108.362, 30141, 29001.8, 29117),
    ('Ladnia', 1849, 235, 108.861, 30171, 28998.6, 29144),
    ('Harpur', 1849, 219, 111.523, 30221, 29026.1, 29146),
    ('Minai', 1850, 228, 113.761, 30282, 28990.4, 29160),
]
assert abs(sum(r[5] for r in T) / 6 - 29002.3) < 0.05

if PART == 'fan':
    # ---------- the scene
    GY = 70.0                     # the plain, near
    HY = 39.0                     # the foot of the mountains, far
    SX, SY = 112.0, 9.5          # the summit of Peak XV
    # far range: a long low line of snow peaks, Peak XV the highest point drawn
    rng = [(14, HY), (24, HY - 5), (32, HY - 3), (40, HY - 9), (48, HY - 6), (58, HY - 14), (66, HY - 12), (76, HY - 18), (86, HY - 16),
           (98, HY - 20), (SX, SY + 0.0), (120, HY - 17.5), (126, HY - 14.5), (133, HY - 18), (141, HY - 14), (148, HY - 15.5), (158, HY - 12), (168, HY - 14),
           (178, HY - 7), (188, HY - 9), (196, HY - 4), (204, HY)]
    o.append(f'<path d="M{P(rng)} Z" fill="{CRUMB}" stroke="{SOFT}" stroke-width="0.35"/>')
    # snow lines on the range: short strokes below each crest
    for (x0, y0), (x1, y1), (x2, y2) in zip(rng, rng[1:], rng[2:]):
        if y1 < y0 and y1 < y2 and y1 < HY - 8:
            o.append(f'<path d="M{x1 - 3.2:.2f},{y1 + 5:.2f} L{x1 - 1.2:.2f},{y1 + 3.4:.2f} L{x1:.2f},{y1 + 5.2:.2f} L{x1 + 1.4:.2f},{y1 + 3.6:.2f} L{x1 + 3.6:.2f},{y1 + 5.4:.2f}" fill="none" stroke="{PALE}" stroke-width="0.3"/>')
    # the plain
    o.append(f'<rect x="2" y="{HY:.2f}" width="203" height="{GY - HY + 18:.2f}" fill="#fff"/>')
    o.append(f'<line x1="2" y1="{HY:.2f}" x2="205" y2="{HY:.2f}" stroke="{SOFT}" stroke-width="0.3"/>')
    for i, yy in enumerate((44.5, 50.5, 57, 63.5)):
        o.append(f'<line x1="{12 + i * 6}" y1="{yy}" x2="{195 - i * 6}" y2="{yy}" stroke="{GRAVEL}" stroke-width="0.25" stroke-dasharray="{3 + i * 2},{2 + i}"/>')
    o.append(f'<line x1="2" y1="{GY:.2f}" x2="205" y2="{GY:.2f}" stroke="{SOFT}" stroke-width="0.35"/>')

    # the towers, and their rays
    XS = [20 + i * 33.3 for i in range(6)]
    def tower(x, y):
        h, b, t = 13.0, 5.2, 3.4
        o.append(f'<path d="M{x - b/2:.2f},{y:.2f} L{x - t/2:.2f},{y - h:.2f} L{x + t/2:.2f},{y - h:.2f} L{x + b/2:.2f},{y:.2f} Z" fill="{CLAY}" stroke="{SOFT}" stroke-width="0.3"/>')
        for k in range(4):
            yy = y - 2.4 - k * 3.0
            o.append(f'<line x1="{x - b/2 + 0.35 + k*0.22:.2f}" y1="{yy:.2f}" x2="{x + b/2 - 0.35 - k*0.22:.2f}" y2="{yy:.2f}" stroke="{GRAVEL}" stroke-width="0.2"/>')
        o.append(f'<rect x="{x - 0.45:.2f}" y="{y - 7.6:.2f}" width="0.9" height="1.6" fill="{SOFT}"/>')
        o.append(f'<rect x="{x - t/2 - 0.5:.2f}" y="{y - h - 0.7:.2f}" width="{t + 1.0:.2f}" height="0.7" fill="{SOFT}"/>')
        # the observing tent on top
        o.append(f'<path d="M{x - 1.5:.2f},{y - h - 0.7:.2f} L{x:.2f},{y - h - 3.0:.2f} L{x + 1.5:.2f},{y - h - 0.7:.2f} Z" fill="#fff" stroke="{SOFT}" stroke-width="0.25"/>')
        return x, y - h - 2.0
    for i, (x, r) in enumerate(zip(XS, T)):
        tx, ty = tower(x, GY)
        o.append(f'<line x1="{tx:.2f}" y1="{ty:.2f}" x2="{SX:.2f}" y2="{SY:.2f}" stroke="{RED}" stroke-width="0.32" stroke-dasharray="1.6,0.9"/>')
        name, yr, sh, mi, raw, wa, one = r
        text(o, x, GY + 4.6, name.upper(), 2.7, 'middle', 'Oswald', 500, INK, ls=0.4)
        text(o, x, GY + 8.2, f'{yr} · {mi:.1f} miles', 2.7, 'middle', 'Newsreader', 400, SOFT, italic=True)
        text(o, x, GY + 12.6, f'{wa:,.1f} ft', 3.4, 'middle', 'Oswald', 500, INK, ls=0.2)
    # the summit marker and label
    o.append(f'<circle cx="{SX:.2f}" cy="{SY:.2f}" r="0.9" fill="{RED}"/>')
    text(o, SX + 3.0, SY - 3.0, 'PEAK XV', 3.2, 'start', 'Oswald', 600, INK, ls=0.6, halo=True, hw=0.8)
    text(o, SX + 3.0, SY + 0.8, 'average of the six: 29,002 ft', 2.8, 'start', 'Newsreader', 400, INK, italic=True, halo=True, hw=0.8)
    # title
    text(o, 2.5, 5.2, 'SIX TOWERS, ONE PEAK', 3.6, 'start', 'Oswald', 600, INK, ls=0.6)
    text(o, 2.5, 9.2, 'Sights taken from the plains in 1849 and 1850.', 2.7, 'start', 'Newsreader', 400, SOFT, italic=True)
    text(o, 2.5, 12.8, 'Not to scale: the peak was 108 to 119 miles', 2.7, 'start', 'Newsreader', 400, SOFT, italic=True)
    text(o, 2.5, 16.4, 'away, and nobody at the towers knew it was the highest.', 2.7, 'start', 'Newsreader', 400, SOFT, italic=True)
    text(o, 204.5, GY + 18.6, 'Under each tower: the year, its distance from the peak, and Waugh’s answer. The towers are drawn in a row, not in their real places.',
         2.6, 'end', 'Newsreader', 400, SOFT, italic=True)

else:
    # ---------- the six answers, on one height scale
    AX, Y0, Y1, F0, F1 = 17.0, 101.0, 31.0, 28900.0, 30400.0
    def fy(f): return Y0 - (f - F0) / (F1 - F0) * (Y0 - Y1)
    text(o, 1.0, 5.2, 'SIX ANSWERS TO ONE QUESTION', 3.4, 'start', 'Oswald', 600, INK, ls=0.5)
    text(o, 1.0, 9.6, 'How high is Peak XV? Each mark is one', 2.4, 'start', 'Newsreader', 400, SOFT, italic=True)
    text(o, 1.0, 12.8, 'tower’s answer, worked out three ways.', 2.4, 'start', 'Newsreader', 400, SOFT, italic=True)
    for f in (29000, 29500, 30000):
        o.append(f'<line x1="{AX:.2f}" y1="{fy(f):.2f}" x2="100" y2="{fy(f):.2f}" stroke="{GRAVEL}" stroke-width="0.25" stroke-dasharray="1.2,0.9"/>')
        text(o, AX - 1.4, fy(f) + 0.9, f'{f:,} ft', 2.3, 'end', 'Oswald', 400, SOFT)
    o.append(f'<line x1="{AX:.2f}" y1="{fy(F0):.2f}" x2="{AX:.2f}" y2="{fy(F1):.2f}" stroke="{SOFT}" stroke-width="0.3"/>')
    COLS = [(34.0, 4, ['Worked out with', 'no allowance for', 'the bending of light'], INK),
            (60.0, 5, ['Waugh’s answers,', 'each with its own', 'allowance (1856)'], INK),
            (86.0, 6, ['Burrard’s, with', 'one allowance for', 'all six (1907)'], INK)]
    for cx, k, lab, col in COLS:
        vals = [r[k] for r in T]
        for j, v in enumerate(vals):
            x = cx - 6.25 + j * 2.5
            o.append(f'<line x1="{x - 1.0:.2f}" y1="{fy(v):.2f}" x2="{x + 1.0:.2f}" y2="{fy(v):.2f}" stroke="{col}" stroke-width="0.8"/>')
        lo, hi = min(vals), max(vals)
        o.append(f'<line x1="{cx + 8.2:.2f}" y1="{fy(lo):.2f}" x2="{cx + 8.2:.2f}" y2="{fy(hi):.2f}" stroke="{SOFT}" stroke-width="0.25"/>')
        for i, s in enumerate(lab):
            text(o, cx, 106.5 + i * 3.0, s, 2.2, 'middle', 'Newsreader', 400, INK, italic=(i > 0))
        rng_ft = round(hi - lo)
        text(o, cx, fy(lo) + 4.4 if k == 5 else fy(hi) - 2.2, f'{lo:,.0f}–{hi:,.0f}', 2.2, 'middle', 'Oswald', 400, SOFT, halo=True)
    # the published figure and today's
    o.append(f'<line x1="{AX:.2f}" y1="{fy(29002):.2f}" x2="100" y2="{fy(29002):.2f}" stroke="{RED}" stroke-width="0.3"/>')
    text(o, 100.0, fy(29002) + 3.4, '29,002 ft, printed in 1856', 2.15, 'end', 'Newsreader', 400, RED, italic=True, halo=True)
    for i, s in enumerate(('Light bends in the thick air of the', 'plains and lifts a distant peak. Until', 'that was allowed for, every answer', 'from the towers was over 30,000 feet.')):
        text(o, 46.5, fy(30330) + i * 2.9, s, 2.2, 'start', 'Newsreader', 400, SOFT, italic=True)
    text(o, 1.0, 126.0, 'Figures: Burrard and Hayden, 1907, Table IX.', 1.95, 'start', 'Newsreader', 400, SOFT, italic=True)
finish(o, sys.argv[1], 'p10_rays')
