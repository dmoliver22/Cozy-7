"""Pages 8 and 9: the map of Kenya, one drawing 644 x 447 mm cut in two at x = 322 (38.94 E), so that it runs through the fold. The big line and the story labels are set by the
page files (p08.mjs, p09.mjs) from n08_places.json. Mercator, 1:2,700,000 on the equator. Data (art/geo, with the scripts that made them): outline as administered, Ilemi Triangle, 1914 and
1938 lines, neighbours, lakes: Natural Earth 1:10m (public domain); Lake Victoria's border by the 1926 Order in Council; the sea line by the International Court of Justice, 12 October 2021;
height bands from 31,349 GeoNames heights (CC BY 4.0), the shape of the land and not exact levels; Athi-Galana, Tsavo, Mara, Turkwel, Kerio approximate; railway of 1901 straight between stations.
n08_map.py <p08.svg> <p09.svg> [<whole.svg>]"""
import base64, json, math, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); GP = HERE + '/geo/'; FONTS = HERE + '/../../../fonts/'
INK, RED, CREAM, LAND, LINE, SOFT = '#141211', '#B5121B', '#faf4e6', '#32302f', '#6f6c67', '#918d85'
W, H = 644, 447; MMD = 111.32 / 2.7; X0, LON0, TOP = 114.0, 33.894, 18.0
my = lambda lat: math.degrees(math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))
pr = lambda lat, lon: (X0 + (lon - LON0) * MMD, TOP + (my(5.06) - my(lat)) * MMD)
load = lambda n: json.load(open(GP + n, encoding='utf-8'))['features']
polys = lambda g: [g['coordinates']] if g['type'] == 'Polygon' else g['coordinates'] if g['type'] == 'MultiPolygon' else [p for q in g.get('geometries', []) for p in polys(q)]
lines = lambda g: [g['coordinates']] if g['type'] == 'LineString' else g['coordinates'] if g['type'] == 'MultiLineString' else [p for q in g.get('geometries', []) for p in lines(q)]
def ring(r, step=.28):
    pts, last = [], None
    for lo, la, *_ in r:
        x, y = pr(la, lo)
        if 188.4 < x < 193 and 32 < y < 36.15: continue                                  # a tooth 3 km wide beside the lake, left by two sources that do not quite meet
        if last is None or abs(x - last[0]) + abs(y - last[1]) >= step: pts.append((x, y)); last = (x, y)
    return 'M' + 'L'.join(f'{a:.2f},{b:.2f}' for a, b in pts) + 'Z' if len(pts) > 2 else ''
gd = lambda g, holes=True: ''.join(ring(r) for p in polys(g) for r in (p if holes else p[:1]))
pl = lambda c: ' '.join(f'{x:.2f},{y:.2f}' for x, y in (pr(la, lo) for lo, la, *_ in c))
KD = gd(load('kenya.geojson')[0]['geometry']); ND = ''.join(gd(f['geometry']) for f in load('neighbours_wide.geojson'))
water = load('water.geojson'); LD = ''.join(gd(f['geometry']) for f in water if f['properties']['kind'] == 'lake' and f['properties']['name'] not in ('Lake Lembeni', 'Lake Eyasi', 'Lake Kyoga', 'Lake Albert', 'Lake Kwania'))
rel = {f['properties']['above']: f['geometry'] for f in load('relief.geojson')}; IL = max((''.join(ring(r) for r in p) for p in polys(load('ilemi.geojson')[0]['geometry'])), key=len); o = []; a = o.append
face = lambda fam, f, wt, st='normal': f'@font-face{{font-family:"{fam}";font-weight:{wt};font-style:{st};src:url(data:font/woff2;base64,{base64.b64encode(open(FONTS + f, "rb").read()).decode()})}}'
CSS = face('P', 'WPPoster-700-latin.woff2', 700) + face('L', 'WPLabel-400-latin.woff2', 400) + face('L', 'WPLabel-700-latin.woff2', 700) + face('R', 'WPRead-400i-latin.woff2', 400, 'italic')
a(f'<defs><style>{CSS}text{{font-kerning:normal}}</style><clipPath id="ke"><path d="{KD}" clip-rule="evenodd"/></clipPath><clipPath id="sea"><path d="M0,0H{W}V{H}H0Z{ND}{KD}" clip-rule="evenodd"/></clipPath>'
  f'<clipPath id="lk"><path d="{LD}"/></clipPath><pattern id="il" width="1.6" height="1.6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M.8,0V1.6" stroke="{SOFT}" stroke-width=".35"/></pattern></defs>')
a(f'<rect width="{W}" height="{H}" fill="{INK}"/><mask id="fade"><rect width="{W}" height="{H}" fill="#fff"/><rect x="496" y="88" width="160" height="124" fill="#000" filter="url(#blur)"/></mask><filter id="blur"><feGaussianBlur stdDeviation="3"/></filter><g mask="url(#fade)"><g clip-path="url(#sea)" fill="none" stroke-linejoin="round">')
for w_, c in ((17, .12), (12.4, .15), (8.4, .18), (5, .21), (2.2, .25)):                       # water lines along the shore, as the old chart makers drew them
    a(f'<path d="{ND}{KD}" stroke="{SOFT}" stroke-width="{w_}"/><path d="{ND}{KD}" stroke="{INK}" stroke-width="{w_ - 2 * c:.2f}"/>')
a(f'</g></g><path d="{ND}" fill="{LAND}" stroke="{LINE}" stroke-width=".35"/><path d="{KD}" fill="{CREAM}" fill-rule="evenodd"/><g clip-path="url(#ke)">')
for e, col in ((500, '#efe9dc'), (1000, '#dcd7cb'), (1500, '#c4bfb5'), (2000, '#a8a49b'), (3000, '#7f7c76')): a(f'<path d="{gd(rel[e])}" fill="{col}" fill-rule="evenodd"/>')
a(f'<path d="{IL}" fill="{CREAM}" fill-opacity=".8"/><path d="{IL}" fill="url(#il)"/></g>')
a(f'<path d="{LD}" fill="{INK}"/><g clip-path="url(#lk)" fill="none" stroke-linejoin="round">')
for w_, c in ((8.4, .15), (5, .18), (2.2, .22)): a(f'<path d="{LD}" stroke="{SOFT}" stroke-width="{w_}"/><path d="{LD}" stroke="{INK}" stroke-width="{w_ - 2 * c:.2f}"/>')
a('</g><g fill="none" stroke-linejoin="round">')
for f in water:
    n = f['properties'].get('name')
    if f['properties']['kind'] == 'river' and n in ('Tana', 'Omo', 'Jubba'):
        for ln in lines(f['geometry']): a(f'<polyline points="{pl(ln)}" stroke="{INK if n == "Tana" else LINE}" stroke-width="{.5 if n == "Tana" else .4}"/>')
for f in load('rivers.geojson'):
    k, n = f['properties']['kind'], f['properties']['name'] if 'name' in f['properties'] else ''
    if k == 'river': a(f'<polyline points="{pl(f["geometry"]["coordinates"])}" stroke="{INK}" stroke-width="{.5 if n in ("Athi", "Galana") else .32}"/>')
    if k == 'rail': a(f'<polyline points="{pl(f["geometry"]["coordinates"])}" stroke="{RED}" stroke-width="2.3"/><polyline points="{pl(f["geometry"]["coordinates"])}" stroke="#fff" stroke-width="1" stroke-dasharray="2.6,2.6"/>')
a(f'<path d="M270,259L272.8,259.4" stroke="{INK}" stroke-width=".5"/></g>')                       # the Tana between two reservoirs
for la, lo, w_, h_, rot in ((-.7658, 36.3556, 4.6, 4.2, 0), (-.4383, 36.2416, 1.9, 2.4, 0), (-.3603, 36.0935, 2.3, 3.9, 0), (.6466, 36.0637, 3.2, 7.4, 0), (.2594, 36.0939, 1.5, 6.2, -8), (-1.9012, 36.27, 1.8, 10, 8)):
    x, y = pr(la, lo); a(f'<ellipse cx="{x:.2f}" cy="{y:.2f}" rx="{w_/2}" ry="{h_/2}" transform="rotate({rot} {x:.2f} {y:.2f})" fill="{INK}"/>')
for f in load('lines.geojson'):
    k = f['properties']['kind']; p = pl(f['geometry']['coordinates'])
    if k == 'dashed': a(f'<polyline points="{p}" fill="none" stroke="{CREAM}" stroke-width="1.4"/><polyline points="{p}" fill="none" stroke="{INK}" stroke-width=".7" stroke-dasharray="2.2,1.5"/>')
    elif k == 'dotted': a(f'<polyline points="{p}" fill="none" stroke="{SOFT}" stroke-width=".9" stroke-dasharray=".01,2" stroke-linecap="round"/>')
ey = pr(0, 34)[1]
a(f'<path d="M0,{ey:.2f}H{W}" stroke="{RED}" stroke-width=".55" stroke-dasharray="9,1.6,1,1.6"/>')
a(f'<defs><filter id="soft" color-interpolation-filters="sRGB" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="5"/></filter></defs>' + ''.join(f'<rect x="{x_}" y="{y_}" width="{w_}" height="{h_}" fill="{LAND}" filter="url(#soft)"/>' for x_, y_, w_, h_ in ((562, -8, 100, 42), (496, 34, 160, 34), (560, 60, 100, 28))))   # the neighbours' frontiers fade out behind the title
esc = lambda s: s.replace('&', '&amp;')
def T(x, y, s, sz, fam='L', wt=400, fill=INK, an='start', it=False, ls=0, rot=0, halo=None):
    a(f'<text x="{x:.2f}" y="{y:.2f}" font-family="{fam}" font-size="{sz}" font-weight="{wt}" fill="{fill}" text-anchor="{an}"' + (' font-style="italic"' if it else '') + (f' letter-spacing="{ls}"' if ls else '')
      + (f' transform="rotate({rot} {x} {y})"' if rot else '') + (f' stroke="{halo}" stroke-width=".9" paint-order="stroke" stroke-linejoin="round"' if halo else '') + f'>{esc(s)}</text>')
for s, x, y, sz, ls, rot in (('UGANDA', 26, 214, 4.4, 1.6, 0), ('TANZANIA', 168, 313, 4.4, 1.6, 0), ('ETHIOPIA', 282, 14, 4.4, 1.6, 0), ('SOMALIA', 455, 176, 4.4, 1.6, -78), ('SOUTH SUDAN', 107, 37, 4.4, 1.1, 0)): T(x, y, s, sz, wt=700, fill=SOFT, an='middle', ls=ls, rot=rot)
for s, x, y, sz, col, rot in (('Lake Victoria', 86, 257, 5.6, CREAM, 0), ('Indian Ocean', 548, 366, 6.4, SOFT, 0), ('Great Rift Valley', 214, 168, 4.2, INK, -82), ('Lake Turkana', 221, 87, 4.6, INK, 62), ('The equator', 640, ey - 1.8, 4.2, CREAM, 0)):
    T(x, y, s, sz, 'R', 400, col, 'end' if s == 'The equator' else 'middle', True, rot=rot)
J = json.load(open(HERE + '/n08_places.json', encoding='utf-8'))
for nm, la, lo, side in J['towns']:
    x, y = pr(la, lo); big = nm == 'Nairobi'; pin = any(abs(s['at'][0] - la) + abs(s['at'][1] - lo) < .12 for s in J['stories']); off = 2.0 if pin else 0; dx, dy, an = {'e': (2.2 + off, 1.2, 'start'), 'w': (-2.2 - off, 1.2, 'end'), 'n': (0, -2.2 - off, 'middle'), 'sk': (3.6, 5.2, 'start'), 's': (0, 4.4 + off, 'middle'), 'se': (1.2, 4.6, 'start'), 'sw': (-4.6 - off, 4.6, 'end'), 'ww': (-3.6 - 1.6 * off, 1.2, 'end'), 'nw': (-1 - off, -2.4, 'end')}[side]
    a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{1.5 if big else .9}" fill="{INK}"/>'); T(x + dx, y + dy, nm, 4.4 if big else 3.2, 'L', 700 if big else 400, INK, an)
x, y = pr(-.15252, 37.30833); T(x + 3.6, y + 1.4, 'Mount Kenya', 3.6, 'L', 700, INK)
x, y = pr(-3.0758, 37.3533); a(f'<path d="M{x-2.4:.2f},{y+1.7:.2f}L{x:.2f},{y-2.4:.2f}L{x+2.4:.2f},{y+1.7:.2f}Z" fill="{SOFT}"/>'); T(x, y + 5.4, 'Kilimanjaro,', 3.0, 'L', 400, SOFT, 'middle'); T(x, y + 9, 'in Tanzania', 3.0, 'L', 400, SOFT, 'middle')
for s in J['stories']:                                                                            # a line from the place to its label, and the page in a red disc
    x, y = pr(*s['at']); lx, ly = s['disc']; dark = s['dark']; pts = [(x, y)] + [tuple(e) for e in s.get('via', [])] + [(lx, ly)]
    p = ' '.join(f'{q[0]:.2f},{q[1]:.2f}' for q in pts); a(f'<polyline points="{p}" fill="none" stroke="{INK}" stroke-width="1.1"/>'); a(f'<polyline points="{p}" fill="none" stroke="{RED}" stroke-width=".55"/>')
for s in J['stories']:
    x, y = pr(*s['at']); a(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="2.1" fill="{RED}" stroke="#fff" stroke-width=".7"/>')
for s in J['stories']:
    lx, ly = s['disc']; a(f'<circle cx="{lx}" cy="{ly}" r="6.2" fill="{RED}"/>'); T(lx, ly + 2.75, str(s['page']), 8.4, 'P', 700, '#fff', 'middle')
for lab, x, y in J['notes']: T(x, y, lab, 3.0, 'L', 400, SOFT if y < 40 else CREAM)
kx, ky = 546, 388
for i, (lab, d) in enumerate((('Border of Kenya', 'k'), ('Border in dispute', 'd'), ('Sea border set in 2021', 's'), ('Railway of 1901', 'r'))):
    y = ky + i * 5.4
    a({'k': f'<path d="M{kx},{y}h9v3h-9z" fill="{CREAM}"/>', 'd': f'<path d="M{kx},{y+1.5}h9" stroke="{CREAM}" stroke-width=".7" stroke-dasharray="2.2,1.5"/>', 's': f'<path d="M{kx+.4},{y+1.5}h9" stroke="{SOFT}" stroke-width=".9" stroke-dasharray=".01,2" stroke-linecap="round"/>',
       'r': f'<path d="M{kx},{y+1.5}h9" stroke="{RED}" stroke-width="2"/><path d="M{kx},{y+1.5}h9" stroke="#fff" stroke-width=".9" stroke-dasharray="2.2,2.2"/>'}[d]); T(kx + 12, y + 2.6, lab, 3.1, 'L', 400, CREAM)
sx = 546; sy = 381; a(f'<path d="M{sx},{sy-1.6}v3.2M{sx},{sy}H{sx+200/2.7:.2f}M{sx+200/2.7:.2f},{sy-1.6}v3.2M{sx+100/2.7:.2f},{sy-1}v2" stroke="{CREAM}" stroke-width=".5" fill="none"/>'); T(sx, sy - 3, '0', 3, fill=CREAM); T(sx + 100 / 2.7, sy - 3, '100', 3, fill=CREAM, an='middle'); T(sx + 200 / 2.7, sy - 3, '200 km', 3, fill=CREAM, an='middle')
body = ''.join(o)
def out(p, x, w): open(p, 'w', encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{H}mm" viewBox="{x} 0 {w} {H}">{body}</svg>'); print(p, os.path.getsize(p))
out(sys.argv[1], 0, 322); out(sys.argv[2], 322, 322)
if len(sys.argv) > 3: out(sys.argv[3], 0, 644)
