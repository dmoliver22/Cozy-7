"""Issue 008 page 9: sunrise crossing India on 15 August, by the one clock the whole country keeps. 150 x 146 mm.
Outline: India as India claims it, Natural Earth 5.1.1, India point of view (public domain), as on the big map; same projection,
Lambert conformal conic (12 and 30 N), at 1:26,500,000. The half-hour lines are our calculation: NOAA's sunrise equations with the
Sun's declination and the equation of time for 15 August (the same to the minute in 2027, 2030 and 2035), sea-level horizon
(-0.833 degrees), IST = UTC + 5.30. The three times are those of p09_small.py: east tip (27.995 N 97.362 E) 4.30, New Delhi 5.50,
west tip (23.613 N 68.143 E) 6.33 (rounded to the nearest minute). Usage: p09_sunrise.py out.svg (SIZE=WxH in mm)."""
import json, math, os, sys
from common import *
OUT = sys.argv[1]
W, H, o = start('150x146'); del o[2]
SCR = '/tmp/claude-0/s/504754327388/scratchpad'
V5 = f'{SCR}/issue008/dl-V5/map'
R = 6371.0
p1, p2, p0, l0 = map(math.radians, (12.0, 30.0, 22.0, 82.5))
n = math.log(math.cos(p1) / math.cos(p2)) / math.log(math.tan(math.pi/4 + p2/2) / math.tan(math.pi/4 + p1/2))
F = math.cos(p1) * math.tan(math.pi/4 + p1/2) ** n / n
rho0 = R * F / math.tan(math.pi/4 + p0/2) ** n
K = 1 / 26.5
def pr(lat, lon):
    rho = R * F / math.tan(math.pi/4 + math.radians(lat)/2) ** n
    t = n * (math.radians(lon) - l0)
    return 74.5 + rho * math.sin(t) * K, 84.5 - (rho0 - rho * math.cos(t)) * K
# the Sun on 15 August, 00 h UTC (NOAA)
def sun(jd):
    T = (jd - 2451545.0) / 36525
    L = (280.46646 + T * (36000.76983 + 0.0003032 * T)) % 360; M = 357.52911 + T * (35999.05029 - 0.0001537 * T)
    e = 0.016708634 - T * 0.000042037
    m = math.radians(M)
    C = math.sin(m) * (1.914602 - 0.004817 * T) + math.sin(2*m) * 0.019993 + math.sin(3*m) * 0.000289
    om = math.radians(125.04 - 1934.136 * T)
    lam = math.radians(L + C - 0.00569 - 0.00478 * math.sin(om))
    eps = math.radians(23 + (26 + 21.448/60) / 60 - 0.0130042 * T + 0.00256 * math.cos(om))
    dec = math.asin(math.sin(eps) * math.sin(lam))
    y = math.tan(eps/2) ** 2; l = math.radians(L)
    eq = 4 * math.degrees(y*math.sin(2*l) - 2*e*math.sin(m) + 4*e*y*math.sin(m)*math.cos(2*l) - 0.5*y*y*math.sin(4*l) - 1.25*e*e*math.sin(2*m))
    return dec, eq
DEC, EQ = sun(2461632.5)                       # 15 August 2027, 00 h UTC
def ha(lat):
    f = math.radians(lat)
    return math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(f) * math.cos(DEC)) - math.tan(f) * math.tan(DEC)))
def rise(lat, lon): return 720 - 4 * (lon + ha(lat)) - EQ + 330          # minutes after midnight, IST
def lon_at(lat, t): return (720 - EQ + 330 - t) / 4 - ha(lat)
for nm, la, lo in (('east', 27.995, 97.362), ('delhi', 28.621, 77.215), ('west', 23.613, 68.143)):
    m = rise(la, lo); print(nm, f'{int(m//60)}.{m%60:04.1f}', file=sys.stderr)

g = json.load(open(f'{V5}/india_claimed.geojson'))
gs = [f['geometry'] for f in g['features']] if 'features' in g else [g['geometry']]
d = []
for ge in gs:
    for poly in ([ge['coordinates']] if ge['type'] == 'Polygon' else ge['coordinates']):
        pts, last = [], None
        for lo, la in poly[0]:
            q = pr(la, lo)
            if last is None or abs(q[0]-last[0]) + abs(q[1]-last[1]) > 0.18: pts.append(q); last = q
        if len(pts) > 3: d.append('M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z')
d = ' '.join(d)
o.append(f'<defs><clipPath id="ind"><path d="{d}"/></clipPath></defs>')
LATS = [2 + k * 0.5 for k in range(80)]
def edge(t): return [pr(la, lon_at(la, t)) for la in LATS]
BANDS = [(240, 300, '#ffffff'), (300, 330, CRUMB), (330, 360, CLAY), (360, 390, GRAVEL), (390, 450, PALE)]
o.append('<g clip-path="url(#ind)">')
for a, b, col in BANDS: o.append(f'<polygon points="{P(edge(a) + edge(b)[::-1])}" fill="{col}"/>')
o.append('</g>')
o.append(f'<path d="{d}" fill="none" stroke="{INK}" stroke-width="0.45"/>')
# the lines, a little past the coast at each end, with their times
def inside_span(t):
    xs = [la for la in LATS]; return xs
for t, lab, la0, la1, up in ((300, '5.00', 20.6, 28.2, 0), (330, '5.30', 15.4, 36.1, 0), (360, '6.00', 8.7, 35.6, 0), (390, '6.30', 21.9, 25.4, 1)):
    pts = [pr(la0 + (la1 - la0) * k / 40, lon_at(la0 + (la1 - la0) * k / 40, t)) for k in range(41)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{RED}" stroke-width="0.55"/>')
    x, y = pts[-1] if up else pts[0]
    text(o, x, y - 1.6 if up else y + 4.6, lab, 4.0, 'middle', fam='Oswald', weight=600, fill=RED)
def clock(cx, cy, r, hh, mm, head, sub, t1, t2):
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="0.7"/>')
    for k in range(60):
        a = math.radians(k * 6); r1 = r - (2.2 if k % 5 == 0 else 1.0)
        o.append(f'<line x1="{cx + r1*math.sin(a):.2f}" y1="{cy - r1*math.cos(a):.2f}" x2="{cx + (r-0.4)*math.sin(a):.2f}" y2="{cy - (r-0.4)*math.cos(a):.2f}" stroke="{INK}" stroke-width="{0.5 if k % 5 == 0 else 0.18}"/>')
    for h in (12, 3, 6, 9):
        a = math.radians(h * 30); text(o, cx + (r - 4.8) * math.sin(a), cy - (r - 4.8) * math.cos(a) + 1.3, str(h), 3.6, 'middle', fam='Oswald', weight=500, fill=SOFT)
    ah = math.radians((hh % 12 + mm / 60) * 30); am = math.radians(mm * 6)
    o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + r*0.5*math.sin(ah):.2f}" y2="{cy - r*0.5*math.cos(ah):.2f}" stroke="{INK}" stroke-width="1.4"/>')
    o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + r*0.8*math.sin(am):.2f}" y2="{cy - r*0.8*math.cos(am):.2f}" stroke="{RED}" stroke-width="0.8"/><circle cx="{cx}" cy="{cy}" r="1.1" fill="{INK}"/>')
    text(o, cx, cy - r - 6.6, head, 2.9, 'middle', fam='Oswald', weight=600, ls=0.45)
    text(o, cx, cy - r - 2.6, sub, 2.9, 'middle', italic=True, fill=SOFT)
    text(o, cx, cy + r + 8.0, t1, 7.4, 'middle', fam='Oswald', weight=600, fill=RED)
    text(o, cx, cy + r + 12.2, t2, 2.8, 'middle', italic=True)
def lead(la, lo, *pts):
    x, y = pr(la, lo)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.1" fill="{RED}" stroke="#fff" stroke-width="0.3"/><polyline points="{x:.2f},{y:.2f} {P(pts)}" fill="none" stroke="{RED}" stroke-width="0.35"/>')
lead(28.621, 77.215, (105.0, 29.6))
clock(117, 23.0, 12.8, 5, 50, 'NEW DELHI', 'the capital', '5.50 a.m.', 'sunset 7.01 p.m.')
lead(27.995, 97.362, (135.0, 75.0))
clock(135.6, 98, 12.8, 4, 30, 'THE EASTERN TIP', 'Arunachal Pradesh', '4.30 a.m.', 'sunset 5.40 p.m.')
lead(23.613, 68.143, (15.0, 89.0))
clock(14.6, 112, 12.8, 6, 33, 'THE WESTERN TIP', 'Kutch, Gujarat', '6.33 a.m.', 'sunset 7.31 p.m.')
text(o, 0.5, 4.2, 'SUNRISE ON INDEPENDENCE DAY', 3.4, 'start', fam='Oswald', weight=600, fill=RED, ls=0.5)
for k, s_ in enumerate(('The red lines join the places where the', 'sun comes up at the same time on 15 August.', 'The paler the ground, the earlier.')): text(o, 0.5, 9.0 + k * 3.9, s_, 2.95, 'start', italic=True)
finish(o, OUT, 'p09_sunrise')
