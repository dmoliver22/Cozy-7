"""Annual rainfall at Armagh and at Valentia Observatory, 1850 to 2010, from the homogenised Island of Ireland precipitation series
(Noone and others, 2016), as two panels on one scale with a ten-year running average. Default 101.33 x 133 mm; env SIZE=WxH.
python3 -I rainfall.py data.csv out.svg"""
import sys, os, csv; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
W, H, o = start('101.33x133')
t = lambda *a, **k: text(o, *a, **k)
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf-8'))]
years = [int(r['year']) for r in rows]
series = [('ARMAGH OBSERVATORY, ARMAGH', [float(r['armagh_annual_rain_mm']) for r in rows]),
          ('VALENTIA OBSERVATORY, KERRY', [float(r['valentia_annual_rain_mm']) for r in rows])]
X0, X1 = 13.0, 96.5
YMAX = 2500.0
def running(v, n=10):
    out = []
    for i in range(len(v)):
        a, b = i - n // 2, i - n // 2 + n
        out.append(sum(v[a:b]) / n if a >= 0 and b <= len(v) else None)
    return out
panels = [(14.5, 59.5), (77.5, 122.5)]
for (title, v), (top, bot) in zip(series, panels):
    def X(y): return X0 + (y - years[0]) / (years[-1] - years[0]) * (X1 - X0)
    def Y(mm): return bot - mm / YMAX * (bot - top)
    for g in range(0, 2501, 500):
        o.append(f'<line x1="{X0}" y1="{Y(g):.2f}" x2="{X1}" y2="{Y(g):.2f}" stroke="{PALE if g else INK}" stroke-width="{0.2 if g else 0.35}"/>')
        t(X0 - 1.2, Y(g) + 0.7, f'{g:,}', 1.9, 'end', 'Oswald', 400, SOFT)
    for yr in range(1850, 2011, 25):
        o.append(f'<line x1="{X(yr):.2f}" y1="{bot:.2f}" x2="{X(yr):.2f}" y2="{bot+1.0:.2f}" stroke="{INK}" stroke-width="0.3"/>')
        t(X(yr), bot + 3.2, str(yr), 1.9, 'middle', 'Oswald', 400, SOFT)
    mean = sum(v) / len(v)
    o.append(f'<line x1="{X0}" y1="{Y(mean):.2f}" x2="{X1}" y2="{Y(mean):.2f}" stroke="{SOFT}" stroke-width="0.25" stroke-dasharray="0.6 0.8"/>')
    o.append(f'<path d="M{P([(X(y), Y(m)) for y, m in zip(years, v)])}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    rm = running(v)
    pts = [(X(y), Y(m)) for y, m in zip(years, rm) if m is not None]
    o.append(f'<path d="M{P(pts)}" fill="none" stroke="{RED}" stroke-width="0.8"/>')
    t(X0, top - 2.6, title, 2.4, 'start', 'Oswald', 500, INK, ls=0.6)
    t(X1, top - 2.6, f'average {mean:,.0f} mm a year', 2.0, 'end', italic=True, fill=SOFT)
    o.append(f'<line x1="{X1-33.5:.2f}" y1="{top-3.3:.2f}" x2="{X1-27.5:.2f}" y2="{top-3.3:.2f}" stroke="{SOFT}" stroke-width="0.25" stroke-dasharray="0.6 0.8"/>')
    # the wettest year, named
    i = max(range(len(v)), key=lambda k: v[k])
    o.append(f'<circle cx="{X(years[i]):.2f}" cy="{Y(v[i]):.2f}" r="0.7" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    side = 'end' if X(years[i]) > (X0 + X1) / 2 else 'start'
    t(X(years[i]) + (-1.6 if side == 'end' else 1.6), Y(v[i]) - 0.6, f'{years[i]}: {v[i]:,.0f} mm', 1.9, side, italic=True, fill=INK)
    i = min(range(len(v)), key=lambda k: v[k])
    o.append(f'<circle cx="{X(years[i]):.2f}" cy="{Y(v[i]):.2f}" r="0.7" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    side = 'end' if X(years[i]) > (X0 + X1) / 2 else 'start'
    t(X(years[i]) + (-1.6 if side == 'end' else 1.6), Y(v[i]) + 3.0, f'{years[i]}: {v[i]:,.0f} mm', 1.9, side, italic=True, fill=INK)
    # the two lines named at their ends
    t(X1 + 0.8, Y(rm[-6]) + 0.7, 'ten-year', 1.8, 'start', 'Oswald', 500, RED) if False else None
# the key, once, under the top panel's title row
ky = 68.2
o.append(f'<line x1="{X0}" y1="{ky:.2f}" x2="{X0+6}" y2="{ky:.2f}" stroke="{INK}" stroke-width="0.3"/>')
t(X0 + 7.5, ky + 0.7, 'each year', 2.0, 'start', italic=True, fill=SOFT)
o.append(f'<line x1="{X0+26}" y1="{ky:.2f}" x2="{X0+32}" y2="{ky:.2f}" stroke="{RED}" stroke-width="0.8"/>')
t(X0 + 33.5, ky + 0.7, 'ten-year running average', 2.0, 'start', italic=True, fill=SOFT)
t(X0, 6.6, 'RAIN, YEAR BY YEAR: MILLIMETRES, ONE SCALE FOR BOTH', 2.4, 'start', 'Oswald', 500, RED, ls=0.6)
t(W - 4, H - 2.6, 'Data: the Island of Ireland precipitation series, Noone and others (2016). Drawn for this issue.', 1.7, 'end', italic=True, fill=PALE)
finish(o, sys.argv[2], 'rainfall')
