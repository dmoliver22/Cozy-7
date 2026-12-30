"""Issue 009 pages 8-9: the wall map of Kenya, drawn as one picture 644 x 426 mm and cut in two at x = 322 (38.94 E), so that it runs
through the fold: pages 8 and 9 are one sheet of paper (no word stands within 8 mm of the fold). Mercator, 1:2,700,000 on the equator (0.4 per cent larger at 5 degrees).

Every story in the issue is written beside its own place, with its page and a small drawing; there is no list to look up.

Data (all in geoprep/, with the scripts that made them):
- Kenya's outline as administered, the Ilemi Triangle, the 1914 and 1938 lines, neighbours: Natural Earth 1:10m (public domain);
  Lake Victoria's border by the 1926 Order in Council (research_notes/I section 2).
- The sea line set by the International Court of Justice, 12 October 2021: coordinates from the judgment (research_notes/V2).
- Height bands: 31,349 GeoNames heights (CC BY 4.0): the shape of the land, not exact levels.
- Lakes and the Tana: Natural Earth. Athi-Galana, Tsavo, Mara, Turkwel, Kerio: build_rivers.py, courses approximate.
- The climb of the railway: the timetable of 1906 (see profile()).
  Naivasha, Nakuru, Elmenteita, Baringo, Bogoria, Magadi: small shapes at their GeoNames positions, sizes approximate.
- The Uganda Railway, Mombasa to Port Florence (Kisumu), finished 1901: straight between its stations (GeoNames).
Inputs: wall_places.json. Usage: wall_map.py out.svg (SIZE=644x426)."""
import json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import start, finish, text, P, INK, RED, SOFT, PALE, SAND, CRUMB, CLAY, GRAVEL, PINK
OUT = sys.argv[1]; W, H, o = start('644x426'); del o[2]
GP = HERE + '/geoprep/'
MMD = 111.32 / 2.7                                   # mm per degree of longitude
X0, LON0, TOP = 114.0, 33.894, 12.0
def my(lat): return math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))
def pr(lat, lon): return X0 + (lon - LON0) * MMD, TOP + (my(5.06) - my(lat)) * MMD
def load(n): return json.load(open(GP + n, encoding='utf-8'))['features']
def polys(g):
    return [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates'] if g['type'] == 'MultiPolygon' else \
        [p for q in g.get('geometries', []) for p in polys(q)]
def lines(g):
    return [g['coordinates']] if g['type'] == 'LineString' else g['coordinates'] if g['type'] == 'MultiLineString' else \
        [p for q in g.get('geometries', []) for p in lines(q)]
def ring(r, step=0.15):
    pts, last = [], None
    for lo, la, *_ in r:
        x, y = pr(la, lo)
        if last is None or abs(x - last[0]) + abs(y - last[1]) >= step: pts.append((x, y)); last = (x, y)
    return 'M' + ' L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + ' Z' if len(pts) > 2 else ''
def gd(g, holes=True, step=0.15): return ' '.join(ring(r, step) for p in polys(g) for r in (p if holes else p[:1]))
def pline(coords): return P([pr(la, lo) for lo, la, *_ in coords])

ke = load('kenya.geojson')[0]['geometry']; KD = gd(ke)
nb = load('neighbours_wide.geojson'); ND = ' '.join(gd(f['geometry']) for f in nb)
water = load('water.geojson'); lakes = [f for f in water if f['properties']['kind'] == 'lake']
LD = ' '.join(gd(f['geometry']) for f in lakes if f['properties']['name'] not in ('Lake Lembeni', 'Lake Eyasi'))
rel = {f['properties']['above']: f['geometry'] for f in load('relief.geojson')}
ilemi = load('ilemi.geojson')[0]['geometry']
o.append(f'<defs><clipPath id="fr"><rect width="{W}" height="{H}"/></clipPath><clipPath id="ke"><path d="{KD}" clip-rule="evenodd"/></clipPath>'
         f'<clipPath id="land"><path d="{ND}"/></clipPath><clipPath id="sea"><path d="M0,0 H{W} V{H} H0 Z {ND} {KD}" clip-rule="evenodd"/></clipPath><clipPath id="lk"><path d="{LD}"/></clipPath>'
         f'<pattern id="dots" width="1.1" height="1.1" patternUnits="userSpaceOnUse"><circle cx="0.55" cy="0.55" r="0.2" fill="{SOFT}"/></pattern>'
         f'<pattern id="il" width="1.5" height="1.5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0.75" y1="0" x2="0.75" y2="1.5" stroke="{PALE}" stroke-width="0.3"/></pattern></defs>')
o.append('<g clip-path="url(#fr)">')
o.append(f'<rect width="{W}" height="{H}" fill="{INK}"/>')
# the sea: water lines along the shore, as the old chart makers drew them
for w_, c in ((14, 0.12), (10.4, 0.14), (7.2, 0.17), (4.4, 0.2), (2.0, 0.24)):
    o.append(f'<path d="{ND} {KD}" fill="none" stroke="{SOFT}" stroke-width="{w_}" stroke-linejoin="round"/>')
    o.append(f'<path d="{ND} {KD}" fill="none" stroke="{INK}" stroke-width="{w_ - 2 * c:.2f}" stroke-linejoin="round"/>')
o.append(f'<path d="{ND}" fill="{CRUMB}"/>')
o.append(f'<path d="{ND}" fill="none" stroke="{PALE}" stroke-width="0.3"/>')
o.append(f'<g clip-path="url(#land)"><path d="{KD}" fill="none" stroke="{CLAY}" stroke-width="7" stroke-linejoin="round"/></g>')
o.append(f'<path d="{KD}" fill="{SAND}" fill-rule="evenodd"/>')
o.append('<g clip-path="url(#ke)">')
for e, col in ((500, CLAY), (1000, GRAVEL), (1500, PALE), (2000, '#a39c8e'), (3000, SOFT)):
    o.append(f'<path d="{gd(rel[e])}" fill="{col}" fill-rule="evenodd"/>')
o.append(f'<path d="{gd(ilemi)}" fill="{CRUMB}" fill-opacity="0.75"/><path d="{gd(ilemi)}" fill="url(#il)"/>')
o.append('</g>')
# lakes, with their own water lines
o.append(f'<path d="{LD}" fill="{PINK}"/><g clip-path="url(#lk)">')
for w_, c in ((7.2, 0.14), (4.4, 0.17), (2.0, 0.2)):
    o.append(f'<path d="{LD}" fill="none" stroke="{SOFT}" stroke-width="{w_}"/><path d="{LD}" fill="none" stroke="{PINK}" stroke-width="{w_ - 2 * c:.2f}"/>')
o.append(f'</g><path d="{LD}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
# rivers
for f in water:
    if f['properties']['kind'] == 'river' and f['properties']['name'] in ('Tana', 'Omo', 'Jubba', 'Pangani', 'Victoria Nile', ''):
        for ln in lines(f['geometry']):
            big = f['properties']['name'] == 'Tana'
            o.append(f'<polyline points="{pline(ln)}" fill="none" stroke="{SOFT if big else PALE}" stroke-width="{0.55 if big else 0.35}"/>')
for f in load('rivers.geojson'):
    if f['properties']['kind'] == 'river':
        n = f['properties']['name']
        o.append(f'<polyline points="{pline(f["geometry"]["coordinates"])}" fill="none" stroke="{SOFT}" stroke-width="{0.5 if n in ("Athi", "Galana") else 0.35}"/>')
# the small lakes of the Rift Valley
for la, lo, w_, h_, rot in ((-0.7658, 36.3556, 4.6, 4.2, 0), (-0.4383, 36.2416, 1.9, 2.4, 0), (-0.3603, 36.0935, 2.3, 3.9, 0), (0.6466, 36.0637, 3.2, 7.4, 0),
                            (0.2594, 36.0939, 1.5, 6.2, -8), (-1.9012, 36.2700, 1.8, 10.0, 8)):
    x, y = pr(la, lo)
    o.append(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{w_/2}" ry="{h_/2}" transform="rotate({rot} {x:.2f} {y:.2f})" fill="{PINK}" stroke="{INK}" stroke-width="0.35"/>')
# the railway of 1901
rail = [f for f in load('rivers.geojson') if f['properties']['kind'] == 'rail'][0]['geometry']['coordinates']
o.append(f'<polyline points="{pline(rail)}" fill="none" stroke="{INK}" stroke-width="0.9"/><polyline points="{pline(rail)}" fill="none" stroke="#fff" stroke-width="0.5" stroke-dasharray="2.2,2.2" stroke-linecap="butt"/>')
# borders
o.append(f'<path d="{KD}" fill="none" stroke="{INK}" stroke-width="0.9"/>')
for f in load('lines.geojson'):
    k = f['properties']['kind']; pts = pline(f['geometry']['coordinates'])
    if k == 'dashed':
        o.append(f'<polyline points="{pts}" fill="none" stroke="{CRUMB}" stroke-width="1.3"/><polyline points="{pts}" fill="none" stroke="{INK}" stroke-width="0.6" stroke-dasharray="2.2,1.5" stroke-linecap="butt"/>')
    elif k == 'dotted':
        o.append(f'<polyline points="{pts}" fill="none" stroke="{PALE}" stroke-width="0.85" stroke-dasharray="0.01,1.9"/>')
# the equator, across both pages
ex, ey = pr(0, 34)
o.append(f'<line x1="0" y1="{ey:.2f}" x2="{W}" y2="{ey:.2f}" stroke="{INK}" stroke-width="0.35" stroke-dasharray="9,1.5,0.9,1.5" stroke-linecap="butt"/>')
o.append(f'<g clip-path="url(#sea)"><line x1="0" y1="{ey:.2f}" x2="{W}" y2="{ey:.2f}" stroke="#fff" stroke-width="0.35" stroke-dasharray="9,1.5,0.9,1.5" stroke-linecap="butt"/></g>')
for lat in (-4, -2, 2, 4):
    y = pr(lat, 34)[1]; o.append(f'<line x1="0" y1="{y:.2f}" x2="2.5" y2="{y:.2f}" stroke="{SOFT}" stroke-width="0.3"/><line x1="{W-2.5}" y1="{y:.2f}" x2="{W}" y2="{y:.2f}" stroke="{SOFT}" stroke-width="0.3"/>')
    text(o, 3.4, y + 0.8, f'{abs(lat)}°{"N" if lat > 0 else "S"}', 2.3, fam='Oswald', fill=SOFT)
J = json.load(open(HERE + '/wall_places.json', encoding='utf-8'))
# names of land and water
for s, x, y, sz, fam, wt, col, ls, rot, it in J['names']:
    text(o, x, y, s, sz, 'middle', fam, wt, {'S': SOFT, 'P': PALE, 'I': INK, 'R': RED, 'W': '#fff'}[col], bool(it), ls, rot or None)
# towns
for nm, la, lo, side, *off in J['towns']:
    x, y = pr(la, lo)
    if nm == 'Nairobi': o.append(f'<rect x="{x-1.7:.2f}" y="{y-1.7:.2f}" width="3.4" height="3.4" fill="{INK}" stroke="#fff" stroke-width="0.35"/>')
    else: o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.85" fill="{INK}" stroke="#fff" stroke-width="0.25"/>')
    dx, dy, an = {'e': (1.9, 1.05, 'start'), 'w': (-1.9, 1.05, 'end'), 'n': (0, -1.9, 'middle'), 's': (0, 4.0, 'middle')}[side]
    dx += off[0] if off else 0; dy += off[1] if len(off) > 1 else 0
    if side != '-': text(o, x + dx, y + dy, nm, 4.2 if nm == 'Nairobi' else 3.1, an, 'Newsreader', 700 if nm == 'Nairobi' else 400, INK, halo=None)
# summits
def peak(x, y, s=1.9):
    o.append(f'<path d="M{x-s:.2f},{y+s*0.72:.2f} L{x:.2f},{y-s:.2f} L{x+s:.2f},{y+s*0.72:.2f} Z" fill="{INK}" stroke="#fff" stroke-width="0.3"/>')
for nm, la, lo, side in J['peaks']:
    x, y = pr(la, lo); peak(x, y)
    if nm: text(o, x + (3.2 if side == 'e' else -2.6), y + 1.1, nm, 3.1, 'start' if side == 'e' else 'end', 'Newsreader', 400, INK, True, halo=None)
# the climb of the railway, in the empty sea: every station's miles from Mombasa and feet above the sea, as the timetable of 1906 prints them
# (Handbook for East Africa, Uganda & Zanzibar, 1906, pp. 168-169, page images; Kenani's first figure from p. 171). Port Florence is Kisumu.
LINE = [(0, 70), (6, 180), (16, 530), (35, 570), (44, 910), (61, 1180), (85, 1700), (103, 1830), (133, 1530), (148, 2080), (165, 2500), (185, 2900), (196, 2990), (209, 3280),
        (229, 3350), (248, 3790), (267, 4860), (276, 5250), (288, 5350), (311, 4850), (327, 5450), (342, 6700), (352, 7340), (364, 7390), (371, 6790), (391, 6230), (409, 6460),
        (431, 5890), (449, 5950), (461, 6990), (474, 6820), (484, 7940), (500, 7410), (518, 6220), (536, 4980), (550, 4140), (561, 3820), (578, 3650), (584, 3650)]
def profile(o):
    x0, x1, base, top = 534.0, 634.0, 409.0, 374.0; X = lambda m: x0 + (x1 - x0) * m / 584; Y = lambda f: base - (base - top) * f / 7940
    text(o, x0, 354.5, 'Up from the sea by train', 5.8, 'start', 'Fraunces', 700, '#fff')
    text(o, x0, 359.6, 'THE RAILWAY IN 1906', 3.1, 'start', 'Oswald', 600, PINK, ls=0.4)
    text(o, x0, 364.2, 'Forty-six hours from Mombasa to Lake Victoria', 3.8, 'start', 'Newsreader', 400, '#fff', True)
    pts = [(X(m), Y(f)) for m, f in LINE]
    o.append(f'<path d="M{x0},{base} L{" L".join(f"{a:.2f},{b:.2f}" for a, b in pts)} L{x1},{base} Z" fill="{SOFT}"/><polyline points="{P(pts)}" fill="none" stroke="#fff" stroke-width="0.7"/>')
    o.append(f'<line x1="{x0}" y1="{base}" x2="{x1}" y2="{base}" stroke="#fff" stroke-width="0.35"/>')
    for nm, m, f, an, dx, up in (('Mombasa', 0, 70, 'start', 0, 0), ('Tsavo', 133, 1530, 'middle', 3.0, 2), ('Nairobi', 327, 5450, 'end', -1.6, 1), ('Molo', 484, 7940, 'middle', 0, 1), ('Kisumu', 584, 3650, 'end', 0, 0)):
        x, y = X(m), Y(f); o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="0.95" fill="{RED}" stroke="#fff" stroke-width="0.35"/>'); lab = f'{nm} {round(f * 0.3048):,} m'
        if up == 2: text(o, x + dx, y + 4.7, lab, 3.1, an, 'Newsreader', 400, '#fff')
        elif up: text(o, x + dx, y - 2.2 + (1.2 if an == 'end' else 0), lab, 3.1, an, 'Newsreader', 400, '#fff')
        else: text(o, x + dx, base + 4.4, lab, 3.1, an, 'Newsreader', 400, '#fff')
    text(o, (x0 + x1) / 2, base + 4.4, '940 kilometres', 3.1, 'middle', 'Newsreader', 400, PALE, True)
# the stories, each beside its place
import wall_icons
for s in J['stories']:
    x, y = pr(*s['at']); lx, ly = s['label']; an = s.get('anchor', 'start'); sgn = 1 if an == 'start' else -1
    c, b = ('#fff', INK) if s.get('dark') else (INK, CRUMB)
    pts = [(x, y)] + [tuple(e) for e in s.get('elbow', [])] + [(lx - sgn * 1.2, ly + 0.6)]
    o.append(f'<polyline points="{P(pts)}" fill="none" stroke="{RED}" stroke-width="0.5"/>')
    o.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.7" fill="{RED}" stroke="#fff" stroke-width="0.5"/>')
    if s.get('icon'):
        ix = lx if an == 'start' else lx - 11
        o.append(f'<g transform="translate({ix} {ly-4.4}) scale(1.1)">'); wall_icons.ICONS[s['icon']](o, c, b); o.append('</g>'); tx = lx + sgn * 13.6
    else: tx = lx + sgn * 1.4
    nm = s['name'].split('\n'); hl = None if s.get('dark') else s.get('halo', CRUMB)
    for k, ln in enumerate(nm): text(o, tx, ly + 6.0 * k, ln, s.get('size', 5.8), an, 'Fraunces', 700, c, halo=hl, hw=s.get('hw', 1.0))
    ly += 6.0 * (len(nm) - 1)
    text(o, tx, ly + 4.7, s['page'].upper(), 3.1, an, 'Oswald', 600, RED if not s.get('dark') else PINK, ls=0.4, halo=hl, hw=s.get('hw', 0.9))
    for k, ln in enumerate(s['lines']): text(o, tx, ly + 9.4 + 4.4 * k, ln, 3.8, an, 'Newsreader', 400, c, True, halo=hl, hw=s.get('hw', 0.9))
x, y = pr(-0.15252, 37.30833); text(o, x - 0.6, y + 7.2, 'Mount Kenya,', 3.1, 'start', 'Newsreader', 400, INK, True); text(o, x - 0.6, y + 11.0, '5,199 m', 3.1, 'start', 'Newsreader', 400, INK, True)
for nm, la, lo, side, dx, dy in J['places']:                 # the name beside each red dot that is not a town
    x, y = pr(la, lo); ox, oy, an = {'e': (1.9, 1.05, 'start'), 'w': (-1.9, 1.05, 'end'), 's': (0, 4.0, 'middle')}[side]
    text(o, x + ox + dx, y + oy + dy, nm, 3.1, an, 'Newsreader', 400, INK)
profile(o)
wall_icons.furniture(o, W, H, pr, ey, MMD)
o.append('</g>')
if os.environ.get('FOLD'): o.append(f'<line x1="322" y1="0" x2="322" y2="{H}" stroke="{RED}" stroke-width="0.3" stroke-dasharray="3 2"/>')
finish(o, OUT, 'wall_map')
