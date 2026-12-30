"""Issue 008 page 9: two small drawings, chosen by WHICH (env): 'rain' or 'clock'.

rain (101.33 x 25.5 mm): the months from June, the four monsoon months shaded, and below them a bar for the year's rain split at
  three-quarters. Source: MoSPI, Statistical Year Book India, ch. 34 "Rainfall": "more than 75 % of annual rainfall is received
  during the south-west monsoon season" (research_notes/V4, Question 3). The bar is drawn at 75 per cent.
clock (150 x 38 mm, for the strip on the pages 8-9 map): sunrise on 15 August by Indian Standard Time (UTC + 5.30) at India's
  eastern tip (27.995 N, 97.362 E), New Delhi (28.621 N, 77.215 E) and the western tip (23.613 N, 68.143 E), the tips being the
  extreme points of Natural Earth's India point-of-view outline. Our calculation: scripts M_clock.py with V4_almanac.py (NOAA
  algorithm, sea-level horizon): sunrise 04:30, 05:50 and 06:32; sunset 17:39, 19:00 and 19:30. Times set in Oswald 600 (the
  review found the display serif's 4 too thin to read).
  The same to the minute in 2027, 2030 and 2035.
"""
import math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL

OUT = sys.argv[1]
WHICH = os.environ.get('WHICH', 'rain')

if WHICH == 'rain':
    W, H, o = start('101.33x25.5')
    del o[2]
    MONTHS = ['JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC', 'JAN', 'FEB', 'MAR', 'APR', 'MAY']
    x0, cw, y0, ch = 0.5, (W - 1.0) / 12, 5.2, 7.0
    text(o, x0, 3.4, 'THE YEAR, FROM JUNE', 2.3, 'start', 'Oswald', 500, SOFT, ls=0.5)
    for i, m in enumerate(MONTHS):
        fill = CLAY if i < 4 else '#fff'
        o.append(f'<rect x="{x0 + i*cw:.2f}" y="{y0:.2f}" width="{cw:.2f}" height="{ch:.2f}" fill="{fill}" stroke="{PALE}" stroke-width="0.25"/>')
        text(o, x0 + (i + 0.5) * cw, y0 + ch / 2 + 0.95, m, 2.3, 'middle', 'Oswald', 500 if i < 4 else 400, INK if i < 4 else SOFT, ls=0.2)
    o.append(f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{4*cw:.2f}" height="{ch:.2f}" fill="none" stroke="{INK}" stroke-width="0.45"/>')
    # the year's rain
    by, bh = 17.0, 7.0
    split = x0 + 0.75 * (W - 1.0)
    text(o, x0, by - 1.4, 'THE YEAR’S RAIN', 2.3, 'start', 'Oswald', 500, SOFT, ls=0.5)
    o.append(f'<rect x="{x0:.2f}" y="{by:.2f}" width="{split - x0:.2f}" height="{bh:.2f}" fill="{RED}"/>')
    o.append(f'<rect x="{split:.2f}" y="{by:.2f}" width="{W - 0.5 - split:.2f}" height="{bh:.2f}" fill="#fff" stroke="{PALE}" stroke-width="0.25"/>')
    text(o, x0 + 2.0, by + bh / 2 + 0.95, 'FROM JUNE TO SEPTEMBER: ABOUT THREE-QUARTERS', 2.35, 'start', 'Oswald', 500, '#fff', ls=0.3)
    text(o, (split + W - 0.5) / 2, by + bh / 2 + 0.95, 'THE REST', 2.3, 'middle', 'Oswald', 400, SOFT, ls=0.3)
    # the bracket: four months against three-quarters
    o.append(f'<path d="M{x0 + 4*cw:.2f},{y0 + ch + 0.6:.2f} L{split:.2f},{by - 0.6:.2f}" fill="none" stroke="{INK}" stroke-width="0.25" stroke-dasharray="0.8,0.6"/>')
    text(o, W - 0.5, by - 1.4, 'for India as a whole', 2.2, 'end', 'Newsreader', 400, SOFT, italic=True)
    finish(o, OUT, 'p09_rain')
else:
    W, H, o = start('150x38')
    del o[2]
    text(o, W / 2, 3.2, 'SUNRISE ON 15 AUGUST, BY THE SAME CLOCK', 2.4, 'middle', 'Oswald', 500, INK, ls=0.6)
    def clock(cx, cy, r, hh, mm, head, sub, t1, t2):
        o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="{r:.2f}" fill="{SAND}" stroke="{INK}" stroke-width="0.55"/>')
        for k in range(60):
            a = math.radians(k * 6)
            r1 = r - (1.9 if k % 5 == 0 else 0.9)
            o.append(f'<line x1="{cx + r1*math.sin(a):.2f}" y1="{cy - r1*math.cos(a):.2f}" x2="{cx + (r-0.35)*math.sin(a):.2f}" y2="{cy - (r-0.35)*math.cos(a):.2f}" stroke="{INK}" stroke-width="{0.45 if k % 5 == 0 else 0.18}"/>')
        for h in (12, 3, 6, 9):
            a = math.radians(h * 30)
            text(o, cx + (r - 4.0) * math.sin(a), cy - (r - 4.0) * math.cos(a) + 1.1, str(h), 3.0, 'middle', 'Oswald', 500, SOFT, halo=False)
        ah = math.radians((hh % 12 + mm / 60) * 30); am = math.radians(mm * 6)
        o.append(f'<line x1="{cx:.2f}" y1="{cy:.2f}" x2="{cx + r*0.5*math.sin(ah):.2f}" y2="{cy - r*0.5*math.cos(ah):.2f}" stroke="{INK}" stroke-width="1.1"/>')
        o.append(f'<line x1="{cx:.2f}" y1="{cy:.2f}" x2="{cx + r*0.78*math.sin(am):.2f}" y2="{cy - r*0.78*math.cos(am):.2f}" stroke="{RED}" stroke-width="0.6"/>')
        o.append(f'<circle cx="{cx:.2f}" cy="{cy:.2f}" r="0.9" fill="{INK}"/>')
        tx = cx + r + 2.6
        text(o, tx, cy - 6.6, head, 2.5, 'start', 'Oswald', 500, INK, ls=0.4)
        text(o, tx, cy - 3.4, sub, 2.4, 'start', 'Newsreader', 400, SOFT, italic=True)
        text(o, tx, cy + 2.6, t1, 5.2, 'start', 'Oswald', 600, RED, ls=0.2)
        text(o, tx, cy + 6.2, t2, 2.4, 'start', 'Newsreader', 400, INK, italic=True)
    step = W / 3
    clock(11.0, 20.5, 10.5, 4, 30, 'THE EASTERN TIP', 'Arunachal Pradesh', '4.30 a.m.', 'sunset 5.40 p.m.')
    clock(11.0 + step, 20.5, 10.5, 5, 50, 'NEW DELHI', 'the capital', '5.50 a.m.', 'sunset 7.01 p.m.')
    clock(11.0 + 2 * step, 20.5, 10.5, 6, 33, 'THE WESTERN TIP', 'Kutch, Gujarat', '6.33 a.m.', 'sunset 7.31 p.m.')
    text(o, W / 2, H - 1.2, 'Our calculation, for a level horizon, Indian Standard Time', 2.0, 'middle', 'Newsreader', 400, SOFT, italic=True)
    finish(o, OUT, 'p09_clock')
