"""Page 14: the nights of May 2027 in Reykjavik, one bar a night, from 9 in the evening to 6 in the morning. Black: dark (sun more than 6 degrees down). Tint: sun down, still light.
NOAA solar equations; checked against research_notes/verify-regulars.md, part 4. 93 x 70 mm.  python3 -P art/n14_night.py images"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from engrave import *
from datetime import datetime, timedelta
OUT = sys.argv[1]; LAT, LON = 64.1411, -21.9436
def alt(t):
    jd = (t - datetime(2000, 1, 1, 12)).total_seconds() / 86400; T = jd / 36525; r = math.radians
    L = (280.46646 + T * (36000.76983 + T * .0003032)) % 360; M = 357.52911 + T * (35999.05029 - .0001537 * T); e = .016708634 - T * .000042037
    C = math.sin(r(M)) * (1.914602 - T * .004817) + math.sin(r(2 * M)) * .019993 + math.sin(r(3 * M)) * .000289; om = 125.04 - 1934.136 * T; lam = L + C - .00569 - .00478 * math.sin(r(om))
    ep = 23.439291 - .0130042 * T + .00256 * math.cos(r(om)); dec = math.asin(math.sin(r(ep)) * math.sin(r(lam))); y = math.tan(r(ep / 2)) ** 2
    eq = 4 * math.degrees(y * math.sin(2 * r(L)) - 2 * e * math.sin(r(M)) + 4 * e * y * math.sin(r(M)) * math.cos(2 * r(L)) - .5 * y * y * math.sin(4 * r(L)) - 1.25 * e * e * math.sin(2 * r(M)))
    ha = r(((t.hour * 60 + t.minute + t.second / 60 + eq + 4 * LON) / 4) - 180); return math.degrees(math.asin(math.sin(r(LAT)) * math.sin(dec) + math.cos(r(LAT)) * math.cos(dec) * math.cos(ha)))
rows = []
for day in range(1, 32):
    t0 = datetime(2027, 5, day, 21); s = [(k, alt(t0 + timedelta(minutes=k))) for k in range(0, 541)]
    down = [k for k, a in s if a < -.833]; dark = [k for k, a in s if a < -6]; rows.append((day, down[0], down[-1], dark[0] if dark else None, dark[-1] if dark else None))
f = lambda k: (datetime(2027, 1, 1, 21) + timedelta(minutes=k)).strftime('%H:%M') if k is not None else '-'
for r in rows: print(r[0], *[f(k) for k in r[1:]])
W, H, X0 = 99.3, 66.0, 11.0; o = []; bw = (W - X0) / 31; Y = lambda k: H * k / 540
for h in range(0, 10, 3): o.append(line([(0 if h else 0, Y(h * 60)), (W, Y(h * 60))], .18, INK))
for day, a, b, c, e in rows:
    x = X0 + (day - 1) * bw; o.append(f'<rect x="{x + .2:.2f}" y="{Y(a):.2f}" width="{bw - .4:.2f}" height="{Y(b - a):.2f}" fill="#cfcac0"/>')
    if c is not None: o.append(f'<rect x="{x + .2:.2f}" y="{Y(c):.2f}" width="{bw - .4:.2f}" height="{max(.25, Y(e - c)):.2f}" fill="{INK}"/>')
open(f'{OUT}/n14-night.svg', 'w').write(svg(W, H, o).replace('viewBox="0 0 99.3 66.0"', 'viewBox="0 -1 99.3 71"'))
