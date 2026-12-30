"""Issue 008 · page 2: the two lines Sir Cyril Radcliffe drew, through the Punjab and through Bengal, at one scale.
Outlines: Natural Earth 1:10m admin-1 (public domain): today's Punjab (Pakistan); Punjab, Haryana and Chandigarh (India), which together are close in area to the East Punjab of 1947;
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
    return lambda lon, lat: (x0 + (lon - lon0) * c * K, 20.0 + (latN - lat) * K)
PJ = panel(1.0, 34.05, 69.3, 31.0); BG = panel(117.5, 27.3, 86.3, 24.0)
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
xr = None
west = S[('Pakistan', 'Punjab')]
east = [r for n in ('Punjab', 'Haryana', 'Chandigarh') for r in S[('India', n)]]
poly(PJ, west, GRAVEL, SOFT, 0.5); poly(PJ, east, SAND, SOFT, 0.5)
poly(PJ, east, SAND)                                   # hides the edges between today's three units
poly(PJ, west, GRAVEL)
sh = shared(west, S[('India', 'Punjab')], lambda x, y: y > 30.39)
line(PJ, sh[False], SOFT, 0.4); line(PJ, sh[True], RED, 1.4)
# ---- Bengal
wb = S[('India', 'West Bengal')]; bd = [r for (a, n), v in S.items() if a == 'Bangladesh' for r in v]
poly(BG, bd, GRAVEL, SOFT, 0.5); poly(BG, wb, SAND, SOFT, 0.5); poly(BG, bd, GRAVEL); poly(BG, wb, SAND)
sh = shared(bd, wb, lambda x, y: not (y > 25.9 and 88.95 < x < 89.87))
line(BG, sh[False], SOFT, 0.4); line(BG, sh[True], RED, 1.4)
print('runs', {k: len(v) for k, v in sh.items()}, file=sys.stderr)
# ---- titles
text(o, 1.0, 5.4, 'THE TWO LINES SIR CYRIL RADCLIFFE DREW', 3.6, 'start', fam='Oswald', weight=700, fill=RED, ls=0.5)
for x, t in ((1.0, 'THE PUNJAB'), (111.0, 'BENGAL')):
    text(o, x, 15.6, t, 6.4, 'start', fam='Oswald', weight=700, ls=0.5)
def half(pr, lon, lat, head, sub):
    x, y = pr(lon, lat)
    text(o, x, y, head, 3.3, 'middle', fam='Oswald', weight=700, ls=0.4); text(o, x, y + 4.1, sub, 3.3, 'middle', italic=True)
half(PJ, 72.75, 32.5, 'WEST PUNJAB', 'to Pakistan'); half(PJ, 76.0, 29.75, 'EAST PUNJAB', 'to India')
half(BG, 87.42, 23.28, 'WEST BENGAL', 'to India'); half(BG, 90.35, 24.75, 'EAST BENGAL', 'to Pakistan; now Bangladesh')
# ---- shares, as two bars under each map, west on the left
def bars(x0, w, rows, heads, cols):
    lab = 17.0; bw = w - lab; y0 = 125.4
    text(o, x0 + lab, y0 - 1.6, heads[0], 2.9, 'start', fam='Oswald', weight=600, ls=0.4); text(o, x0 + w, y0 - 1.6, heads[1], 2.9, 'end', fam='Oswald', weight=600, ls=0.4)
    for k, (nm, a) in enumerate(rows):
        y = y0 + k * 8.2; aw = bw * a / 100
        text(o, x0, y + 4.8, nm, 3.4, 'start', italic=True)
        for bx, ww, col in ((x0 + lab, aw, cols[0]), (x0 + lab + aw, bw - aw, cols[1])):
            o.append(f'<rect x="{bx:.2f}" y="{y:.2f}" width="{ww:.2f}" height="7" fill="{col}" stroke="{SOFT}" stroke-width="0.35"/>')
        text(o, x0 + lab + 2, y + 5.5, f'{a}%', 5.2, 'start', fam='Oswald', weight=600); text(o, x0 + w - 2, y + 5.5, f'{100 - a}%', 5.2, 'end', fam='Oswald', weight=600)
        o.append(f'<line x1="{x0 + lab + aw:.2f}" y1="{y - 0.4:.2f}" x2="{x0 + lab + aw:.2f}" y2="{y + 7.4:.2f}" stroke="{RED}" stroke-width="1.1"/>')
bars(1.0, 95.0, (('the land', 62), ('the people', 55)), ('TO PAKISTAN', 'TO INDIA'), (GRAVEL, SAND))
bars(111.0, 95.0, (('the land', 36), ('the people', 35)), ('TO INDIA', 'TO PAKISTAN'), (SAND, GRAVEL))
# ---- towns
def town(pr, lat, lon, name, side='e', big=False):
    x, y = pr(lon, lat)
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{1.05 if big else 0.8}" fill="{INK}"/>')
    dx, dy, a = {'e': (1.9, 1.15, 'start'), 'w': (-1.9, 1.15, 'end'), 'n': (0, -2.0, 'middle'), 's': (0, 4.2, 'middle'), 'sw': (-1.2, 4.0, 'end'), 'se': (1.4, 3.6, 'start'), 'nw': (-1.4, -1.4, 'end'), 'ne': (1.4, -1.4, 'start')}[side]
    text(o, x + dx, y + dy, name, 3.7 if big else 3.3, a, weight=700 if big else 500)
town(PJ, 31.558, 74.351, 'Lahore', 'sw', True); town(PJ, 31.622, 74.875, 'Amritsar', 'se')
town(PJ, 30.197, 71.471, 'Multan', 's')
town(BG, 22.563, 88.363, 'Calcutta', 'w', True); town(BG, 22.809, 89.564, 'Khulna', 'n', True); town(BG, 23.710, 90.407, 'Dhaka', 'w', True)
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
y = H - 5.0
o.append(f'<line x1="1" y1="{y - 4.6}" x2="{W - 1}" y2="{y - 4.6}" stroke="{INK}" stroke-width="0.25"/>')
text(o, 1, y, 'Drawn on today’s states, at one scale. The old provinces were not quite these shapes: the princely states among them were not Radcliffe’s to divide.', 2.95, 'start', italic=True, fill=SOFT)
text(o, 1, y + 4.0, 'Shares of each old province: V. P. Menon, 1957, and for the Punjab “about”. Outlines: Natural Earth. Towns: GeoNames (CC BY 4.0).', 2.95, 'start', italic=True, fill=SOFT)
finish(o, sys.argv[1], 'p02_lines')
