"""Issue 008 · page 2: the two lines Sir Cyril Radcliffe drew, through the Punjab and through Bengal, at one scale.
Outlines: Natural Earth 1:10m admin-1 (public domain): today's Punjab (Pakistan); Punjab, Haryana, Himachal Pradesh and Chandigarh (India);
West Bengal; Bangladesh. The old provinces were not quite these shapes, and the picture says so. Nothing outside the two provinces is drawn.
Red: the shared edge of the two halves, which follows the awards of 1947; left grey where the old edge was a princely state's (Bahawalpur
below the Sulemanki headworks, 30.4 N; Cooch Behar, 88.95 to 89.87 E north of 25.9 N), which the awards did not divide.
Shares of land and people: V. P. Menon, The Transfer of Power in India (1957), read at source (ledger A, story 3 §1): West Bengal 36% and 35%;
East Punjab "about" 38% and 45%. Towns: GeoNames (CC BY 4.0)."""
import json, math, sys
from common import *
W, H, o = start('206.67x154')
o[2] = ''
d = json.load(open('/tmp/claude-0/s/504754327388/scratchpad/geo/ne_10m_admin_1_states_provinces.geojson'))
S = {}
for f in d['features']:
    p, g = f['properties'], f['geometry']
    if p.get('admin') in ('India', 'Pakistan', 'Bangladesh'):
        S[(p['admin'], p['name'])] = [q[0] for q in (g['coordinates'] if g['type'] == 'MultiPolygon' else [g['coordinates']])]
K = 15.1                                       # mm per degree of latitude: about 1:7,400,000
def panel(x0, latN, lon0, latm):
    c = math.cos(math.radians(latm))
    return lambda lon, lat: (x0 + (lon - lon0) * c * K, 30 + (latN - lat) * K)
PJ = panel(1.0, 34.05, 69.3, 31.0); BG = panel(114.0, 27.3, 86.3, 24.0)
def poly(pr, rings, fill, stroke='none', sw=0.0, clip=None):
    dd = ' '.join('M' + ' L'.join(f'{x:.2f},{y:.2f}' for x, y in (pr(*q[:2]) for q in r)) + ' Z' for r in rings)
    o.append(f'<path d="{dd}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"' + (f' clip-path="url(#{clip})"' if clip else '') + '/>')
def shared(a, b, keep):
    """the runs of ring a whose points are also points of b, split by keep(lon,lat)"""
    B = {(round(x, 5), round(y, 5)) for r in b for x, y, *_ in r}
    out = {True: [], False: []}
    for r in a:
        run, kind = [], None
        for q in list(r) + [None]:
            k = None if q is None or (round(q[0], 5), round(q[1], 5)) not in B else bool(keep(q[0], q[1]))
            if k != kind:
                if len(run) > 1: out[kind].append(run + ([q[:2]] if k is not None else []))
                run, kind = [], k
            if k is not None: run.append(q[:2])
    return out
def line(pr, runs, col, sw, dash=''):
    for r in runs:
        o.append(f'<polyline points="{P([pr(*q) for q in r])}" fill="none" stroke="{col}" stroke-width="{sw}"{dash}/>')

# ---- the Punjab
xr = PJ(77.75, 30)[0]
o.append(f'<defs><clipPath id="pj"><rect x="0" y="18" width="{xr:.2f}" height="{H}"/></clipPath></defs>')
west = S[('Pakistan', 'Punjab')]
east = [r for n in ('Punjab', 'Haryana', 'Himachal Pradesh', 'Chandigarh') for r in S[('India', n)]]
poly(PJ, west, GRAVEL, GRAVEL, 0.3); poly(PJ, east, SAND, SAND, 0.3, 'pj')
poly(PJ, west, 'none', SOFT, 0.25); 
sh = shared(west, S[('India', 'Punjab')], lambda x, y: y > 30.39)
line(PJ, sh[False], SOFT, 0.4); line(PJ, sh[True], RED, 1.3)
# the east side fades out where the drawing stops, short of the hills
o.append(f'<defs><linearGradient id="fd"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff"/></linearGradient></defs><rect x="{xr - 14:.2f}" y="24" width="14.4" height="66" fill="url(#fd)"/>')
# ---- Bengal
wb = S[('India', 'West Bengal')]; bd = [r for (a, n), v in S.items() if a == 'Bangladesh' for r in v]
poly(BG, bd, GRAVEL, GRAVEL, 0.35); poly(BG, wb, SAND, SOFT, 0.25)
sh = shared(bd, wb, lambda x, y: not (y > 25.9 and 88.95 < x < 89.87))
line(BG, sh[False], SOFT, 0.4); line(BG, sh[True], RED, 1.3)
print('runs', {k: len(v) for k, v in sh.items()}, file=sys.stderr)

# ---- titles
for x, t in ((1.0, 'THE PUNJAB'), (114.0, 'BENGAL')):
    text(o, x, 19.0, t, 6.4, 'start', fam='Oswald', weight=700, ls=0.5)
text(o, 1.0, 5.4, 'THE TWO LINES SIR CYRIL RADCLIFFE DREW', 3.6, 'start', fam='Oswald', weight=700, fill=RED, ls=0.5)
# ---- shares
def wide(x, y, head, land, people, sub):
    text(o, x, y, head, 3.2, 'start', fam='Oswald', weight=700, ls=0.45); text(o, x + 22.6, y, sub, 2.8, 'start', italic=True, fill=SOFT)
    text(o, x, y + 7.6, land, 7.0, 'start', fam='Oswald', weight=600); text(o, x, y + 11.6, 'of the land', 3.2, 'start', italic=True)
    text(o, x + 21, y + 7.6, people, 7.0, 'start', fam='Oswald', weight=600); text(o, x + 21, y + 11.6, 'of the people', 3.2, 'start', italic=True)
def share(x, y, head, land, people, anchor='start', sub=None, ls=0.45):
    text(o, x, y, head, 3.2, anchor, fam='Oswald', weight=700, ls=ls, fill=INK)
    if sub: text(o, x, y + 3.9, sub, 2.9, anchor, italic=True, fill=SOFT); y += 3.6
    text(o, x, y + 7.6, land, 7.0, anchor, fam='Oswald', weight=600); text(o, x, y + 11.6, 'of the land', 3.2, anchor, italic=True)
    text(o, x, y + 19.2, people, 7.0, anchor, fam='Oswald', weight=600); text(o, x, y + 23.2, 'of the people', 3.2, anchor, italic=True)
x, y = PJ(71.9, 33.14); share(x, y, 'TO PAKISTAN', '62%', '55%', ls=0.25)
x, y = PJ(76.0, 31.2); share(x, y, 'TO INDIA', '38%', '45%')
x, y = BG(86.3, 26.55); share(x, y, 'TO INDIA', '36%', '35%')
x, y = BG(89.1, 24.95); wide(x, y, 'TO PAKISTAN', '64%', '65%', 'now Bangladesh')
# ---- towns
def town(pr, lat, lon, name, side='e', big=False):
    x, y = pr(lon, lat)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{1.05 if big else 0.8}" fill="{INK}"/>')
    dx, dy, a = {'e': (1.9, 1.15, 'start'), 'w': (-1.9, 1.15, 'end'), 'n': (0, -2.0, 'middle'), 's': (0, 4.2, 'middle'), 'sw': (-1.2, 4.0, 'end'), 'se': (1.4, 3.6, 'start'), 'nw': (-1.4, -1.4, 'end'), 'ne': (1.4, -1.4, 'start')}[side]
    text(o, x + dx, y + dy, name, 3.7 if big else 3.3, a, weight=700 if big else 500)
town(PJ, 31.558, 74.351, 'Lahore', 'sw', True); town(PJ, 31.622, 74.875, 'Amritsar', 'e', True)
town(PJ, 30.197, 71.471, 'Multan', 's')
town(BG, 22.563, 88.363, 'Calcutta', 'w', True); town(BG, 22.809, 89.564, 'Khulna', 'e', True); town(BG, 23.710, 90.407, 'Dhaka', 'e', True)
# ---- the two streams across the Punjab line
def arrow(pr, a, b, bend, col):
    (x0, y0), (x1, y1) = pr(*a), pr(*b)
    mx, my = (x0 + x1) / 2 + bend * (y1 - y0) / 10, (y0 + y1) / 2 - bend * (x1 - x0) / 10
    t = math.atan2(y1 - my, x1 - mx)
    h = [(x1 + 1.2 * math.cos(t), y1 + 1.2 * math.sin(t))] + [(x1 - 2.8 * math.cos(t) + s * 1.6 * math.sin(t), y1 - 2.8 * math.sin(t) - s * 1.6 * math.cos(t)) for s in (1, -1)]
    o.append(f'<path d="M{x0:.2f},{y0:.2f} Q{mx:.2f},{my:.2f} {x1 - 1.8*math.cos(t):.2f},{y1 - 1.8*math.sin(t):.2f}" fill="none" stroke="{col}" stroke-width="0.9"/><polygon points="{P(h)}" fill="{col}"/>')
arrow(PJ, (72.75, 30.72), (75.05, 30.55), 1.4, INK); arrow(PJ, (74.72, 30.18), (72.75, 30.36), 1.4, INK)
x, y = PJ(72.68, 30.72); text(o, x, y + 0.8, 'Hindus and Sikhs', 3.3, 'end', italic=True, weight=600)
x, y = PJ(74.85, 30.18); text(o, x, y + 1.2, 'Muslims', 3.3, 'start', italic=True, weight=600)
# ---- the note
y = H - 5.4
o.append(f'<line x1="1" y1="{y - 4.6}" x2="{W - 1}" y2="{y - 4.6}" stroke="{INK}" stroke-width="0.25"/>')
text(o, 1, y, 'Drawn on today’s states, at one scale. The old provinces were not quite these shapes: the princely states among them were not Radcliffe’s to divide.', 2.95, 'start', italic=True, fill=SOFT)
text(o, 1, y + 4.0, 'Shares of each old province: V. P. Menon, 1957, and for the Punjab “about”. Outlines: Natural Earth. Towns: GeoNames (CC BY 4.0).', 2.95, 'start', italic=True, fill=SOFT)
finish(o, sys.argv[1], 'p02_lines')
