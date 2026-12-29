"""Issue 007 page 8: Peru cut through, from the Pacific at Callao over the Ticlio pass to La Oroya, then through Tarma and
La Merced to the Ucayali at Atalaya. Heights: geoprep/peru_prep.py (GeoNames 'dem' heights, inverse-distance, smoothed over
3 km; CC BY 4.0). Spot heights on the labels are GeoNames' own for each place, rounded to the nearest 10 m; the pass is
GeoNames' survey point Señal Ticlio Bajo (4,810 m). Heights are exaggerated 20 times. The three regions are drawn roughly.
Run: python3 p08_section.py out.svg  (render at 312 x 104)"""
import json, os, sys
from common import INK, RED, SOFT, PALE, SAND, CLAY, GRAVEL, start, text, finish, P
SEC = os.environ.get('SEC', '/tmp/claude-0/s/504754327388/scratchpad/issue007/geo2/section.json')
d = json.load(open(SEC, encoding='utf-8'))
prof, marks = d['profile'], dict(d['marks'])
W, H, o = start('312x104')
del o[2]
L = prof[-1][0]
PX0, PX1, BASE = 24.0, 292.0, 84.0
KX = (PX1 - PX0) / L                       # mm per km
KZ = KX / 1000 * 20                        # mm per metre, heights x20
def X(km): return PX0 + km * KX
def Y(m): return BASE - m * KZ
text(o, 4, 6.5, 'PERU, CUT THROUGH', size=3.6, fam='Oswald', weight=600, ls=0.4)
text(o, 4, 11.2, f'From the Pacific at Callao, over the Andes, down to the Ucayali, a river of the Amazon: {round(L)} km in a line', size=2.7, italic=True, fill=SOFT)
# height grid, labelled on the right
for m in range(1000, 5001, 1000):
    y = Y(m)
    o.append(f'<line x1="{PX0:.2f}" y1="{y:.2f}" x2="{PX1:.2f}" y2="{y:.2f}" stroke="{GRAVEL}" stroke-width="0.18" stroke-dasharray="1,1"/>')
    text(o, PX1 + 2, y + 0.8, f'{m:,} m', size=2.2, fam='Oswald', weight=400, fill=SOFT)
text(o, PX1 + 2, Y(0) + 0.8, 'sea level', size=2.2, fam='Oswald', weight=400, fill=SOFT)
# the ground, coloured by height like the map
pts = [(X(k), Y(m)) for k, m in prof]
ground = pts + [(X(L), BASE + 3), (X(0), BASE + 3)]
o.append(f'<clipPath id="g"><polygon points="{P(ground)}"/></clipPath>')
o.append('<defs><pattern id="dots" width="1.2" height="1.2" patternUnits="userSpaceOnUse"><circle cx="0.6" cy="0.6" r="0.18" fill="#6b665c"/></pattern></defs>')
o.append('<g clip-path="url(#g)">')
for lo, hi, col in ((-100, 500, SAND), (500, 1500, CLAY), (1500, 3000, GRAVEL), (3000, 4500, PALE), (4500, 7000, PALE)):
    o.append(f'<rect x="{PX0-1:.2f}" y="{Y(hi):.2f}" width="{PX1-PX0+2:.2f}" height="{Y(lo)-Y(hi):.2f}" fill="{col}"/>')
o.append(f'<rect x="{PX0-1:.2f}" y="{Y(7000):.2f}" width="{PX1-PX0+2:.2f}" height="{Y(4500)-Y(7000):.2f}" fill="url(#dots)"/>')
o.append('</g>')
o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
o.append(f'<line x1="{PX0:.2f}" y1="{BASE+3:.2f}" x2="{PX1:.2f}" y2="{BASE+3:.2f}" stroke="{INK}" stroke-width="0.3"/>')
# the sea
o.append(f'<path d="M4,{BASE:.2f} L{PX0:.2f},{BASE:.2f}" stroke="{SOFT}" stroke-width="0.3"/>')
for k in range(4):
    y = BASE + 1.2 + k * 1.2
    o.append(f'<path d="M5,{y:.2f} ' + ' '.join(f'q0.75,-0.5 1.5,0 t1.5,0' for _ in range(int((PX0 - 6) / 3))) + f'" fill="none" stroke="{PALE}" stroke-width="0.2"/>')
text(o, 4, BASE - 2.2, 'PACIFIC', size=2.3, fam='Oswald', weight=500, fill=SOFT, ls=0.5)
# km along the foot
for k in range(0, int(L) + 1, 100):
    x = X(k)
    o.append(f'<line x1="{x:.2f}" y1="{BASE+3:.2f}" x2="{x:.2f}" y2="{BASE+4.4:.2f}" stroke="{INK}" stroke-width="0.25"/>')
    text(o, x, BASE + 7.0, f'{k} km' if k == 0 else str(k), size=2.1, fam='Oswald', weight=400, fill=SOFT, anchor='middle')
# the three regions, roughly
for a, b, name in ((0, 42, 'THE COAST'), (46, 238, 'THE MOUNTAINS'), (242, L, 'THE FOREST')):
    x0, x1 = X(a) + 0.4, X(b) - 0.4; y = BASE + 11.5
    o.append(f'<path d="M{x0:.2f},{y-1.4:.2f} L{x0:.2f},{y:.2f} L{x1:.2f},{y:.2f} L{x1:.2f},{y-1.4:.2f}" fill="none" stroke="{INK}" stroke-width="0.3"/>')
    text(o, (x0 + x1) / 2, y + 4.0, name, size=2.6, fam='Oswald', weight=600, anchor='middle', ls=0.6)
# places: (name, height label, label height above the ground in mm, anchor, dx)
PL = [('Callao', 'sea level', 9.0, 'end', -0.8), ('Lima', 'about 150 m', 16.0, 'start', 0.8), ('Chosica', 'about 830 m', 19.0, 'start', 0.8),
      ('Matucana', 'about 2,470 m', 8.0, 'end', -0.8), ('Ticlio', '', 0, 'middle', 0), ('La Oroya', 'about 3,770 m', 7.5, 'start', 0.8),
      ('Tarma', 'about 3,060 m', 11.0, 'start', 0.8), ('La Merced', 'about 750 m', 9.0, 'start', 0.8),
      ('Puerto Bermúdez', 'about 250 m', 9.0, 'middle', 0), ('Atalaya', 'about 230 m', 9.0, 'end', 0)]
zat = lambda km: min(prof, key=lambda p: abs(p[0] - km))[1]
for name, hl, up, anc, dx in PL:
    km = marks[name]; x = X(km); y = Y(zat(km))
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.7" fill="{RED}" stroke="#fff" stroke-width="0.2"/>')
    if name == 'Ticlio': continue
    ty = y - up
    o.append(f'<line x1="{x:.2f}" y1="{y-0.8:.2f}" x2="{x:.2f}" y2="{ty+1.0:.2f}" stroke="{SOFT}" stroke-width="0.2"/>')
    text(o, x + dx, ty - 2.6, name.upper(), size=2.35, fam='Oswald', weight=600, anchor=anc, ls=0.3)
    text(o, x + dx, ty, hl, size=2.3, italic=True, fill=SOFT, anchor=anc)
# the pass
x, y = X(marks['Ticlio']), Y(zat(marks['Ticlio']))
o.append(f'<line x1="{x:.2f}" y1="{y-0.8:.2f}" x2="{x:.2f}" y2="{y-6.0:.2f}" stroke="{SOFT}" stroke-width="0.2"/>')
text(o, x, y - 10.2, 'THE TICLIO PASS', size=2.6, fam='Oswald', weight=600, anchor='middle', ls=0.3)
text(o, x, y - 7.2, 'about 4,800 m', size=2.4, italic=True, fill=SOFT, anchor='middle')
# notes
text(o, 4, Y(0) - 31.0, 'Lima: rain is rare', size=2.3, italic=True, fill=INK)
text(o, 4, Y(0) - 28.0, '(page 3)', size=2.3, italic=True, fill=SOFT)
text(o, X(92), Y(4500) - 6.6, 'The railway to La Oroya', size=2.3, italic=True, fill=INK, anchor='end')
text(o, X(92), Y(4500) - 3.6, '(page 7) crosses this range', size=2.3, italic=True, fill=INK, anchor='end')
text(o, X(330), Y(2200), 'Down into the forest of the Amazon basin', size=2.5, italic=True, fill=INK, anchor='middle')
text(o, PX1, Y(5000) - 4.0, 'Heights exaggerated 20 times', size=2.2, italic=True, fill=SOFT, anchor='end')
finish(o, sys.argv[1], 'p08_section')
